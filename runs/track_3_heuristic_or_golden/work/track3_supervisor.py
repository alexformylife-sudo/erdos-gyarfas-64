#!/usr/bin/env python3
"""T-040 Track 3 supervisor: g420 gold first, then heuristic. Never writes T-012. Never opens g450."""
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
T3 = ROOT / "runs/track_3_heuristic_or_golden"
GDIR = T3 / "work/g420_gold"
PY = ROOT / "venv" / "bin" / "python"
G420 = ROOT / "candidates/T-012/exoo_g420.json"
HARD_END = datetime(2026, 11, 30, 10, 0, 0, tzinfo=CST)
SAT_LIM = 600.0
G420_WALL = 1800.0
AS_BYTES = 900_000_000
CPUS = "4-5"


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def remaining() -> float:
    return max(1.0, (HARD_END - datetime.now(CST)).total_seconds())


def mem_available_mib() -> float:
    txt = Path("/proc/meminfo").read_text()
    for line in txt.splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024.0
    return 0.0


def launch(cmd: list[str], wall: float, logfile: Path, pidfile: Path) -> dict:
    """taskset 4-5, prlimit AS, process wall, SIGKILL only this child after wall+grace."""
    full = ["taskset", "-c", CPUS, "prlimit", f"--as={AS_BYTES}", "--"] + cmd
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    if mem_available_mib() < 1200:
        return {"status": "REFUSED_RAM", "mem_available_mib": mem_available_mib(), "cmd": full}
    stdout = logfile.with_suffix(".stdout.log")
    stderr = logfile.with_suffix(".stderr.log")
    t0 = time.time()
    with stdout.open("w") as so, stderr.open("w") as se:
        proc = subprocess.Popen(full, stdout=so, stderr=se, env=env, start_new_session=True)
        pidfile.write_text(str(proc.pid) + "\n")
        grace = 120.0
        rc = None
        try:
            rc = proc.wait(timeout=wall)
        except subprocess.TimeoutExpired:
            # SIGTERM then SIGKILL only THIS process group
            try:
                os.killpg(proc.pid, signal.SIGTERM)
            except OSError:
                pass
            try:
                rc = proc.wait(timeout=grace)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except OSError:
                    pass
                rc = proc.wait(timeout=30)
            return {
                "status": "TIMEOUT",
                "returncode": rc,
                "pid": proc.pid,
                "cmd": full,
                "wall_time_sec": round(time.time() - t0, 3),
                "treated_timeout_as_unsat": False,
                "classification": "INCONCLUSIVE, never UNSAT, never a bound, not 'not a CE'",
            }
    return {
        "status": "EXITED",
        "returncode": rc,
        "pid": proc.pid,
        "cmd": full,
        "wall_time_sec": round(time.time() - t0, 3),
        "treated_timeout_as_unsat": False,
    }


def classify_g420(gold_json: Path, runrec: dict) -> dict:
    out = {
        "graph": str(G420),
        "n": 420,
        "min_degree": 3,
        "regular": True,
        "run": runrec,
        "gold_json_path": str(gold_json) if gold_json.is_file() else None,
        "treated_timeout_as_unsat": False,
        "t012_modified": False,
        "g450_opened": False,
        "written_cst": now_cst(),
    }
    if runrec.get("status") == "REFUSED_RAM":
        out["classification"] = "INCONCLUSIVE_REFUSED_RAM"
        out["is_certified_candidate"] = False
        return out
    if runrec.get("status") == "TIMEOUT" or not gold_json.is_file():
        out["classification"] = "INCONCLUSIVE"
        out["is_certified_candidate"] = False
        out["note"] = "No complete gold JSON, or process wall/prlimit hit. INCONCLUSIVE, not excluded, not a CE."
        return out
    try:
        r = json.loads(gold_json.read_text())
    except Exception as e:
        out["classification"] = "INCONCLUSIVE_ERROR"
        out["error"] = str(e)
        out["is_certified_candidate"] = False
        return out
    out["gold_accept"] = r
    out["verdict"] = r.get("verdict")
    out["is_certified_candidate"] = bool(r.get("is_certified_candidate"))
    if out["is_certified_candidate"] or r.get("verdict") == "CERTIFIED_CANDIDATE":
        out["classification"] = "CANDIDATE_COUNTEREXAMPLE"
        out["priority"] = "P0"
    elif str(r.get("verdict") or "").startswith("REJECTED_"):
        out["classification"] = str(r.get("verdict"))
    else:
        out["classification"] = "INCONCLUSIVE"
        out["note"] = f"gold verdict {r.get('verdict')} is not a rejection and not a certified CE"
    return out


def main() -> int:
    GDIR.mkdir(parents=True, exist_ok=True)
    (T3 / "logs").mkdir(parents=True, exist_ok=True)
    start = {
        "task_id": "T-040",
        "track": "track_3",
        "phase": "g420_gold",
        "started_cst": now_cst(),
        "sat_time_limit_sec": SAT_LIM,
        "g420_wall_sec": G420_WALL,
        "prlimit_as_bytes": AS_BYTES,
        "taskset_cpus": CPUS,
        "max_threads": 2,
        "hard_end_cst": "2026-11-30 10:00:00",
        "g450_opened": False,
        "input_readonly": str(G420),
        "out_dir": str(GDIR),
    }
    (T3 / "status" / "track3_start.json").write_text(json.dumps(start, indent=2) + "\n")
    cmd = [str(PY), str(GDIR / "run_gold_one.py"), str(G420), str(GDIR), str(SAT_LIM)]
    runrec = launch(cmd, min(G420_WALL, remaining()), T3 / "logs" / "g420_gold", T3 / "logs" / "g420_gold.pid")
    gold_json = GDIR / "gold_exoo_g420.json"
    summary = classify_g420(gold_json, runrec)
    (GDIR / "g420_track3_result.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str) + "\n")
    (T3 / "status" / "g420_result.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2, default=str) + "\n")
    print("G420_DONE", json.dumps({k: summary.get(k) for k in ("classification", "verdict", "is_certified_candidate")}, ensure_ascii=False), flush=True)

    if summary.get("is_certified_candidate"):
        cand = ROOT / "candidates" / "candidate_counterexample_exoo_g420_T-040_track3.json"
        cand.write_text(json.dumps({"claim_level": "CANDIDATE_COUNTEREXAMPLE", "priority": "P0", "task_id": "T-040", "graph_source": str(G420), "gold": summary}, ensure_ascii=False, indent=2, default=str) + "\n")
        print("P0 CANDIDATE_COUNTEREXAMPLE freeze", cand, flush=True)
        return 10

    # Heuristic only after g420 process ended. Not a CE either way.
    hwall = remaining() - 5
    if hwall < 30:
        (T3 / "status" / "heuristic_skipped.json").write_text(json.dumps({"reason": "insufficient wall before hard_end", "remaining_sec": hwall, "written_cst": now_cst()}) + "\n")
        return 0
    (T3 / "status" / "heuristic_start.json").write_text(json.dumps({"started_cst": now_cst(), "timeout_sec": hwall, "n": 24, "seed": 0, "taskset": CPUS, "prlimit_as": AS_BYTES}, indent=2) + "\n")
    hcmd = [str(PY), str(T3 / "work" / "heuristic_near_miss.py"), "--workdir", str(T3 / "work"), "--timeout-sec", str(hwall), "--seed", "0", "--n", "24"]
    hrec = launch(hcmd, hwall, T3 / "logs" / "heuristic", T3 / "logs" / "heuristic.pid")
    (T3 / "status" / "heuristic_run.json").write_text(json.dumps(hrec, indent=2, default=str) + "\n")
    print("HEURISTIC_DONE", json.dumps(hrec.get("status")), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
