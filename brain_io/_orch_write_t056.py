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
assert nled == 27, nled
assert abs(spend - 11.27978) < 1e-9, spend

h_env055 = "bedcd8317f31d99ee241b2ead50f643f1744bf51efc58b5861a7c659f3b5e3de"
h_note054 = "89b6703c9d931b4b16cef3bf6e92efb48a424b08ba669465c1462bac2a8e47f5"
h_opus = "e934304dbfa48017fde5a4632365f6c2734eaae23d0b99e8c3db4bbf9091b950"
h_rep055 = "f0039b7bfe257acb6fd5cb00656dcd782378ebe1a15d2b6e3c697f4f88abf3b1"
h_rec055 = "d501a854ea20bb5c5135ade0b081b28ff45a8e804ae51637c9f3130507d88d5e"
h_rec054 = "a0b722bef9639f30fc18f74b8e7d4027f1860218bfe4333a66e3193531f6f944"
h_t042 = "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
h_t050 = "8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc"
h_t050st = "931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac"
h_t052 = "abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e"
h_w1 = "97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f"
h_t2 = "37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94"
h_self042 = "e0a3d6f22c08f819cfc331252d88c9d912790b174d4027db3174c0041900db90"

assert sha(ws / "inbox/REFEREE_T-055.json") == h_env055
assert sha(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md") == h_note054
assert sha(ws / "brain_io/T055_opus_high_out.md") == h_opus
assert sha(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md") == h_rep055
assert sha(ws / "inbox/ORCH_T-055_receipt.json") == h_rec055
assert sha(ws / "inbox/ORCH_T-054_receipt.json") == h_rec054
assert sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == h_t042
assert sha(ws / "proofs/W2_THEO_T-042_selftest.py") == h_self042
assert sha(ws / "proofs/W2_THEO_T-050_L42_repair.md") == h_t050
assert sha(ws / "proofs/W2_THEO_T-050_selftest.py") == h_t050st
assert sha(ws / "proofs/W2_THEO_T-052_L42_wording.md") == h_t052
assert sha(ws / "reports/FINAL_REPORT.md") == h_w1
assert sha(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py") == h_t2

note054 = (ws / "proofs/W2_THEO_T-054_bridge_from_AB.md").read_text()
s7 = "If \\(X\\) is disconnected, then \\(\\deg_G(x)=\\deg_G(y)=3\\)."
s8 = "If \\(X\\in\\mathcal{F}\\), then at least one of \\(\\deg_G(x)\\) and \\(\\deg_G(y)\\) equals 3."
assert s7 in note054
assert s8 in note054
assert "by the reductions on file" in note054
assert bad not in note054

rec = json.loads((ws / "inbox/ORCH_T-055_receipt.json").read_text())
p = rec["payload"]
assert p["verdict"] == "OVERCLAIM_ONLY"
assert p["claim_level"] == "CANDIDATE_RESULT"
assert p["anything_found_that_forbids_d0_bridge"] is False
assert p["s7_s8_forbid_bridge"] is False
assert p["s7_s8_are_corollary_22"] is False
assert p["locked"] is False
assert p["encoded"] is False
assert p["verified_results_written"] is False
assert p["t054_rewritten"] is False
assert p["approved_statement_wording"]["S7_lead"] == s7
assert p["approved_statement_wording"]["S8_lead"] == s8
assert p["approved_statement_wording"]["still_candidate"] is True
assert p["t054_sha256"] == h_note054
assert p["report_sha256"] == h_rep055

assert not (ws / "inbox/THEORIST_T-056.json").exists()
assert not list(ws.glob("proofs/W2_THEO_T-056*"))

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
(ws / "checkpoints" / ("research_state_pre_T056_" + time.strftime("%Y%m%d_%H%M%S") + ".json")).write_text(raw)
d = json.loads(raw)
w = d["window2"]
assert w["tasks"]["T-054"]["status"] == "INGESTED_CANDIDATE_OBSTRUCTION_AWAITING_REFEREE"
assert w["tasks"]["T-055"]["status"] == "DISPATCHED"
vr = d["verified_results"]
assert vr.get("theorems_and_lemmas") == []

w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)

w["tasks"]["T-054"].update({
    "status": "INGESTED_CANDIDATE_OBSTRUCTION_REFEREE_OVERCLAIM_ONLY",
    "referee_task": "T-055",
    "referee_verdict": "OVERCLAIM_ONLY",
    "not_locked": True,
    "not_encoded": True,
    "do_not_rewrite_from_t055": True,
})

w["tasks"]["T-055"].update({
    "status": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "ingested_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-055_receipt.json"),
    "receipt_sha256": h_rec055,
    "report": str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
    "report_sha256": h_rep055,
    "opus_out": str(ws / "brain_io/T055_opus_high_out.md"),
    "opus_out_sha256": h_opus,
    "envelope_sha256_at_ingest": h_env055,
    "brain": "one claude-opus-5-5 high OK, wall 288.95s, estimated_usd 1.52171, not EMPTY, not retried, no emergency, no model switch",
    "verdict": "OVERCLAIM_ONLY",
    "claim_level": "CANDIDATE_RESULT",
    "obstruction_no_proof": "ACCURATE_AS_CANDIDATE_FOR_REDUCTIONS_ON_FILE",
    "anything_found_that_forbids_d0_bridge": False,
    "s1_through_s8": "SOUND as candidate. S1 reason incomplete T055-W1 MINOR; conclusion true.",
    "s6_table": "SOUND. T055-W2 MINOR on line 49 only-if wording.",
    "s7_s8": "SOUND as candidate. Do not forbid a D0-bridge. Not Corollary 2.2. Not 2-edge-connectivity.",
    "s9": "No silent contraction, suppression that adds an edge, Lemma 2.1, or Corollary 2.2.",
    "s10_last_sentences": "SOUND: hypotheses do not, by the reductions on file, rule out a D0-bridge; not a proof a bridged CE exists; not a proof none exists.",
    "t055_w3_minor": "S10 first sentence and status paragraph line 11 exhaustiveness not proved. Only the six-row S6 table was audited. Do not promote. Do not rewrite T-054.",
    "t055_w4_minor_unaudited": "In F0 or a hereditary class, iterated ordinary vertex deletion of degree-less-than-3 vertices (3-core of each side, no edge added) would be a smaller CE if nonempty, so both sides would be 2-degenerate. Also no proper induced subgraph of a V-minimal CE in F0 has delta>=3. Still does not forbid a D0-bridge. Not Corollary 2.2. Do not encode. Do not lock. T-056 asks THEORIST to prove or refute this, then whether it plus (A)+(B)+S7+S8 forces a 2^k-cycle without contraction.",
    "t055_w5_minor": "S7 closing even-less-of-a-CE empty wording. Ignore. Does not affect S7 lead.",
    "t055_r1_major_standing": "Do not lock or encode S7, S8, (A), (B), Lemma 2.1, Corollary 2.2, or the 3-core constraint. Do not write verified_results. Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Do not rewrite T-042/T-050/T-052/T-054/W1. Do not adopt Call 1 CLOSED. Keep NOT CLOSED. Do not retry Track 2. ORCH must not self-promote.",
    "approved_statement_wording": {
        "still_candidate": True,
        "verified_results": False,
        "S7_lead": s7,
        "S8_lead": s8,
        "under_hypotheses": "T-054 section 0 and S1 through S6",
        "S10_first_sentence": None,
        "status_paragraph_exhaustiveness": None,
        "includes_headings_or_s10_or_status": False,
        "does_not_forbid_d0_bridge": True,
        "not_corollary_22": True,
    },
    "local_checks": "NOT opus-backed. 54 checks ALL_LOCAL True. No tested graph is a CE.",
    "orch_independent": "Hashes of envelope, note, opus, report, receipt match. T-042/T-050/T-052/T-054/W1/Track2 sha unchanged. S7 and S8 lead sentences in T-054 match approved wording word for word. S1 written reason does not exclude a third component of G-e; such a component would already be a component of G, so conclusion stands (W1 MINOR). S7 D0 of ux/uy looks locally coherent: only edge leaving Cx is ux. S8 looks locally coherent: X induced, cannot acquire a 2^k-cycle G lacks. W3: line 11 and S10 first sentence claim exhaustiveness beyond the six-row table. W4 not treated as a lemma and not treated as forbidding a bridge. Ledger SUM estimated_usd matches 27 lines. No CE files. T-038 no result json. Tracks not signaled. Heartbeat W2-HB-019 observed the receipt; this cycle ingests it.",
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "l42_wording_loop": "STOPPED",
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t052_unchanged": True,
    "t054_unchanged": True,
    "w1_unchanged": True,
})

w["l42_candidate"].update({
    "status": "CANDIDATE_RESULT",
    "not_verified_lemma": True,
    "not_locked": True,
    "not_encoded": True,
    "contraction_scope": "NOT CLOSED",
    "call1_closed_adopted": False,
    "t054_t055": "OBSTRUCTION_NO_PROOF accurate as candidate for reductions on file. REFEREE T-055 OVERCLAIM_ONLY. S7 and S8 leads approved word for word still CANDIDATE; do not forbid a D0-bridge; not Corollary 2.2. Exhaustiveness of ordinary reductions not proved (T055-W3). F0/hereditary 3-core / 2-degenerate sides unaudited and does not forbid a bridge (T055-W4).",
})

prev = json.loads((ws / "inbox/THEORIST_T-054.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R12-THEO-T-056",
    "round": 12,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "THEORIST",
    "task_id": "T-056",
    "continues": "T-055",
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
        "note": "New mathematical question after T-055. Not a restatement of T-054/T-055, not an L42 wording repair, not a rewrite of T-054. If EMPTY_CONTENT, do not retry and do not switch model; write a local note clearly labeled as not gpt-backed.",
    },
    "timeout_min": 45,
    "requires_gate": ["REFEREE"],
    "user_authorization": prev["user_authorization"],
    "summary": "T-055 OVERCLAIM_ONLY. Obstruction of the six-row ordinary deletions stands as candidate. Unaudited T055-W4 says that in F0 or a hereditary class, both sides of a D0-bridge of a V-minimal CE are 2-degenerate, and that this still does not forbid the bridge. Write a NEW note that proves or refutes W4 as a candidate, then determines whether that plus (A)+(B)+S7+S8 forces a 2^k-cycle or still obstructs, without contraction / Lemma 2.1 / Corollary 2.2.",
    "payload": {
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
            str(ws / "reports/FINAL_REPORT.md"),
            str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
        ],
        "t042_sha256_must_remain": h_t042,
        "t050_sha256_must_remain": h_t050,
        "t052_sha256_must_remain": h_t052,
        "t054_sha256_must_remain": h_note054,
        "w1_sha256_must_remain": h_w1,
        "t055_receipt": str(ws / "inbox/ORCH_T-055_receipt.json"),
        "t055_receipt_sha256": h_rec055,
        "t055_report": str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
        "t055_report_sha256": h_rep055,
        "t054_note": str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
        "t050_note": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        "t052_note": str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
        "new_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
        "standing_of_prior": (
            "T-053 OVERCLAIM_ONLY on (A) and (B) hyp+concl, still CANDIDATE. "
            "T-054 OBSTRUCTION_NO_PROOF still CANDIDATE. T-055 OVERCLAIM_ONLY. "
            "Approved word for word still CANDIDATE, under T-054 section 0 and S1-S6, S7 lead and S8 lead only: "
            + s7 + " " + s8
            + " These do not forbid a D0-bridge and are not Corollary 2.2. "
            "S10 first sentence and status-paragraph exhaustiveness are NOT approved. "
            "L42 wording loop STOPPED. Do not rewrite T-052. Cite T-050 R1-R5, never unrepaired T-042 S10. "
            "Do not cite T-042 S12 as closing 2-edge-connectivity. NOT CLOSED kept. Call 1 CLOSED not adopted. Do not encode. Do not lock."
        ),
        "part_1_question": (
            "Let F be closed under taking induced subgraphs obtained by ordinary vertex deletion "
            "(in particular F0, the class of all finite simple undirected graphs; also any hereditary class). "
            "Let G be a V-minimal CE in F. Let e=uv be a D0-bridge, with A,B as in T-054 S1. "
            "Prove, or give a precise gap, that G[A] and G[B] are 2-degenerate, equivalently that their 3-cores are empty, "
            "via iterated deletion of vertices of degree less than 3 and no edge added. State the closure actually used. "
            "Contrast T-042 S6: L42 / weak closure alone does not imply 2-degenerate sides. "
            "Also, if it is immediate from V-minimality plus hereditary, say in at most a few lines that no proper induced subgraph "
            "of a V-minimal CE in such an F has delta>=3; do not pad it. Do not claim Part 1 forbids a D0-bridge. "
            "REFEREE already recorded that it does not, and B-T054-1 is a non-CE cubic graph with a D0-bridge and empty 3-cores on both sides that contains C4."
        ),
        "part_2_question": (
            "Using Part 1 as candidate, plus candidate (A), (B), S7, S8: can you prove, without edge contraction, "
            "without suppression of a degree-2 vertex that adds an edge, without Lemma 2.1, and without Corollary 2.2, "
            "that G has no D0-bridge, or that G must contain a simple 2^k-cycle for some k>=2? "
            "If that proof is complete as a candidate, write every step. If not, write the precise obstruction. "
            "A schematic that is 2-degenerate on both sides, has delta(G)>=3, has a D0-bridge, and contains a C4 or other 2^k-cycle "
            "is NOT a CE and does not by itself prove that every such graph has a 2^k-cycle. "
            "Do not claim a CE exists. Do not run the gold 7-check as if something were a CE. "
            "Do not claim the conjecture. Do not claim Corollary 2.2 is closed."
        ),
        "optional_hedge_in_new_note_only": "You may record T055-W1 (S1 third-component reason), T055-W2 (line 49 only-if), and T055-W3 (six-row table is not proved exhaustive) as hedges in the NEW note. Do not rewrite T-054.",
        "do_not": [
            "Do not restate T-054/T-055 as the deliverable.",
            "Do not reopen L42 wording. Do not rewrite T-042, T-050, T-052, or T-054.",
            "Do not adopt Call 1 CLOSED.",
            "Do not treat S7, S8, or the 3-core constraint as Corollary 2.2 or as 2-edge-connectivity.",
            "Do not encode (A), (B), S7, S8, the 3-core constraint, Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, PC1-PC4, or C1-C4 into any solver.",
            "Do not signal Track PIDs.",
            "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
            "Do not run g420. Do not pass --allow-g420.",
            "Local NetworkX only on cores 6-7, prlimit AS 900MB, if used. No tested graph is a CE unless gold 7-check says so; do not run gold 7-check to claim a CE.",
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "do_not_signal_tracks": True,
        "l42_wording_loop": "STOPPED",
    },
    "acceptance_criteria": [
        "NEW file proofs/W2_THEO_T-056_hereditary_3core.md only. T-042, T-050, T-052, T-054, W1 FINAL sha unchanged.",
        "Part 1: candidate proof or precise gap for 2-degenerate sides / empty 3-core under the stated closure. Must not claim it forbids a D0-bridge.",
        "Part 2: either a written candidate non-contraction proof that a D0-bridge is impossible or forces a 2^k-cycle, or a precise obstruction that does not pretend to be a proof of either side.",
        "Claim level at most CANDIDATE_RESULT. NOT CLOSED kept. Call 1 CLOSED not adopted.",
        "One gpt-6.2-sol high call, or explicit EMPTY and local note labeled not gpt-backed. No --emergency. No model switch. No retry.",
        "Receipt inbox/ORCH_T-056_receipt.json. No Track signal. Nothing encoded.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-056_receipt.json"),
}

assert "Part 2:" in env["acceptance_criteria"][2]
assert "S8 leads" in w["l42_candidate"]["t054_t055"]
assert "T055-W4" in w["l42_candidate"]["t054_t055"]
assert "T055-W4" in env["summary"]

s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
assert bad not in json.dumps(w["l42_candidate"]["t054_t055"])
outp = ws / "inbox/THEORIST_T-056.json"
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)

w["tasks"]["T-056"] = {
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
    "new_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
    "do_not_lock_or_encode": True,
    "do_not_rewrite_t054": True,
    "l42_wording_loop": "STOPPED",
    "not_a_claim_that_3core_forbids_bridge": True,
}
w["last_orch_dispatch_cst"] = now_cst
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T055-INGEST-T056",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t054": "INGESTED_CANDIDATE_OBSTRUCTION_REFEREE_OVERCLAIM_ONLY",
    "t055": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "t056": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": "Heartbeat W2-HB-019 had already recorded spend 11.2798 and the new T-055 inbox. This cycle independently verifies and ingests T-055. Does not lock or encode. Does not rewrite T-042/T-050/T-052/T-054/W1. Mid-run gold_count is rejected SAT models, not CEs.",
}
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, nled, esh)
print("state", sha(src))
