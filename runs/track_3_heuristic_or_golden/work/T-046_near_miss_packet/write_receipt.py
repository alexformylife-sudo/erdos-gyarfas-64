#!/usr/bin/env python3
import json, hashlib, os
from datetime import datetime, timezone, timedelta
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
OUT = ROOT / "runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet"

def now_cst():
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")

def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

man = json.loads((OUT / "manifest.json").read_text())
if "recorded_hit_integrity" not in man:
    man["recorded_hit_integrity"] = (
        "Each selected file's recorded hit vertices were checked to form a simple cycle of that length "
        "in that file's edge set. This does not check other 2^k lengths and is not gold."
    )
man["scan_cmd"] = (
    "taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python "
    "/workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet/scan_t046.py"
)
live = {}
for pid in (196191, 196218, 241073, 241076, 241098, 241371):
    st = Path("/proc/%d/stat" % pid)
    if not st.is_file():
        live[str(pid)] = {"alive": False}
        continue
    parts = st.read_text().split()
    live[str(pid)] = {"alive": True, "state": parts[2], "ppid": int(parts[3])}
man["live_pids_at_receipt"] = live
man["heuristic_still_same_pid_after_scan"] = bool(live["241371"].get("alive") and live["241371"].get("state") not in ("Z", "X"))
(OUT / "manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=2) + "\n")

cum = json.loads((ROOT / "api_cost_ledger.jsonl").read_text().splitlines()[-1])["cumulative_usd"]
ts = now_cst()
repro = man["scan_cmd"]
ncount = man["exact_json_count_at_sample"]

best = None
for s in man["selected"]:
    if s["packet_index"] == 6:
        best = {
            "file": Path(s["src_path"]).name,
            "packet_path": s["packet_path"],
            "n": s["n"],
            "min_degree": s["min_degree"],
            "sa_steps": s["sa_steps"],
            "hit_lengths": s["cycle_profile_cycle_detect_not_gold"]["hit_lengths"],
            "timed_out_lengths": s["cycle_profile_cycle_detect_not_gold"]["timed_out_lengths"],
            "score": s["cycle_profile_cycle_detect_not_gold"]["score"],
            "label": "EMPIRICAL_OBSERVATION / cycle_detect near-miss, not a CE, not gold, not a bound",
        }

receipt = {
    "protocol_version": "2.0",
    "msg_id": "W2R9-EXP-T-046-RECEIPT",
    "round": 9,
    "research_window": 2,
    "timestamp_utc": now_utc(),
    "timestamp_asia_shanghai": ts,
    "from": "EXPERIMENTER",
    "to": "ORCH",
    "task_id": "T-046",
    "track": "TRACK_B_HEURISTIC",
    "msg_type": "ARTIFACT_SUBMISSION",
    "claim_level": "EMPIRICAL_OBSERVATION",
    "priority": "P2",
    "summary": (
        "Track 3 near_misses exact count at %s is %d. Read-only scan on taskset 6-7. "
        "Packet of 8 graphs: 6 with recorded hits only C16 (no recorded C4 or C8), 2 C8-only as contrast. "
        "timed_out_lengths nonempty count is 0. All still not CEs, not gold, not bounds. "
        "No C4 hit was recorded in any of the %d files; that is cycle_detect within its per-length time cap, not a proof of C4-freeness and not gold. "
        "No brain. No signal to standing PIDs. Heuristic 241371 still alive same PID."
    ) % (man["sample_cst"], ncount, ncount),
    "artifact_refs": [
        "/workspace/erdos64_workspace/reports/W2_EXP_T-046_near_miss_sample.md",
        "/workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet/manifest.json",
        "/workspace/erdos64_workspace/inbox/ORCH_T-046_receipt.json",
    ] + [s["packet_path"] for s in man["selected"]],
    "requires_gate": [],
    "reproducibility_cmd": repro,
    "external_api_usage": {
        "calls_made": 0,
        "model_used": None,
        "est_usd_this_msg": 0.0,
        "cumulative_usd_after": cum,
        "allow_external_brain": False,
        "api_budget_hint_usd": 0.0,
    },
    "graph_class": "heuristic_cubic_n24_near_miss_sample",
    "n": 24,
    "solver_status": "N/A_HEURISTIC_SAMPLE",
    "wall_time_sec": man["scan_wall_sec"],
    "blocking_clauses_added": None,
    "best_near_miss": best,
    "user_authorization_note": "ORCH envelope cites user t58u 15:42 CST. EXPERIMENTER did not independently witness that utterance.",
    "payload": {
        "sample_cst": man["sample_cst"],
        "exact_json_count_at_sample": ncount,
        "orch_approx_note": "ORCH ~96392 at 15:45 CST; directory still growing; exact count is this sample.",
        "parse_errors": man["parse_errors"],
        "n_histogram": man["n_histogram"],
        "min_degree_histogram": man["min_degree_histogram"],
        "hit_length_histogram": man["recorded_hit_length_histogram_each_length_counted_once_per_graph"],
        "hit_length_set_histogram": man["hit_length_set_histogram"],
        "score_histogram": man["score_histogram"],
        "n_graphs_with_timed_out_lengths": man["n_graphs_with_timed_out_lengths"],
        "n_preferred_C16_only_recorded": man["n_preferred_avoid_C4_C8_only_C16_or_longer"],
        "n_c8_only": man["n_c8_only"],
        "n_c8_and_c16": man["n_c8_and_other"],
        "note_C4": "Detector does search C4 (find_c4) and C8/C16 (MITM); L>n skipped so no C32/C64 on n=24. Zero recorded C4 hits is not a proof of C4-freeness and is not gold.",
        "selected": [
            {
                "packet_index": s["packet_index"],
                "role": s["packet_role"],
                "src": s["src_path"],
                "packet": s["packet_path"],
                "sha256": s["sha256"],
                "hit_lengths": s["cycle_profile_cycle_detect_not_gold"]["hit_lengths"],
                "timed_out_lengths": s["cycle_profile_cycle_detect_not_gold"]["timed_out_lengths"],
                "score": s["cycle_profile_cycle_detect_not_gold"]["score"],
                "sa_steps": s["sa_steps"],
                "recorded_hit_is_simple_cycle_in_edge_set": s.get("recorded_hit_is_simple_cycle_in_edge_set"),
                "label": "near_miss_not_a_counterexample; cycle_profile_cycle_detect_not_gold; not a CE; gold not implied.",
            }
            for s in man["selected"]
        ],
        "wrote_into_near_misses_dir": False,
        "signalled_pids": [],
        "live_pids_at_receipt": live,
        "hashes_untouched": {
            "reports/FINAL_REPORT.md": sha(ROOT / "reports/FINAL_REPORT.md"),
            "verifiers/independent_eg_verifier.py": sha(ROOT / "verifiers/independent_eg_verifier.py"),
            "code/gold_accept.py": sha(ROOT / "code/gold_accept.py"),
        },
        "external_brain_called": False,
    },
    "blocking_issues": [],
    "recommended_next_action": "Packet may go to THEORIST as structure samples only. Do not treat as CEs or as n=24 exclusion. T-045 continues separately.",
}
rp = ROOT / "inbox/ORCH_T-046_receipt.json"
assert not rp.exists()
rp.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")

ledger = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "task_id": "T-046",
    "caller": "EXPERIMENTER",
    "experiment": "w2_track3_near_miss_readonly_sample",
    "research_window": 2,
    "graph_class": "heuristic_cubic_n24",
    "n": 24,
    "solver_status": "N/A_HEURISTIC_SAMPLE",
    "wall_time_sec": man["scan_wall_sec"],
    "blocking_clauses_added": None,
    "best_near_miss": best,
    "reproducibility_cmd": repro,
    "seed": 0,
    "exact_json_count_at_sample": ncount,
    "sample_cst": man["sample_cst"],
    "n_selected": len(man["selected"]),
    "treated_as_ce": False,
    "treated_as_gold": False,
    "external_api_usage": {"calls_made": 0, "model_used": None, "est_usd_this_msg": 0.0},
    "notes": "Read-only. Did not write into near_misses/. Did not signal 241371 or other standing PIDs. Not CEs.",
}
with (ROOT / "experiment_ledger.jsonl").open("a") as f:
    f.write(json.dumps(ledger, ensure_ascii=False) + "\n")

print("receipt", ts, ncount, live["241371"])
print("FINAL", receipt["payload"]["hashes_untouched"])
json.loads(rp.read_text())
print("json ok")
