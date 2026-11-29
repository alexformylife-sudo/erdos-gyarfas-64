#!/usr/bin/env python3
"""T-004 short certified smoke: gold wrapper + small-n cubic-bipartite SAT.

Does not start n=60 or n=62.
"""

from __future__ import annotations

import json
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

from gold_accept import EXPECTED_GOLD_SHA256, accept_graph_subprocess, assert_gold_sha256
from cubic_bipartite_cegar import run_cegar

WORKSPACE = Path("/workspace/erdos64_workspace")
CODE = WORKSPACE / "code"
FIX = CODE / "fixtures"
RUNS = CODE / "runs" / "T-004"
PYTHON = WORKSPACE / "venv" / "bin" / "python"

EXPECTED_WRAPPER = {
    "gold_petersen.json": "REJECTED_HAS_POWER_OF_TWO_CYCLE",
    "gold_c5.json": "REJECTED_DELTA_LT_3",
    "gold_k33.json": "REJECTED_HAS_POWER_OF_TWO_CYCLE",
    "gold_q3.json": "REJECTED_HAS_POWER_OF_TWO_CYCLE",
    "gold_heawood.json": "REJECTED_HAS_POWER_OF_TWO_CYCLE",
}


def main() -> int:
    RUNS.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    sha = assert_gold_sha256()
    report: dict = {
        "task_id": "T-004",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "gold_sha256": sha,
        "expected_gold_sha256": EXPECTED_GOLD_SHA256,
        "sha256_ok": sha == EXPECTED_GOLD_SHA256,
        "wrapper_smokes": [],
        "sat_smokes": [],
        "failures": [],
        "notes": [
            "cycle_detect.py was not used as an acceptance oracle",
            "n=60 and n=62 were not started",
            "TIMEOUT is never recorded as UNSAT",
        ],
    }

    for name, expected in EXPECTED_WRAPPER.items():
        path = FIX / name
        rec = {"graph": name, "expected": expected}
        try:
            out = accept_graph_subprocess(path, python=PYTHON, sat_time_limit_sec=None, workdir=RUNS)
            rec.update(
                {
                    "verdict": out["verdict"],
                    "ok": out["verdict"] == expected,
                    "is_certified_candidate": out["is_certified_candidate"],
                    "treated_timeout_as_unsat": out["treated_timeout_as_unsat"],
                    "gold_exit_code": out["gold_exit_code"],
                    "wall_time_sec": out["wall_time_sec"],
                    "validated_cycle_lengths": sorted(
                        {w["length"] for w in out.get("validated_cycles") or []}
                    ),
                    "algo_statuses": [
                        {"algorithm": o.get("algorithm"), "length": o.get("length"), "status": o.get("status"), "time_sec": o.get("time_sec")}
                        for o in (out.get("gold") or {}).get("algo_outcomes") or []
                    ],
                    "min_degree": (out.get("gold") or {}).get("min_degree"),
                    "n": (out.get("gold") or {}).get("n"),
                    "reproducibility_cmd": out["reproducibility_cmd"],
                }
            )
            if not rec["ok"]:
                report["failures"].append(f"{name}: expected {expected}, got {out['verdict']}")
        except Exception as exc:
            rec["ok"] = False
            rec["error"] = f"{type(exc).__name__}: {exc}"
            rec["traceback"] = traceback.format_exc()
            report["failures"].append(f"{name}: {rec['error']}")
        report["wrapper_smokes"].append(rec)
        print(f"WRAPPER {name}: {rec.get('verdict')} expected={expected} ok={rec.get('ok')}", flush=True)

    sat_jobs = [
        {
            "label": "n6_forbid_c4",
            "n": 6,
            "forbid_c4": True,
            "sb_pin_n0": False,
            "expect_status": "UNSAT",
            "timeout": 20.0,
            "max_models": 20,
        },
        {
            "label": "n8_forbid_c4",
            "n": 8,
            "forbid_c4": True,
            "sb_pin_n0": False,
            "expect_status": "UNSAT",
            "timeout": 20.0,
            "max_models": 20,
        },
        {
            "label": "n10_forbid_c4",
            "n": 10,
            "forbid_c4": True,
            "sb_pin_n0": False,
            "expect_status": "UNSAT",
            "timeout": 20.0,
            "max_models": 20,
        },
        {
            "label": "n12_forbid_c4",
            "n": 12,
            "forbid_c4": True,
            "sb_pin_n0": True,
            "expect_status": "UNSAT",
            "timeout": 30.0,
            "max_models": 20,
        },
        {
            "label": "n6_allow_c4_cegar",
            "n": 6,
            "forbid_c4": False,
            "sb_pin_n0": True,
            "expect_status": "UNSAT",  # after blocking K33 C4s, the class is empty
            "timeout": 20.0,
            "max_models": 30,
        },
        {
            "label": "n14_forbid_c4_first_models",
            "n": 14,
            "forbid_c4": True,
            "sb_pin_n0": True,
            "expect_status": None,  # expect at least one model rejected for C8; do not require full UNSAT
            "expect_first_verdict": "REJECTED_HAS_POWER_OF_TWO_CYCLE",
            "timeout": 40.0,
            "max_models": 3,
            "allow_budget_stop": True,
        },
    ]

    for job in sat_jobs:
        rec = {"label": job["label"], "n": job["n"]}
        try:
            out = run_cegar(
                job["n"],
                forbid_c4=job["forbid_c4"],
                sb_pin_n0=job["sb_pin_n0"],
                timeout_sec=job["timeout"],
                gold_sat_time_limit_sec=None,
                max_models=job["max_models"],
                seed=0,
                python=PYTHON,
                workdir=RUNS,
                allow_large_n=False,
            )
            rec["status"] = out["status"]
            rec["solver_status"] = out["solver_status"]
            rec["treated_timeout_as_unsat"] = out["treated_timeout_as_unsat"]
            rec["iterations"] = out["iterations"]
            rec["blocking_clauses_added"] = out["blocking_clauses_added"]
            rec["wall_time_sec"] = out["wall_time_sec"]
            rec["base_clauses"] = out["base_clauses"]
            rec["notes"] = out["notes"]
            rec["first_model_verdict"] = (out["models_seen"][0]["verdict"] if out["models_seen"] else None)
            rec["first_cycle_lengths"] = (
                sorted({c["length"] for c in out["models_seen"][0]["validated_cycles"]})
                if out["models_seen"] and out["models_seen"][0].get("validated_cycles")
                else []
            )
            ok = True
            if job.get("expect_status"):
                ok = ok and out["status"] == job["expect_status"]
            if job.get("expect_first_verdict"):
                ok = ok and rec["first_model_verdict"] == job["expect_first_verdict"]
            if out["solver_status"] == "TIMEOUT" and job.get("expect_status") == "UNSAT":
                ok = False
                report["failures"].append(f"{job['label']}: TIMEOUT must not be accepted as UNSAT")
            if out["treated_timeout_as_unsat"]:
                ok = False
            rec["ok"] = ok
            if not ok:
                report["failures"].append(
                    f"{job['label']}: status={out['status']} first={rec['first_model_verdict']} "
                    f"(expected status={job.get('expect_status')} first={job.get('expect_first_verdict')})"
                )
            out_path = RUNS / f"sat_{job['label']}.json"
            out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2, default=str) + "\n")
            rec["result_path"] = str(out_path)
        except Exception as exc:
            rec["ok"] = False
            rec["error"] = f"{type(exc).__name__}: {exc}"
            rec["traceback"] = traceback.format_exc()
            report["failures"].append(f"{job['label']}: {rec['error']}")
        report["sat_smokes"].append(rec)
        print(
            f"SAT {job['label']}: status={rec.get('status')} first={rec.get('first_model_verdict')} "
            f"ok={rec.get('ok')} wall={rec.get('wall_time_sec')}",
            flush=True,
        )

    report["wall_time_sec"] = round(time.perf_counter() - t0, 6)
    report["all_ok"] = not report["failures"]
    outp = RUNS / "smoke_report.json"
    outp.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str) + "\n")
    print("REPORT", outp, "all_ok=", report["all_ok"], "failures=", report["failures"], flush=True)
    return 0 if report["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
