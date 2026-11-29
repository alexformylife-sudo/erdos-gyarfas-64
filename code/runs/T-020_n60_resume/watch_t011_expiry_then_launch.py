#!/usr/bin/env python3
"""Short watch around the T-011 process-level expiry, then maybe launch T-020.

Armed 2026-11-29 06:48 CST. Intensive poll 07:25-07:32 Asia/Shanghai, with a
clock-drift margin to 07:45. This script never sends a signal to T-011 or
T-012, never starts n=62, and never rewrites TIMEOUT as UNSAT. It only
invokes launch_n60_resume.sh after both recorded T-011 PIDs are dead, and
only when the prior result is not a certified candidate and not a recorded
UNSAT. The launch script's own dry-guards remain the last word.
"""
from __future__ import annotations

import json
import os
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
SCAF = ROOT / "code/runs/T-020_n60_resume"
T011_WORK = ROOT / "code/runs/T-008_n60_scaffold/work"
RESULT = T011_WORK / "n60_result.json"
WRAPPER = ROOT / "code/runs/T-008_n60_scaffold/work/n60_wrapper_result.json"
# The wrapper may write beside the work dir; check a few names later.
LAUNCH = SCAF / "launch_n60_resume.sh"
STATUS = SCAF / "WATCH_T011_EXPIRY.json"
INBOX = ROOT / "inbox/ORCH_T011_WATCH_STATUS.json"
LOG = SCAF / "logs" / "watch_t011_expiry.log"
T011_PIDS = (753859, 753862)
T012_PIDS = (769199, 769202)

START_POLL = datetime(2026, 11, 29, 7, 25, 0, tzinfo=CST)
INTENSE_END = datetime(2026, 11, 29, 7, 32, 0, tzinfo=CST)
HARD_WATCH_END = datetime(2026, 11, 29, 7, 45, 0, tzinfo=CST)


def now() -> datetime:
    return datetime.now(CST)


def log(msg: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    line = f"{now().strftime('%Y-%m-%d %H:%M:%S %Z')} {msg}"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")
        f.flush()


def write_status(**kw) -> dict:
    rec = {
        "updated_cst": now().strftime("%Y-%m-%d %H:%M:%S"),
        "watch": "T-011 process-level expiry then T-020 launch",
        "t011_pids": list(T011_PIDS),
        "never_signals_t011_or_t012": True,
        "timeout_never_unsat": True,
        "n62_denied": True,
        **kw,
    }
    text = json.dumps(rec, ensure_ascii=False, indent=2) + "\n"
    STATUS.write_text(text, encoding="utf-8")
    INBOX.write_text(text, encoding="utf-8")
    return rec


def pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def t011_live_pids() -> list[int]:
    return [p for p in T011_PIDS if pid_alive(p)]


def extra_t011_processes() -> list[str]:
    """Read-only scan; never used to send signals."""
    try:
        out = subprocess.check_output(
            ["ps", "-eo", "pid,cmd"], text=True, stderr=subprocess.DEVNULL
        )
    except Exception as exc:
        return [f"ps_failed:{exc}"]
    hits = []
    for line in out.splitlines():
        if "T-008_n60_scaffold/run_n60_scaffolded.py" in line or "T-008_n60_scaffold/work/_n60_child.py" in line:
            hits.append(line.strip())
    return hits


def resume_already_running() -> list[str]:
    try:
        out = subprocess.check_output(
            ["ps", "-eo", "pid,cmd"], text=True, stderr=subprocess.DEVNULL
        )
    except Exception as exc:
        return [f"ps_failed:{exc}"]
    hits = []
    for line in out.splitlines():
        if "T-020_n60_resume/run_n60_resume.py" in line or "launch_n60_resume.sh" in line:
            if "watch_t011_expiry_then_launch.py" in line:
                continue
            hits.append(line.strip())
    return hits


def load_json(path: Path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"_read_error": str(exc), "_path": str(path)}


def classify_prior() -> dict:
    child = load_json(RESULT)
    # wrapper result may be absent; classification follows T-020 launch_guards
    status = None
    certified_candidate = False
    recorded_unsat = False
    if isinstance(child, dict) and "_read_error" not in child:
        status = child.get("solver_status") or child.get("status")
        certified_candidate = bool(
            child.get("certified_candidate")
            or child.get("status") == "SAT_CERTIFIED_CANDIDATE"
            or child.get("solver_status") == "SAT"
        )
        recorded_unsat = status == "UNSAT" or bool(child.get("certified_unsat"))
    decision = "LAUNCH_ALLOWED_TIMEOUT_OR_INCONCLUSIVE"
    if certified_candidate:
        decision = "REFUSE_CERTIFIED_CANDIDATE_P0"
    elif recorded_unsat:
        decision = "REFUSE_RECORDED_UNSAT"
    elif child is None:
        decision = "LAUNCH_ALLOWED_NO_RESULT_FILE_TIMEOUT_OR_INCONCLUSIVE"
    elif status in {
        "TIMEOUT",
        "INCONCLUSIVE",
        "BUDGET_EXHAUSTED_INCONCLUSIVE",
        "INCONCLUSIVE_PROOF_INCONSISTENCY",
        "INCONCLUSIVE_TIMEOUT",
        "INCONCLUSIVE_ERROR",
        "INCONCLUSIVE_OTHER",
    }:
        decision = "LAUNCH_ALLOWED_TIMEOUT_OR_INCONCLUSIVE"
    elif status in {"SAT", "SAT_CERTIFIED_CANDIDATE"}:
        decision = "REFUSE_CERTIFIED_CANDIDATE_P0"
        certified_candidate = True
    elif status == "UNSAT":
        decision = "REFUSE_RECORDED_UNSAT"
        recorded_unsat = True
    elif status is not None:
        decision = "REFUSE_UNKNOWN_STATUS_NEEDS_ORCH"
    return {
        "result_present": RESULT.exists(),
        "result_path": str(RESULT),
        "solver_status": status,
        "certified_candidate": certified_candidate,
        "recorded_unsat": recorded_unsat,
        "decision": decision,
        "timeout_never_rewritten_as_unsat": True,
    }


def try_launch(reason: str) -> dict:
    already = resume_already_running()
    if already:
        return {"action": "SKIP_ALREADY_RUNNING", "already": already, "reason": reason}
    if t011_live_pids() or extra_t011_processes():
        return {
            "action": "REFUSE_T011_STILL_LIVE",
            "t011_pids": t011_live_pids(),
            "extra": extra_t011_processes(),
            "reason": reason,
        }
    prior = classify_prior()
    if not prior["decision"].startswith("LAUNCH_ALLOWED"):
        return {"action": prior["decision"], "prior": prior, "reason": reason}
    log(f"invoking launch_n60_resume.sh because {reason} prior={prior}")
    try:
        proc = subprocess.run(
            ["bash", str(LAUNCH)],
            cwd=str(SCAF),
            capture_output=True,
            text=True,
            timeout=180,
        )
        return {
            "action": "LAUNCH_SCRIPT_RETURNED",
            "reason": reason,
            "prior": prior,
            "returncode": proc.returncode,
            "stdout": (proc.stdout or "")[-4000:],
            "stderr": (proc.stderr or "")[-4000:],
            "resume_procs_after": resume_already_running(),
        }
    except Exception as exc:
        return {"action": "LAUNCH_SCRIPT_ERROR", "error": str(exc), "prior": prior, "reason": reason}


def sleep_until(target: datetime) -> None:
    while True:
        remaining = (target - now()).total_seconds()
        if remaining <= 0:
            return
        time.sleep(min(remaining, 15.0))


def main() -> int:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    log("watcher start; will not signal T-011/T-012; TIMEOUT is never UNSAT")
    write_status(
        phase="ARMED",
        start_poll_cst=START_POLL.strftime("%Y-%m-%d %H:%M:%S"),
        intense_end_cst=INTENSE_END.strftime("%Y-%m-%d %H:%M:%S"),
        hard_watch_end_cst=HARD_WATCH_END.strftime("%Y-%m-%d %H:%M:%S"),
        t011_live=t011_live_pids(),
        t012_pids_left_alone=list(T012_PIDS),
        note="Armed before the 07:25 short window. Does not rely only on the 15-minute heartbeat.",
    )
    if now() < START_POLL:
        log(f"sleeping until {START_POLL}")
        sleep_until(START_POLL)
    log("entering poll loop")
    launched = False
    last = None
    while now() <= HARD_WATCH_END:
        live = t011_live_pids()
        extras = extra_t011_processes()
        last = {
            "phase": "POLLING",
            "t011_live": live,
            "extra_t011": extras,
            "n60_result_present": RESULT.exists(),
            "inside_intense_window": START_POLL <= now() <= INTENSE_END,
        }
        write_status(**last)
        if not live and not extras and not launched:
            outcome = try_launch("t011_pids_and_matching_cmds_dead")
            last = {"phase": "DECIDED", **outcome, "t011_live": live, "extra_t011": extras}
            write_status(**last)
            log(f"decision {outcome.get('action')} rc={outcome.get('returncode')}")
            launched = outcome.get("action") == "LAUNCH_SCRIPT_RETURNED" and outcome.get("returncode") == 0
            if outcome.get("action") in {
                "LAUNCH_SCRIPT_RETURNED",
                "REFUSE_CERTIFIED_CANDIDATE_P0",
                "REFUSE_RECORDED_UNSAT",
                "REFUSE_UNKNOWN_STATUS_NEEDS_ORCH",
                "SKIP_ALREADY_RUNNING",
            }:
                break
            # REFUSE_T011_STILL_LIVE: keep polling
        interval = 5 if now() <= INTENSE_END else 10
        time.sleep(interval)
    if last is None or last.get("phase") == "POLLING":
        write_status(
            phase="WATCH_ENDED_STILL_RUNNING" if t011_live_pids() or extra_t011_processes() else "WATCH_ENDED_NO_LAUNCH",
            t011_live=t011_live_pids(),
            extra_t011=extra_t011_processes(),
            n60_result_present=RESULT.exists(),
            note="Short watch ended without a successful launch. Heartbeats may still act later if T-011 later dies with TIMEOUT/INCONCLUSIVE. This watcher did not kill any job.",
        )
        log("watch ended without launch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
