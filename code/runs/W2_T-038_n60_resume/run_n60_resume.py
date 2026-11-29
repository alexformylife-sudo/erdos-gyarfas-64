#!/usr/bin/env python3
"""n=60 CEGAR resume runner for W2 T-038.

Copied from T-020 run_n60_resume.py and adapted. The T-020 original is
left byte-identical and must not be reused in place (its hard_end is past
and it only reconstructs T-011 gold).

Launches at most ONE cubic-bipartite n=60 CEGAR resume under
code/runs/W2_T-038_n60_resume. Preloads existence-sound blocking clauses
from BOTH T-008_n60_scaffold/work and T-020_n60_resume/work gold graphs.
Refuses if any n=60 CEGAR is already live. Does not start n=62.
Does not modify T-008 / T-020 / T-012 files or reports/FINAL_REPORT.md.
Does not modify the gold verifier or the pinned encoder.
Wall-clock expiry is TIMEOUT, never UNSAT. Mid-run gold graphs are
rejected models, not counterexamples.
Never signals historical PIDs; the only kill is this job's own child
after wall+grace, classified TIMEOUT, never UNSAT.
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
RESUME = ROOT / "code" / "runs" / "W2_T-038_n60_resume"
T011_SCAF = ROOT / "code" / "runs" / "T-008_n60_scaffold"
T011_WORK = T011_SCAF / "work"
T011_AUTH = T011_SCAF / "AUTHORIZATION_FROM_ORCH.json"
T020_RESUME = ROOT / "code" / "runs" / "T-020_n60_resume"
T020_WORK = T020_RESUME / "work"
T012_DIR = ROOT / "code" / "runs" / "T-012"
FINAL_REPORT = ROOT / "reports" / "FINAL_REPORT.md"
PYTHON = ROOT / "venv" / "bin" / "python"
CST = timezone(timedelta(hours=8))
T011_PIDS_AT_ASSIGNMENT = (753859, 753862)
T020_PIDS_AT_ASSIGNMENT = (11428, 11450)
T012_PIDS_AT_ASSIGNMENT = (769199, 769202)
GOLD_DIRS = (T011_WORK, T020_WORK)
ALLOWED_SCOPES = {
    "W2_RESUME_FROM_T011_AND_T020_GOLD_ONLY",
    "ALLOW_ONE_RESUME_JOB_ONLY",
}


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


def is_t020_command(cmd: str) -> bool:
    markers = (
        "T-020_n60_resume/run_n60_resume.py",
        "T-020_n60_resume/work/_n60_resume_child.py",
        "T-020_n60_resume/launch_n60_resume.sh",
        "T-020_n60_resume/AUTHORIZATION_FOR_RESUME.json",
    )
    return any(m in cmd for m in markers)


def is_w2_t038_command(cmd: str) -> bool:
    """Python runner or CEGAR child, not the bash launcher that has not yet spawned them."""
    if "W2_T-038_n60_resume" not in cmd:
        return False
    if "launch_n60_resume.sh" in cmd and "run_n60_resume.py" not in cmd and "_n60_resume_child.py" not in cmd:
        return False
    return (
        "run_n60_resume.py" in cmd
        or "_n60_resume_child.py" in cmd
        or "resume_cegar.py" in cmd
    )


def is_n60_cegar_command(cmd: str) -> bool:
    """Any cubic-bipartite n=60 CEGAR/solver job, including this W2 job.

    Future concurrent guards must treat a live W2 T-038 job as an n=60 job.
    Never sends a signal. Cadical195/Kissat used by these jobs are in-process
    (PySAT) or appear in the same cmdline; a stray cadical/kissat whose cwd
    is an n=60 work dir also counts.
    """
    if is_t011_command(cmd):
        return True
    if is_t020_command(cmd):
        return True
    if is_w2_t038_command(cmd):
        return True
    if "T-020_n60_resume" in cmd and ("run_n60_resume.py" in cmd or "_n60_resume_child.py" in cmd):
        return True
    if "cubic_bipartite_cegar" in cmd and ("n=60" in cmd or "n 60" in cmd or "60" in cmd):
        # Require an n=60 marker, not every mention of 60.
        if any(tok in cmd for tok in ("n=60", "n 60", " 60 ", "_n60", "n60")):
            return True
    if "_n60_child.py" in cmd or "_n60_resume_child.py" in cmd:
        return True
    if "run_n60_scaffolded.py" in cmd or "run_n60_resume.py" in cmd:
        return True
    low = cmd.lower()
    if ("cadical" in low or "kissat" in low) and any(
        m in cmd for m in ("n60", "n=60", "T-008_n60", "T-020_n60", "W2_T-038")
    ):
        return True
    return False


def _ancestor_pids(pid: int) -> set[int]:
    """Read-only parent chain. Never signals."""
    out: set[int] = set()
    cur = pid
    for _ in range(64):
        try:
            status = Path(f"/proc/{cur}/status").read_text(encoding="utf-8", errors="replace")
        except OSError:
            break
        ppid = None
        for line in status.splitlines():
            if line.startswith("PPid:"):
                ppid = int(line.split()[1])
                break
        if ppid is None or ppid <= 1 or ppid in out:
            break
        out.add(ppid)
        cur = ppid
    return out


def live_n60_jobs(exclude_self: int | None = None) -> list[dict[str, Any]]:
    """Read-only /proc scan. Never signals any PID.

    Excludes this process and its ancestors so the bash launcher that is
    about to spawn this runner is not mistaken for an already-live n=60 job.
    """
    found: list[dict[str, Any]] = []
    mypid = os.getpid()
    skip = {mypid} | _ancestor_pids(mypid)
    if exclude_self is not None:
        skip.add(exclude_self)
        skip |= _ancestor_pids(exclude_self)
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        if pid in skip:
            continue
        alive, cmd = pid_alive_with_cmd(pid)
        if not alive:
            continue
        if is_n60_cegar_command(cmd):
            found.append({"pid": pid, "cmd": cmd, "match": "cmdline"})
            continue
        # Cadical/kissat whose cwd is an n=60 work dir of the known jobs.
        if "cadical" in cmd.lower() or "kissat" in cmd.lower():
            try:
                cwd = str(Path(f"/proc/{pid}/cwd").resolve())
            except OSError:
                cwd = ""
            if any(m in cwd for m in (
                "T-008_n60_scaffold",
                "T-020_n60_resume",
                "W2_T-038_n60_resume",
            )):
                found.append({"pid": pid, "cmd": cmd, "cwd": cwd, "match": "cwd"})
    return found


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


def _status_and_certified(rec: dict | None) -> tuple[Any, bool]:
    if not isinstance(rec, dict) or rec.get("_unreadable"):
        return None, False
    status = rec.get("solver_status") or rec.get("status")
    certified = bool(
        rec.get("status") == "SAT_CERTIFIED_CANDIDATE"
        or rec.get("certified_candidate")
        or status == "SAT"
        or (rec.get("child_payload") or {}).get("certified_candidate")
        or (rec.get("child_payload") or {}).get("status") == "SAT_CERTIFIED_CANDIDATE"
    )
    return status, certified


def prior_status(t011_work: Path = T011_WORK) -> dict[str, Any]:
    child = load_json_if_present(t011_work / "n60_result.json")
    wrapper = load_json_if_present(t011_work / "n60_wrapper_result.json")
    t020_child = load_json_if_present(T020_WORK / "n60_resume_result.json")
    t020_wrapper = load_json_if_present(T020_WORK / "n60_resume_wrapper_result.json")
    w2_child = load_json_if_present(RESUME / "work" / "n60_resume_result.json")
    w2_wrapper = load_json_if_present(RESUME / "work" / "n60_resume_wrapper_result.json")
    freeze_hits = list((ROOT / "candidates").glob("candidate_counterexample*.json"))
    freeze_hits += list(t011_work.glob("candidate_counterexample*.json"))
    freeze_hits += list(T020_WORK.glob("candidate_counterexample*.json"))
    freeze_hits += list((RESUME / "work").glob("candidate_counterexample*.json"))
    status = None
    certified = False
    st, ce = _status_and_certified(child)
    if st is not None:
        status = st
    certified = certified or ce
    st, ce = _status_and_certified(wrapper)
    if status is None and st is not None:
        status = st
    certified = certified or ce
    t020_status, t020_ce = _status_and_certified(t020_child)
    if t020_status is None:
        t020_status, _ = _status_and_certified(t020_wrapper)
    certified = certified or t020_ce
    st, ce = _status_and_certified(t020_wrapper)
    certified = certified or ce
    w2_status, w2_ce = _status_and_certified(w2_child)
    if w2_status is None:
        w2_status, _ = _status_and_certified(w2_wrapper)
    certified = certified or w2_ce
    st, ce = _status_and_certified(w2_wrapper)
    certified = certified or ce
    # Prefer the most recent window-1 terminal status for the resume-allowed check.
    # T-011 has no result (TIMEOUT_INCONCLUSIVE). T-020 wrote TIMEOUT. Neither is UNSAT.
    prior_terminal = w2_status if w2_status is not None else (
        t020_status if t020_status is not None else status
    )
    if freeze_hits:
        certified = True
    def _present(rec: dict | None) -> bool:
        return bool(rec) and not (isinstance(rec, dict) and rec.get("_unreadable") and len(rec) <= 2)

    return {
        "n60_result": child,
        "wrapper_result": wrapper,
        "status": prior_terminal,
        "t011_status": status,
        "t020_status": t020_status,
        "w2_status": w2_status,
        "certified_candidate": certified,
        "freeze_paths": [str(p) for p in freeze_hits],
        "result_present": _present(child),
        "t020_result_present": _present(t020_child),
        "w2_result_present": _present(w2_child),
        "t011_status_note": "Absent n60_result.json after process death is TIMEOUT/INCONCLUSIVE, never UNSAT.",
        "t020_status_note": "T-020 raw solver_status is used as-is. TIMEOUT is never UNSAT and is not a bound.",
    }


def load_auth(path: Path) -> dict:
    if not path.is_file():
        refuse(f"authorization file absent: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    allow_vals = {"ALLOW", "ALLOW_ONE_RESUME_JOB_ONLY"}
    if data.get("from") != "ORCH" or data.get("authorization_n60") not in allow_vals or data.get("n") != 60:
        refuse(
            "authorization file is present but is not a valid ORCH n=60 ALLOW "
            f"(from={data.get('from')!r}, authorization_n60={data.get('authorization_n60')!r}, n={data.get('n')!r})"
        )
    if data.get("authorization_n62") in {"ALLOW", "ALLOW_ONE"}:
        refuse("this runner will not start n=62; authorization_n62 ALLOW is not accepted here")
    if str(data.get("authorization_n62") or "DENY").upper() != "DENY":
        refuse(f"authorization_n62 must be DENY, got {data.get('authorization_n62')!r}")
    scope = data.get("authorization_n60_scope")
    if scope not in ALLOWED_SCOPES:
        refuse(f"unexpected authorization_n60_scope={scope!r}; expected one of {sorted(ALLOWED_SCOPES)}")
    if int(data.get("n") or 0) == 62:
        refuse("n=62 is DENY")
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
    extra = auth.get("required_do_not_modify_sha256") or {}
    for rel, expected in extra.items():
        path = ROOT / rel if not str(rel).startswith("/") else Path(rel)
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
    hard_s = auth.get("hard_end_cst") or "2026-11-30 10:00:00"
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


ALLOWED_PRIOR = {
    None,
    "TIMEOUT",
    "INCONCLUSIVE",
    "BUDGET_EXHAUSTED_INCONCLUSIVE",
    "INCONCLUSIVE_PROOF_INCONSISTENCY",
    "INCONCLUSIVE_TIMEOUT",
    "INCONCLUSIVE_ERROR",
    "INCONCLUSIVE_OTHER",
    "TIMEOUT_INCONCLUSIVE",
}


def launch_guards(*, may_launch: bool) -> dict[str, Any]:
    """Refuse if ANY n=60 CEGAR is already alive. Never signals any PID."""
    t011 = live_t011_pids()
    prior = prior_status()
    live = live_n60_jobs(exclude_self=os.getpid())
    reasons: list[str] = []
    if live:
        reasons.append(
            "an n=60 CEGAR/solver process is already alive; not starting a second n=60. "
            + "; ".join(f"pid={x['pid']} cmd={x['cmd'][:200]}" for x in live)
        )
    if prior["certified_candidate"]:
        reasons.append(
            "a certified / frozen n=60 candidate is present; do not resume; escalate P0. "
            + ", ".join(prior["freeze_paths"])
        )
    for label, st in (
        ("T-011", prior.get("t011_status")),
        ("T-020", prior.get("t020_status")),
        ("W2-T-038", prior.get("w2_status")),
    ):
        if st == "UNSAT":
            reasons.append(
                f"{label} recorded solver_status=UNSAT (empirical unless proof verified); "
                "resume is only for TIMEOUT/INCONCLUSIVE. This is not rewritten as a bound."
            )
        elif st == "SAT" or st == "SAT_CERTIFIED_CANDIDATE":
            reasons.append(f"{label} recorded {st!r}; freeze/escalate P0, do not continue excluding.")
        elif st not in ALLOWED_PRIOR and st is not None:
            reasons.append(f"{label} finished with unexpected status={st!r}; refusing to auto-resume. Not calling it UNSAT.")
    if prior.get("w2_result_present") and prior.get("w2_status") not in ALLOWED_PRIOR:
        reasons.append(
            f"W2 T-038 already has a result with status={prior.get('w2_status')!r}; not launching another n=60."
        )
    ok = not reasons
    return {
        "ok_to_launch": ok,
        "reasons": reasons,
        "t011_live": t011,
        "live_n60": live,
        "historical_pids_not_signalled": {
            "t011": list(T011_PIDS_AT_ASSIGNMENT),
            "t020": list(T020_PIDS_AT_ASSIGNMENT),
            "t012": list(T012_PIDS_AT_ASSIGNMENT),
        },
        "prior": {
            "status": prior["status"],
            "t011_status": prior.get("t011_status"),
            "t020_status": prior.get("t020_status"),
            "w2_status": prior.get("w2_status"),
            "certified_candidate": prior["certified_candidate"],
            "t011_result_present": prior.get("result_present"),
            "t020_result_present": prior.get("t020_result_present"),
            "w2_result_present": prior.get("w2_result_present"),
            "freeze_paths": prior["freeze_paths"],
        },
        "note": (
            "Any live n=60 CEGAR (T-008, T-020, W2 T-038, cubic_bipartite_cegar n=60, "
            "or cadical/kissat bound to those workdirs) is a refuse. "
            "T-011 missing result and T-020 TIMEOUT are TIMEOUT/INCONCLUSIVE, never UNSAT. "
            "Historical PIDs are never signalled."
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
        help="Reconstruct blocking cycles into the W2 T-038 work dir and exit without solving",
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
            gold_workdirs=list(GOLD_DIRS),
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
    # Default: fast DFS only. Official gold fallback writes only under W2 work.
    use_gold_fallback = bool(args.gold_fallback) and not t012_live
    rec = reconstruct(
        gold_workdirs=list(GOLD_DIRS),
        out_dir=work,
        limit=None,
        gold_fallback=use_gold_fallback,
        python=PYTHON,
    )
    if rec.get("certified_candidates"):
        refuse(
            "P0: reconstruct/gold found a certified candidate among window-1 gold graphs; "
            "frozen under candidates/. Not launching a resume search."
        )
    if rec.get("graphs_with_no_recovered_cycle"):
        refuse(
            "some unique gold graphs had no recovered 2^k cycle and gold_fallback was not used "
            "or did not certify them. Not skipping them as CEs and not launching. "
            "This is INCONCLUSIVE, never UNSAT. paths="
            + ", ".join(rec["graphs_with_no_recovered_cycle"][:20])
        )
    cycles = [item["cycle_vertices"] for item in rec.get("cycles") or []]
    if not cycles:
        refuse(
            "reconstruct recovered zero blocking cycles; refusing to start a from-scratch second n=60. "
            "This is INCONCLUSIVE, never UNSAT."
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
        "task_id": auth.get("task_id", "T-038"),
        "research_window": 2,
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
        "t020_files_not_modified": str(T020_RESUME),
        "t012_files_not_modified": str(T012_DIR),
        "final_report_not_modified": str(FINAL_REPORT),
        "preload_gold_dirs": [str(p) for p in GOLD_DIRS],
        "n62_denied": True,
        "mid_run_gold_graphs_are_not_counterexamples": True,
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
        "    dest = Path('" + str(ROOT / "candidates") + "') / 'candidate_counterexample_cubic_bipartite_n60_W2_T-038.json'\n"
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
    live_again = live_n60_jobs(exclude_self=os.getpid())
    if live_again:
        refuse(
            "n=60 CEGAR became live after reconstruct; not starting. "
            + "; ".join(f"pid={x['pid']} cmd={x['cmd'][:200]}" for x in live_again)
        )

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
