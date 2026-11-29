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
(ws / "checkpoints" / ("research_state_pre_T052_" + time.strftime("%Y%m%d_%H%M%S") + ".json")).write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend

r51 = json.loads((ws / "inbox/ORCH_T-051_receipt.json").read_text())
assert sha(ws / "inbox/ORCH_T-051_receipt.json") == "f0644f7c4ec06d5bcf7160e23fb7112e8f3ec2c92b9bd073b281f48b524d2602"
assert sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
assert sha(ws / "proofs/W2_THEO_T-050_L42_repair.md") == "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc"

w["tasks"]["T-051"] = {
    "status": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "orch_confirm_cst": now_cst,
    "receipt_sha256": sha(ws / "inbox/ORCH_T-051_receipt.json"),
    "report_sha256": sha(ws / "reports/W2_REF_T-051_t050_L42_repair.md"),
    "opus_out_sha256": sha(ws / "brain_io/T051_opus_high_out.md"),
    "verdict": "OVERCLAIM_ONLY",
    "claim_level": "CANDIDATE_RESULT",
    "approved_statement_wording": None,
    "t042_unchanged": True,
    "t050_unchanged": True,
    "orch_checked_W1": "T-050 section 7 line 163 requires weak closure, then line 168 says if in addition F satisfies strong closure then connected. That conjunction is not R1 (line 43), which needs only strong closure and therefore covers the cubic class. R6 already says cubic is strongly closed. Wording null is justified. Repaired steps live in T-050, not in unrepaired T-042 S10.",
    "g1_g2": "REFEREE: repaired S10 delta(H)>=3 SOUND as candidate. D0 and L42.1 S4 under D0 SOUND as candidate. Not C1. Not locked. Not encoded.",
    "blocking": r51["payload"]["blocking_issues"],
    "brain": "1 claude-opus-5-5 high $1.32602 OK. Not rubber-stamped.",
    "promoted": False,
    "encoded": False,
}
w["heartbeat_w2_hb_016"] = {
    "cst": "2026-11-29 16:20:46 CST",
    "note": "Spend then $6.6603, now $7.98634. T-049/T-050 already ingested. T-051 ingested this cycle. gold_count claimed 4594 rejected SAT models, not CEs; ORCH did not recount. Not P0. Tracks live. No user ping for the heartbeat itself.",
}

t50 = json.loads((ws / "inbox/THEORIST_T-050.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R10-THEO-T-052",
    "round": 10,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "THEORIST",
    "task_id": "T-052",
    "continues": "T-050",
    "msg_type": "TASK_DISPATCH",
    "priority": "P1",
    "claim_level_cap": "CANDIDATE_RESULT",
    "allow_external_brain": True,
    "api_budget_hint_usd": 2.0,
    "brain_policy": {
        "required": False,
        "model": "gpt-6.2-sol",
        "reasoning_effort": "high",
        "max_calls": 1,
        "emergency": False,
        "note": "This is a wording split that REFEREE already specified. Prefer a local write. Call the brain only if you find a mathematical hole in R1 vs L42, not to restate the known fix. No slop.",
    },
    "timeout_min": 25,
    "requires_gate": ["REFEREE"],
    "user_authorization": t50["user_authorization"],
    "summary": "Write a NEW wording file that splits L42 (weak closure) from repaired S10 R1 (strong closure alone). Do not rewrite T-042 or T-050. Do not lock or encode.",
    "payload": {
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        ],
        "t042_sha256_must_remain": "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9",
        "t050_sha256_must_remain": "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc",
        "t051_receipt": str(ws / "inbox/ORCH_T-051_receipt.json"),
        "t051_report": str(ws / "reports/W2_REF_T-051_t050_L42_repair.md"),
        "new_note": str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
        "fixes": [
            "T051-W1 MINOR, the reason wording is null. T-050 section 7 currently states L42 under weak closure, then says if in addition F satisfies strong closure, every V-minimal CE is connected. That sentence requires both closures, so it does not restate R1 and does not cover the cubic class. State two separate candidate statements: (A) L42.1 and L42.2 under weak closure and D0 only; (B) repaired S10 / R1 under strong closure alone, with no added weak-closure hypothesis. Cite T-050 R1-R5 for (B), not unrepaired T-042 S10. Note that (B) covers F0, bipartite, and cubic because they are strongly closed, and still does not forbid a bridge. (A) does not apply to cubic-restricted minimality.",
            "T051-W2 MINOR: keep the two G4 bullets. Keep NOT CLOSED. Do not treat the quantified transfer as a proof of nonexistence. Do not encode.",
            "T051-W3 MINOR: write the non-implication paragraph as does not claim / does not prove. Do not apply the cubic L42.2 tautology sentence to R1. Do not claim proved independence.",
            "T051-W4 optional, does not affect the lemma. Skip unless trivial.",
            "T051-R1: do not lock, do not encode, do not write verified_results. Do not cite unrepaired T-042 S10 as the repaired step.",
        ],
        "do_not": [
            "Do not adopt Call 1 CLOSED. Keep contraction-scope NOT CLOSED.",
            "Do not adopt opus claims REFEREE rejected.",
            "Do not signal Track PIDs. Do not use cores 0-5.",
            "Do not claim VERIFIED_LEMMA or originality.",
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "do_not_signal_tracks": True,
    },
    "acceptance_criteria": [
        "T-042 and T-050 sha unchanged.",
        "New note states (A) L42 under weak closure and D0, and (B) R1 under strong closure alone, as two separate candidate statements.",
        "Does not claim / does not prove wording for non-implications. NOT CLOSED kept. Call 1 CLOSED not adopted.",
        "L42 and R1 remain CANDIDATE_RESULT. Nothing encoded. No Track signal.",
        "Receipt inbox/ORCH_T-052_receipt.json. If no brain call, say so.",
    ],
    "standing": t50["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-052_receipt.json"),
}
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
outp = ws / "inbox/THEORIST_T-052.json"
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-052"] = {
    "status": "DISPATCHED",
    "to": "THEORIST",
    "envelope": str(outp),
    "envelope_sha256": esh,
    "allow_external_brain": True,
    "brain_required": False,
    "api_budget_hint_usd": 2.0,
    "dispatched_cst": now_cst,
    "do_not_rewrite_t042_t050": True,
    "do_not_lock_or_encode": True,
}
d["updated_cst"] = now_cst
d["this_cycle"] = {
    "id": "W2-R10-T051-INGEST-T052",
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
