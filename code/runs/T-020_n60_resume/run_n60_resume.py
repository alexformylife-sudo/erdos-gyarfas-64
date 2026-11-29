#!/usr/bin/env python3
"""n=60 CEGAR resume runner for T-020.

Refuses to start while the live T-011 job is still running, if a
certified candidate is already present, or if a second concurrent n=60
would be created. Wall-clock expiry is TIMEOUT, never UNSAT. Does not
start n=62. Does not modify the gold verifier or the pinned T-011
encoder. Does not overwrite the live T-011 AUTHORIZATION_FROM_ORCH.json.

Wall timeout is computed at launch so the job ends by hard_end_cst
(2026-11-29 10:00 Asia/Shanghai), leaving margin before Phase 4 at 10:20.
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
from typing import Any

ROOT = Path("/workspace/erdos64_workspace")
RESUME = ROOT / "code" / "runs" / "T-020_n60_resume"
T011_SCAF = ROOT / "code" / "runs" / "T-008_n60_scaffold"
T011_WORK = T011_SCAF / "work"
T011_AUTH = T011_SCAF / "AUTHORIZATION_FROM_ORCH.json"
PYTHON = ROOT / "venv" / "bin" / "python"
CST = timezone(timedelta(hours=8))
T011_PIDS_AT_ASSIGNMENT = (753859, 753862)

# Known live T-012 gold PIDs: do not touch, and do not start a competing gold job
# while they are still the official G420 check.
T012_PIDS_AT_ASSIGNMENT = (769199, 769202)


def refuse(msg: str, code: int = 2) -> None:
    print(f"REFUSED: {msg}", file=sys.stderr)
    sys.exit(code)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def cst_now() -> tuple[str, str, datetime]:
    utc = datetime.now(timezone.utc)
    cst = utc.astimezone(CST)
    return utc.isoformat(), cst.strftime("%Y-%m-%d %H:%M:%S CST"), cst


def pid_alive_with_cmd(pid: int) -> tuple[bool, str]:
    """Read-only /proc inspection. Never sends a signal."""
    proc = Path(f"/proc/{pid}")
    if not proc.is_dir():
        return False, ""
    cmdline_path = proc / "cmdline"
    try:
        raw = cmdline_path.read_bytes()
    except OSError:
        return False, ""
    cmd = raw.replace(b"\x00", b" ").decode("utf-8", "replace").strip()
    return True, cmd


def is_t011_command(cmd: str) -> bool:
    markers = (
        "T-008_n60_scaffold/run_n60_scaffolded.py",
        "T-008_n60_scaffold/work/_n60_child.py",
        "T-008_n60_scaffold/AUTHORIZATION_FROM_ORCH.json",
    )
    return any(m in cmd for m in markers)


def is_n60_cegar_command(cmd: str) -> bool:
    if is_t011_command(cmd):
        return True
    if "T-020_n60_resume" in cmd and ("run_n60_resume.py" in cmd or "_n60_resume_child.py" in cmd):
        return True
    if "cubic_bipartite_cegar" in cmd and "n=60" in cmd:
        return True
    return False


def live_t011_pids(expected: tuple[int, ...] = T011_PIDS_AT_ASSIGNMENT) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    seen: set[int] = set()
    for pid in expected:
        alive, cmd = pid_alive_with_cmd(pid)
        if alive and is_t011_command(cmd):
            found.append({"pid": pid, "cmd": cmd})
            seen.add(pid)
    # Also scan /proc for a replaced T-011 command under a new PID.
    proc_root = Path("/proc")
    for entry in proc_root.iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if pid in seen:
            continue
        alive, cmd = pid_alive_with_cmd(pid)
        if alive and is_t011_command(cmd):
            found.append({"pid": pid, "cmd": cmd})
    return found


def concurrent_n60_jobs(exclude_self: int | None = None) -> list[dict[str, Any]]:
    found: list[dict[str, Any]] = []
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if exclude_self is not None and pid == exclude_self:
            continue
        alive, cmd = pid_alive_with_cmd(pid)
        if alive and is_n60_cegar_command(cmd):
            found.append({"pid": pid, "cmd": cmd})
    return found


def load_json_if_present(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"_unreadable": True, "path": str(path)}


def prior_status(t011_work: Path = T011_WORK) -> dict[str, Any]:
    child = load_json_if_present(t011_work / "n60_result.json")
    wrapper = load_json_if_present(t011_work / "n60_wrapper_result.json")
    freeze_hits = list((ROOT / "candidates").glob("candidate_counterexample_cubic_bipartite_n60*.json"))
    freeze_hits += list(t011_work.glob("candidate_counterexample_cubic_bipartite_n60*.json"))
    status = None
    certified = False
    if isinstance(child, dict) and not child.get("_unreadable"):
        status = child.get("solver_status") or child.get("status")
        certified = bool(
            child.get("status") == "SAT_CERTIFIED_CANDIDATE"
            or child.get("certified_candidate")
            or child.get("solver_status") == "SAT"
        )
    if not certified and isinstance(wrapper, dict) and not wrapper.get("_unreadable"):
        wstatus = wrapper.get("solver_status")
        if status is None:
            status = wstatus
        if wstatus == "SAT" or wrapper.get("certified_candidate"):
            certified = True
    if freeze_hits:
        certified = True
    return {
        "n60_result": child,
        "wrapper_result": wrapper,
        "status": status,
        "certified_candidate": certified,
        "freeze_paths": [str(p) for p in freeze_hits],
        "result_present": bool(child) and not (isinstance(child, dict) and child.get("_unreadable") and len(child) <= 2),
    }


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
    scope = data.get("authorization_n60_scope")
    if scope not in {None, "RESUME_AFTER_T011_TIMEOUT_ONLY"}:
        refuse(f"unexpected authorization_n60_scope={scope!r}")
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


def compute_timeout(auth: dict, now_cst: datetime) -> float:
    hard_s = auth.get("hard_end_cst") or "2026-11-29 10:00:00"
    hard = datetime.strptime(hard_s.replace(" CST", ""), "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST)
    remaining = (hard - now_cst).total_seconds()
    if remaining < 120:
        refuse(
            f"remaining wall until hard_end_cst={hard.strftime('%Y-%m-%d %H:%M:%S CST')} "
            f"is {remaining:.1f}s; not launching (TIMEOUT would be immediate, never UNSAT)"
        )
    cap = auth.get("wall_timeout_sec_cap")
    if cap is not None:
        remaining = min(remaining, float(cap))
    return float(remaining)


def launch_guards(*, may_launch: bool) -> dict[str, Any]:
    t011 = live_t011_pids()
    prior = prior_status()
    concurrent = concurrent_n60_jobs(exclude_self=os.getpid())
    reasons: list[str] = []
    if t011:
        reasons.append(
            "T-011 still running: " + ", ".join(str(x["pid"]) for x in t011) + "; do not start a concurrent n=60"
        )
    if prior["certified_candidate"]:
        reasons.append(
            "a certified / frozen n=60 candidate is present; do not resume; escalate P0. "
            + ", ".join(prior["freeze_paths"])
        )
    if prior["status"] == "UNSAT":
        reasons.append(
            "T-011 already recorded solver_status=UNSAT (empirical unless proof verified); "
            "resume is only for TIMEOUT/INCONCLUSIVE. This is not rewritten here."
        )
    # If T-011 is dead and there is no result, that is TIMEOUT, and resume is allowed.
    # If result is TIMEOUT or INCONCLUSIVE, resume is allowed.
    if not t011 and prior["status"] not in {
        None,
        "TIMEOUT",
        "INCONCLUSIVE",
        "BUDGET_EXHAUSTED_INCONCLUSIVE",
        "INCONCLUSIVE_PROOF_INCONSISTENCY",
        "INCONCLUSIVE_TIMEOUT",
        "INCONCLUSIVE_ERROR",
        "INCONCLUSIVE_OTHER",
    } and not prior["certified_candidate"] and prior["status"] != "UNSAT":
        # Unknown non-empty status: do not launch blindly, but do not call it UNSAT.
        reasons.append(f"T-011 finished with unexpected status={prior['status']!r}; refusing to auto-resume")
    # Concurrent: if T-011 is dead, leftover list should be empty except maybe this runner.
    extra = [j for j in concurrent if not (t011 and j["pid"] in {x["pid"] for x in t011})]
    if extra and may_launch:
        # If T-011 still running, that is already a reason. If a *second* resume or stray n=60 exists, refuse.
        if not t011:
            reasons.append(
                "another n=60 CEGAR process is live: " + ", ".join(str(j["pid"]) for j in extra)
            )
    ok = not reasons
    return {
        "ok_to_launch": ok,
        "reasons": reasons,
        "t011_live": t011,
        "prior": {
            "status": prior["status"],
            "certified_candidate": prior["certified_candidate"],
            "result_present": bool(prior["n60_result"]),
            "wrapper_present": bool(prior["wrapper_result"]),
            "freeze_paths": prior["freeze_paths"],
        },
        "note": (
            "If both T-011 PIDs are dead and n60_result.json is absent, classify the prior job "
            "as TIMEOUT or INCONCLUSIVE, never UNSAT."
        ),
    }


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--authorize-file", required=True)
    p.add_argument("--dry-check-auth", action="store_true")
    p.add_argument("--dry-guards", action="store_true", help="Print launch-guard status and exit without solving")
    p.add_argument(
        "--dry-reconstruct",
        action="store_true",
        help="Reconstruct blocking cycles into the T-020 work dir and exit without solving",
    )
    p.add_argument("--reconstruct-limit", type=int, default=None)
    p.add_argument(
        "--gold-fallback",
        action="store_true",
        help="On reconstruct, call official gold only for graphs with no fast cycle",
    )
    args = p.parse_args()

    auth_path = Path(args.authorize_file)
    auth = load_auth(auth_path)
    hashes = check_live_hashes(auth)
    utc, cst, now_cst = cst_now()
    guards = launch_guards(may_launch=not (args.dry_check_auth or args.dry_guards or args.dry_reconstruct))

    if args.dry_check_auth:
        print(
            json.dumps(
                {
                    "ok": True,
                    "authorized": True,
                    "will_solve": False,
                    "auth_task": auth.get("task_id"),
                    "hashes": hashes,
                    "guards": guards,
                },
                ensure_ascii=False,
                indent=2,
                default=str,
            )
        )
        return 0

    if args.dry_guards:
        print(json.dumps(guards, ensure_ascii=False, indent=2, default=str))
        return 0 if guards["ok_to_launch"] else 3

    sys.path.insert(0, str(RESUME))
    from reconstruct_blocking_clauses import reconstruct

    work = RESUME / "work"
    logs = RESUME / "logs"
    work.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)

    if args.dry_reconstruct:
        rec = reconstruct(
            t011_work=T011_WORK,
            out_dir=work,
            limit=args.reconstruct_limit,
            gold_fallback=args.gold_fallback,
            python=PYTHON,
        )
        show = {k: v for k, v in rec.items() if k != "cycles"}
        show["will_solve"] = False
        show["guards"] = guards
        print(json.dumps(show, ensure_ascii=False, indent=2, default=str))
        return 10 if rec.get("certified_candidates") else 0

    # ---- actual launch path ----
    if not guards["ok_to_launch"]:
        refuse("launch guards failed: " + " | ".join(guards["reasons"]))

    # Prefer exact models_seen; if absent (TIMEOUT kill), reconstruct from gold graphs.
    # Gold fallback is enabled here only after T-011 is dead. Still avoid it if the
    # T-012 G420 gold PIDs are alive, unless a graph truly has no fast cycle — the
    # reconstruct default is fast_dfs first; gold_fallback off unless requested.
    t012_live = []
    for pid in T012_PIDS_AT_ASSIGNMENT:
        alive, cmd = pid_alive_with_cmd(pid)
        if alive:
            t012_live.append({"pid": pid, "cmd": cmd})
    use_gold_fallback = args.gold_fallback and not t012_live
    rec = reconstruct(
        t011_work=T011_WORK,
        out_dir=work,
        limit=None,
        gold_fallback=use_gold_fallback,
        python=PYTHON,
    )
    if rec.get("certified_candidates"):
        refuse(
            "P0: reconstruct/gold found a certified candidate among T-011 models; "
            "frozen under candidates/. Not launching a resume search."
        )
    cycles = [item["cycle_vertices"] for item in rec.get("cycles") or []]
    if not cycles:
        refuse(
            "reconstruct recovered zero blocking cycles; refusing to start a from-scratch second n=60. "
            "Inspect T-011 workdir. This is INCONCLUSIVE, never UNSAT."
        )

    timeout = compute_timeout(auth, now_cst)
    grace_sec = float(auth.get("grace_sec") or 120)
    json_out = work / "n60_resume_result.json"
    raw_max = auth.get("max_models", None)
    max_models = 10**9 if raw_max is None else int(raw_max)
    export_proof = bool(auth.get("export_proof", True))
    check_proof = bool(auth.get("check_proof", True))
    if auth.get("gold_sat_time_limit_sec") not in (None, 0, 0.0):
        refuse(
            f"gold_sat_time_limit_sec={auth.get('gold_sat_time_limit_sec')!r} is not authorized"
        )

    # Persist the cycle list for the child (do not depend on a huge argv).
    cycles_path = work / "resume_initial_cycles.json"
    cycles_path.write_text(json.dumps({"cycles": cycles, "meta": {k: v for k, v in rec.items() if k != "cycles"}}, ensure_ascii=False) + "\n", encoding="utf-8")

    start_rec = {
        "task_id": auth.get("task_id", "T-020"),
        "n": 60,
        "n62_started": False,
        "resume": True,
        "started_utc": utc,
        "started_asia_shanghai": cst,
        "hard_end_cst": auth.get("hard_end_cst"),
        "wall_timeout_sec": timeout,
        "grace_sec": grace_sec,
        "export_proof": export_proof,
        "check_proof": check_proof,
        "gold_sat_time_limit_sec": None,
        "preloaded_blocking_clauses": len(cycles),
        "reconstruction_summary_path": rec.get("summary_path"),
        "hashes_checked": hashes,
        "authorize_file": str(auth_path),
        "runner_pid": os.getpid(),
        "treated_timeout_as_unsat": False,
        "live_t011_auth_not_overwritten": str(T011_AUTH),
    }
    start_path = logs / "n60_resume_start.json"
    start_path.write_text(json.dumps(start_rec, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"started": True, "start_record": str(start_path), "runner_pid": os.getpid(), "wall_timeout_sec": timeout, "preloaded_blocking_clauses": len(cycles)}), flush=True)

    child = work / "_n60_resume_child.py"
    child.write_text(
        "import json, sys\n"
        "sys.path.insert(0, '" + str(RESUME) + "')\n"
        "sys.path.insert(0, '" + str(ROOT / "code") + "')\n"
        "from pathlib import Path\n"
        "from resume_cegar import run_cegar_resume\n"
        "timeout = float(sys.argv[1])\n"
        "workdir = Path(sys.argv[2])\n"
        "json_out = Path(sys.argv[3])\n"
        "max_models = int(sys.argv[4])\n"
        "export_proof = sys.argv[5] == '1'\n"
        "check_proof = sys.argv[6] == '1'\n"
        "bundle = json.loads(Path(sys.argv[7]).read_text(encoding='utf-8'))\n"
        "rec = run_cegar_resume(\n"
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
        "    initial_blocked_cycles=bundle['cycles'],\n"
        "    reconstruction_meta=bundle.get('meta'),\n"
        ")\n"
        "json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\\n')\n"
        "if rec.get('certified_candidate') or rec.get('status') == 'SAT_CERTIFIED_CANDIDATE':\n"
        "    dest = Path('" + str(ROOT / "candidates") + "') / 'candidate_counterexample_cubic_bipartite_n60.json'\n"
        "    dest.write_text(json.dumps(rec.get('certified_candidate'), indent=2, default=str) + '\\n')\n"
        "    rec['candidates_frozen_path'] = str(dest)\n"
        "    json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\\n')\n"
        "print(json.dumps({\n"
        "    'solver_status': rec.get('solver_status'),\n"
        "    'status': rec.get('status'),\n"
        "    'treated_timeout_as_unsat': rec.get('treated_timeout_as_unsat', False),\n"
        "    'blocking_clauses_added': rec.get('blocking_clauses_added'),\n"
        "    'preloaded_blocking_clauses': rec.get('preloaded_blocking_clauses'),\n"
        "    'proof_verified': (rec.get('proof_export') or {}).get('verified'),\n"
        "    'certified_candidate': rec.get('status') == 'SAT_CERTIFIED_CANDIDATE',\n"
        "    'candidates_frozen_path': rec.get('candidates_frozen_path'),\n"
        "}))\n",
        encoding="utf-8",
    )

    child_stdout = work / "n60_resume_child_stdout.log"
    child_stderr = work / "n60_resume_child_stderr.log"
    cmd = [
        str(PYTHON),
        str(child),
        str(timeout),
        str(work),
        str(json_out),
        str(max_models),
        "1" if export_proof else "0",
        "1" if check_proof else "0",
        str(cycles_path),
    ]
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
            "SAT",
            "UNSAT",
            "TIMEOUT",
            "INCONCLUSIVE",
            "BUDGET_EXHAUSTED_INCONCLUSIVE",
        }:
            status = payload["solver_status"]
        else:
            status = "INCONCLUSIVE"
        child_rec = load_json_if_present(json_out)
        if status == "UNSAT":
            inconsistent = bool((child_rec or {}).get("proof_export", {}).get("inconsistent_with_cegar_unsat"))
            if inconsistent:
                status = "INCONCLUSIVE"
        result = {
            "solver_status": status,
            "timed_out": False,
            "treated_timeout_as_unsat": False,
            "certified_unsat": bool(
                status == "UNSAT"
                and child_rec
                and (child_rec.get("proof_export") or {}).get("verified")
                and not (child_rec.get("proof_export") or {}).get("inconsistent_with_cegar_unsat")
            ),
            "returncode": rc,
            "wall_time_sec": wall,
            "preloaded_blocking_clauses": len(cycles),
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
            "preloaded_blocking_clauses": len(cycles),
            "note": f"process-level wall clock expired after {timeout}+{grace_sec}s; classified TIMEOUT, never UNSAT",
        }

    end_utc, end_cst, _ = cst_now()
    result["finished_utc"] = end_utc
    result["finished_asia_shanghai"] = end_cst
    out = work / "n60_resume_wrapper_result.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n")
    print(
        json.dumps(
            {
                "wrapper_result": str(out),
                "solver_status": result["solver_status"],
                "treated_timeout_as_unsat": False,
                "certified_unsat": result.get("certified_unsat", False),
            }
        ),
        flush=True,
    )
    return 1 if result["solver_status"] == "ERROR" else 0


if __name__ == "__main__":
    sys.exit(main())
