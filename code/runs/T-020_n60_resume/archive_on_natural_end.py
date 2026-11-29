#!/usr/bin/env python3
"""Watch T-020 until natural end. Never signal/kill, never launch a new n=60.
Archive logs and a clause inventory. TIMEOUT/kill is never recorded as UNSAT.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

WS = Path("/workspace/erdos64_workspace")
RUN = WS / "code/runs/T-020_n60_resume"
WORK = RUN / "work"
LOGS = RUN / "logs"
ARCH = RUN / "natural_end_archive"
STATUS = LOGS / "T020_ARCHIVE_STATUS.json"
PIDS = (11428, 11450)
HARD_END = datetime(2026, 11, 29, 10, 0, 0)
GRACE_END = datetime(2026, 11, 29, 10, 5, 0)  # observe only; do not kill
CST = timezone(timedelta(hours=8))

def now_cst() -> datetime:
    return datetime.now(CST).replace(tzinfo=None)

def iso() -> str:
    return now_cst().strftime("%Y-%m-%d %H:%M:%S")

def sha256(p: Path) -> str | None:
    if not p.is_file():
        return None
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def pid_alive(pid: int) -> bool:
    return Path(f"/proc/{pid}").exists()

def write_status(payload: dict) -> None:
    STATUS.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATUS.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(STATUS)
    inbox = WS / "inbox" / "ORCH_T020_ARCHIVE_STATUS.json"
    inbox.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")

def inventory() -> dict:
    gold = sorted(WORK.glob("_gold_graph_*.json"))
    result = WORK / "n60_resume_result.json"
    wrapper = WORK / "n60_wrapper_result.json"
    classification = "STILL_RUNNING"
    solver_status = None
    certified = False
    if result.exists() or wrapper.exists():
        src = result if result.exists() else wrapper
        try:
            data = json.loads(src.read_text())
            solver_status = data.get("solver_status") or data.get("status") or data.get("verdict")
        except Exception as e:
            solver_status = f"UNREADABLE:{e}"
        raw = str(solver_status or "").upper()
        if "SAT_CERTIFIED" in raw or "CANDIDATE_COUNTEREXAMPLE" in raw:
            classification = "SAT_CERTIFIED_CANDIDATE"
            certified = True
        elif "UNSAT" in raw:
            # Do not trust a mid-timeout label blindly; still record the raw field
            # but refuse to promote a killed/timeout run.
            classification = "RAW_STATUS_RECORDED_NOT_PROMOTED"
        elif "TIMEOUT" in raw or "INCONCLUSIVE" in raw:
            classification = "TIMEOUT_INCONCLUSIVE"
        else:
            classification = f"RESULT_PRESENT_{raw or 'UNKNOWN'}"
    elif not any(pid_alive(p) for p in PIDS):
        classification = "TIMEOUT_INCONCLUSIVE"

    honesty = {
        "TIMEOUT_is_never_UNSAT": True,
        "kill_or_missing_result_is_INCONCLUSIVE": True,
        "this_archive_is_not_a_bound": True,
        "do_not_start_a_second_n60": True,
    }
    return {
        "written_cst": iso(),
        "task_id": "T-020",
        "classification": classification,
        "raw_solver_status": solver_status,
        "certified_candidate": certified,
        "never_unsat_promotion": True,
        "pids_alive": {str(p): pid_alive(p) for p in PIDS},
        "n60_resume_result_present": result.exists(),
        "n60_wrapper_result_present": wrapper.exists(),
        "preloaded_blocking_clauses": 8689,
        "new_gold_graph_count": len(gold),
        "total_blocking_assets": 8689 + len(gold),
        "gold_dir": str(WORK),
        "result_sha256": sha256(result),
        "wrapper_sha256": sha256(wrapper),
        "start_record_sha256": sha256(LOGS / "n60_resume_start.json"),
        "stdout_sha256": sha256(LOGS / "n60_resume_stdout.log"),
        "stderr_sha256": sha256(LOGS / "n60_resume_stderr.log"),
        "initial_cycles_sha256": sha256(WORK / "resume_initial_cycles.json"),
        "reconstruction_summary_sha256": sha256(WORK / "reconstructed_blocking_cycles_summary.json"),
        "honesty": honesty,
        "note": "Logs and gold graphs are left in place as the resume-ready P2/P3 asset. This file is an inventory, not a new n=60 launch.",
    }

def copy_logs() -> list[str]:
    ARCH.mkdir(parents=True, exist_ok=True)
    copied = []
    for rel in [
        LOGS / "n60_resume_start.json",
        LOGS / "n60_resume_stdout.log",
        LOGS / "n60_resume_stderr.log",
        LOGS / "n60_resume.pid",
        WORK / "reconstructed_blocking_cycles_summary.json",
        WORK / "n60_resume_result.json",
        WORK / "n60_wrapper_result.json",
    ]:
        if rel.is_file():
            dest = ARCH / rel.name
            dest.write_bytes(rel.read_bytes())
            copied.append(str(dest))
    return copied

def main() -> None:
    # Armed
    write_status({
        "phase": "ARMED",
        "written_cst": iso(),
        "watch_pids": list(PIDS),
        "do_not_kill": True,
        "do_not_launch_second_n60": True,
        "hard_end_cst": "2026-11-29 10:00:00",
        "note": "Waiting for natural process death or a result file. No signals will be sent.",
    })
    while True:
        alive = [p for p in PIDS if pid_alive(p)]
        result_exists = (WORK / "n60_resume_result.json").exists() or (WORK / "n60_wrapper_result.json").exists()
        if not alive or result_exists:
            break
        if now_cst() >= GRACE_END and not alive:
            break
        # After 10:05, keep waiting if still alive: still do not kill.
        time.sleep(5)
    # One short settle in case the wrapper is writing the result
    time.sleep(3)
    inv = inventory()
    copied = copy_logs()
    inv["phase"] = "ARCHIVED"
    inv["copied_sidecar_files"] = copied
    inv["archive_dir"] = str(ARCH)
    write_status(inv)
    inv_path = ARCH / "T020_NATURAL_END_INVENTORY.json"
    inv_path.write_text(json.dumps(inv, ensure_ascii=False, indent=2) + "\n")

if __name__ == "__main__":
    main()
