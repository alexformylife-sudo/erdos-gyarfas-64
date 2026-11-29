#!/usr/bin/env python3
"""T-041: one Exoo g420 gold retry under prlimit AS=2147483648.

Does not call track3_supervisor.launch() (that helper is still 900MB).
Does not write T-012, does not open g450, does not signal Track 1/2 or supervisor 241076.
Does not SIGKILL/SIGTERM heuristic 241371. After g420 exits, SIGCONT 241371 unless P0.
TIMEOUT / MemoryError / missing json = INCONCLUSIVE, never UNSAT, never excluded, never a CE.
"""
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
GDIR = T3 / "work/g420_gold_as2g"
PY = str(ROOT / "venv" / "bin" / "python")
G420 = ROOT / "candidates/T-012/exoo_g420.json"
STATUS_OUT = T3 / "status/g420_result_as2g.json"
PAUSE_JSON = T3 / "status/T-041_heuristic_pause_resume.json"
HEUR_PID = 241371
AS_BYTES = 2147483648  # exactly 2GiB; do not raise; do not remove prlimit
SAT_LIM = 600.0
WALL = 1800.0
GRACE = 120.0
CPUS = "4-5"
REFUSE_BELOW_MIB = 2400.0


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def mem_available_mib() -> float:
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024.0
    return 0.0


def proc_state(pid: int) -> dict:
    p = Path(f"/proc/{pid}")
    if not p.is_dir():
        return {"pid": pid, "alive": False}
    stt = (p / "status").read_text()
    info = {"pid": pid, "alive": True}
    for line in stt.splitlines():
        if line.startswith("State:"):
            info["state"] = line.split(":", 1)[1].strip()
        elif line.startswith("PPid:"):
            info["ppid"] = int(line.split()[1])
        elif line.startswith("VmRSS:"):
            info["vmrss"] = line.split(":", 1)[1].strip()
        elif line.startswith("Cpus_allowed_list:"):
            info["cpus_allowed"] = line.split(":", 1)[1].strip()
    info["cmd"] = (p / "cmdline").read_bytes().replace(b"\0", b" ").decode().strip()
    return info


def load_pause() -> dict:
    if PAUSE_JSON.is_file():
        return json.loads(PAUSE_JSON.read_text())
    return {}


def save_pause(d: dict) -> None:
    tmp = PAUSE_JSON.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(PAUSE_JSON)


def write_status(d: dict) -> None:
    tmp = STATUS_OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(STATUS_OUT)


def classify_gold(gold_path: Path) -> dict:
    if not gold_path.is_file():
        return {
            "classification": "INCONCLUSIVE",
            "verdict": "INCONCLUSIVE_NO_JSON",
            "is_certified_candidate": False,
            "treated_timeout_as_unsat": False,
            "note": "run_gold_one did not write gold_exoo_g420.json; not excluded, not a CE, not UNSAT",
        }
    g = json.loads(gold_path.read_text())
    verdict = g.get("verdict")
    certified = bool(g.get("is_certified_candidate")) or (
        (g.get("gold") or {}).get("is_candidate_counterexample") is True
    )
    if certified or verdict == "CERTIFIED_CANDIDATE":
        cls = "SAT_CERTIFIED_CANDIDATE"
    elif verdict == "REJECTED_HAS_POWER_OF_TWO_CYCLE":
        cls = "REJECTED_HAS_POWER_OF_TWO_CYCLE"
    elif verdict in ("INCONCLUSIVE_TIMEOUT", "INCONCLUSIVE_ERROR", "INCONCLUSIVE_NO_JSON") or (
        verdict and str(verdict).startswith("INCONCLUSIVE")
    ):
        cls = "INCONCLUSIVE"
    else:
        cls = "INCONCLUSIVE"
        # unknown verdict is never UNSAT / never excluded
    return {
        "classification": cls,
        "verdict": verdict,
        "is_certified_candidate": certified,
        "treated_timeout_as_unsat": bool(g.get("treated_timeout_as_unsat")),
        "gold_exit_code": g.get("gold_exit_code"),
        "wall_time_sec_in_gold": g.get("wall_time_sec"),
        "validated_cycle_lengths": [c.get("length") for c in (g.get("validated_cycles") or [])],
        "stderr_tail": (g.get("stderr") or "")[-1500:],
        "notes": g.get("notes"),
        "gold_json_path": str(gold_path),
    }


def maybe_p0(cls: dict) -> str | None:
    if cls.get("classification") != "SAT_CERTIFIED_CANDIDATE" and not cls.get("is_certified_candidate"):
        return None
    dest = ROOT / "candidates" / "candidate_counterexample_exoo_g420_T-041_track3.json"
    payload = {
        "priority": "P0",
        "claim_level": "CANDIDATE_COUNTEREXAMPLE",
        "task_id": "T-041",
        "track": "track_3_heuristic_or_golden",
        "graph_source": str(G420),
        "n": None,
        "note": "Do not announce the conjecture as refuted. Requires VERIFIER. Frozen from readonly T-012 input plus gold_accept output.",
        "input_sha256": subprocess_sha(G420),
        "gold": json.loads(Path(cls["gold_json_path"]).read_text()) if cls.get("gold_json_path") else None,
        "written_cst": now_cst(),
    }
    src = json.loads(G420.read_text())
    payload["n"] = src.get("n")
    payload["edges"] = src.get("edges")
    payload["vertices"] = src.get("vertices")
    payload["adj"] = src.get("adj") or src.get("adjacency") or src.get("adj_list")
    if not dest.exists():
        dest.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    return str(dest)


def subprocess_sha(p: Path) -> str:
    import hashlib
    return hashlib.sha256(p.read_bytes()).hexdigest()


def sigcont_heuristic(pause: dict) -> dict:
    info_before = proc_state(HEUR_PID)
    out = {"resume_attempt_cst": now_cst(), "before": info_before}
    if not info_before.get("alive"):
        out["action"] = "NOT_SIGNALLED_DEAD"
        out["note"] = "241371 not alive; did not relaunch; continuity not claimed"
        pause["resume"] = out
        save_pause(pause)
        return out
    if "T (stopped)" in str(info_before.get("state", "")):
        os.kill(HEUR_PID, signal.SIGCONT)
        out["action"] = "SIGCONT"
        out["signals"] = "SIGCONT only; no SIGTERM/SIGKILL"
    else:
        out["action"] = "ALREADY_NOT_STOPPED"
        out["signals"] = "none"
    time.sleep(0.3)
    out["after"] = proc_state(HEUR_PID)
    pause["resume"] = out
    save_pause(pause)
    return out


def main() -> int:
    t0 = time.time()
    mem0 = mem_available_mib()
    pause = load_pause()
    gold_path = GDIR / "gold_exoo_g420.json"
    cmd = [
        "taskset", "-c", CPUS,
        "prlimit", f"--as={AS_BYTES}", "--",
        PY, str(GDIR / "run_gold_one.py"),
        str(G420), str(GDIR), str(SAT_LIM),
    ]
    base = {
        "task_id": "T-041",
        "track": "track_3",
        "kind": "g420_gold_as2g",
        "written_cst": now_cst(),
        "input_readonly": str(G420),
        "workdir": str(GDIR),
        "previous_g420_result_not_overwritten": True,
        "t012_modified": False,
        "g450_opened": False,
        "prlimit_as_bytes": AS_BYTES,
        "sat_time_limit_sec": SAT_LIM,
        "process_wall_cap_sec": WALL,
        "taskset_cpus": CPUS,
        "used_supervisor_launch": False,
        "mem_available_mib_immediately_before_launch": mem0,
        "refuse_below_mib": REFUSE_BELOW_MIB,
        "treated_timeout_as_unsat": False,
        "cmd": cmd,
    }
    if mem0 < REFUSE_BELOW_MIB:
        base.update({
            "status": "REFUSED_RAM",
            "classification": "NOT_LAUNCHED",
            "g420_ran": False,
            "refuse_reason": f"MemAvailable {mem0:.1f} MiB < {REFUSE_BELOW_MIB} MiB",
        })
        write_status(base)
        resume = sigcont_heuristic(pause)
        base["heuristic_resume"] = resume
        base["written_cst"] = now_cst()
        write_status(base)
        print(json.dumps({"status": "REFUSED_RAM", "mem": mem0, "resume": resume}, ensure_ascii=False), flush=True)
        return 3

    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    stdout = T3 / "logs" / "g420_gold_as2g.stdout.log"
    stderr = T3 / "logs" / "g420_gold_as2g.stderr.log"
    pidfile = T3 / "logs" / "g420_gold_as2g.pid"
    with stdout.open("w") as so, stderr.open("w") as se:
        proc = subprocess.Popen(cmd, stdout=so, stderr=se, env=env, start_new_session=True)
        pidfile.write_text(str(proc.pid) + "\n")
        pause["g420_as2g_pid"] = proc.pid
        pause["g420_as2g_started_cst"] = now_cst()
        save_pause(pause)
        base["run"] = {
            "status": "RUNNING",
            "pid": proc.pid,
            "started_cst": now_cst(),
            "cmd": cmd,
        }
        write_status(base)
        rc = None
        timed_out = False
        try:
            rc = proc.wait(timeout=WALL)
        except subprocess.TimeoutExpired:
            timed_out = True
            try:
                os.killpg(proc.pid, signal.SIGTERM)
            except OSError:
                pass
            try:
                rc = proc.wait(timeout=GRACE)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except OSError:
                    pass
                rc = proc.wait(timeout=30)

    wall = round(time.time() - t0, 3)
    cls = classify_gold(gold_path)
    if timed_out:
        cls["classification"] = "INCONCLUSIVE"
        cls["run_status"] = "TIMEOUT"
        cls.setdefault("note_timeout", "process wall 1800s hit; INCONCLUSIVE, never UNSAT, not excluded, not a CE")
    p0 = maybe_p0(cls) if cls.get("is_certified_candidate") else None
    base["run"] = {
        "status": "TIMEOUT" if timed_out else "EXITED",
        "returncode": rc,
        "pid": proc.pid,
        "cmd": cmd,
        "wall_time_sec": wall,
        "treated_timeout_as_unsat": False,
    }
    base["gold_accept"] = cls
    base["classification"] = cls["classification"]
    base["is_certified_candidate"] = cls.get("is_certified_candidate")
    base["p0_freeze_path"] = p0
    base["mem_available_mib_after"] = mem_available_mib()
    base["stdout_path"] = str(stdout)
    base["stderr_path"] = str(stderr)
    if p0:
        base["heuristic_resume"] = {
            "action": "NOT_RESUMED_P0",
            "note": "CERTIFIED_CANDIDATE: do not resume heuristic as if nothing happened. Heuristic 241371 left SIGSTOP'd if still stopped. Track 1/2 not killed.",
            "heuristic_now": proc_state(HEUR_PID),
        }
        pause["resume"] = base["heuristic_resume"]
        pause["p0"] = True
        save_pause(pause)
    else:
        base["heuristic_resume"] = sigcont_heuristic(pause)
    base["written_cst"] = now_cst()
    write_status(base)
    print(json.dumps({k: base.get(k) for k in ("classification", "is_certified_candidate", "p0_freeze_path", "run", "heuristic_resume")}, ensure_ascii=False, default=str), flush=True)
    return 10 if p0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
