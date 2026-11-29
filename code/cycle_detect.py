#!/usr/bin/env python3
"""Exact 2^k-cycle detectors for the Erdős–Gyárfás search pipeline.

Algorithms
----------
- C4: common-neighborhood bitset test (two vertices with >= 2 common neighbors).
- C8 and longer even lengths: meet-in-the-middle on simple paths of length L/2
  that share only the two endpoints. The start vertex is required to be the
  minimum vertex of the cycle; this is existence-lossless symmetry breaking
  (every cycle has a unique minimum vertex).
- Optional reconstruction of one witnessing cycle.

This module is infrastructure. Running it is not a counterexample search and
does not imply any graph class is free of 2^k cycles.

CLI supports --seed (reserved for later randomized heuristics; the exact
detectors are deterministic), --timeout, and structured JSON output.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass
from typing import Iterable, Iterator


POWER_OF_TWO_LENGTHS = (4, 8, 16, 32, 64)


class TimeoutExpired(Exception):
    """Raised when a detector exceeds its wall-clock budget."""


@dataclass
class CycleHit:
    length: int
    vertices: list[int]

    def as_dict(self) -> dict:
        return {"length": self.length, "vertices": list(self.vertices)}


@dataclass
class DetectionResult:
    has_power_of_two_cycle: bool
    hits: list[CycleHit]
    checked_lengths: list[int]
    timed_out_lengths: list[int]
    wall_time_sec: float
    n: int
    m: int
    min_degree: int
    notes: str = ""

    def as_dict(self) -> dict:
        return {
            "has_power_of_two_cycle": self.has_power_of_two_cycle,
            "hits": [h.as_dict() for h in self.hits],
            "checked_lengths": self.checked_lengths,
            "timed_out_lengths": self.timed_out_lengths,
            "wall_time_sec": round(self.wall_time_sec, 6),
            "n": self.n,
            "m": self.m,
            "min_degree": self.min_degree,
            "notes": self.notes,
        }


def normalize_edges(n: int, edges: Iterable[Iterable[int]]) -> list[tuple[int, int]]:
    seen: set[tuple[int, int]] = set()
    out: list[tuple[int, int]] = []
    for e in edges:
        u, v = int(e[0]), int(e[1])
        if u == v:
            raise ValueError(f"loop at vertex {u} is not allowed in a simple graph")
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"edge {(u, v)} is outside [0, {n})")
        a, b = (u, v) if u < v else (v, u)
        if (a, b) not in seen:
            seen.add((a, b))
            out.append((a, b))
    return out


def adjacency_bitsets(n: int, edges: Iterable[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def adjacency_lists(n: int, edges: Iterable[tuple[int, int]]) -> list[list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for nbrs in adj:
        nbrs.sort()
    return adj


def degrees(adj_bits: list[int]) -> list[int]:
    return [bits.bit_count() for bits in adj_bits]


def min_degree_of(adj_bits: list[int]) -> int:
    if not adj_bits:
        return 0
    return min(degrees(adj_bits))


def edge_count(adj_bits: list[int]) -> int:
    return sum(bits.bit_count() for bits in adj_bits) // 2


def _deadline_guard(deadline: float | None) -> None:
    if deadline is not None and time.perf_counter() >= deadline:
        raise TimeoutExpired()


def find_c4(adj_bits: list[int], deadline: float | None = None) -> CycleHit | None:
    """Return one C4 if two vertices share at least two neighbors."""
    n = len(adj_bits)
    for u in range(n):
        _deadline_guard(deadline)
        bu = adj_bits[u]
        for v in range(u + 1, n):
            common = bu & adj_bits[v]
            if common.bit_count() >= 2:
                x = common.bit_count() and (common & -common).bit_length() - 1
                rest = common & ~(1 << x)
                y = (rest & -rest).bit_length() - 1
                return CycleHit(length=4, vertices=[u, x, v, y])
    return None


def _iter_simple_paths(
    adj_lists: list[list[int]],
    start: int,
    length_edges: int,
    forbidden_lt: int,
    deadline: float | None,
) -> Iterator[tuple[int, int, tuple[int, ...]]]:
    """Yield (end, mask, vertex_tuple) for simple paths with `length_edges` edges.

    Vertices strictly less than `forbidden_lt` are excluded (lossless if
    forbidden_lt == start and start is required to be the cycle minimum).
    The mask and tuple include `start`.
    """
    n_needed = length_edges + 1
    path = [start]
    holder = [1 << start]

    def dfs() -> Iterator[tuple[int, int, tuple[int, ...]]]:
        _deadline_guard(deadline)
        if len(path) == n_needed:
            yield path[-1], holder[0], tuple(path)
            return
        last = path[-1]
        for w in adj_lists[last]:
            if w < forbidden_lt:
                continue
            bit = 1 << w
            if holder[0] & bit:
                continue
            path.append(w)
            holder[0] |= bit
            yield from dfs()
            holder[0] &= ~bit
            path.pop()

    yield from dfs()


def find_even_cycle_mitm(
    adj_lists: list[list[int]],
    length: int,
    deadline: float | None = None,
) -> CycleHit | None:
    """Find a simple cycle of even length L >= 6 by MITM paths of length L/2.

    Lossless symmetry breaking: the start vertex is the unique minimum
    vertex of the returned cycle, so each cycle is considered once.
    """
    if length < 6 or length % 2 != 0:
        raise ValueError(f"MITM even-cycle finder requires even L >= 6, got {length}")
    half = length // 2
    n = len(adj_lists)
    for s in range(n):
        _deadline_guard(deadline)
        # Map endpoint t -> list of (mask, path) with t > s.
        buckets: dict[int, list[tuple[int, tuple[int, ...]]]] = {}
        for end, mask, path in _iter_simple_paths(
            adj_lists, s, half, forbidden_lt=s, deadline=deadline
        ):
            if end <= s:
                continue
            endpoint_bits = (1 << s) | (1 << end)
            for other_mask, other_path in buckets.get(end, ()):
                if (mask & other_mask) == endpoint_bits:
                    # path: s = v0..v_half = t; other: s = w0..w_half = t
                    # Cycle: path forward + other interior reversed (exclude t and s).
                    vertices = list(path) + list(reversed(other_path[1:-1]))
                    if len(vertices) != length:
                        continue
                    return CycleHit(length=length, vertices=vertices)
            buckets.setdefault(end, []).append((mask, path))
    return None


def find_cycle_of_length(
    adj_bits: list[int],
    adj_lists: list[list[int]],
    length: int,
    deadline: float | None = None,
) -> CycleHit | None:
    if length == 4:
        return find_c4(adj_bits, deadline=deadline)
    if length >= 6 and length % 2 == 0:
        return find_even_cycle_mitm(adj_lists, length, deadline=deadline)
    raise ValueError(f"unsupported cycle length {length}")


def detect_power_of_two_cycles(
    n: int,
    edges: Iterable[Iterable[int]],
    max_len: int = 64,
    timeout_sec: float | None = 30.0,
    find_all_lengths: bool = False,
) -> DetectionResult:
    """Check 2^k cycle lengths in {4, 8, ..., max_len}.

    By default stops at the first hit (enough to reject a counterexample
    candidate). Set find_all_lengths=True to record every requested length
    that is present, still aborting a single length on timeout.
    """
    t0 = time.perf_counter()
    deadline = None if timeout_sec is None else t0 + float(timeout_sec)
    edges_n = normalize_edges(n, edges)
    adj_bits = adjacency_bitsets(n, edges_n)
    adj_lists = adjacency_lists(n, edges_n)
    lengths = [L for L in POWER_OF_TWO_LENGTHS if L <= max_len]
    hits: list[CycleHit] = []
    checked: list[int] = []
    timed_out: list[int] = []

    for L in lengths:
        if n < L:
            checked.append(L)
            continue
        try:
            hit = find_cycle_of_length(adj_bits, adj_lists, L, deadline=deadline)
        except TimeoutExpired:
            timed_out.append(L)
            break
        checked.append(L)
        if hit is not None:
            hits.append(hit)
            if not find_all_lengths:
                break

    wall = time.perf_counter() - t0
    return DetectionResult(
        has_power_of_two_cycle=bool(hits),
        hits=hits,
        checked_lengths=checked,
        timed_out_lengths=timed_out,
        wall_time_sec=wall,
        n=n,
        m=len(edges_n),
        min_degree=min_degree_of(adj_bits) if n else 0,
    )


def load_graph_json(path: str) -> tuple[int, list[list[int]]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "n" not in data or "edges" not in data:
        raise ValueError("graph JSON must contain 'n' and 'edges'")
    return int(data["n"]), list(data["edges"])


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Detect 2^k cycles in a simple undirected graph")
    p.add_argument("--graph", required=True, help="JSON file with keys n, edges")
    p.add_argument("--max-len", type=int, default=64, choices=POWER_OF_TWO_LENGTHS)
    p.add_argument("--timeout", type=float, default=30.0, help="wall-clock seconds; 0 means no limit")
    p.add_argument("--seed", type=int, default=0, help="reserved; exact detectors ignore this")
    p.add_argument("--all-lengths", action="store_true", help="do not stop at the first 2^k hit")
    p.add_argument("--json-out", default=None, help="write the result JSON to this path")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    n, edges = load_graph_json(args.graph)
    timeout = None if args.timeout == 0 else args.timeout
    result = detect_power_of_two_cycles(
        n,
        edges,
        max_len=args.max_len,
        timeout_sec=timeout,
        find_all_lengths=args.all_lengths,
    )
    payload = result.as_dict()
    payload["seed"] = args.seed
    payload["timeout_sec"] = timeout
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    print(text)
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    if result.timed_out_lengths and not result.hits:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
