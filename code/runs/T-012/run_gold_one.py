#!/usr/bin/env python3
"""Run gold_accept on one T-012 graph JSON. Does not edit the gold verifier."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, "/workspace/erdos64_workspace/code")
from gold_accept import accept_graph_subprocess, assert_gold_sha256, EXPECTED_GOLD_SHA256

def main():
    gpath = Path(sys.argv[1])
    workdir = Path(sys.argv[2] if len(sys.argv) > 2 else "/workspace/erdos64_workspace/code/runs/T-012")
    sat_lim = None
    if len(sys.argv) > 3 and sys.argv[3] not in ("", "none", "None", "0"):
        sat_lim = float(sys.argv[3])
    workdir.mkdir(parents=True, exist_ok=True)
    sha = assert_gold_sha256()
    print(f"gold_sha256={sha} expected={EXPECTED_GOLD_SHA256} ok={sha==EXPECTED_GOLD_SHA256}", flush=True)
    print(f"START {gpath} sat_time_limit={sat_lim}", flush=True)
    t0 = time.time()
    result = accept_graph_subprocess(gpath, workdir=workdir, sat_time_limit_sec=sat_lim)
    out = workdir / f"gold_{gpath.stem}.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n")
    gold = result.get("gold") or {}
    print("verdict", result["verdict"], "certified", result["is_certified_candidate"],
          "exit", result["gold_exit_code"], "wall_s", round(result["wall_time_sec"], 3), flush=True)
    print("is_candidate_counterexample", gold.get("is_candidate_counterexample"),
          "min_degree", gold.get("min_degree"), "n", gold.get("n"),
          "disagreements", gold.get("disagreements"), flush=True)
    for o in gold.get("algo_outcomes") or []:
        print(" algo", o, flush=True)
    print("validated_cycles lengths", [c.get("length") for c in result.get("validated_cycles") or []], flush=True)
    print(f"END wrote {out} elapsed={time.time()-t0:.3f}", flush=True)
    if result["verdict"] == "CERTIFIED_CANDIDATE" or gold.get("is_candidate_counterexample") is True:
        print("P0 CANDIDATE_COUNTEREXAMPLE", flush=True)
        return 10
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
