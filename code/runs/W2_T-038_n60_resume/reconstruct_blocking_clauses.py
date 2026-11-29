#!/usr/bin/env python3
"""Reconstruct CEGAR blocking cycles for W2 T-038 n=60 resume.

Copied from T-020 reconstruct_blocking_clauses.py and adapted to scan
BOTH window-1 gold dirs. The T-020 original is left byte-identical.

The pinned encoder (code/cubic_bipartite_cegar.py) does NOT checkpoint
blocking clauses incrementally. `_gold_graph_*.json` files are SAT models
handed to gold (written at the start of each gold call). They store only
n / vertices / edges. Any validated 2^k-cycle in such a model yields an
existence-sound blocking clause. That reconstruction is existence-lossless,
but it is not a bit-identical replay of the in-memory clause set or of
Cadical's learned lemmas.

This script is read-only on T-008 and T-020 workdirs. It writes only under
the W2 T-038 work dir. Mid-run gold graphs are rejected models, not
counterexamples. A graph with no recovered 2^k cycle is not skipped as a
CE; it goes to official gold / P0 freeze if gold_fallback is on, otherwise
it is listed and the runner must refuse to launch.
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
T020_WORK = ROOT / "code" / "runs" / "T-020_n60_resume" / "work"
DEFAULT_OUT = ROOT / "code" / "runs" / "W2_T-038_n60_resume" / "work"
DEFAULT_GOLD_DIRS = (T011_WORK, T020_WORK)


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


def _assert_out_dir_is_w2(out_dir: Path) -> None:
    out_dir = out_dir.resolve()
    allowed = (ROOT / "code" / "runs" / "W2_T-038_n60_resume").resolve()
    if allowed not in out_dir.parents and out_dir != allowed:
        raise ValueError(f"refusing to write reconstruct output outside W2 dir: {out_dir}")
    forbidden = [
        ROOT / "code" / "runs" / "T-008_n60_scaffold",
        ROOT / "code" / "runs" / "T-020_n60_resume",
        ROOT / "code" / "runs" / "T-012",
        ROOT / "reports" / "FINAL_REPORT.md",
    ]
    for f in forbidden:
        f = f.resolve()
        if out_dir == f or f in out_dir.parents:
            raise ValueError(f"refusing to write into protected path {f}")


def reconstruct(
    *,
    gold_workdirs: list[Path] | None = None,
    out_dir: Path = DEFAULT_OUT,
    limit: int | None = None,
    gold_fallback: bool = False,
    python: Path = ROOT / "venv" / "bin" / "python",
) -> dict[str, Any]:
    """Build a portable list of blocked cycles from ALL listed gold dirs.

    Writes JSON/JSONL under out_dir only (must be inside W2_T-038_n60_resume).
    """
    t0 = time.perf_counter()
    out_dir = Path(out_dir)
    _assert_out_dir_is_w2(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    gold_workdirs = [Path(p) for p in (gold_workdirs or list(DEFAULT_GOLD_DIRS))]

    per_dir: dict[str, dict[str, Any]] = {}
    unique_graphs: list[tuple[Path, dict[str, Any], str]] = []
    seen_edges: set[tuple[tuple[int, int], ...]] = set()
    unreadable: list[str] = []
    cross_dir_duplicates = 0
    total_files = 0

    for workdir in gold_workdirs:
        items = load_gold_graphs(workdir)
        dstat = {
            "workdir": str(workdir),
            "gold_graph_files_seen": len(items),
            "unique_edge_sets": 0,
            "duplicate_gold_files": 0,
            "unreadable": 0,
        }
        for path, data in items:
            total_files += 1
            if data.get("_unreadable"):
                unreadable.append(f"{path}: {data['_unreadable']}")
                dstat["unreadable"] += 1
                continue
            edges = data.get("edges") or []
            key = edge_key(edges)
            if key in seen_edges:
                dstat["duplicate_gold_files"] += 1
                cross_dir_duplicates += 1
                continue
            seen_edges.add(key)
            dstat["unique_edge_sets"] += 1
            unique_graphs.append((path, data, str(workdir)))
        per_dir[str(workdir)] = dstat

    processed = unique_graphs
    if limit is not None:
        processed = unique_graphs[: int(limit)]

    reconstructed: list[dict[str, Any]] = []
    no_cycle: list[str] = []
    gold_fallback_used = 0
    certified: list[dict[str, Any]] = []
    cycle_lens: dict[str, int] = {}

    method_note = (
        "reconstructing existence-sound clauses from _gold_graph_*.json in both "
        "T-008_n60_scaffold/work and T-020_n60_resume/work; one cycle per unique edge set. "
        "Not bit-identical to any live Cadical clause set. Mid-run gold graphs are "
        "rejected SAT models, not counterexamples."
    )

    for path, data, src_dir in processed:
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
        cycle_lens[str(len(cyc))] = cycle_lens.get(str(len(cyc)), 0) + 1
        reconstructed.append(
            {
                "source": str(path),
                "source_workdir": src_dir,
                "cycle_vertices": cyc,
                "cycle_len": len(cyc),
                "method": method,
                "verdict": gold_verdict,
            }
        )

    t020_exact = 0
    t020_result = T020_WORK / "n60_resume_result.json"
    t020_status = None
    if t020_result.is_file():
        try:
            data = json.loads(t020_result.read_text(encoding="utf-8"))
            t020_status = data.get("solver_status") or data.get("status")
            for rec in data.get("models_seen") or []:
                blocked = rec.get("blocked_cycle") or {}
                verts = list(blocked.get("vertices") or [])
                if verts:
                    t020_exact += 1
        except Exception as exc:
            t020_status = f"unreadable:{exc}"

    payload = {
        "gold_workdirs": [str(p) for p in gold_workdirs],
        "per_dir": per_dir,
        "gold_graph_files_seen_total": total_files,
        "unique_edge_sets": len(seen_edges),
        "unique_processed": len(processed),
        "duplicate_or_cross_dir_skipped": cross_dir_duplicates,
        "unreadable_gold_files": unreadable,
        "blocking_cycles_recovered": len(reconstructed),
        "cycle_len_histogram": cycle_lens,
        "graphs_with_no_recovered_cycle": no_cycle,
        "gold_fallback_used": gold_fallback_used,
        "certified_candidates": [
            {"path": c["path"], "note": "P0: do not resume; freeze and escalate"}
            for c in certified
        ],
        "existence_lossless": len(no_cycle) == 0 and not certified,
        "bit_identical_to_live_clause_set": False,
        "t020_n60_resume_result_present": t020_result.is_file(),
        "t020_result_status": t020_status,
        "t020_result_exact_blocked_cycles": t020_exact,
        "t020_status_note": (
            "T-020 solver_status is recorded as-is. TIMEOUT/INCONCLUSIVE is never UNSAT "
            "and is not a bound. Exact models_seen.blocked_cycle records are counted but "
            "preload uses one DFS/gold cycle per unique gold edge set, as T-038 specified."
        ),
        "method_note": method_note,
        "cycles": reconstructed,
        "wall_time_sec": round(time.perf_counter() - t0, 6),
        "treated_timeout_as_unsat": False,
        "mid_run_gold_graphs_are_not_counterexamples": True,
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
            dest = freeze_dir / f"candidate_counterexample_cubic_bipartite_n60_W2_T-038_scan_{i}.json"
            dest.write_text(json.dumps(item["graph"], indent=2) + "\n", encoding="utf-8")
            payload["certified_candidates"][i]["frozen_path"] = str(dest)
    return payload


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Reconstruct n=60 CEGAR blocking cycles from both window-1 gold dirs (no solver launch)")
    p.add_argument("--gold-dirs", nargs="+", default=[str(T011_WORK), str(T020_WORK)])
    p.add_argument("--out-dir", default=str(DEFAULT_OUT))
    p.add_argument("--limit", type=int, default=None, help="process at most this many unique gold graphs")
    p.add_argument(
        "--gold-fallback",
        action="store_true",
        help="call official gold_accept only for graphs with no fast 2^k cycle; writes gold snapshots only under W2 out-dir",
    )
    p.add_argument("--python", default=str(ROOT / "venv" / "bin" / "python"))
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    rec = reconstruct(
        gold_workdirs=[Path(p) for p in args.gold_dirs],
        out_dir=Path(args.out_dir),
        limit=args.limit,
        gold_fallback=args.gold_fallback,
        python=Path(args.python),
    )
    show = {k: v for k, v in rec.items() if k != "cycles"}
    print(json.dumps(show, ensure_ascii=False, indent=2))
    if rec.get("certified_candidates"):
        return 10
    if rec.get("graphs_with_no_recovered_cycle"):
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
