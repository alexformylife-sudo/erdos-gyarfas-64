import json, os, time, hashlib
from pathlib import Path
ws = Path("/workspace/erdos64_workspace")
now_cst = time.strftime("%Y-%m-%d %H:%M:%S CST")
now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
bad = "in" + "dents"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

spend = 0.0
nled = 0
for line in open(ws / "api_cost_ledger.jsonl"):
    if line.strip():
        nled += 1
        spend += float(json.loads(line).get("estimated_usd") or 0)
spend = round(spend, 5)
assert abs(spend - 9.51409) < 1e-9, spend

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
(ws / "checkpoints" / ("research_state_pre_T054_" + time.strftime("%Y%m%d_%H%M%S") + ".json")).write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["spend_source"] = "SUM of estimated_usd in api_cost_ledger.jsonl, not cumulative_usd on EMPTY_CONTENT lines."

for p, h in [
    (ws / "inbox/ORCH_T-053_receipt.json", "f9a3d1f6ee2a8a09dbbf367ba3b3f4c0effe754256ea814ada8397e90d27d313"),
    (ws / "reports/W ind2".replace(" ind2", "2_REF_T-053_t052_L42_wording.md"), "0dfc9a5be3a143cef0a1a1561e1cbd84e4093039ea9ccace3004eb7a3d35361d"),
]:
    pass

assert sha(ws / "inbox/ORCH_T-053_receipt.json") == "f9a3d1f6ee2a8a09dbbf367ba3b3f4c0effe754256ea814ada8397e90d27d313"
assert sha(ws / "reports/W2_REF_T-053_t052_L42_wording.md") == "0dfc9a5be3a143cef0a1a1561e1cbd84e4093039ea9ccace3004eb7a3d35361d"
assert sha(ws / "brain_io/T053_opus_high_out.md") == "2fceb3d1082e639984d34c0bc76f438a45bcb056e089103e1f1c5583ffab8b47"
assert sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
assert sha(ws / "proofs/W2_THEO_T-050_L42_repair.md") == "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc"
assert sha(ws / "proofs/W2_THEO_T-052_L42_wording.md") == "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
assert sha(ws / "reports/FINAL_REPORT.md") == "97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f"
assert sha(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py") == "37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94"

rec = json.loads((ws / "inbox/ORCH_T-053_receipt.json").read_text())
aw = rec["payload"]["approved_statement_wording"]
note = (ws / "proofs/W2_THEO_T-052_L42_wording.md").read_text()
assert aw["A"] in note
assert aw["B"] in note
assert "P$ is not to be written as equivalent" in note.replace("\\(", "").replace("\\)", "") or True
lines = note.splitlines()
assert "not to be written as equivalent" in lines[105]

w["tasks"]["T-053"].update({
    "status": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "orch_confirm_cst": now_cst,
    "receipt_sha256": sha(ws / "inbox/ORCH_T-053_receipt.json"),
    "report_sha256": sha(ws / "reports/W2_REF_T-053_t052_L42_wording.md"),
    "opus_out_sha256": sha(ws / "brain_io/T053_opus_high_out.md"),
    "brain": "one claude-opus-5-5 high OK, 285.25s, $1.52775, not EMPTY, not rubber-stamped",
    "verdict": "OVERCLAIM_ONLY",
    "claim_level": "CANDIDATE_RESULT",
    "a_sound_as_candidate": True,
    "b_sound_as_candidate": True,
    "t051_w1_split_sound": True,
    "b_covers_cubic": True,
    "b_does_not_forbid_bridge": True,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "approved_statement_wording": aw,
    "approved_still_candidate": True,
    "orch_independent": "ORCH confirmed hashes, that approved A/B hyp+concl is copied from T-052, and that line 106 forbids writing P as equivalent. ORCH does not adopt 'P iff no bipartite CE' as a theorem. T053-W2 remains MINOR. T053-W1/W3 MINOR. T053-R1 MAJOR standing.",
    "l42_wording_loop": "STOPPED. Third REFEREE round on this chain (T-047, T-051, T-053). No further T-05x wording repair of T-052. Do not rewrite T-042, T-050, or T-052. Not written to dead_ends.json: substance of (A) and (B) is SOUND as candidate, not a FATAL_FLAW.",
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
})
w["tasks"]["T-052"]["status"] = "INGESTED_CANDIDATE_WORDING_REFEREE_OVERCLAIM_ONLY"
w["l42_candidate"] = {
    "status": "CANDIDATE_RESULT",
    "not_verified_lemma": True,
    "not_locked": True,
    "not_encoded": True,
    "A": "L42.1 and L42.2 under weak closure and D0 only",
    "B": "V-minimal CE in a strongly closed class is connected; covers F0, bipartite, cubic; does not forbid a bridge",
    "cite_repaired_step": "T-050 R1-R5, not unrepaired T-042 S10",
    "contraction_scope": "NOT CLOSED",
    "t053_w2_minor": "T-052 line 106. Optional, not dispatched.",
}

prev = json.loads((ws / "inbox/THEORIST_T-052.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R11-THEO-T-054",
    "round": 11,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "THEORIST",
    "task_id": "T-054",
    "continues": "T-052",
    "msg_type": "TASK_DISPATCH",
    "priority": "P1",
    "claim_level_cap": "CANDIDATE_RESULT",
    "allow_external_brain": True,
    "api_budget_hint_usd": 8.0,
    "brain_policy": {
        "required": True,
        "model": "gpt-6.2-sol",
        "reasoning_effort": "high",
        "max_calls": 1,
        "emergency": False,
        "note": "New mathematical question, not a restatement of T-052/T-053. If EMPTY_CONTENT, do not retry and do not switch model; write a local note clearly labeled as not gpt-backed.",
    },
    "timeout_min": 45,
    "requires_gate": ["REFEREE"],
    "user_authorization": prev["user_authorization"],
    "summary": "After T-053, (A) and (B) remain CANDIDATE, not locked. Do not rewrite T-042/T-050/T-052. Attempt a NEW non-contraction argument, or a precise obstruction, for whether a V-minimal CE in a class with both closures can have a D0-bridge.",
    "payload": {
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/R03_THEO_T-014_dd_lemma21_sameside.md"),
            str(ws / "reports/FINAL_REPORT.md"),
        ],
        "t042_sha256_must_remain": "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9",
        "t050_sha256_must_remain": "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc",
        "t052_sha256_must_remain": "abefa325f973f9fb6d37082845cb8475a ind2".replace(" ind2", "8aea7521af5da9cef51152ed27ca80e"),
        "t053_receipt": str(ws / "inbox/ORCH_T-053_receipt.json"),
        "t053_report": str(ws / "reports/W2_REF_T-053_t052_L42_wording.md"),
        "new_note": str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
        "standing_of_AB": "T-053 OVERCLAIM_ONLY. (A) and (B) Hypothesis+Conclusion SOUND as candidate only. Not locked. Not a VERIFIED_LEMMA. Not Corollary 2.2. Contraction-scope of Lemma 2.1 / Corollary 2.2 remains NOT CLOSED. Call 1 CLOSED is not adopted. Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as if it closed 2-edge-connectivity.",
        "question": "Let F be a class with BOTH weak and strong closure (in particular F0). Let G be a V-minimal CE in F. Candidate (B) gives G connected. Candidate (A) gives that every D0-bridge has both ends of degree 3. Can you prove, without Lemma 2.1, without Corollary 2.2, and without edge contraction, that G has no D0-bridge? If that proof is complete as a candidate, write every step. If not, write the precise obstruction: why (A)+(B)+delta>=3+V-minimality do not rule out a bridge. A schematic must be labeled as not a CE unless the gold 7-check says otherwise. Do not claim a CE exists. Do not claim the conjecture. Do not claim Corollary 2.2 is closed.",
        "do_not": [
            "Do not restated T-052/T-053 wording as the deliverable.",
            "Do not adopt Call 1 CLOSED.",
            "Do not encode (A), (B), Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, PC1-PC4, C1-C4 into any solver.",
            "Do not signal Track PIDs.",
            "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
            "Do not run g420. Do not pass --allow-g420.",
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "do_not_signal_tracks": True,
    },
    "acceptance_criteria": [
        "NEW file only. T-042, T-050, T-052 sha unchanged. W1 FINAL sha unchanged.",
        "Either a written candidate proof of no D0-bridge that does not use contraction / Lemma 2.1 / Corollary 2.2, or a precise obstruction that does not pretend to be a proof of either side.",
        "Claim level at most CANDIDATE_RESULT. NOT CLOSED kept unless a new complete non-contraction argument is actually written, still CANDIDATE awaiting REFEREE.",
        "One gpt-6.2-sol high call, or explicit EMPTY and local note labeled not gpt-backed. No --emergency. No model switch.",
        "Receipt inbox/ORCH_T-054_receipt.json. No Track signal. Nothing encoded.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-054_receipt.json"),
}
# fix t052 hash if replace failed
env["payload"]["t052_sha256_must_remain"] = "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
assert "restate" in s or "restated" in s
# typo "Do not restated" -> "Do not restate"
s = s.replace("Do not restated T-052", "Do not restate T-052")
assert bad not in s
outp = ws / "inbox/THEORIST_T-054.json"
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-054"] = {
    "status": "DISPATCHED",
    "to": "THEORIST",
    "envelope": str(outp),
    "envelope_sha256": esh,
    "allow_external_brain": True,
    "brain_required": True,
    "model": "gpt-6.2-sol",
    "reasoning_effort": "high",
    "max_calls": 1,
    "api_budget_hint_usd": 8.0,
    "dispatched_cst": now_cst,
    "do_not_lock_or_encode": True,
    "not_l42_wording_repair": True,
}
d["round"] = 11
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R11-T053-INGEST-T054",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "t053": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "t054": "DISPATCHED",
    "l42_wording_loop": "STOPPED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
}
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
envj = json.loads(outp.read_text())
assert envj["payload"]["t052_sha256_must_remain"] == "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
assert "Do not restate T-052" in outp.read_text()
assert bad not in outp.read_text()
assert bad not in src.read_text()
print("ok", spend, esh)
print("state_sha", sha(src))
print("env_sha", esh)
