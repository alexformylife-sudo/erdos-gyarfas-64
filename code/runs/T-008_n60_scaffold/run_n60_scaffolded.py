#!/usr/bin/env python3
"""n=60 launch runner.

Refuses without a valid ORCH authorization file and without matching
required_live_sha256. Wall-clock expiry is TIMEOUT, never UNSAT.
Does not pass time_limit into Cadical195.solve(). Does not start n=62.
Does not modify the gold verifier.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path("/workspace/erdos64_workspace")
SCAF = ROOT / "code" / "runs" / "T-008_n60_scaffold"
MANIFEST_PATH = SCAF / "manifest_template.json"
PYTHON = ROOT / "venv" / "bin" / "python"
CODE = ROOT / "code"
CANDIDATES = ROOT / "candidates"


def refuse(msg: str, code: int = 2) -> None:
    print(f"REFUSED: {msg}", file=sys.stderr)
    sys.exit(code)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def cst_now() -> tuple[str, str]:
    utc = datetime.now(timezone.utc)
    cst = utc + timedelta(hours=8)
    return utc.isoformat(), cst.strftime("%Y-%m-%d %H:%M:%S CST")


def load_auth(path: Path) -> dict:
    if not path.is_file():
        refuse(f"authorization file absent: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("from") != "ORCH" or data.get("authorization_n60") != "ALLOW" or data.get("n") != 60:
        refuse(
            "authorization file is present but is not a valid ORCH n=60 ALLOW "
            f"(from={data.get('from')!r}, authorization_n60={data.get('authorization_n60')!r}, n={data.get('n')!r})"
        )
    if data.get("authorization_n62") == "ALLOW":
        refuse("this runner will not start n=62; authorization_n62=ALLOW is not accepted here")
    return data


def check_live_hashes(auth: dict) -> dict[str, str]:
    required = auth.get("required_live_sha256") or {}
    if not required:
        refuse("authorization file has no required_live_sha256; refusing to start")
    got: dict[str, str] = {}
    mismatches = []
    for rel, expected in required.items():
        path = ROOT / rel
        if not path.is_file():
            mismatches.append(f"{rel}: missing")
            continue
        digest = sha256_file(path)
        got[rel] = digest
        if digest != expected:
            mismatches.append(f"{rel}: got {digest}, expected {expected}")
    if mismatches:
        refuse("live sha256 mismatch; not starting the solver. " + "; ".join(mismatches))
    return got


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--authorize-file", required=True)
    p.add_argument("--dry-check-auth", action="store_true", help="Only validate the auth file and hashes, then exit 0 without solving")
    args = p.parse_args()

    auth_path = Path(args.authorize_file)
    auth = load_auth(auth_path)
    hashes = check_live_hashes(auth)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if args.dry_check_auth:
        print(json.dumps({"ok": True, "authorized": True, "will_solve": False, "auth_task": auth.get("task_id"), "hashes": hashes}))
        return 0

    work = Path(manifest["paths_if_launched"]["workdir"])
    logs = Path(manifest["paths_if_launched"]["logs_dir"])
    work.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    CANDIDATES.mkdir(parents=True, exist_ok=True)

    timeout = float(auth.get("wall_timeout_sec") or manifest["wall_timeout_sec"])
    json_out = Path(manifest["paths_if_launched"]["json_out"])
    # max_models=None means unrestricted. The current encoder compares
    # `iterations >= max_models` and would TypeError on None; we must not
    # change cubic_bipartite_cegar.py (hash-pinned). Use a sentinel instead.
    raw_max = auth.get("max_models", None)
    if raw_max is None:
        max_models = 10**9
        max_models_note = "auth max_models=null; passing 10**9 as an unrestricted sentinel so the pinned encoder does not TypeError"
    else:
        max_models = int(raw_max)
        max_models_note = f"auth max_models={max_models}"

    export_proof = bool(auth.get("export_proof", True))
    check_proof = bool(auth.get("check_proof", True))
    if auth.get("gold_sat_time_limit_sec") not in (None, 0, 0.0):
        refuse(
            f"gold_sat_time_limit_sec={auth.get('gold_sat_time_limit_sec')!r} is not authorized; "
            "this build must call gold with gold_sat_time_limit_sec=None"
        )

    utc, cst = cst_now()
    start_rec = {
        "task_id": auth.get("task_id", "T-011"),
        "n": 60,
        "n62_started": False,
        "started_utc": utc,
        "started_asia_shanghai": cst,
        "wall_timeout_sec": timeout,
        "export_proof": export_proof,
        "check_proof": check_proof,
        "gold_sat_time_limit_sec": None,
        "max_models_passed": max_models,
        "max_models_note": max_models_note,
        "hashes_checked": hashes,
        "authorize_file": str(auth_path),
        "runner_pid": os.getpid(),
    }
    start_path = logs / "n60_start.json"
    start_path.write_text(json.dumps(start_rec, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"started": True, "start_record": str(start_path), "runner_pid": os.getpid(), "wall_timeout_sec": timeout}), flush=True)

    child = work / "_n60_child.py"
    child.write_text(
        "import json, shutil, sys\n"
        "sys.path.insert(0, '" + str(CODE) + "')\n"
        "from pathlib import Path\n"
        "from cubic_bipartite_cegar import run_cegar\n"
        "timeout = float(sys.argv[1])\n"
        "workdir = Path(sys.argv[2])\n"
        "json_out = Path(sys.argv[3])\n"
        "max_models = int(sys.argv[4])\n"
        "export_proof = sys.argv[5] == '1'\n"
        "check_proof = sys.argv[6] == '1'\n"
        "rec = run_cegar(\n"
        "    n=60,\n"
        "    forbid_c4=True,\n"
        "    sb_pin_n0=True,\n"
        "    timeout_sec=timeout,\n"
        "    per_solve_timeout_sec=None,\n"
        "    gold_sat_time_limit_sec=None,\n"
        "    max_models=max_models,\n"
        "    seed=0,\n"
        "    workdir=workdir,\n"
        "    allow_large_n=True,\n"
        "    export_proof=export_proof,\n"
        "    check_proof=check_proof,\n"
        "    proof_stem='cegar_n60_forbidc4_sbpin_acc',\n"
        ")\n"
        "json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\\n')\n"
        "if rec.get('certified_candidate') or rec.get('status') == 'SAT_CERTIFIED_CANDIDATE':\n"
        "    dest = Path('" + str(CANDIDATES) + "') / 'candidate_counterexample_cubic_bipartite_n60.json'\n"
        "    dest.write_text(json.dumps(rec.get('certified_candidate'), indent=2, default=str) + '\\n')\n"
        "    rec['candidates_frozen_path'] = str(dest)\n"
        "    json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\\n')\n"
        "print(json.dumps({\n"
        "    'solver_status': rec.get('solver_status'),\n"
        "    'status': rec.get('status'),\n"
        "    'treated_timeout_as_unsat': rec.get('treated_timeout_as_unsat', False),\n"
        "    'blocking_clauses_added': rec.get('blocking_clauses_added'),\n"
        "    'proof_verified': (rec.get('proof_export') or {}).get('verified'),\n"
        "    'certified_candidate': rec.get('status') == 'SAT_CERTIFIED_CANDIDATE',\n"
        "    'candidates_frozen_path': rec.get('candidates_frozen_path'),\n"
        "}))\n",
        encoding="utf-8",
    )

    child_stdout = work / "n60_child_stdout.log"
    child_stderr = work / "n60_child_stderr.log"
    cmd = [
        str(PYTHON),
        str(child),
        str(timeout),
        str(work),
        str(json_out),
        str(max_models),
        "1" if export_proof else "0",
        "1" if check_proof else "0",
    ]
    grace_sec = 120.0
    t0 = time.perf_counter()
    payload = None
    try:
        with child_stdout.open("w", encoding="utf-8") as so, child_stderr.open("w", encoding="utf-8") as se:
            proc = subprocess.Popen(cmd, stdout=so, stderr=se, text=True)
            def _forward(signum, _frame, p=proc):
                try:
                    p.terminate()
                except Exception:
                    pass
            signal.signal(signal.SIGTERM, _forward)
            signal.signal(signal.SIGINT, _forward)
            try:
                rc = proc.wait(timeout=timeout + grace_sec)
            except subprocess.TimeoutExpired:
                proc.kill()
                try:
                    proc.wait(timeout=30)
                except Exception:
                    pass
                raise
        wall = time.perf_counter() - t0
        stdout_txt = child_stdout.read_text(encoding="utf-8", errors="replace")
        stderr_txt = child_stderr.read_text(encoding="utf-8", errors="replace")
        if stdout_txt.strip():
            for line in reversed(stdout_txt.splitlines()):
                if line.startswith("{"):
                    try:
                        payload = json.loads(line)
                    except json.JSONDecodeError:
                        payload = None
                    break
        if rc != 0:
            status = "ERROR"
        elif payload and payload.get("solver_status") in {
            "SAT", "UNSAT", "TIMEOUT", "INCONCLUSIVE", "BUDGET_EXHAUSTED_INCONCLUSIVE"
        }:
            status = payload["solver_status"]
        else:
            status = "INCONCLUSIVE"
        # Honesty: unverified or inconsistent proof cannot be a certified UNSAT.
        certified_unsat = False
        child_rec = None
        if json_out.is_file():
            try:
                child_rec = json.loads(json_out.read_text(encoding="utf-8"))
            except Exception:
                child_rec = None
        if status == "UNSAT":
            pe = (child_rec or {}).get("proof_export") or (payload or {})
            verified = bool((child_rec or {}).get("proof_export", {}).get("verified")) if child_rec else bool(payload and payload.get("proof_verified"))
            inconsistent = bool((child_rec or {}).get("proof_export", {}).get("inconsistent_with_cegar_unsat"))
            if inconsistent:
                status = "INCONCLUSIVE"
            elif not verified:
                certified_unsat = False  # retain empirical UNSAT only; wrapper does not upgrade it
        result = {
            "solver_status": status,
            "timed_out": False,
            "treated_timeout_as_unsat": False,
            "certified_unsat": bool(status == "UNSAT" and child_rec and (child_rec.get("proof_export") or {}).get("verified") and not (child_rec.get("proof_export") or {}).get("inconsistent_with_cegar_unsat")),
            "returncode": rc,
            "wall_time_sec": wall,
            "child_payload": payload,
            "stdout_tail": stdout_txt[-4000:],
            "stderr_tail": stderr_txt[-4000:],
        }
    except subprocess.TimeoutExpired:
        wall = time.perf_counter() - t0
        result = {
            "solver_status": "TIMEOUT",
            "timed_out": True,
            "treated_timeout_as_unsat": False,
            "certified_unsat": False,
            "returncode": None,
            "wall_time_sec": wall,
            "note": f"process-level wall clock expired after {timeout}+{grace_sec}s; classified TIMEOUT, never UNSAT",
        }

    end_utc, end_cst = cst_now()
    result["finished_utc"] = end_utc
    result["finished_asia_shanghai"] = end_cst
    out = work / "n60_wrapper_result.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n")
    print(json.dumps({"wrapper_result": str(out), "solver_status": result["solver_status"], "treated_timeout_as_unsat": False, "certified_unsat": result.get("certified_unsat", False)}), flush=True)
    return 1 if result["solver_status"] == "ERROR" else 0


if __name__ == "__main__":
    sys.exit(main())
