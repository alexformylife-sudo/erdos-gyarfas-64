#!/usr/bin/env python3
"""Independent T-025 audit of the T-020 reconstruction snapshot.

Read-only on T-011 work and the official T-020 snapshot. Writes only under
verifiers/t025_repro/. Does not import code/ or start a solver.
"""
from __future__ import annotations

import json
import os
import time
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path("/workspace/erdos64_workspace")
T011_WORK = ROOT / "code" / "runs" / "T-008_n60_scaffold" / "work"
SNAP_JSONL = ROOT / "code" / "runs" / "T-020_n60_resume" / "work" / "reconstructed_blocking_cycles.jsonl"
SNAP_SUM = ROOT / "code" / "runs" / "T-020_n60_resume" / "work" / "reconstructed_blocking_cycles_summary.json"
OUT = ROOT / "verifiers" / "t025_repro"
CST = timezone(timedelta(hours=8))
POW2 = (4, 8, 16, 32, 64)


def cst_now() -> str:
    return datetime.now(timezone.utc).astimezone(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def verify_cycle(edges, vertices) -> bool:
    verts = [int(x) for x in vertices]
    L = len(verts)
    if L < 4 or (L & (L - 1)) != 0:
        return False
    if len(set(verts)) != L:
        return False
    eset = {frozenset((int(u), int(v))) for u, v in edges}
    for i, u in enumerate(verts):
        v = verts[(i + 1) % L]
        if frozenset((u, v)) not in eset:
            return False
    return True


def find_one_pow2_cycle(n: int, edges, lengths=POW2):
    """Independent simple 2^k-cycle search, shortest length first."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        u, v = int(u), int(v)
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            continue
        adj[u].append(v)
        adj[v].append(u)
    for i in range(n):
        adj[i] = sorted(set(adj[i]))

    def find_len(target: int):
        used = [False] * n
        path = []

        def dfs(start: int) -> bool:
            if len(path) == target:
                last = path[-1]
                return last in adj[start] and last != path[1]
            last = path[-1]
            parent = path[-2] if len(path) >= 2 else None
            for w in adj[last]:
                if used[w] or w < start or w == parent:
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
        if cyc is not None and verify_cycle(edges, cyc):
            return cyc
    return None


def main() -> int:
    t0 = time.perf_counter()
    recs = []
    with SNAP_JSONL.open() as fh:
        for line in fh:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    official_sum = json.loads(SNAP_SUM.read_text())

    ok_cycles = 0
    bad = []
    missing_src = []
    lens = Counter()
    methods = Counter()
    snap_sources = set()
    for rec in recs:
        src = rec.get("source")
        verts = rec.get("cycle_vertices") or []
        lens[len(verts)] += 1
        methods[rec.get("method")] += 1
        snap_sources.add(src)
        p = Path(src) if src else None
        if p is None or not p.is_file():
            missing_src.append(src)
            bad.append({"reason": "missing_source", "source": src})
            continue
        data = json.loads(p.read_text())
        edges = data.get("edges") or []
        if not verify_cycle(edges, verts):
            bad.append({"reason": "cycle_not_on_graph", "source": src, "cycle": verts})
            continue
        if rec.get("cycle_len") != len(verts):
            bad.append({"reason": "len_mismatch", "source": src, "cycle": verts})
            continue
        ok_cycles += 1

    gold_paths = sorted(T011_WORK.glob("_gold_graph_*.json"), key=lambda p: p.name)
    newest = gold_paths[-1] if gold_paths else None
    newest_mtime = None
    if newest:
        newest_mtime = datetime.fromtimestamp(newest.stat().st_mtime, CST).strftime("%Y-%m-%d %H:%M:%S CST")

    new_paths = [p for p in gold_paths if str(p) not in snap_sources]
    # Independent scan of graphs not in the 06:22 snapshot (existence only).
    new_with_cycle = 0
    new_no_cycle = []
    new_unreadable = []
    new_lens = Counter()
    # Cap is not needed; 1-2k graphs at C8 is expected to be fast. Still be polite.
    for p in new_paths:
        try:
            data = json.loads(p.read_text())
        except Exception as exc:
            new_unreadable.append(f"{p}: {exc}")
            continue
        n = int(data.get("n") or len(data.get("vertices") or []))
        edges = data.get("edges") or []
        cyc = find_one_pow2_cycle(n, edges)
        if cyc is None:
            new_no_cycle.append(str(p))
        else:
            new_with_cycle += 1
            new_lens[len(cyc)] += 1

    n60_result = (T011_WORK / "n60_result.json").is_file()
    wrapper = (T011_WORK / "n60_wrapper_result.json").is_file()
    payload = {
        "measured_at_asia_shanghai": cst_now(),
        "official_snapshot_gold_graph_files_seen": official_sum.get("gold_graph_files_seen"),
        "official_snapshot_blocking_cycles_recovered": official_sum.get("blocking_cycles_recovered"),
        "official_snapshot_bit_identical_to_live_clause_set": official_sum.get("bit_identical_to_live_clause_set"),
        "official_snapshot_existence_lossless": official_sum.get("existence_lossless"),
        "official_jsonl_lines": len(recs),
        "independent_verified_cycles_ok": ok_cycles,
        "independent_bad_cycles": bad,
        "missing_sources": missing_src,
        "snapshot_cycle_len_histogram": {str(k): v for k, v in sorted(lens.items())},
        "snapshot_methods": dict(methods),
        "live_gold_graph_count": len(gold_paths),
        "newest_gold_mtime_cst": newest_mtime,
        "newest_gold_path": str(newest) if newest else None,
        "gold_graphs_not_in_06_22_snapshot": len(new_paths),
        "new_graphs_independent_cycle_found": new_with_cycle,
        "new_graphs_cycle_len_histogram": {str(k): v for k, v in sorted(new_lens.items())},
        "new_graphs_with_no_recovered_cycle": new_no_cycle,
        "new_graphs_unreadable": new_unreadable,
        "n60_result_present": n60_result,
        "n60_wrapper_result_present": wrapper,
        "bit_identical_possible": n60_result,
        "treated_timeout_as_unsat": False,
        "wall_time_sec": round(time.perf_counter() - t0, 6),
        "t011_work_not_modified": True,
        "official_snapshot_not_modified": True,
    }
    outp = OUT / "independent_reconstruct_audit.json"
    outp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if bad or new_no_cycle:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
