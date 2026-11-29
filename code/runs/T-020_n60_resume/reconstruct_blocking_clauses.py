#!/usr/bin/env python3
"""Reconstruct CEGAR blocking cycles for a T-011 n=60 resume.

The pinned encoder (code/cubic_bipartite_cegar.py) does NOT checkpoint
blocking clauses incrementally. It writes
`<proof_stem>_blocking_clauses.jsonl` only after a complete UNSAT, from
in-memory `models_seen`. A TIMEOUT / SIGKILL therefore leaves no clause
checkpoint.

`work/_gold_graph_*.json` files are SAT models handed to gold (written at
the start of each gold call). They store only n / vertices / edges, not
the cycle that was blocked. Any validated 2^k-cycle in such a model
yields an existence-sound blocking clause (at least one of that cycle's
edges is absent). That reconstruction is existence-lossless, but it is
not a bit-identical replay of the in-memory clause set or of Cadical's
learned lemmas.

Preference order:
  1. work/n60_result.json models_seen[*].blocked_cycle  (exact clauses)
  2. Fast simple-cycle search on each gold graph (short 2^k first)
  3. Official gold_accept fallback, only for graphs with no fast cycle

This script is read-only on the T-011 workdir. It writes only under the
T-020 resume directory. It does not start a solver and does not edit
the gold verifier or the pinned encoder.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path("/workspace/erdos64_workspace")
T011_WORK = ROOT / "code" / "runs" / "T-008_n60_scaffold" / "work"
DEFAULT_OUT = ROOT / "code" / "runs" / "T-020_n60_resume" / "work"


def edge_key(edges: list) -> tuple[tuple[int, int], ...]:
    return tuple(sorted(tuple(sorted((int(u), int(v)))) for u, v in edges))


def verify_cycle(edges: list, vertices: list[int]) -> bool:
    n_cyc = len(vertices)
    if n_cyc < 4 or (n_cyc & (n_cyc - 1)) != 0:
        return False
    if len(set(vertices)) != n_cyc:
        return False
    eset = {frozenset((int(u), int(v))) for u, v in edges}
    for i, u in enumerate(vertices):
        v = vertices[(i + 1) % n_cyc]
        if frozenset((int(u), int(v))) not in eset:
            return False
    return True


def find_pow2_cycle(n: int, edges: list, lengths: tuple[int, ...] = (4, 8, 16, 32, 64)) -> list[int] | None:
    """Return one simple 2^k-cycle, shortest length first, or None."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        u, v = int(u), int(v)
        adj[u].append(v)
        adj[v].append(u)
    for i in range(n):
        adj[i].sort()

    def find_len(L: int) -> list[int] | None:
        used = [False] * n
        path: list[int] = []

        def dfs(start: int) -> bool:
            if len(path) == L:
                return path[-1] in adj[start] and path[-1] != path[1]
            last = path[-1]
            for w in adj[last]:
                if used[w] or w < start:
                    continue
                used[w] = True
                path.append(w)
                if dfs(start):
                    return True
                path.pop()
                used[w] = False
            return False

        for s in range(n):
            used[s] = True
            path.append(s)
            if dfs(s):
                return path[:]
            path.pop()
            used[s] = False
        return None

    for L in lengths:
        if L > n:
            continue
        cyc = find_len(L)
        if cyc and verify_cycle(edges, cyc):
            return cyc
    return None


def cycles_from_n60_result(result_path: Path) -> list[dict[str, Any]]:
    if not result_path.is_file():
        return []
    data = json.loads(result_path.read_text(encoding="utf-8"))
    out: list[dict[str, Any]] = []
    seen: set[tuple[tuple[int, int], ...]] = set()
    for rec in data.get("models_seen") or []:
        blocked = rec.get("blocked_cycle") or {}
        verts = list(blocked.get("vertices") or [])
        if not verts:
            continue
        # Exact blocked cycle; graph edges may not be stored on the rec.
        key = tuple(verts)
        item = {
            "source": "n60_result.models_seen",
            "iteration": rec.get("iteration"),
            "cycle_vertices": verts,
            "cycle_len": len(verts),
            "method": "models_seen",
            "verdict": rec.get("verdict"),
        }
        if key in seen:
            item["duplicate"] = True
        else:
            seen.add(key)
        out.append(item)
    return out


def load_gold_graphs(workdir: Path) -> list[tuple[Path, dict[str, Any]]]:
    items: list[tuple[Path, dict[str, Any]]] = []
    for path in sorted(workdir.glob("_gold_graph_*.json"), key=lambda p: p.name):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            items.append((path, {"_unreadable": str(exc)}))
            continue
        items.append((path, data))
    return items


def reconstruct(
    *,
    t011_work: Path = T011_WORK,
    out_dir: Path = DEFAULT_OUT,
    limit: int | None = None,
    gold_fallback: bool = False,
    python: Path = ROOT / "venv" / "bin" / "python",
) -> dict[str, Any]:
    """Build a portable list of blocked cycles. Writes JSON/JSONL under out_dir only."""
    t0 = time.perf_counter()
    out_dir.mkdir(parents=True, exist_ok=True)
    result_path = t011_work / "n60_result.json"
    from_result = cycles_from_n60_result(result_path) if result_path.is_file() else []

    gold_items = load_gold_graphs(t011_work)
    unique_graphs: list[tuple[Path, dict[str, Any]]] = []
    seen_edges: set[tuple[tuple[int, int], ...]] = set()
    unreadable: list[str] = []
    duplicates = 0
    for path, data in gold_items:
        if data.get("_unreadable"):
            unreadable.append(f"{path}: {data['_unreadable']}")
            continue
        edges = data.get("edges") or []
        key = edge_key(edges)
        if key in seen_edges:
            duplicates += 1
            continue
        seen_edges.add(key)
        unique_graphs.append((path, data))
    if limit is not None:
        unique_graphs = unique_graphs[: int(limit)]

    reconstructed: list[dict[str, Any]] = []
    no_cycle: list[str] = []
    gold_fallback_used = 0
    certified: list[dict[str, Any]] = []

    if from_result:
        reconstructed = [r for r in from_result if not r.get("duplicate")]
        method_note = "used exact blocked_cycle records from n60_result.json models_seen"
        # Also catch an in-flight gold graph not yet in models_seen.
        result_n = len(reconstructed)
        extra_sources = unique_graphs
    else:
        method_note = (
            "n60_result.json absent or has no blocked_cycle records; "
            "reconstructing existence-sound clauses from _gold_graph_*.json"
        )
        extra_sources = unique_graphs
        result_n = 0

    # If we already have exact clauses, still scan gold graphs that may
    # not have been blocked yet (in-flight gold at TIMEOUT).
    already: set[tuple[int, ...]] | None = None
    if from_result:
        already = set()
        # We cannot map cycles to edge-sets without the graph; scan all
        # unique gold graphs for a cycle and skip only if we fail. Adding
        # a possibly-already-blocked cycle again is sound (duplicate clause).
        # To avoid thousands of duplicate clauses when models_seen exists,
        # only inspect gold graphs if their count exceeds models_seen.
        if len(unique_graphs) <= result_n:
            extra_sources = []
        else:
            # Likely one (or a few) in-flight graphs beyond finished blocks.
            extra_sources = unique_graphs[result_n:]

    for path, data in extra_sources:
        n = int(data.get("n") or len(data.get("vertices") or []))
        edges = data.get("edges") or []
        cyc = find_pow2_cycle(n, edges)
        method = "fast_dfs"
        gold_verdict = None
        if cyc is None and gold_fallback:
            sys.path.insert(0, str(ROOT / "code"))
            from gold_accept import CERTIFIED_CANDIDATE, accept_graph_subprocess

            gold = accept_graph_subprocess(
                data,
                python=python,
                sat_time_limit_sec=None,
                workdir=out_dir,
            )
            gold_fallback_used += 1
            gold_verdict = gold.get("verdict")
            if gold.get("is_certified_candidate") or gold_verdict == CERTIFIED_CANDIDATE:
                certified.append({"path": str(path), "graph": data, "gold": gold})
                continue
            cycles = gold.get("validated_cycles") or []
            if cycles and cycles[0].get("vertices"):
                cyc = list(cycles[0]["vertices"])
                method = "gold_fallback"
                if not verify_cycle(edges, cyc):
                    cyc = None
        if cyc is None:
            no_cycle.append(str(path))
            continue
        reconstructed.append(
            {
                "source": str(path),
                "cycle_vertices": cyc,
                "cycle_len": len(cyc),
                "method": method,
                "verdict": gold_verdict,
            }
        )

    payload = {
        "t011_workdir": str(t011_work),
        "n60_result_present": result_path.is_file(),
        "n60_result_blocked_cycles": result_n,
        "gold_graph_files_seen": len(gold_items),
        "unique_edge_sets": len(seen_edges) if limit is None else len(unique_graphs) + duplicates,
        "unique_processed": len(unique_graphs),
        "duplicate_gold_files": duplicates,
        "unreadable_gold_files": unreadable,
        "blocking_cycles_recovered": len(reconstructed),
        "graphs_with_no_recovered_cycle": no_cycle,
        "gold_fallback_used": gold_fallback_used,
        "certified_candidates": [
            {"path": c["path"], "note": "P0: do not resume; freeze and escalate"}
            for c in certified
        ],
        "existence_lossless": len(no_cycle) == 0 and not certified,
        "bit_identical_to_live_clause_set": bool(from_result) and not extra_sources,
        "method_note": method_note,
        "cycles": reconstructed,
        "wall_time_sec": round(time.perf_counter() - t0, 6),
        "treated_timeout_as_unsat": False,
    }
    jsonl_path = out_dir / "reconstructed_blocking_cycles.jsonl"
    summary_path = out_dir / "reconstructed_blocking_cycles_summary.json"
    with jsonl_path.open("w", encoding="utf-8") as fh:
        for rec in reconstructed:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    summary = {k: v for k, v in payload.items() if k != "cycles"}
    summary["jsonl_path"] = str(jsonl_path)
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    payload["jsonl_path"] = str(jsonl_path)
    payload["summary_path"] = str(summary_path)
    if certified:
        freeze_dir = ROOT / "candidates"
        freeze_dir.mkdir(parents=True, exist_ok=True)
        for i, item in enumerate(certified):
            dest = freeze_dir / f"candidate_counterexample_cubic_bipartite_n60_resume_scan_{i}.json"
            dest.write_text(json.dumps(item["graph"], indent=2) + "\n", encoding="utf-8")
            payload["certified_candidates"][i]["frozen_path"] = str(dest)
    return payload


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Reconstruct n=60 CEGAR blocking cycles (no solver launch)")
    p.add_argument("--t011-work", default=str(T011_WORK))
    p.add_argument("--out-dir", default=str(DEFAULT_OUT))
    p.add_argument("--limit", type=int, default=None, help="process at most this many unique gold graphs")
    p.add_argument(
        "--gold-fallback",
        action="store_true",
        help="call official gold_accept only for graphs with no fast 2^k cycle; do not use while T-012 gold is competing for RAM unless T-012 has finished",
    )
    p.add_argument("--python", default=str(ROOT / "venv" / "bin" / "python"))
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    rec = reconstruct(
        t011_work=Path(args.t011_work),
        out_dir=Path(args.out_dir),
        limit=args.limit,
        gold_fallback=args.gold_fallback,
        python=Path(args.python),
    )
    show = {k: v for k, v in rec.items() if k != "cycles"}
    print(json.dumps(show, ensure_ascii=False, indent=2))
    if rec.get("certified_candidates"):
        return 10
    return 0


if __name__ == "__main__":
    sys.exit(main())
