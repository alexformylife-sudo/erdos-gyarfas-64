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
assert abs(spend - 9.75807) < 1e-9, spend

h_receipt = "a0b722bef9639f30fc18f74b8e7d4027f1860218bfe4333a66e3193531f6f944"
h_note = "89b6703c9d931b4b16cef3bf6e92efb48a424b08ba669465c1462bac2a8e47f5"
h_gpt = "ed9269feda551e748c96cdebffbc93d8c184b5ffb42fa48e50e594ec2d7d95bb"
h_t042 = "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
h_t050 = "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc"
h_t050st = "931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac"
h_t052 = "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
h_w1 = "97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f"
h_t2 = "37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94"
h_env054 = "5224de598a5fad1dd5131b02809a068848269bf9a8bfdbec31fdc9dadae10faa"

assert sha(ws / "inbox/ORCH_T-054_receipt.json") == h_receipt
assert sha(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md") == h_note
assert sha(ws / "brain_io/T054_gpt62sol_high_out.md") == h_gpt
assert sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == h_t042
assert sha(ws / "proofs/W2_THEO_T-050_L42_repair.md") == h_t050
assert sha(ws / "proofs/W2_THEO_T-050_selftest.py") == h_t050st
assert sha(ws / "proofs/W2_THEO_T-052_L42_wording.md") == h_t052
assert sha(ws / "reports/FINAL_REPORT.md") == h_w1
assert sha(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py") == h_t2
assert sha(ws / "inbox/THEORIST_T-054.json") == h_env054

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
(ws / "checkpoints" / ("research_state_pre_T055_" + time.strftime("%Y%m%d_%H%M%S") + ".json")).write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)

note = (ws / "proofs/W2_THEO_T-054_bridge_from_AB.md").read_text()
assert "OBSTRUCTION" in note.upper() or "obstruction" in note.lower()
assert "not a proof that a CE with a bridge exists" in note.lower() or "not a proof that a V-minimal CE with a D0-bridge exists" in note
assert "Call 1 CLOSED" in note
assert "NOT CLOSED" in note
assert "unrepaired T-042 S10" in note

w["tasks"]["T-054"].update({
    "status": "INGESTED_CANDIDATE_OBSTRUCTION_AWAITING_REFEREE",
    "orch_confirm_cst": now_cst,
    "receipt_sha256": h_receipt,
    "note_sha256": h_note,
    "gpt_out_sha256": h_gpt,
    "brain": "one gpt-6.2-sol high OK, 116.4s, $0.24398, not EMPTY, not retried, no model switch",
    "verdict_theorist": "OBSTRUCTION_NO_PROOF",
    "claim_level": "CANDIDATE_RESULT",
    "orch_read": "S2: after (A), each side of a D0-bridge has delta=2, so V-minimality does not fire on the side. S6: G-e, G-u, G-v fail delta; X=G[A minus u] has delta>=3 iff both neighbours of u in A have deg>=4. S7: if X disconnected, ux and uy are D0-bridges, so (A) gives both neighbours deg 3. S8: if X in F, in particular F0, then at least one neighbour has deg 3, else X would be a smaller CE. ORCH finds S8 locally coherent as a candidate given (A) and V-minimality, because X is an induced subgraph so it cannot acquire a 2^k-cycle G lacks. S7 D0 claim on ux/uy is for REFEREE. S7/S8 do not forbid the bridge and are not Corollary 2.2. Schematics contain C4, not CEs, gold 7-check not run. Forbidden tools stated as not used.",
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t052_unchanged": True,
    "w1_unchanged": True,
    "l42_wording_loop": "STOPPED",
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
})

prev = json.loads((ws / "inbox/REFEREE_T-053.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R11-REF-T-055",
    "round": 11,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "REFEREE",
    "task_id": "T-055",
    "continues": "T-054",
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
        "note": "One opus-high adversarial line-check of NEW T-054 obstruction. Do not retry Track 2. Do not reopen the stopped L42 wording loop. If EMPTY_CONTENT, do not loop; local check must be labeled not opus-backed.",
    },
    "timeout_min": 45,
    "requires_gate": [],
    "user_authorization": prev["user_authorization"],
    "summary": "Adversarial review of THEORIST T-054 OBSTRUCTION_NO_PROOF. Do not lock. Do not encode. Do not rewrite T-042, T-050, T-052, or T-054.",
    "payload": {
        "note": str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
        "note_sha256": h_note,
        "t054_receipt": str(ws / "inbox/ORCH_T-054_receipt.json"),
        "t054_receipt_sha256": h_receipt,
        "gpt_out": str(ws / "brain_io/T054_gpt62sol_high_out.md"),
        "gpt_out_sha256": h_gpt,
        "t050_note": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        "t050_sha256": h_t050,
        "t052_note": str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
        "t052_sha256": h_t052,
        "t042_note": str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
        "t042_sha256": h_t042,
        "t053_receipt": str(ws / "inbox/ORCH_T-053_receipt.json"),
        "orch_read": "ORCH read S1-S10. S2/S6 look locally coherent. S8 looks locally coherent as candidate: X induced in G cannot have a 2^k-cycle G lacks, so if both neighbours of u in A have deg>=4 and X in F then X would be a smaller CE. Attack S5 (every component of X contains x or y), S7 (ux and uy are D0-bridges; V(G) minus Cx remains connected), S8 quantifier, S6 membership column, and whether any ordinary non-contraction reduction was missed. Do not treat S7/S8 as Corollary 2.2 or as forbidding a bridge. Schematics are not CEs.",
        "check": [
            "Is OBSTRUCTION_NO_PROOF accurate, or did THEORIST miss a non-contraction reduction that would forbid a D0-bridge from (A)+(B)+delta>=3+V-minimality?",
            "Did any step silently use contraction, suppression of a degree-2 vertex, Lemma 2.1, or Corollary 2.2?",
            "Are S7 and S8 SOUND as candidate observations, overclaims, or gaps?",
            "Connectedness cites T-050 R1-R5, not unrepaired T-042 S10? T-042 S12 not cited as closing 2-edge-connectivity?",
            "Non-claims adequate? Vacuity B-T054-5 not treated as a proof? Schematics not treated as CEs?",
            "NOT CLOSED kept. Call 1 CLOSED not adopted.",
            "approved_statement_wording only for any sentence you would PASS word for word. Otherwise null. Still CANDIDATE. Do not write verified_results.",
        ],
        "do_not_signal_tracks": True,
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
            str(ws / "reports/FINAL_REPORT.md"),
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "l42_wording_loop": "STOPPED. T053-W2 not in scope.",
    },
    "acceptance_criteria": [
        "Verdict PASS / OVERCLAIM_ONLY / GAP_REPAIRABLE / REJECT / FATAL_FLAW on the obstruction note, with blocking_issues if not PASS.",
        "T-042, T-050, T-052, T-054, W1 FINAL not rewritten. No Track signal. One opus call. No --emergency.",
        "Receipt inbox/ORCH_T-055_receipt.json. Report reports/W2_REF_T-055_t054_bridge_obstruction.md.",
        "Do not lock or encode S7, S8, (A), (B), Lemma 2.1, or Corollary 2.2.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-055_receipt.json"),
}
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
outp = ws / "inbox/REFEREE_T-055.json"
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-055"] = {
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
d["round"] = 11
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R11-T054-INGEST-T055",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "t054": "INGESTED_CANDIDATE_OBSTRUCTION_AWAITING_REFEREE",
    "t055": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
}
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, esh)
print("state", sha(src))
