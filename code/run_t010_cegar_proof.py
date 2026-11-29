#!/usr/bin/env python3
"""T-010: CEGAR accumulated-CNF DRAT export smoke.

Does not start n=60 or n=62. Does not launch the T-008 scaffold.
Does not modify the gold verifier. gold_sat_time_limit_sec is always None.
"""

from __future__ import annotations

import json
import sys
import traceback
from datetime import datetime, timezone, timedelta
from pathlib import Path

from cubic_bipartite_cegar import run_cegar

WORKSPACE = Path("/workspace/erdos64_workspace")
CODE = WORKSPACE / "code"
RUNS = CODE / "runs" / "T-010"
PYTHON = WORKSPACE / "venv" / "bin" / "python"


def cst_now() -> tuple[str, str]:
    utc = datetime.now(timezone.utc)
    cst = utc + timedelta(hours=8)
    return utc.isoformat(), cst.strftime("%Y-%m-%d %H:%M:%S CST")


def summarize(rec: dict) -> dict:
    pe = rec.get("proof_export") or {}
    return {
        "n": rec["n"],
        "forbid_c4": rec["forbid_c4"],
        "sb_pin_n0": rec["sb_pin_n0"],
        "status": rec["status"],
        "solver_status": rec["solver_status"],
        "treated_timeout_as_unsat": rec.get("treated_timeout_as_unsat", False),
        "iterations": rec["iterations"],
        "blocking_clauses_added": rec["blocking_clauses_added"],
        "base_clauses": rec.get("base_clauses"),
        "accumulated_clauses": rec.get("accumulated_clauses"),
        "gold_sat_time_limit_sec": rec.get("gold_sat_time_limit_sec"),
        "wall_time_sec": rec["wall_time_sec"],
        "models_seen": rec.get("models_seen"),
        "notes": rec.get("notes"),
        "proof_export": {
            "cnf_path": pe.get("cnf_path"),
            "proof_path": pe.get("proof_path"),
            "n_vars": pe.get("n_vars"),
            "n_clauses": pe.get("n_clauses"),
            "proof_solver_status": pe.get("proof_solver_status"),
            "proof_n_lines": pe.get("proof_n_lines"),
            "proof_wall_time_sec": pe.get("proof_wall_time_sec"),
            "verified": pe.get("verified"),
            "checker_attempted": pe.get("checker_attempted"),
            "checker_cmd": pe.get("checker_cmd"),
            "checker_exit_code": pe.get("checker_exit_code"),
            "checker_retry_plain_cmd": pe.get("checker_retry_plain_cmd"),
            "checker_retry_plain_exit_code": pe.get("checker_retry_plain_exit_code"),
            "note": pe.get("note"),
            "blocking_clause_checkpoint": pe.get("blocking_clause_checkpoint"),
            "blocking_clauses_in_formula": pe.get("blocking_clauses_in_formula"),
            "treated_timeout_as_unsat": pe.get("treated_timeout_as_unsat"),
            "inconsistent_with_cegar_unsat": pe.get("inconsistent_with_cegar_unsat"),
        }
        if pe
        else None,
    }


def main() -> int:
    RUNS.mkdir(parents=True, exist_ok=True)
    utc, cst = cst_now()
    report: dict = {
        "task_id": "T-010",
        "timestamp_utc": utc,
        "measured_at_asia_shanghai": cst,
        "python": str(PYTHON),
        "n60_n62_started": False,
        "scaffold_launched": False,
        "gold_verifier_modified": False,
        "gold_sat_time_limit_sec_used": None,
        "external_api_usage": {"calls_made": 0, "est_usd_this_msg": 0.0},
        "jobs": [],
        "failures": [],
        "notes": [
            "C2 refinements, C4-equality, and Ducoffe's strict >2/3 were not added as hard constraints.",
            "allow_large_n remains False; n=60/62 solving was not started; T-008 scaffold was not launched.",
        ],
    }

    jobs = [
        {
            "name": "n6_allowc4_sbpin_cegar",
            "kwargs": dict(
                n=6,
                forbid_c4=False,
                sb_pin_n0=True,
                timeout_sec=30.0,
                gold_sat_time_limit_sec=None,
                max_models=10,
                seed=0,
                workdir=RUNS / "n6_allowc4_sbpin",
                allow_large_n=False,
                export_proof=True,
                check_proof=True,
            ),
            "expect": {
                "solver_status": "UNSAT",
                "min_blocking": 1,
                "verified": True,
            },
        },
        {
            "name": "n6_forbidc4_singleshot",
            "kwargs": dict(
                n=6,
                forbid_c4=True,
                sb_pin_n0=False,
                timeout_sec=30.0,
                gold_sat_time_limit_sec=None,
                max_models=10,
                seed=0,
                workdir=RUNS / "n6_forbidc4",
                allow_large_n=False,
                export_proof=True,
                check_proof=True,
            ),
            "expect": {
                "solver_status": "UNSAT",
                "min_blocking": 0,
                "max_blocking": 0,
                "verified": True,
            },
        },
    ]

    for job in jobs:
        name = job["name"]
        print(f"START {name}", flush=True)
        try:
            rec = run_cegar(**job["kwargs"])
        except Exception as exc:
            report["failures"].append(f"{name}: {type(exc).__name__}: {exc}")
            report["jobs"].append(
                {
                    "name": name,
                    "error": f"{type(exc).__name__}: {exc}",
                    "traceback": traceback.format_exc(),
                }
            )
            print(f"ERROR {name}: {type(exc).__name__}: {exc}", flush=True)
            continue
        summary = summarize(rec)
        summary["name"] = name
        report["jobs"].append(summary)
        pe = rec.get("proof_export") or {}
        print(
            f"DONE {name}: status={rec['solver_status']} blocks={rec['blocking_clauses_added']} "
            f"verified={pe.get('verified')} note={pe.get('note')}",
            flush=True,
        )
        exp = job["expect"]
        if rec["solver_status"] != exp["solver_status"]:
            report["failures"].append(
                f"{name}: expected solver_status={exp['solver_status']}, got {rec['solver_status']}"
            )
        if rec["solver_status"] == "TIMEOUT":
            if rec.get("treated_timeout_as_unsat"):
                report["failures"].append(f"{name}: TIMEOUT was treated as UNSAT")
        if rec["blocking_clauses_added"] < exp.get("min_blocking", 0):
            report["failures"].append(
                f"{name}: expected a genuine CEGAR path with >= {exp['min_blocking']} blocking clause(s), "
                f"got {rec['blocking_clauses_added']}"
            )
        if "max_blocking" in exp and rec["blocking_clauses_added"] > exp["max_blocking"]:
            report["failures"].append(
                f"{name}: expected a single-shot zero with <= {exp['max_blocking']} blocking clauses, "
                f"got {rec['blocking_clauses_added']}"
            )
        if rec.get("gold_sat_time_limit_sec") is not None:
            report["failures"].append(f"{name}: gold_sat_time_limit_sec was {rec['gold_sat_time_limit_sec']}, expected None")
        if exp.get("verified") and not pe.get("verified"):
            report["failures"].append(
                f"{name}: proof was not verified ({pe.get('note')}). No certificate is claimed."
            )

    # Guard: n=60 must still refuse without allow_large_n.
    try:
        run_cegar(60, allow_large_n=False, timeout_sec=1.0, workdir=RUNS / "should_not_exist")
        report["failures"].append("run_cegar(n=60, allow_large_n=False) did not raise")
        report["n60_guard"] = "FAILED_TO_REFUSE"
    except ValueError as exc:
        report["n60_guard"] = f"ValueError: {exc}"
        print("GUARD n=60 refused:", exc, flush=True)

    report["all_ok"] = not report["failures"]
    outp = RUNS / "cegar_proof_smoke_report.json"
    outp.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str) + "\n")
    print("REPORT", outp, "all_ok=", report["all_ok"], "failures=", report["failures"], flush=True)
    return 0 if report["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
