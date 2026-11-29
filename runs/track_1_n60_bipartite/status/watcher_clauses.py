#!/usr/bin/env python3
"""T-040 Track 1 read-only gold/clause snapshot watcher.

Never signals PIDs. Never writes into W2_T-038, T-008, T-020, or T-012.
Every ~8 minutes, scans live work/_gold_graph_*.json and copies a manifest
into this track_1/status directory only. Mid-run gold graphs are rejected
SAT models, not counterexamples.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
W2 = ROOT / "code/runs/W2_T-038_n60_resume"
WORK = W2 / "work"
OUT = ROOT / "runs/track_1_n60_bipartite/status"
INTERVAL = 480
HARD_END = datetime(2026, 11, 30, 10, 0, 0, tzinfo=CST)
RUNNER, CHILD = 196191, 196218


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def alive(pid: int) -> bool:
    return Path(f"/proc/{pid}").is_dir()


def pid_rss(pid: int) -> str | None:
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return line.split(":", 1)[1].strip()
    except OSError:
        return None
    return None


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    while datetime.now(CST) < HARD_END + timedelta(seconds=180):
        golds = sorted(WORK.glob("_gold_graph_*.json"), key=os.path.getmtime)
        newest = None
        newest_cycle_note = "not opened; gold json has edges/n/vertices only"
        if golds:
            g = golds[-1]
            newest = {
                "path": str(g),
                "mtime_cst": time.strftime("%Y-%m-%d %H:%M:%S CST", time.localtime(g.stat().st_mtime)),
                "sha256": hashlib.sha256(g.read_bytes()).hexdigest(),
                "n": json.loads(g.read_text()).get("n"),
                "n_edges": len(json.loads(g.read_text()).get("edges") or []),
            }
        ic = json.loads((WORK / "resume_initial_cycles.json").read_text())
        summary = json.loads((WORK / "reconstructed_blocking_cycles_summary.json").read_text())
        snap = {
            "track": "track_1_n60_bipartite",
            "kind": "READ_ONLY_CLAUSE_SNAPSHOT",
            "written_cst": now_cst(),
            "live_work": str(WORK),
            "wrote_into_w2": False,
            "signalled_pids": False,
            "runner_pid": RUNNER,
            "child_pid": CHILD,
            "runner_alive": alive(RUNNER),
            "child_alive": alive(CHILD),
            "runner_rss": pid_rss(RUNNER),
            "child_rss": pid_rss(CHILD),
            "n60_resume_result_present": (WORK / "n60_resume_result.json").is_file(),
            "n60_resume_wrapper_result_present": (WORK / "n60_resume_wrapper_result.json").is_file(),
            "preload_cycles_in_resume_initial_cycles_json": len(ic.get("cycles") or []),
            "reconstructed_unique_edge_sets": summary.get("unique_edge_sets"),
            "w2_gold_graph_count": len(golds),
            "newest_gold": newest,
            "blocking_clause_checkpoint_besides_gold": (
                "none observed; pinned CEGAR writes a blocking-clause checkpoint only after complete UNSAT"
            ),
            "mid_run_gold_graphs_are_not_counterexamples": True,
            "classification_if_result_absent_or_timeout": "RUNNING or TIMEOUT/INCONCLUSIVE, never UNSAT, never a bound",
        }
        ts = datetime.now(CST).strftime("%Y%m%dT%H%M%S")
        path = OUT / f"clause_snapshot_{ts}.json"
        path.write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        latest = OUT / "clause_snapshot_latest.json"
        latest.write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if not alive(CHILD) and (WORK / "n60_resume_result.json").is_file():
            break
        if not alive(RUNNER) and not alive(CHILD):
            break
        time.sleep(INTERVAL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
