#!/usr/bin/env python3
"""Low-memory exact simple-cycle finder for lengths L = 2^k.

T-045. EMPIRICAL_OBSERVATION / CANDIDATE_RESULT only after unit tests actually
run. This file does not, by itself, say anything about Exoo g420 or the
Erdős–Gyárfás conjecture.

This module never builds a SAT CNF and never calls the pinned verifier's SAT
path or its full verify function. Do not edit the pinned verifier.

Statuses per length
-------------------
SAT           a witness was returned and validated as a simple L-cycle
UNSAT         the exact search completed with no such cycle
INCONCLUSIVE  timeout, RSS budget, exception, or any incomplete search

Timeout / MemoryError / RSS-budget abort is never reported as UNSAT.

Memory
------
Primary algorithm is a bitmask DFS whose extra memory is the current path
of length at most L plus an integer visited mask (n bits). It does not
store all L/2-paths. Optional C8/C16 MITM is memory-capped; on cap it
falls back to DFS rather than growing. C4 uses n integer bitsets.

Lossless symmetry breaking (must remain existence-lossless)
-----------------------------------------------------------
For the DFS, every simple cycle has a unique minimum vertex index `start`.
We only search cycles that contain `start` as that minimum, so vertices
with index < start are forbidden, and we never start a cycle at a vertex
after a smaller vertex of that cycle. Orientation is fixed by requiring
the first hop index < the last hop index. Each undirected simple cycle is
therefore considered exactly once. This does not remove any cycle.

The optional MITM uses the same unique-minimum start vertex. Paths of
length L/2 from start to an endpoint t>start are paired when their
interiors are disjoint. If the per-start bucket of stored paths would
exceed --mitm-max-paths, MITM is abandoned for that L and DFS runs
instead. A completed DFS (or a completed MITM that never hit the cap)
is required before UNSAT.

CLI refuses to open a path whose name contains exoo_g420 unless
--allow-g420 is given. T-045 must not pass that flag.
"""
from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable

DEFAULT_LENGTHS = (4, 8, 16, 32, 64, 128, 256)
STATUS_SAT = "SAT"
STATUS_UNSAT = "UNSAT"
STATUS_INCONCLUSIVE = "INCONCLUSIVE"


class SearchCutoff(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


def now_rss_kb() -> int:
    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return int(line.split()[1])
    except Exception:
        pass
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def peak_rss_kb() -> int:
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def normalize_edges(n: int, edges: Iterable[Iterable[int]]) -> list[tuple[int, int]]:
    seen: set[tuple[int, int]] = set()
    out: list[tuple[int, int]] = []
    for e in edges:
        u, v = int(e[0]), int(e[1])
        if u == v:
            raise ValueError("loop at vertex %d" % u)
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("edge (%d, %d) outside [0, %d)" % (u, v, n))
        a, b = (u, v) if u < v else (v, u)
        if (a, b) not in seen:
            seen.add((a, b))
            out.append((a, b))
    return out


def adj_lists(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for row in adj:
        row.sort()
    return adj


def adj_bits(n: int, edges: list[tuple[int, int]]) -> list[int]:
    bits = [0] * n
    for u, v in edges:
        bits[u] |= 1 << v
        bits[v] |= 1 << u
    return bits


def is_simple_cycle(n: int, bits: list[int], path: list[int], expected: int) -> tuple[bool, str]:
    if len(path) != expected:
        return False, "length %d != expected %d" % (len(path), expected)
    if expected < 3:
        return False, "length < 3"
    if len(set(path)) != len(path):
        return False, "not simple"
    if any(not (0 <= v < n) for v in path):
        return False, "vertex out of range"
    for i, u in enumerate(path):
        v = path[(i + 1) % len(path)]
        if not (bits[u] >> v) & 1:
            return False, "missing edge %d-%d" % (u, v)
    return True, "ok"


@dataclass
class LenResult:
    length: int
    status: str
    algorithm: str
    witness: list[int] | None
    wall_time_sec: float
    detail: str

    def as_dict(self) -> dict:
        d = asdict(self)
        d["treated_timeout_as_unsat"] = False
        return d


class Budget:
    def __init__(self, deadline: float | None, max_rss_kb: int | None):
        self.deadline = deadline
        self.max_rss_kb = max_rss_kb
        self.ops = 0

    def check(self, every: int = 4096) -> None:
        self.ops += 1
        if self.ops % every != 0:
            return
        if self.deadline is not None and time.perf_counter() >= self.deadline:
            raise SearchCutoff("timeout")
        if self.max_rss_kb is not None and now_rss_kb() >= self.max_rss_kb:
            raise SearchCutoff("rss_budget")


def find_c4(bits: list[int], budget: Budget) -> list[int] | None:
    """Exact: two vertices with at least two common neighbors yield a C4."""
    n = len(bits)
    for u in range(n):
        budget.check(every=1)
        bu = bits[u]
        for v in range(u + 1, n):
            common = bu & bits[v]
            if common.bit_count() >= 2:
                x = (common & -common).bit_length() - 1
                rest = common & ~(1 << x)
                y = (rest & -rest).bit_length() - 1
                return [u, x, v, y]
    return None


def find_cycle_dfs(
    adj: list[list[int]],
    bits: list[int],
    length: int,
    budget: Budget,
) -> list[int] | None:
    """Exact bitmask DFS. See module docstring for the SB argument."""
    n = len(adj)
    if length < 3 or length > n:
        return None
    found: list[int] | None = None

    def rec(start: int, curr: int, depth: int, mask: int, first_hop: int, path: list[int]) -> bool:
        nonlocal found
        budget.check()
        if depth == length:
            if first_hop < curr and (bits[curr] >> start) & 1:
                found = path.copy()
                return True
            return False
        remaining = length - depth
        tail = ((1 << n) - 1) ^ ((1 << (start + 1)) - 1)
        if (tail & ~mask).bit_count() < remaining:
            return False
        for nxt in adj[curr]:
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
        budget.check(every=1)
        start_bit = 1 << start
        for first in adj[start]:
            if first <= start:
                continue
            path = [start, first]
            if rec(start, first, 2, start_bit | (1 << first), first, path):
                return found
    return None


def find_cycle_mitm_capped(
    adj: list[list[int]],
    length: int,
    budget: Budget,
    max_paths: int,
) -> tuple[list[int] | None, bool]:
    """Memory-capped MITM on simple L/2-paths sharing only the endpoints.

    Returns (witness_or_None, completed).
    completed=False means the path cap was hit (or cutoff); caller must not
    treat a None witness as UNSAT. completed=True and None means this
    lossless MITM found no cycle (start = unique minimum vertex).
    """
    if length < 6 or length % 2 != 0:
        return None, False
    half = length // 2
    n = len(adj)
    stored = 0

    def paths_from(s: int):
        path = [s]
        mask = [1 << s]

        def dfs():
            budget.check()
            if len(path) == half + 1:
                yield path[-1], mask[0], tuple(path)
                return
            last = path[-1]
            for w in adj[last]:
                if w < s:
                    continue
                bit = 1 << w
                if mask[0] & bit:
                    continue
                path.append(w)
                mask[0] |= bit
                yield from dfs()
                mask[0] &= ~bit
                path.pop()

        yield from dfs()

    try:
        for s in range(n):
            budget.check(every=1)
            buckets: dict[int, list[tuple[int, tuple[int, ...]]]] = {}
            for end, mask, path in paths_from(s):
                if end <= s:
                    continue
                endpoint_bits = (1 << s) | (1 << end)
                for other_mask, other_path in buckets.get(end, ()):
                    if (mask & other_mask) == endpoint_bits:
                        verts = list(path) + list(reversed(other_path[1:-1]))
                        if len(verts) == length:
                            return verts, True
                lst = buckets.setdefault(end, [])
                lst.append((mask, path))
                stored += 1
                if stored > max_paths:
                    return None, False
        return None, True
    except SearchCutoff:
        return None, False


def search_length(
    n: int,
    adj: list[list[int]],
    bits: list[int],
    length: int,
    deadline: float | None,
    max_rss_kb: int | None,
    mitm_max_paths: int,
    use_mitm: bool,
) -> LenResult:
    t0 = time.perf_counter()
    budget = Budget(deadline, max_rss_kb)
    algo = "none"
    try:
        if length < 3 or length > n:
            return LenResult(
                length, STATUS_UNSAT, "range", None, time.perf_counter() - t0,
                "L out of range for this n; no simple L-cycle exists",
            )
        if length == 4:
            algo = "c4_common_neighbors"
            wit = find_c4(bits, budget)
        else:
            wit = None
            completed_mitm = False
            if use_mitm and length >= 8 and length % 2 == 0 and mitm_max_paths > 0:
                algo = "mitm_capped"
                wit, completed_mitm = find_cycle_mitm_capped(adj, length, budget, mitm_max_paths)
                if wit is None and not completed_mitm:
                    algo = "mitm_capped_then_dfs_bitmask"
                    budget_dfs = Budget(deadline, max_rss_kb)
                    wit = find_cycle_dfs(adj, bits, length, budget_dfs)
                elif wit is None and completed_mitm:
                    pass
            else:
                algo = "dfs_bitmask"
                wit = find_cycle_dfs(adj, bits, length, budget)
        dt = time.perf_counter() - t0
        if wit is not None:
            ok, detail = is_simple_cycle(n, bits, wit, length)
            if not ok:
                return LenResult(length, STATUS_INCONCLUSIVE, algo, wit, dt,
                                 "witness failed validation: " + detail)
            return LenResult(length, STATUS_SAT, algo, wit, dt, "simple cycle found")
        return LenResult(length, STATUS_UNSAT, algo, None, dt,
                         "exact search completed; no simple cycle of this length")
    except SearchCutoff as e:
        dt = time.perf_counter() - t0
        return LenResult(
            length, STATUS_INCONCLUSIVE, algo, None, dt,
            "incomplete search (%s); INCONCLUSIVE, not UNSAT" % e.reason,
        )
    except MemoryError:
        dt = time.perf_counter() - t0
        return LenResult(
            length, STATUS_INCONCLUSIVE, algo, None, dt,
            "MemoryError; INCONCLUSIVE, not UNSAT",
        )
    except Exception as e:
        dt = time.perf_counter() - t0
        return LenResult(
            length, STATUS_INCONCLUSIVE, algo, None, dt,
            "error %s: %s; INCONCLUSIVE, not UNSAT" % (type(e).__name__, e),
        )


def power_of_two_lengths(n: int, requested: list[int] | None = None) -> list[int]:
    if requested is None:
        return [L for L in DEFAULT_LENGTHS if L <= n]
    out = []
    for L in requested:
        L = int(L)
        if L < 3:
            continue
        if L & (L - 1) != 0:
            raise ValueError("length %d is not a power of two" % L)
        out.append(L)
    return out


def search_graph(
    n: int,
    edges: Iterable[Iterable[int]],
    lengths: list[int] | None = None,
    timeout_sec: float | None = None,
    max_rss_kb: int | None = None,
    mitm_max_paths: int = 200000,
    use_mitm: bool = True,
) -> dict:
    t0 = time.perf_counter()
    t_abs0 = time.perf_counter()
    e = normalize_edges(n, edges)
    adj = adj_lists(n, e)
    bits = adj_bits(n, e)
    degs = [len(row) for row in adj]
    Ls = power_of_two_lengths(n, lengths)
    results: list[LenResult] = []
    deadline_all = None if not timeout_sec else t_abs0 + float(timeout_sec)
    for L in Ls:
        if deadline_all is not None and time.perf_counter() >= deadline_all:
            results.append(LenResult(
                L, STATUS_INCONCLUSIVE, "not_started", None, 0.0,
                "global timeout before this length; INCONCLUSIVE, not UNSAT",
            ))
            continue
        results.append(search_length(
            n, adj, bits, L, deadline_all, max_rss_kb, mitm_max_paths, use_mitm,
        ))
    incomplete = [r.length for r in results if r.status == STATUS_INCONCLUSIVE]
    sat_len = [r.length for r in results if r.status == STATUS_SAT]
    unsat_len = [r.length for r in results if r.status == STATUS_UNSAT]
    return {
        "n": n,
        "n_edges": len(e),
        "min_degree": min(degs) if degs else 0,
        "max_degree": max(degs) if degs else 0,
        "regular": bool(degs) and min(degs) == max(degs),
        "lengths_requested": Ls,
        "per_length": [r.as_dict() for r in results],
        "sat_lengths": sat_len,
        "unsat_lengths_search_completed": unsat_len,
        "inconclusive_lengths": incomplete,
        "treated_timeout_as_unsat": False,
        "peak_rss_kb": peak_rss_kb(),
        "now_rss_kb": now_rss_kb(),
        "wall_time_sec": round(time.perf_counter() - t0, 6),
        "timeout_sec": timeout_sec,
        "max_rss_kb": max_rss_kb,
        "mitm_max_paths": mitm_max_paths,
        "note": (
            "Exact only where status is SAT or UNSAT. INCONCLUSIVE is not absence. "
            "This is not gold_accept and not a statement about Exoo g420 or the conjecture."
        ),
    }


def load_graph_json(path: str, allow_g420: bool = False) -> tuple[int, list]:
    p = Path(path)
    if "exoo_g420" in p.name.lower() and not allow_g420:
        raise SystemExit(
            "REFUSED: path looks like Exoo g420 (%s). T-045 must not run it. "
            "Pass --allow-g420 only under a later authorized envelope." % p
        )
    data = json.loads(p.read_text())
    if "n" not in data or "edges" not in data:
        raise ValueError("graph JSON must contain n and edges")
    return int(data["n"]), list(data["edges"])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Low-memory exact 2^k simple-cycle finder")
    ap.add_argument("--graph", required=True)
    ap.add_argument("--timeout", type=float, default=30.0, help="0 means no wall limit")
    ap.add_argument("--seed", type=int, default=0, help="reserved; exact search ignores it")
    ap.add_argument("--json-out", default=None)
    ap.add_argument("--lengths", default=None, help="comma-separated 2^k lengths; default all 2^k in 4..256 with L<=n")
    ap.add_argument("--max-rss-kb", type=int, default=None)
    ap.add_argument("--mitm-max-paths", type=int, default=200000)
    ap.add_argument("--no-mitm", action="store_true")
    ap.add_argument("--allow-g420", action="store_true", help="do not use on T-045")
    args = ap.parse_args(argv)
    n, edges = load_graph_json(args.graph, allow_g420=args.allow_g420)
    lengths = None if not args.lengths else [int(x) for x in args.lengths.split(",") if x.strip()]
    timeout = None if args.timeout == 0 else args.timeout
    result = search_graph(
        n, edges,
        lengths=lengths,
        timeout_sec=timeout,
        max_rss_kb=args.max_rss_kb,
        mitm_max_paths=args.mitm_max_paths,
        use_mitm=not args.no_mitm,
    )
    result["seed_ignored"] = args.seed
    result["graph_path"] = str(Path(args.graph).resolve())
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n")
    print(text)
    if result["inconclusive_lengths"]:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
