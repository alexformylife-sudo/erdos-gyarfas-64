import json, os, time, hashlib
from pathlib import Path
ws = Path("/workspace/erdos64_workspace")
now_cst = time.strftime("%Y-%m-%d %H:%M:%S CST")
now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
bad = "in" + "dents"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

spend = 0.0
for line in open(ws / "api_cost_ledger.jsonl"):
    if line.strip():
        spend += float(json.loads(line).get("estimated_usd") or 0)
spend = round(spend, 5)

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
(ws / "checkpoints" / ("research_state_pre_T053_" + time.strftime("%Y%m%d_%H%M%S") + ".json")).write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend

note = ws / "proofs/W2_THEO_T-052_L42_wording.md"
assert sha(note) == "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
assert sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
assert sha(ws / "proofs/W2_THEO_T-050_L42_repair.md") == "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc"
assert sha(ws / "inbox/ORCH_T-052_receipt.json") == "905ed6ad2a3e25bf0e8a2468ff10c72fe7a5194e7b19ef115d8af4db8c7532c4"

w["tasks"]["T-052"].update({
    "status": "INGESTED_CANDIDATE_WORDING_AWAITING_REFEREE",
    "orch_confirm_cst": now_cst,
    "receipt_sha256": sha(ws / "inbox/ORCH_T-052_receipt.json"),
    "note_sha256": sha(note),
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t050_selftest_unchanged": True,
    "brain": "not called, $0",
    "orch_read": "Statement (A) L42.1/L42.2 under weak closure and D0 only. Statement (B) G connected under strong closure alone, cites T-050 R1-R5, covers F0/bipartite/cubic, does not forbid a bridge. Non-claims written as does not claim / does not prove. G4 two bullets kept. NOT CLOSED kept. Heading says CANDIDATE_LEMMA; that is not a promotion. approved_statement_wording remains null until REFEREE.",
    "promoted": False,
    "encoded": False,
})

t51 = json.loads((ws / "inbox/REFEREE_T-051.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R10-REF-T-053",
    "round": 10,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "REFEREE",
    "task_id": "T-053",
    "continues": "T-051",
    "msg_type": "TASK_DISPATCH",
    "priority": "P1",
    "claim_level_cap": "CANDIDATE_RESULT",
    "allow_external_brain": True,
    "api_budget_hint_usd": 8.0,
    "brain_policy": {
        "required": True,
        "model": "claude-opus-5-5",
        "reasoning_effort": "high",
        "max_calls": 1,
        "emergency": False,
        "note": "One opus-high line-check of the NEW T-052 wording against T051-W1/W2/W3 and R1. Do not retry the T-043 Track 2 prompt. If EMPTY_CONTENT, do not loop; record it and still give a local adversarial check clearly labeled as not opus-backed.",
    },
    "timeout_min": 40,
    "requires_gate": [],
    "user_authorization": t51["user_authorization"],
    "summary": "Adversarial review of THEORIST T-052 split wording of L42 (A) and repaired S10 R1 (B). Do not lock. Do not encode. Do not rewrite T-042, T-050, or T-052.",
    "payload": {
        "wording_note": str(note),
        "wording_note_sha256": sha(note),
        "t052_receipt": str(ws / "inbox/ORCH_T-052_receipt.json"),
        "t050_note": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        "t050_sha256": "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc",
        "t042_note": str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
        "t042_sha256": "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9",
        "t051_receipt": str(ws / "inbox/ORCH_T-051_receipt.json"),
        "t051_report": str(ws / "reports/W2_REF_T-051_t050_L42_repair.md"),
        "orch_read": "ORCH read the note. (A) is weak closure + D0 only. (B) is strong closure alone, G connected, cites T-050 R1-R5. Cubic is claimed inside (B) and outside (A). Heading CANDIDATE_LEMMA is not a promotion. No new proof step is claimed. Brain was not called.",
        "check": [
            "T051-W1: are (A) and (B) now separate, with no added weak-closure hypothesis on (B) and no added strong-closure hypothesis on (A)? Does (B) cover the cubic class? Does the note incorrectly present T-050 section 7 as R1?",
            "Does (A) still match the T-051 SOUND candidate L42.1/L42.2? Does (B) still match R1-R5 with delta(H)>=3?",
            "T051-W2 and T051-W3 wording. Keep NOT CLOSED. Call 1 CLOSED must not be adopted.",
            "Any new overclaim, including the CANDIDATE_LEMMA heading, the cubic-component degree remark, or scope of F0/bipartite/cubic?",
            "approved_statement_wording only if you would actually PASS (A) and/or (B) word for word, separately. Otherwise null. A PASS of wording is still CANDIDATE until SCOUT originality and ORCH does not self-promote.",
            "Do not write verified_results. Do not encode. Do not cite unrepaired T-042 S10 as the repaired step.",
        ],
        "do_not_signal_tracks": True,
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
    },
    "acceptance_criteria": [
        "Verdict PASS / OVERCLAIM_ONLY / GAP_REPAIRABLE / REJECT / FATAL_FLAW, with blocking_issues if not PASS.",
        "T-042, T-050, T-052 files not rewritten. No Track signal. One opus call. No --emergency.",
        "Receipt inbox/ORCH_T-053_receipt.json. Report reports/W2_REF_T-053_t052_L42_wording.md.",
    ],
    "standing": t51["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-053_receipt.json"),
}
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
outp = ws / "inbox/REFEREE_T-053.json"
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-053"] = {
    "status": "DISPATCHED",
    "to": "REFEREE",
    "envelope": str(outp),
    "envelope_sha256": esh,
    "allow_external_brain": True,
    "brain_required": True,
    "model": "claude-opus-5-5",
    "reasoning_effort": "high",
    "max_calls": 1,
    "api_budget_hint_usd": 8.0,
    "dispatched_cst": now_cst,
    "do_not_lock_or_encode": True,
}
d["updated_cst"] = now_cst
d["this_cycle"] = {
    "id": "W2-R10-T052-INGEST-T053",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "tracks_untouched": True,
}
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, esh)
