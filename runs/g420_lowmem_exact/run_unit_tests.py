#!/usr/bin/env python3
"""T-045 unit-test launcher. Small graphs only. Does NOT run Exoo g420.

taskset 6-7, prlimit --as=900000000, MemAvailable guard 1500 MiB.
Does not signal any standing PID. A test failure/timeout/MemoryError is
INCONCLUSIVE for g420; it says nothing about the conjecture.
"""
from __future__ import annotations

import json
import os
import resource
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
WD = ROOT / "runs/g420_lowmem_exact"
AS_BYTES = 900000000
GUARD_MIB = 1500.0
CPUS = "6-7"


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def mem_available_mib() -> float:
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024.0
    return 0.0


def main() -> int:
    logs = WD / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    code_files = [WD / "lowmem_exact.py", WD / "test_lowmem_exact.py"]
    status = {
        "task_id": "T-045",
        "kind": "unit_tests_small_graphs_only",
        "written_cst": now_cst(),
        "as_bytes": AS_BYTES,
        "taskset_cpus": CPUS,
        "guard_mib": GUARD_MIB,
        "ran_exoo_g420": False,
        "treated_timeout_as_unsat": False,
    }
    for p in code_files:
        if not p.is_file():
            status["classification"] = "INCONCLUSIVE"
            status["reason"] = "missing " + str(p)
            (WD / "status" / "unit_test_result.json").parent.mkdir(parents=True, exist_ok=True)
            (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, indent=2) + "\n")
            print(json.dumps(status, indent=2))
            return 2
        txt = p.read_text()
        if "candidates/T-012/exoo_g420" in txt:
            status["classification"] = "INCONCLUSIVE"
            status["reason"] = "code references the real Exoo g420 path; refused"
            (WD / "status").mkdir(parents=True, exist_ok=True)
            (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, indent=2) + "\n")
            print(json.dumps(status, indent=2))
            return 5
        sat_marks = ("import pysat", "from pysat", "Cadical195", "find_cycle_sat(", "verify(")
        if p.name == "lowmem_exact.py" and any(s in txt for s in sat_marks):
            status["classification"] = "INCONCLUSIVE"
            status["reason"] = "lowmem_exact.py appears to call SAT/CNF or verify(); refused under T-045"
            (WD / "status").mkdir(parents=True, exist_ok=True)
            (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, indent=2) + "\n")
            print(json.dumps(status, indent=2))
            return 6
        if p.name == "test_lowmem_exact.py" and (
            "import pysat" in txt or "from pysat" in txt or "Cadical195" in txt
            or "import verify" in txt or "verify()" in txt
        ):
            status["classification"] = "INCONCLUSIVE"
            status["reason"] = "tests appear to call SAT or verify(); refused under T-045"
            (WD / "status").mkdir(parents=True, exist_ok=True)
            (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, indent=2) + "\n")
            print(json.dumps(status, indent=2))
            return 6

    mem = mem_available_mib()
    status["mem_available_mib_before"] = mem
    if mem < GUARD_MIB:
        status["classification"] = "INCONCLUSIVE"
        status["reason"] = "REFUSED_RAM"
        (WD / "status").mkdir(parents=True, exist_ok=True)
        (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, indent=2) + "\n")
        print(json.dumps(status, indent=2))
        return 4

    cmd = [
        "taskset", "-c", CPUS,
        "prlimit", "--as=%d" % AS_BYTES, "--",
        str(ROOT / "venv/bin/python"), "-m", "unittest", "test_lowmem_exact", "-v",
    ]
    status["cmd"] = cmd
    env = dict(os.environ)
    env["OMP_NUM_THREADS"] = "1"
    env["PYTHONUNBUFFERED"] = "1"
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        cmd,
        cwd=str(WD),
        env=env,
        stdout=open(logs / "unittest.stdout.log", "w"),
        stderr=open(logs / "unittest.stderr.log", "w"),
        start_new_session=True,
    )
    status["pid"] = proc.pid
    rc = proc.wait()
    wall = time.perf_counter() - t0
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    status["returncode"] = rc
    status["wall_time_sec"] = round(wall, 3)
    status["peak_rss_kb_rusage_children"] = int(ru.ru_maxrss)
    status["mem_available_mib_after"] = mem_available_mib()
    out = (logs / "unittest.stdout.log").read_text()
    err = (logs / "unittest.stderr.log").read_text()
    status["stdout_tail"] = out[-2000:]
    status["stderr_tail"] = err[-3000:]
    ok_token = ("OK" in err[-400:] or "OK" in out[-400:]) and "FAILED" not in err[-400:] and "FAILED" not in out[-400:]
    if rc == 0 and ok_token:
        status["unittest_status"] = "PASS"
        status["classification"] = "EMPIRICAL_OBSERVATION_UNIT_TESTS_ONLY"
        status["note"] = "Small-graph unit tests passed. Not a g420 result. Not gold. Not a bound. Not a CE."
    elif rc < 0:
        status["unittest_status"] = "SIGNAL_%d" % (-rc)
        status["classification"] = "INCONCLUSIVE"
        status["note"] = "Process killed (possible AS limit). INCONCLUSIVE, not UNSAT, says nothing about g420."
    else:
        status["unittest_status"] = "FAIL_OR_ERROR"
        status["classification"] = "INCONCLUSIVE"
        status["note"] = "Unit tests did not pass. INCONCLUSIVE. Says nothing about g420."
    (WD / "status").mkdir(parents=True, exist_ok=True)
    (WD / "status" / "unit_test_result.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: status[k] for k in status if k not in ("stdout_tail", "stderr_tail")}, ensure_ascii=False, indent=2))
    print("--- stderr tail ---")
    print(status["stderr_tail"][-1500:])
    return 0 if rc == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
