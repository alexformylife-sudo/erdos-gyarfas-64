#!/usr/bin/env python3
"""Independent golden verifier for the Erdős–Gyárfás conjecture (erdosproblems.com/64).

VERIFIER-owned, written from the mathematical definition only.
Do not import anything under the EXPERIMENTER code/ tree.

A finite undirected simple graph G with minimum degree at least 3 is a
candidate counterexample only if it contains no simple cycle whose length
is a power of two in the range 4 <= 2^k <= n.  Existence of each such
length is decided by two independent exact algorithms:

  A. bitmask-pruned depth-first search
  B. a PySAT encoding of exact-length simple-cycle existence (Cadical195)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

DEFAULT_LOG_PATH = Path(__file__).resolve().parent / "self_test_log.txt"
SOLVER_NAME = "Cadical195"


# ---------------------------------------------------------------------------
# Data types
# ---------------------------------------------------------------------------

@dataclass
class CheckItem:
    item: int
    name: str
    ok: bool
    detail: str


@dataclass
class CycleWitness:
    length: int
    algorithm: str
    vertices: list[Any]


@dataclass
class AlgoOutcome:
    length: int
    algorithm: str
    status: str  # SAT | UNSAT | TIMEOUT | ERROR | SKIPPED
    witness: list[Any] | None
    time_sec: float
    detail: str = ""


@dataclass
class VerificationResult:
    n: int | None
    vertices: list[Any]
    edges: list[list[Any]]
    adj: dict[str, list[Any]]
    min_degree: int | None
    degrees: dict[str, int]
    structural_ok: bool
    is_candidate_counterexample: bool
    checklist: list[CheckItem]
    power_of_two_lengths: list[int]
    algo_outcomes: list[AlgoOutcome]
    cycles_found: list[CycleWitness]
    disagreements: list[str]
    notes: list[str] = field(default_factory=list)

    def check_ok(self, item: int) -> bool:
        for c in self.checklist:
            if c.item == item:
                return c.ok
        return False

    def to_jsonable(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# Graph normalization
# ---------------------------------------------------------------------------

def _canon_edge(u: Any, v: Any) -> tuple[Any, Any]:
    return (u, v) if u <= v else (v, u)


def _as_vertex_list(vertices: Iterable[Any] | None) -> list[Any] | None:
    if vertices is None:
        return None
    return list(vertices)


def parse_graph(
    vertices: Iterable[Any] | None = None,
    edges: Iterable[Sequence[Any]] | None = None,
    adj: Mapping[Any, Iterable[Any]] | None = None,
) -> tuple[list[CheckItem], list[Any], list[tuple[Any, Any]], dict[Any, list[Any]], list[str]]:
    """Normalize and structurally inspect a graph.

    Returns (early_checks, vertex_list, undirected_edges, adj_lists, notes).
    early_checks covers items 1, 2, 3, 6 (item 4 is filled later once degrees
    are known).  The graph may still be returned in a best-effort form even
    when a structural check fails, so callers can quote a concrete witness
    of the defect (a loop, a parallel edge, an asymmetric pair).
    """
    notes: list[str] = []
    checks: list[CheckItem] = []
    raw_edge_list: list[tuple[Any, Any]] = []
    raw_adj: dict[Any, list[Any]] = {}
    provided_both = edges is not None and adj is not None

    if edges is not None:
        for e in edges:
            if e is None or len(e) != 2:
                checks.append(
                    CheckItem(
                        2,
                        "undirected_simple",
                        False,
                        f"edge {e!r} is not a 2-element record",
                    )
                )
                return checks, [], [], {}, notes
            raw_edge_list.append((e[0], e[1]))

    if adj is not None:
        for u, nbrs in adj.items():
            raw_adj[u] = list(nbrs)

    vertex_set: set[Any] = set()
    if vertices is not None:
        vlist_in = list(vertices)
        if len(vlist_in) != len(set(vlist_in)):
            checks.append(
                CheckItem(
                    1,
                    "finite_positive_n",
                    False,
                    f"vertex list has duplicates: {vlist_in!r}",
                )
            )
            return checks, [], [], {}, notes
        vertex_set.update(vlist_in)
    for u, v in raw_edge_list:
        vertex_set.add(u)
        vertex_set.add(v)
    for u, nbrs in raw_adj.items():
        vertex_set.add(u)
        vertex_set.update(nbrs)

    # Item 1: n is a finite positive integer.
    try:
        n = len(vertex_set)
    except TypeError:
        n = -1
    if n < 1:
        checks.append(
            CheckItem(1, "finite_positive_n", False, f"n={n} is not a finite positive integer")
        )
        vlist: list[Any] = []
    else:
        # Stable, comparable order when possible.
        try:
            vlist = sorted(vertex_set)
        except TypeError:
            vlist = list(vertex_set)
        checks.append(CheckItem(1, "finite_positive_n", True, f"n={n}"))

    # Collect loops and multi-edges from each source independently.
    loops: list[Any] = []
    multi_from_edges: list[tuple[Any, Any]] = []
    multi_from_adj: list[tuple[Any, Any]] = []
    asymmetric: list[tuple[Any, Any]] = []

    edge_mult: dict[tuple[Any, Any], int] = {}
    for u, v in raw_edge_list:
        if u == v:
            loops.append(u)
            continue
        key = _canon_edge(u, v)
        edge_mult[key] = edge_mult.get(key, 0) + 1
    for key, c in sorted(edge_mult.items(), key=lambda kv: (str(kv[0]), kv[1])):
        if c > 1:
            multi_from_edges.append(key)

    adj_sets: dict[Any, set[Any]] = {u: set() for u in vlist}
    adj_lists: dict[Any, list[Any]] = {u: [] for u in vlist}
    for u, nbrs in raw_adj.items():
        seen_here: dict[Any, int] = {}
        for v in nbrs:
            if u == v:
                loops.append(u)
            seen_here[v] = seen_here.get(v, 0) + 1
        for v, c in seen_here.items():
            if u != v and c > 1:
                multi_from_adj.append(_canon_edge(u, v))
            if u != v:
                adj_sets.setdefault(u, set()).add(v)
                if v not in adj_lists.setdefault(u, []):
                    adj_lists[u].append(v)

    # If only edges were given, build adj from the normalized simple pairs
    # (multiplicity is remembered separately for the multi-edge check).
    if edges is not None and adj is None:
        adj_sets = {u: set() for u in vlist}
        adj_lists = {u: [] for u in vlist}
        for u, v in raw_edge_list:
            if u == v:
                continue
            adj_sets.setdefault(u, set()).add(v)
            adj_sets.setdefault(v, set()).add(u)
        for u in vlist:
            nbrs = sorted(adj_sets[u], key=lambda x: (str(type(x)), str(x)))
            adj_lists[u] = nbrs

    # If only adj was given, derive the undirected edge set from it.
    if adj is not None and edges is None:
        edge_mult = {}
        for u, nbrs in adj_sets.items():
            for v in nbrs:
                if u == v:
                    continue
                if v not in adj_sets or u not in adj_sets[v]:
                    asymmetric.append((u, v))
                elif u < v or (not (v < u) and str(u) <= str(v)):
                    # count each undirected pair once when the listing is symmetric
                    key = _canon_edge(u, v)
                    edge_mult[key] = 1
        # Asymmetry: an arc listed only in one direction is not a valid
        # undirected simple graph.  Still record the listed pairs.
        if asymmetric:
            for u, v in asymmetric:
                key = _canon_edge(u, v)
                edge_mult[key] = edge_mult.get(key, 0) or 1

    # If both were given, they must describe the exact same undirected edge set.
    consistency_ok = True
    consistency_detail = "adjacency list and edge set are consistent"
    if provided_both:
        edges_as_set = {k for k, c in edge_mult.items() if c >= 1}
        # Rebuild edge set from the supplied edge list only (normalized, loops dropped).
        edges_as_set = set()
        for u, v in raw_edge_list:
            if u != v:
                edges_as_set.add(_canon_edge(u, v))
        adj_as_set: set[tuple[Any, Any]] = set()
        for u, nbrs in adj_sets.items():
            for v in nbrs:
                if u != v:
                    adj_as_set.add(_canon_edge(u, v))
        if edges_as_set != adj_as_set:
            consistency_ok = False
            only_edges = sorted(edges_as_set - adj_as_set, key=str)
            only_adj = sorted(adj_as_set - edges_as_set, key=str)
            consistency_detail = (
                "adjacency list and edge set disagree; "
                f"only_in_edges={only_edges!r} only_in_adj={only_adj!r}"
            )
        # Also demand that the adj listing is symmetric.
        for u, nbrs in adj_sets.items():
            for v in nbrs:
                if u != v and u not in adj_sets.get(v, set()):
                    asymmetric.append((u, v))
                    consistency_ok = False
                    consistency_detail = (
                        consistency_detail
                        + f"; asymmetric adjacency ({u!r}->{v!r})"
                    )

    # Item 3 first (loops / multi-edges), then item 2 (undirected simple).
    unique_loops = []
    seen_l = set()
    for u in loops:
        if u not in seen_l:
            unique_loops.append(u)
            seen_l.add(u)
    unique_multi = []
    seen_m = set()
    for key in multi_from_edges + multi_from_adj:
        if key not in seen_m:
            unique_multi.append(key)
            seen_m.add(key)

    no_loops = len(unique_loops) == 0
    no_multi = len(unique_multi) == 0
    if no_loops and no_multi:
        checks.append(CheckItem(3, "no_loops_no_multiedges", True, "no loops and no parallel edges"))
    else:
        checks.append(
            CheckItem(
                3,
                "no_loops_no_multiedges",
                False,
                f"loops={unique_loops!r} parallel_edges={unique_multi!r}",
            )
        )

    undirected_ok = no_loops and no_multi and not asymmetric and consistency_ok
    if undirected_ok:
        checks.append(
            CheckItem(2, "undirected_simple", True, "undirected simple graph; edge set is symmetric")
        )
    else:
        reasons = []
        if unique_loops:
            reasons.append(f"loops={unique_loops!r}")
        if unique_multi:
            reasons.append(f"parallel_edges={unique_multi!r}")
        if asymmetric:
            reasons.append(f"asymmetric={asymmetric!r}")
        if not consistency_ok:
            reasons.append(consistency_detail)
        checks.append(
            CheckItem(
                2,
                "undirected_simple",
                False,
                "; ".join(reasons) if reasons else "not an undirected simple graph",
            )
        )

    checks.append(CheckItem(6, "adj_edge_consistent", consistency_ok, consistency_detail))

    # Canonical edge list for a simple undirected graph (or best-effort).
    if edges is not None and adj is None:
        canon_edges = sorted({_canon_edge(u, v) for u, v in raw_edge_list if u != v}, key=str)
    elif adj is not None and edges is None:
        canon_edges = sorted(
            {
                _canon_edge(u, v)
                for u, nbrs in adj_sets.items()
                for v in nbrs
                if u != v and (u < v or (not (v < u) and str(u) <= str(v)))
            },
            key=str,
        )
        # Include asymmetric pairs too, once.
        extra = {_canon_edge(u, v) for u, v in asymmetric}
        canon_edges = sorted(set(canon_edges) | extra, key=str)
    else:
        # both or neither
        if edges is not None:
            canon_edges = sorted({_canon_edge(u, v) for u, v in raw_edge_list if u != v}, key=str)
        else:
            canon_edges = []
            if not vlist:
                notes.append("no vertices, no edges, no adjacency list were provided")

    # Make adj symmetric in the returned structure only when the input was
    # already a valid simple undirected graph; otherwise keep listed arcs.
    if undirected_ok:
        adj_lists = {u: [] for u in vlist}
        adj_sets = {u: set() for u in vlist}
        for u, v in canon_edges:
            adj_sets[u].add(v)
            adj_sets[v].add(u)
        for u in vlist:
            adj_lists[u] = sorted(adj_sets[u], key=lambda x: (str(type(x)), str(x)))

    return checks, vlist, canon_edges, adj_lists, notes


def _degrees(adj_lists: Mapping[Any, Sequence[Any]]) -> dict[Any, int]:
    return {u: len(nbrs) for u, nbrs in adj_lists.items()}


def power_of_two_lengths(n: int) -> list[int]:
    lengths: list[int] = []
    k = 2
    while True:
        L = 1 << k
        if L > n:
            break
        if L >= 4:
            lengths.append(L)
        k += 1
    return lengths


# ---------------------------------------------------------------------------
# Witness checker (shared, used to validate both algorithms' outputs)
# ---------------------------------------------------------------------------

def is_simple_cycle(
    path: Sequence[Any],
    adj_sets: Mapping[Any, set[Any]],
    expected_length: int | None = None,
) -> tuple[bool, str]:
    if expected_length is not None and len(path) != expected_length:
        return False, f"path length {len(path)} != expected {expected_length}"
    if len(path) < 3:
        return False, f"path length {len(path)} < 3"
    if len(set(path)) != len(path):
        return False, f"path is not simple: {list(path)!r}"
    for i, u in enumerate(path):
        v = path[(i + 1) % len(path)]
        if v not in adj_sets.get(u, set()):
            return False, f"missing edge {u!r}-{v!r} on path {list(path)!r}"
    return True, "ok"


# ---------------------------------------------------------------------------
# Algorithm A: bitmask-pruned DFS
# ---------------------------------------------------------------------------

def find_cycle_dfs(
    vlist: Sequence[Any],
    adj_lists: Mapping[Any, Sequence[Any]],
    length: int,
) -> AlgoOutcome:
    t0 = time.perf_counter()
    n = len(vlist)
    if length < 4 or length > n:
        return AlgoOutcome(length, "dfs_bitmask", "UNSAT", None, time.perf_counter() - t0, "length out of range")

    index = {v: i for i, v in enumerate(vlist)}
    adj_idx: list[list[int]] = [[] for _ in range(n)]
    for u, nbrs in adj_lists.items():
        ui = index[u]
        for v in nbrs:
            adj_idx[ui].append(index[v])
    for row in adj_idx:
        row.sort()

    # Search only for cycles whose minimum-index vertex is the start, and
    # whose first hop has a smaller index than the last hop (orientation).
    # The visited set is a Python int bitmask (works for n > 64 as well).
    found_path: list[int] | None = None

    def rec(start: int, curr: int, depth: int, mask: int, first_hop: int, path: list[int]) -> bool:
        nonlocal found_path
        if depth == length:
            # Close the cycle: last vertex must be adjacent to start, and
            # first_hop < last to fix orientation (start is already min).
            last = curr
            if first_hop < last and start in adj_idx[last]:
                found_path = path.copy()
                return True
            return False
        remaining = length - depth
        # Bit pruning: every unused neighbour of `curr` that is allowed to
        # appear in the cycle must have index > start (start is the minimum).
        # If too few candidates remain globally, abort.
        # Global remaining-vertex bound:
        # vertices with index > start that are not yet used, plus no others.
        # A cheap upper bound: popcount of bits strictly above `start`.
        # (We cannot use vertices 0..start-1 at all.)
        # Number of still-allowed unused vertices (indices start+1..n-1):
        allowed_unvisited = 0
        # Compute popcount of the free tail bits.  mask bits 0..start are
        # either the start bit or unused-and-forbidden; only start is set
        # among 0..start.
        tail = ((1 << n) - 1) ^ ((1 << (start + 1)) - 1)
        free_tail = tail & ~mask
        allowed_unvisited = free_tail.bit_count()
        if allowed_unvisited < remaining:
            return False

        for nxt in adj_idx[curr]:
            if nxt <= start:
                continue
            bit = 1 << nxt
            if mask & bit:
                continue
            path.append(nxt)
            if rec(start, nxt, depth + 1, mask | bit, first_hop, path):
                return True
            path.pop()
        return False

    for start in range(n):
        start_bit = 1 << start
        for first in adj_idx[start]:
            if first <= start:
                continue
            path = [start, first]
            if rec(start, first, 2, start_bit | (1 << first), first, path):
                labels = [vlist[i] for i in found_path] if found_path is not None else [vlist[i] for i in path]
                adj_sets = {u: set(adj_lists[u]) for u in vlist}
                ok, detail = is_simple_cycle(labels, adj_sets, expected_length=length)
                dt = time.perf_counter() - t0
                if not ok:
                    return AlgoOutcome(length, "dfs_bitmask", "ERROR", labels, dt, f"DFS witness failed validation: {detail}")
                return AlgoOutcome(length, "dfs_bitmask", "SAT", labels, dt, "simple cycle found")
    dt = time.perf_counter() - t0
    return AlgoOutcome(length, "dfs_bitmask", "UNSAT", None, dt, "no simple cycle of this length")


# ---------------------------------------------------------------------------
# Algorithm B: independent PySAT encoding
# ---------------------------------------------------------------------------

def _cadical_solve_unbounded(
    clauses: list[list[int]],
    pos_var: list[list[int]],
    vlist: Sequence[Any],
    adj_lists: Mapping[Any, Sequence[Any]],
    length: int,
) -> AlgoOutcome:
    """Run Cadical195 to completion (no time_limit keyword; this build rejects it)."""
    t0 = time.perf_counter()
    from pysat.solvers import Cadical195

    n = len(vlist)
    try:
        solver = Cadical195(bootstrap_with=clauses)
    except Exception as exc:
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "ERROR",
            None,
            time.perf_counter() - t0,
            f"Cadical195 constructor failed: {exc}",
        )
    try:
        # Cadical195.solve(self, assumptions=[]) in this pysat 1.9.dev25
        # build: it does not accept time_limit.  Limited/interrupt APIs are
        # also unsupported ("Limited solve is currently unsupported by CaDiCaL").
        sat = solver.solve()
        if sat is None:
            return AlgoOutcome(
                length,
                "pysat_cadical195",
                "TIMEOUT",
                None,
                time.perf_counter() - t0,
                "solver.solve() returned None",
            )
        if not sat:
            return AlgoOutcome(
                length,
                "pysat_cadical195",
                "UNSAT",
                None,
                time.perf_counter() - t0,
                "CNF is unsatisfiable",
            )
        model = solver.get_model() or []
        assigned = set(x for x in model if x > 0)
        path_idx: list[int] = []
        for pos in range(length):
            hits = [v for v in range(n) if pos_var[pos][v] in assigned]
            if len(hits) != 1:
                return AlgoOutcome(
                    length,
                    "pysat_cadical195",
                    "ERROR",
                    None,
                    time.perf_counter() - t0,
                    f"model does not assign exactly one vertex at position {pos}: {hits}",
                )
            path_idx.append(hits[0])
        labels = [vlist[i] for i in path_idx]
        adj_sets = {u: set(adj_lists[u]) for u in vlist}
        ok, detail = is_simple_cycle(labels, adj_sets, expected_length=length)
        if not ok:
            return AlgoOutcome(
                length,
                "pysat_cadical195",
                "ERROR",
                labels,
                time.perf_counter() - t0,
                f"SAT witness failed validation: {detail}",
            )
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "SAT",
            labels,
            time.perf_counter() - t0,
            "simple cycle extracted from SAT model",
        )
    except Exception as exc:
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "ERROR",
            None,
            time.perf_counter() - t0,
            f"solver raised: {type(exc).__name__}: {exc}",
        )
    finally:
        try:
            solver.delete()
        except Exception:
            pass


def _cadical_child(
    q: Any,
    clauses: list[list[int]],
    pos_var: list[list[int]],
    vlist: list[Any],
    adj_lists: dict[Any, list[Any]],
    length: int,
) -> None:
    try:
        q.put(_cadical_solve_unbounded(clauses, pos_var, vlist, adj_lists, length))
    except Exception as exc:  # pragma: no cover
        q.put(
            AlgoOutcome(
                length,
                "pysat_cadical195",
                "ERROR",
                None,
                0.0,
                f"SAT child raised: {type(exc).__name__}: {exc}",
            )
        )


def _cadical_solve_with_optional_limit(
    clauses: list[list[int]],
    pos_var: list[list[int]],
    vlist: Sequence[Any],
    adj_lists: Mapping[Any, Sequence[Any]],
    length: int,
    time_limit_sec: float | None,
) -> AlgoOutcome:
    """Solve in-process, or under a process-level wall-clock limit.

    A wall-clock overrun is reported as TIMEOUT, never as ERROR or UNSAT.
    The default self-test path passes time_limit_sec=None and stays in-process.
    """
    if time_limit_sec is None:
        return _cadical_solve_unbounded(clauses, pos_var, vlist, adj_lists, length)

    t0 = time.perf_counter()
    if time_limit_sec <= 0:
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "TIMEOUT",
            None,
            time.perf_counter() - t0,
            f"process-level SAT time limit {time_limit_sec}s was already non-positive",
        )

    import multiprocessing

    ctx = multiprocessing.get_context("fork")
    q = ctx.Queue()
    # Materialize picklable containers for the child.
    vlist_l = list(vlist)
    adj_l = {u: list(adj_lists[u]) for u in vlist_l}
    proc = ctx.Process(
        target=_cadical_child,
        args=(q, clauses, pos_var, vlist_l, adj_l, length),
    )
    proc.start()
    proc.join(time_limit_sec)
    if proc.is_alive():
        proc.terminate()
        proc.join(2.0)
        if proc.is_alive():
            proc.kill()
            proc.join(1.0)
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "TIMEOUT",
            None,
            time.perf_counter() - t0,
            f"process-level SAT time limit {time_limit_sec}s exceeded",
        )
    try:
        outcome = q.get_nowait()
    except Exception:
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "ERROR",
            None,
            time.perf_counter() - t0,
            f"SAT child exited without a result (exitcode={proc.exitcode})",
        )
    if not isinstance(outcome, AlgoOutcome):
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "ERROR",
            None,
            time.perf_counter() - t0,
            f"SAT child returned unexpected payload: {type(outcome)!r}",
        )
    # Keep the child's SAT/UNSAT/ERROR verdict, but report parent wall time
    # (includes process start) so TIMEOUT vs finish is comparable.
    outcome.time_sec = time.perf_counter() - t0
    return outcome


def find_cycle_sat(
    vlist: Sequence[Any],
    adj_lists: Mapping[Any, Sequence[Any]],
    length: int,
    time_limit_sec: float | None = None,
) -> AlgoOutcome:
    t0 = time.perf_counter()
    n = len(vlist)
    if length < 4 or length > n:
        return AlgoOutcome(length, "pysat_cadical195", "UNSAT", None, time.perf_counter() - t0, "length out of range")

    try:
        from pysat.formula import IDPool
    except Exception as exc:  # pragma: no cover - environment failure
        return AlgoOutcome(
            length,
            "pysat_cadical195",
            "ERROR",
            None,
            time.perf_counter() - t0,
            f"failed to import PySAT/IDPool: {exc}",
        )

    index = {v: i for i, v in enumerate(vlist)}
    undirected: set[tuple[int, int]] = set()
    for u, nbrs in adj_lists.items():
        ui = index[u]
        for v in nbrs:
            vi = index[v]
            if ui != vi:
                undirected.add((ui, vi) if ui < vi else (vi, ui))

    def adjacent(a: int, b: int) -> bool:
        return (a, b) in undirected or (b, a) in undirected

    pool = IDPool()

    def p(pos: int, v: int) -> int:
        return pool.id(("pos", pos, v))

    clauses: list[list[int]] = []

    # Exactly one vertex at each position (pairwise encoding, no auxiliary vars).
    for pos in range(length):
        lits = [p(pos, v) for v in range(n)]
        clauses.append(lits)  # at least one
        for i in range(n):
            for j in range(i + 1, n):
                clauses.append([-lits[i], -lits[j]])

    # Each vertex occupies at most one position (simple cycle).
    for v in range(n):
        lits = [p(pos, v) for pos in range(length)]
        for i in range(length):
            for j in range(i + 1, length):
                clauses.append([-lits[i], -lits[j]])

    # Consecutive positions (including wrap-around) must be adjacent in G.
    for pos in range(length):
        nxt = (pos + 1) % length
        for u in range(n):
            for v in range(n):
                if u == v or not adjacent(u, v):
                    clauses.append([-p(pos, u), -p(nxt, v)])

    # Symmetry breaking: position 0 holds the minimum-index vertex of the cycle.
    for u in range(n):
        for v in range(u):
            for pos in range(1, length):
                clauses.append([-p(0, u), -p(pos, v)])

    # Orientation: label at position 1 is strictly smaller than at position L-1.
    for a in range(n):
        for b in range(n):
            if a >= b:
                clauses.append([-p(1, a), -p(length - 1, b)])

    pos_var = [[p(pos, v) for v in range(n)] for pos in range(length)]
    outcome = _cadical_solve_with_optional_limit(
        clauses, pos_var, vlist, adj_lists, length, time_limit_sec
    )
    # If CNF construction itself was cheap, keep the solver-reported time
    # already stored on the outcome (includes process overhead when limited).
    return outcome


# ---------------------------------------------------------------------------
# Top-level verify
# ---------------------------------------------------------------------------

def verify(
    vertices: Iterable[Any] | None = None,
    edges: Iterable[Sequence[Any]] | None = None,
    adj: Mapping[Any, Iterable[Any]] | None = None,
    sat_time_limit_sec: float | None = None,
) -> VerificationResult:
    checks, vlist, canon_edges, adj_lists, notes = parse_graph(vertices, edges, adj)
    n = len(vlist) if vlist else 0
    deg = _degrees(adj_lists) if adj_lists else {}
    min_deg = min(deg.values()) if deg else None

    # Item 4: every vertex has degree >= 3.  Applied only when we have a
    # well-defined vertex set; if the graph already failed to be a simple
    # undirected graph we still report the numerical degrees we can see.
    if n < 1:
        checks.append(CheckItem(4, "min_degree_at_least_3", False, "no vertices, degrees undefined"))
    elif min_deg is not None and min_deg >= 3:
        checks.append(CheckItem(4, "min_degree_at_least_3", True, f"min_degree={min_deg}"))
    else:
        bad = {u: d for u, d in deg.items() if d < 3}
        checks.append(
            CheckItem(
                4,
                "min_degree_at_least_3",
                False,
                f"min_degree={min_deg}; vertices with deg<3: {bad!r}",
            )
        )

    # Sort checklist by item number, keeping first write of each item.
    checks_by_item: dict[int, CheckItem] = {}
    for c in checks:
        checks_by_item.setdefault(c.item, c)
    ordered = [checks_by_item[i] for i in sorted(checks_by_item)]

    structural_simple = all(checks_by_item[i].ok for i in (1, 2, 3, 6) if i in checks_by_item)
    lengths = power_of_two_lengths(n) if n else []
    outcomes: list[AlgoOutcome] = []
    cycles: list[CycleWitness] = []
    disagreements: list[str] = []

    if not structural_simple:
        # Items 5 and 7 cannot be certified on a non-graph / non-simple input.
        checks_by_item[5] = CheckItem(
            5,
            "no_power_of_two_simple_cycles",
            False,
            "skipped: input is not a finite undirected simple graph",
        )
        checks_by_item[7] = CheckItem(
            7,
            "dual_algorithm_agreement",
            False,
            "skipped: input is not a finite undirected simple graph",
        )
        notes.append("cycle algorithms were not run because structural checks 1/2/3/6 failed")
    else:
        adj_sets = {u: set(adj_lists[u]) for u in vlist}
        for L in lengths:
            dfs_out = find_cycle_dfs(vlist, adj_lists, L)
            sat_out = find_cycle_sat(vlist, adj_lists, L, time_limit_sec=sat_time_limit_sec)
            outcomes.extend([dfs_out, sat_out])
            if dfs_out.status == "SAT" and dfs_out.witness:
                cycles.append(CycleWitness(L, dfs_out.algorithm, list(dfs_out.witness)))
            if sat_out.status == "SAT" and sat_out.witness:
                cycles.append(CycleWitness(L, sat_out.algorithm, list(sat_out.witness)))
            if dfs_out.status != sat_out.status:
                disagreements.append(
                    f"L={L}: DFS={dfs_out.status} ({dfs_out.detail}) vs SAT={sat_out.status} ({sat_out.detail})"
                )
            # If either algorithm failed to give a definitive SAT/UNSAT, that
            # is also a disagreement with the "exact, no timeout" requirement.
            if dfs_out.status not in {"SAT", "UNSAT"} or sat_out.status not in {"SAT", "UNSAT"}:
                disagreements.append(
                    f"L={L}: non-definitive status DFS={dfs_out.status} SAT={sat_out.status}"
                )

        found_lengths = sorted({w.length for w in cycles})
        if disagreements:
            checks_by_item[7] = CheckItem(
                7,
                "dual_algorithm_agreement",
                False,
                "; ".join(disagreements),
            )
            checks_by_item[5] = CheckItem(
                5,
                "no_power_of_two_simple_cycles",
                False,
                "dual algorithms disagreed or did not finish; cycle absence is not certified",
            )
        else:
            checks_by_item[7] = CheckItem(
                7,
                "dual_algorithm_agreement",
                True,
                "DFS bitmask and PySAT/Cadical195 agree on every 4 <= 2^k <= n",
            )
            if found_lengths:
                # Quote one validated witness per length (prefer DFS order).
                quoted = []
                seen = set()
                for w in cycles:
                    if w.length not in seen:
                        quoted.append(f"C{w.length} via {w.algorithm}: {w.vertices}")
                        seen.add(w.length)
                checks_by_item[5] = CheckItem(
                    5,
                    "no_power_of_two_simple_cycles",
                    False,
                    "found power-of-two simple cycles: " + "; ".join(quoted),
                )
            else:
                checks_by_item[5] = CheckItem(
                    5,
                    "no_power_of_two_simple_cycles",
                    True,
                    f"no simple cycle of lengths {lengths} (vacuous if empty)",
                )

    ordered = [checks_by_item[i] for i in range(1, 8) if i in checks_by_item]
    all_ok = all(c.ok for c in ordered)
    return VerificationResult(
        n=n if n else None,
        vertices=list(vlist),
        edges=[list(e) for e in canon_edges],
        adj={str(u): list(adj_lists[u]) for u in vlist},
        min_degree=min_deg,
        degrees={str(u): d for u, d in deg.items()},
        structural_ok=structural_simple,
        is_candidate_counterexample=all_ok,
        checklist=ordered,
        power_of_two_lengths=lengths,
        algo_outcomes=outcomes,
        cycles_found=cycles,
        disagreements=disagreements,
        notes=notes,
    )


# ---------------------------------------------------------------------------
# Built-in fixtures (independent constructions)
# ---------------------------------------------------------------------------

def fixture_petersen() -> dict[str, Any]:
    """The Petersen graph on vertices 0..9.

    Outer 5-cycle 0-1-2-3-4-0, spokes 0-5,1-6,2-7,3-8,4-9, and inner
    pentagram 5-7-9-6-8-5.  It is 3-regular of order 10, so the relevant
    lengths are 4 and 8; it is well known to have girth 5 (no C4) and to
    contain 8-cycles.
    """
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
    ]
    return {"vertices": list(range(10)), "edges": edges}


def fixture_cycle(n: int) -> dict[str, Any]:
    edges = [(i, (i + 1) % n) for i in range(n)]
    return {"vertices": list(range(n)), "edges": edges}


def fixture_with_loop() -> dict[str, Any]:
    # K_4 plus a loop at vertex 0: would otherwise be 3-regular of order 4.
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 0)]
    return {"vertices": list(range(4)), "edges": edges}


def fixture_with_multiedge() -> dict[str, Any]:
    # K_4 with the edge {0,1} listed twice.
    edges = [(0, 1), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    return {"vertices": list(range(4)), "edges": edges}


# ---------------------------------------------------------------------------
# Pretty printing / self-test
# ---------------------------------------------------------------------------

def _fmt_check(c: CheckItem) -> str:
    flag = "TRUE " if c.ok else "FALSE"
    return f"  ({c.item}) {c.name}: {flag}  {c.detail}"


def print_result(name: str, result: VerificationResult) -> None:
    print(f"=== {name} ===")
    print(f"n={result.n}  min_degree={result.min_degree}  2^k lengths={result.power_of_two_lengths}")
    print(f"structural_ok={result.structural_ok}  is_candidate_counterexample={result.is_candidate_counterexample}")
    for c in result.checklist:
        print(_fmt_check(c))
    for o in result.algo_outcomes:
        wit = f" witness={o.witness}" if o.witness is not None else ""
        print(f"  algo {o.algorithm} L={o.length}: {o.status} ({o.time_sec:.6f}s) {o.detail}{wit}")
    if result.disagreements:
        print("  DISAGREEMENTS:")
        for d in result.disagreements:
            print(f"    - {d}")
    for n in result.notes:
        print(f"  note: {n}")
    print()


class _Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)
        return len(data)

    def flush(self):
        for s in self.streams:
            s.flush()


def run_self_tests() -> int:
    print("independent_eg_verifier self-test")
    print(f"python: {sys.executable}")
    print(f"solver: {SOLVER_NAME}")
    print(f"started_monotonic_s: {time.monotonic():.6f}")
    print()

    failures: list[str] = []

    def demand(cond: bool, msg: str) -> None:
        if cond:
            print(f"  [PASS] {msg}")
        else:
            print(f"  [FAIL] {msg}")
            failures.append(msg)

    # 1. Petersen must catch C8 (and both algorithms must agree; no C4).
    print("--- test: Petersen must report a C8 (positive control) ---")
    p = fixture_petersen()
    r = verify(vertices=p["vertices"], edges=p["edges"])
    print_result("Petersen", r)
    demand(r.n == 10, f"Petersen n==10 (got {r.n})")
    demand(r.check_ok(1) and r.check_ok(2) and r.check_ok(3) and r.check_ok(4) and r.check_ok(6),
           "Petersen passes structural checks 1,2,3,4,6")
    demand(r.check_ok(7), "Petersen dual algorithms agree on all 2^k lengths")
    demand(not r.check_ok(5), "Petersen is not a counterexample (a 2^k cycle exists)")
    c8_dfs = [o for o in r.algo_outcomes if o.length == 8 and o.algorithm == "dfs_bitmask"]
    c8_sat = [o for o in r.algo_outcomes if o.length == 8 and o.algorithm == "pysat_cadical195"]
    demand(len(c8_dfs) == 1 and c8_dfs[0].status == "SAT" and c8_dfs[0].witness is not None,
           f"DFS finds C8 (got {c8_dfs!r})")
    demand(len(c8_sat) == 1 and c8_sat[0].status == "SAT" and c8_sat[0].witness is not None,
           f"SAT finds C8 (got {c8_sat!r})")
    if c8_dfs and c8_dfs[0].witness:
        print(f"  DFS C8 witness: {c8_dfs[0].witness}")
    if c8_sat and c8_sat[0].witness:
        print(f"  SAT C8 witness: {c8_sat[0].witness}")
    c4_dfs = [o for o in r.algo_outcomes if o.length == 4 and o.algorithm == "dfs_bitmask"]
    c4_sat = [o for o in r.algo_outcomes if o.length == 4 and o.algorithm == "pysat_cadical195"]
    demand(c4_dfs and c4_dfs[0].status == "UNSAT", "DFS reports no C4 in Petersen")
    demand(c4_sat and c4_sat[0].status == "UNSAT", "SAT reports no C4 in Petersen")

    # 2. C5 intercepted because δ<3.
    print("--- test: C5 must be rejected because δ<3 ---")
    c5 = fixture_cycle(5)
    r5 = verify(vertices=c5["vertices"], edges=c5["edges"])
    print_result("C5", r5)
    demand(r5.n == 5, f"C5 n==5 (got {r5.n})")
    demand(r5.min_degree == 2, f"C5 min_degree==2 (got {r5.min_degree})")
    demand(not r5.check_ok(4), "C5 fails check 4 (min degree >= 3)")
    demand(not r5.is_candidate_counterexample, "C5 is not a candidate counterexample")

    # 3. C6 intercepted because δ<3.
    print("--- test: C6 must be rejected because δ<3 ---")
    c6 = fixture_cycle(6)
    r6 = verify(vertices=c6["vertices"], edges=c6["edges"])
    print_result("C6", r6)
    demand(r6.n == 6, f"C6 n==6 (got {r6.n})")
    demand(r6.min_degree == 2, f"C6 min_degree==2 (got {r6.min_degree})")
    demand(not r6.check_ok(4), "C6 fails check 4 (min degree >= 3)")
    demand(not r6.is_candidate_counterexample, "C6 is not a candidate counterexample")

    # 4. Loop intercepted.
    print("--- test: a loop must be rejected ---")
    fl = fixture_with_loop()
    rl = verify(vertices=fl["vertices"], edges=fl["edges"])
    print_result("K4_plus_loop", rl)
    demand(not rl.check_ok(3), "loop graph fails check 3 (no loops / no multi-edges)")
    demand(not rl.check_ok(2), "loop graph fails check 2 (undirected simple)")
    demand(not rl.is_candidate_counterexample, "loop graph is not a candidate counterexample")

    # 5. Multi-edge intercepted.
    print("--- test: a parallel edge must be rejected ---")
    fm = fixture_with_multiedge()
    rm = verify(vertices=fm["vertices"], edges=fm["edges"])
    print_result("K4_plus_multiedge", rm)
    demand(not rm.check_ok(3), "multi-edge graph fails check 3 (no loops / no multi-edges)")
    demand(not rm.check_ok(2), "multi-edge graph fails check 2 (undirected simple)")
    demand(not rm.is_candidate_counterexample, "multi-edge graph is not a candidate counterexample")

    print("--- summary ---")
    if failures:
        print(f"SELF-TEST FAILED: {len(failures)} assertion(s)")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("SELF-TEST PASSED: all required assertions hold")
    return 0


def load_graph_json(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("graph JSON must be an object with vertices/edges/adj")
    return data


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Independent Erdős–Gyárfás golden verifier")
    parser.add_argument("--self-test", action="store_true", help="run built-in fixtures and assertions")
    parser.add_argument("--graph", type=Path, default=None, help="JSON file with vertices/edges/adj")
    parser.add_argument(
        "--log",
        type=Path,
        default=DEFAULT_LOG_PATH,
        help="path for the self-test terminal log (default: verifiers/self_test_log.txt)",
    )
    parser.add_argument("--sat-time-limit", type=float, default=None, help="optional SAT wall-clock limit in seconds (process-level; overrun is TIMEOUT, not ERROR/UNSAT)")
    args = parser.parse_args(argv)

    if args.self_test:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        log_f = args.log.open("w", encoding="utf-8")
        tee = _Tee(sys.stdout, log_f)
        old = sys.stdout
        sys.stdout = tee  # type: ignore[assignment]
        try:
            rc = run_self_tests()
            print(f"log_path: {args.log}")
            return rc
        finally:
            sys.stdout = old
            log_f.close()

    if args.graph is None:
        parser.error("provide --self-test or --graph PATH")

    data = load_graph_json(args.graph)
    result = verify(
        vertices=data.get("vertices"),
        edges=data.get("edges"),
        adj=data.get("adj"),
        sat_time_limit_sec=args.sat_time_limit,
    )
    print_result(str(args.graph), result)
    print(json.dumps(result.to_jsonable(), ensure_ascii=False, indent=2, default=str))
    return 0 if result.is_candidate_counterexample else 2


if __name__ == "__main__":
    sys.exit(main())
