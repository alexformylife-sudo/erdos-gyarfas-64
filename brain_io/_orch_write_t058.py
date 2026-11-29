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
known = json.loads((ws / "brain_io/T058_known_hashes.json").read_text())
files = known["files"]
for k, spec in files.items():
    assert sha(ws / spec["path"]) == spec["sha256"], k
spend_exp = float(known["spend_expected"])
nled_exp = int(known["nled_expected"])
assert abs(spend - spend_exp) < 1e-9, spend
assert nled == nled_exp, nled

h_t042 = files["t042"]["sha256"]
h_t042st = files["t042st"]["sha256"]
h_t050 = files["t050"]["sha256"]
h_t050st = files["t050st"]["sha256"]
h_t052 = files["t052"]["sha256"]
h_t054 = files["t054"]["sha256"]
h_t055rep = files["t055rep"]["sha256"]
h_t055rec = files["t055rec"]["sha256"]
h_t056note = files["t056note"]["sha256"]
h_t056rec = files["t056rec"]["sha256"]
h_t056env = files["t056env"]["sha256"]
h_t057env = files["t057env"]["sha256"]
h_t057rep = files["t057rep"]["sha256"]
h_t057rec = files["t057rec"]["sha256"]
h_t057opus = files["t057opus"]["sha256"]
h_t057sys = files["t057sys"]["sha256"]
h_t057prompt = files["t057prompt"]["sha256"]
h_t057rws = files["t057rws"]["sha256"]
h_t057rwo = files["t057rwo"]["sha256"]
h_w1 = files["w1"]["sha256"]
h_t2 = files["t2"]["sha256"]

assert h_t042.startswith("55051f23")
assert h_t042st.startswith("e0a3d6f2")
assert h_t050.startswith("8cf64179")
assert h_t050st.startswith("931643b2")
assert h_t052.startswith("abefa325")
assert h_t054.startswith("89b6703c")
assert h_t055rep.startswith("f0039b7b")
assert h_t056note.startswith("936daa12")
assert h_t056rec.startswith("404f9e3c")
assert h_t057env.startswith("cb507f78")
assert h_t057rep.startswith("a95274d3")
assert h_t057rec.startswith("c46c2fb5")
assert h_t057opus.startswith("248b0234")
assert h_w1.startswith("97c0e8cf")
assert h_t2.startswith("37140090")
assert not (ws / "reports/FINAL_REPORT_W2.md").exists()
assert not (ws / "inbox/THEORIST_T-058.json").exists()
assert not (ws / "proofs/W2_THEO_T-058_rw_f0_f3.md").exists()

rec = json.loads((ws / "inbox/ORCH_T-057_receipt.json").read_text())
rep = (ws / "reports/W2_REF_T-057_t056_hereditary_3core.md").read_text()
note = (ws / "proofs/W2_THEO_T-056_hereditary_3core.md").read_text()
opus = (ws / "brain_io/T057_opus_high_out.md").read_text()
assert rec["task_id"] == "T-057"
assert rec["payload"]["verdict"] == "GAP_REPAIRABLE"
assert rec["payload"]["claim_level"] == "CANDIDATE_RESULT"
assert rec["payload"]["target_sha256"] == h_t056note
assert rec["payload"]["locked"] is False
assert rec["payload"]["encoded"] is False
assert rec["payload"]["verified_results_written"] is False
assert rec["payload"]["t056_rewritten"] is False
assert rec["payload"]["not_closed"] is True
assert rec["payload"]["call1_closed_adopted"] is False
assert rec["payload"]["part1_s1_status"] == "SOUND_AS_CANDIDATE"
assert rec["payload"]["part1_s2_status"] == "SOUND_AS_CANDIDATE"
assert rec["payload"]["part1_s2_forbids_d0_bridge"] is False
assert rec["payload"]["r_d_forbids_d0_bridge"] is False
assert rec["payload"]["r_w_stays_in_F3_max_degree_at_most_3"] is False
assert rec["payload"]["part1_applies_to_cubic_restricted_via_F3"] is True
assert rec["payload"]["cubic_class_3regular_is_hereditary"] is False
assert rec["payload"]["t056_s8_is_t055_s8"] is False
assert rec["external_api_usage"]["empty_content"] is False
assert rec["external_api_usage"]["emergency"] is False
assert rec["external_api_usage"]["calls"] == 1
assert rec["external_api_usage"]["model"] == "claude-opus-5-5"
assert abs(float(rec["external_api_usage"]["estimated_usd"]) - 2.3507) < 1e-9
assert "GAP_REPAIRABLE" in rep
assert "T057-G1" in rep and "T057-G2" in rep
assert "R-W" in rep and "R-D" in rep
assert "NOT CLOSED" in rep
assert "Call 1 CLOSED" in rep or "Call 1 CLOSED is not adopted" in rep
assert len(opus.strip()) > 100
assert "The cubic class is not hereditary" in note
assert "Part 1 does not apply to cubic-restricted minimality" in note
assert "does **not** forbid" in note.lower() or "does not forbid" in note.lower()
aw = rec["payload"]["approved_statement_wording"]
assert aw["still_candidate"] is True
assert "3-core of \\(G[A]\\) is empty" in aw["s2_3core_empty"]
assert "list is not proved exhaustive" in aw["s10_hedge_four_sentences"]
assert aw["r_w_sentence"] is None
assert aw["part1_does_not_apply_to_cubic_restricted"] is None

ids = [b["issue_id"] for b in rec["payload"]["blocking_issues"]]
assert "T057-G1" in ids and "T057-G2" in ids
assert rec["payload"]["local_checks_opus_backed"] is False
assert rec["payload"]["rw_local_all_passed"] is True
assert rec["payload"]["rw_local_n"] == 24

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
ckpt = ws / "checkpoints" / ("research_state_pre_T058_" + time.strftime("%Y%m%d_%H%M%S") + ".json")
ckpt.write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)
assert d.get("current_phase") == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"
assert w["tasks"]["T-056"]["status"] == "INGESTED_CANDIDATE_PART1_OK_PART2_OBSTRUCTION_AWAITING_REFEREE"
assert w["tasks"]["T-056"]["note_sha256"] == h_t056note
assert w["tasks"]["T-057"]["status"] == "DISPATCHED"
assert w["tasks"]["T-057"]["envelope_sha256"] == h_t057env
assert d["verified_results"]["theorems_and_lemmas"] == []

orch_read = (
    "NOT AUTHORITY. Do not put in the gpt prompt. "
    "ORCH independently verified receipt/report/opus/note hashes, ledger SUM 13.82469 / 29 lines, T-057 opus 2.35070 OK not EMPTY. "
    "ORCH independently reran brain_io/T057_ref_rw_check.py on cores 6-7 AS 900MB: 24 OK, ALL_RW True. Not a proof. No tested graph is a CE. Gold 7-check not run. "
    "R-W as written by REFEREE looks locally coherent as a candidate in F0: two copies of G[A] identified at u; w cut vertex; cycles cannot meet both copies; order 2|A|-1; if |A|<=|B| strictly smaller; symmetric on B; deg w = 2(deg_G(u)-1) >= 4 so R-W leaves F3. "
    "R-D only forces |A|=|B| in F0 and does not forbid the bridge. "
    "If copy-identification / contracting the new R-D edge is declared forbidden contraction, R-W is out of scope. "
    "R-W need not stay in a general D-H class. R-W is not ordinary vertex deletion and is not contraction of an edge of G. "
    "Do not lock R-W. Do not encode it. Do not treat R-W as closing Corollary 2.2 or contraction-scope. NOT CLOSED kept. Call 1 CLOSED not adopted. "
    "G2: the class of 3-regular graphs is not hereditary; F3 = maximum degree at most 3 is hereditary, and its CEs of delta>=3 are exactly the cubic CEs. "
    "T-056 sentence 'Part 1 does not apply to cubic-restricted minimality' is false as stated if cubic-restricted V-minimality means V-minimality in F3. "
    "S1 and S2 remain SOUND as candidate under D-H and do not themselves forbid a D0-bridge. "
    "T-056 S8 is cycle-cannot-use-e, not T-055 S8. T-056 has no heading S7."
)

w["tasks"]["T-057"].update({
    "status": "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED",
    "orch_confirm_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-057_receipt.json"),
    "receipt_sha256": h_t057rec,
    "report": str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
    "report_sha256": h_t057rep,
    "opus_out_sha256": h_t057opus,
    "system_sha256": h_t057sys,
    "prompt_sha256": h_t057prompt,
    "target_note_sha256": h_t056note,
    "brain": "one claude-opus-5-5 high OK, 429.31s, $2.35070, prompt 61358 completion 43428, not EMPTY, not retried, no emergency, no model switch. Timestamp 2026-11-29T09:44:55.435495+00:00 (17:44:55 CST).",
    "verdict": "GAP_REPAIRABLE",
    "claim_level": "CANDIDATE_RESULT",
    "part1_s1_s2": "SOUND_AS_CANDIDATE under D-H; S2 does not itself forbid a D0-bridge",
    "part2": "obstruction accurate as candidate for written ordinary vertex-deletion reductions only",
    "t057_g1": "MAJOR. R-W candidate in F0: no V-minimal CE in F0 has a D0-bridge. Not locked. Not encoded. Not ordinary vertex deletion. Not contraction of an edge of G. Leaves F3. Need not stay in general D-H. R-D only forces equal sides.",
    "t057_g2": "MAJOR wording. Cubic class is not hereditary. Part 1 does apply to cubic-restricted V-minimality via F3.",
    "t057_w1_w5": "MINOR",
    "approved_statement_wording": "only S2 3-core empty sentences and four S10 hedge sentences, still CANDIDATE, word for word. Null for F0 nothing-produces-smaller-CE, cubic-restricted sentence, and R-W itself.",
    "referee_retry_count_on_t056": 1,
    "orch_read": orch_read,
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t052_unchanged": True,
    "t054_unchanged": True,
    "t055_report_unchanged": True,
    "t056_unchanged": True,
    "w1_unchanged": True,
    "t2_unchanged": True,
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "local_rw_rerun_by_orch": "taskset -c 6-7 prlimit --as=900000000 venv/bin/python brain_io/T057_ref_rw_check.py ; 24 OK ALL_RW True; not a proof; no tested graph is a CE; gold not run",
    "gold_7_check_run": False,
    "chat_typo_not_stored": True,
})

w["tasks"]["T-056"]["status"] = "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_AWAITING_T058"
w["tasks"]["T-056"]["referee_t057"] = "GAP_REPAIRABLE"
w["tasks"]["T-056"]["locked"] = False
w["tasks"]["T-056"]["encoded"] = False
w["tasks"]["T-056"]["t056_unchanged"] = True

w["l42_candidate"]["t057"] = (
    "REFEREE T-057 GAP_REPAIRABLE still CANDIDATE_RESULT. Not locked. Not encoded. Not verified_results. "
    "S1 and S2 SOUND as candidate under D-H; S2 does not itself forbid a D0-bridge. "
    "Written ordinary vertex-deletion reductions still do not forbid a D0-bridge and do not force a 2^k-cycle. "
    "T057-G1: R-W (identify two copies of a side at the bridge end) is a candidate that no V-minimal CE in F0 has a D0-bridge. "
    "Not ordinary vertex deletion. Not contraction of an edge of G. Leaves F3. Need not stay in general D-H. "
    "If copy-identification is declared forbidden contraction, R-W is out of scope. R-D only forces |A|=|B| in F0. "
    "Do not treat R-W as closing Corollary 2.2 or contraction-scope. "
    "T057-G2: Part 1 does not apply when F is the class of cubic graphs; Part 1 does apply when F = F3. "
    "Approved word for word still CANDIDATE: S2 3-core empty sentences and four S10 hedge sentences only. "
    "NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop STOPPED. T-056 note not rewritten."
)
w["l42_candidate"]["status"] = "CANDIDATE_RESULT"
w["l42_candidate"]["not_locked"] = True
w["l42_candidate"]["not_encoded"] = True
w["l42_candidate"]["contraction_scope"] = "NOT CLOSED"
w["l42_candidate"]["call1_closed_adopted"] = False
w["l42_candidate"]["do_not_encode"] = (
    "Do not encode S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, R-W, R-D, "
    "F3 cubic-restricted reading, Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1-PC4, or C1-C4 into any solver."
)

prev = json.loads((ws / "inbox/THEORIST_T-056.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R12-THEO-T-058",
    "round": 12,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "THEORIST",
    "task_id": "T-058",
    "continues": "T-057",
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
        "note": (
            "Repair of T-056 after REFEREE T-057 GAP_REPAIRABLE. Not an L42 wording repair. Not a rewrite of T-056. "
            "Not a restatement of T-054/T-055. If EMPTY_CONTENT, do not retry and do not switch model; "
            "write a local note clearly labeled as not gpt-backed."
        ),
    },
    "timeout_min": 45,
    "requires_gate": ["REFEREE"],
    "user_authorization": prev["user_authorization"],
    "summary": (
        "REFEREE T-057 GAP_REPAIRABLE on T-056. S1 and S2 SOUND as candidate under D-H; they do not themselves forbid a D0-bridge. "
        "Written ordinary vertex-deletion reductions still obstruct. Missed construction R-W may forbid a D0-bridge of a V-minimal CE in F0, still candidate. "
        "T057-G2: distinguish the cubic class from F3. Write a NEW note that settles T057-G1 and T057-G2. Do not lock. Do not encode. Do not rewrite T-056."
    ),
    "payload": {
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
            str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
            str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
            str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
            str(ws / "reports/FINAL_REPORT.md"),
        ],
        "t042_sha256_must_remain": h_t042,
        "t050_sha256_must_remain": h_t050,
        "t052_sha256_must_remain": h_t052,
        "t054_sha256_must_remain": h_t054,
        "t056_sha256_must_remain": h_t056note,
        "t055_report_sha256_must_remain": h_t055rep,
        "t057_report_sha256_must_remain": h_t057rep,
        "w1_sha256_must_remain": h_w1,
        "t2_sha256_must_remain": h_t2,
        "docs": {
            "A_t057_report": str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
            "A_sha256": h_t057rep,
            "A_receipt": str(ws / "inbox/ORCH_T-057_receipt.json"),
            "A_receipt_sha256": h_t057rec,
            "B_t056_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
            "B_sha256": h_t056note,
            "C_t050": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            "C_cite": "R1-R5 and R15. Never unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity.",
            "D_t054_t055": "T-054 section 0 and S1-S10; T-055 approved S7 and S8 leads still CANDIDATE.",
        },
        "opus_file_not_authority": str(ws / "brain_io/T057_opus_high_out.md"),
        "new_note": str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
        "referee_retry_count_on_t056": 1,
        "max_referee_retries_before_dead_end": 2,
        "naming": (
            "T-055 S7 and S8 are the approved degree leads still CANDIDATE. "
            "T-056 has no heading S7. T-056 S8 is: a simple cycle cannot use the D0-bridge (same as T-054 S9), not T-055 S8. "
            "F0 = all finite simple undirected graphs. F3 = graphs of maximum degree at most 3. "
            "The cubic class = 3-regular graphs, which is not hereditary. "
            "R-W = identify two copies of G[A] at u (vertex-sum). R-D = two copies of a side joined by a new edge between the copies of the bridge end."
        ),
        "g1_question": (
            "Line-check T057-G1 yourself. Do not rubber-stamp REFEREE. "
            "R-W: G a V-minimal CE in F0, e=uv a D0-bridge, A,B the sides, H=G[A], W = two disjoint copies of H with the two copies of u identified to w. "
            "REFEREE claims: W simple; deg_W(w)=2(deg_G(u)-1)>=4; other degrees at least 3; w a cut vertex; every simple cycle of W is a simple cycle of H hence of G; "
            "|V(W)|=2|A|-1; if |A|<=|B| then W is a strictly smaller CE in F0; symmetric on B; therefore no V-minimal CE in F0 has a D0-bridge. "
            "Claims it uses V-minimality, D0 / T-050 R15, connectedness, and delta(G)>=3, and does not use (A), T-055 S7, T-055 S8, S1, S2, the 3-core process, "
            "contraction of an edge of G, suppression that adds an edge, Lemma 2.1, or Corollary 2.2. "
            "R-D: two copies of H joined by a new edge between the copies of u. REFEREE claims this only forces |A|=|B| in F0 and does not forbid the bridge. "
            "R-W leaves F3. R-W need not stay in a general D-H class. "
            "Write one of: (i) R-W holds as a candidate in F0, withdraw the F0 reading that nothing from the T-056 hypotheses produces a smaller CE, "
            "and restrict the remaining ordinary-deletion obstruction to classes where R-W need not lie in F, and to F3 where R-W leaves the class; "
            "or (ii) explicitly declare copy-identification, equivalently contraction of the new edge of R-D, to be forbidden contraction, keep the written-reductions obstruction, "
            "and still record R-D equal sides in F0 if R-D is admitted; "
            "or (iii) a precise hole in R-W or R-D. Record the choice. "
            "Do not lock R-W. Do not encode it. Do not treat R-W as closing Corollary 2.2 or contraction-scope. "
            "Do not claim a CE exists. Do not claim the conjecture. Local non-CE checks (Boundary 1, 4, 5) do not exercise V-minimality of a CE."
        ),
        "g2_question": (
            "Settle T057-G2. The class of cubic graphs is not hereditary, so Part 1 does not apply when F is that class. "
            "Cubic-restricted V-minimality as minimum order among cubic CEs is V-minimality in the hereditary class F3. "
            "Say whether Part 1 S1 and S2 apply when F=F3, and whether (A) applies there. "
            "Do not transfer Lemma 2.1 or Corollary 2.2. Do not rewrite the T-056 sentence in the T-056 file; write the correction only in the NEW note. "
            "Boundary 1 is not a CE in either reading."
        ),
        "optional_minor_in_new_note_only": "T057-W1 through T057-W5 may be recorded as optional hedges in the NEW note only. Do not rewrite T-056.",
        "approved_still_candidate_do_not_reword": {
            "s2_3core_empty": aw["s2_3core_empty"],
            "s10_hedge_four_sentences": aw["s10_hedge_four_sentences"],
            "t055_s7": aw["t055_s7_unchanged"],
            "t055_s8": aw["t055_s8_unchanged"],
        },
        "do_not": [
            "Do not rewrite T-042, T-050, T-052, T-054, T-056, T-055 report, T-057 report, or W1 FINAL.",
            "Do not reopen L42 wording.",
            "Do not adopt Call 1 CLOSED. Keep NOT CLOSED.",
            "Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1-R5.",
            "Do not treat S1, S2, T-055 S7, T-055 S8, (A), (B), R-W, or R-D as Corollary 2.2 or as 2-edge-connectivity.",
            "Do not encode any of those, or Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1-PC4, C1-C4, or the F3 reading, into any solver.",
            "Do not write verified_results. Do not lock. Do not claim originality.",
            "Do not signal Track PIDs.",
            "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
            "Do not run g420. Do not pass --allow-g420.",
            "Do not run the gold 7-check as if something were a CE. No tested graph is a CE unless that check says so, and it is not asked.",
            "Local NetworkX only on cores 6-7, prlimit AS 900MB, if used. REFEREE script brain_io/T057_ref_rw_check.py may be rerun, not modified.",
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "do_not_signal_tracks": True,
        "l42_wording_loop": "STOPPED",
    },
    "acceptance_criteria": [
        "NEW file proofs/W2_THEO_T-058_rw_f0_f3.md only. T-042, T-050, T-052, T-054, T-056, T-055 report, T-057 report, W1 FINAL, Track 2 script sha unchanged.",
        "G1: written candidate for R-W/R-D with choice (i), (ii), or a precise hole. Must not lock R-W. Must not treat it as Corollary 2.2 or as closing contraction-scope.",
        "G2: distinguish the cubic class from F3. Must not rewrite the T-056 file.",
        "Claim level at most CANDIDATE_RESULT. NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop stays STOPPED.",
        "One gpt-6.2-sol high call, or explicit EMPTY and local note labeled not gpt-backed. No --emergency. No model switch. No retry.",
        "Receipt inbox/ORCH_T-058_receipt.json. No Track signal. Nothing encoded. Requires REFEREE afterwards.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-058_receipt.json"),
}

assert env["api_budget_hint_usd"] == 8.0
assert env["brain_policy"]["model"] == "gpt-6.2-sol"
assert "T057-G1" in env["payload"]["g1_question"]
assert "F3" in env["payload"]["g2_question"]
assert str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md") in env["payload"]["do_not_rewrite"]

s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"

assert bad not in s
outp = ws / "inbox/THEORIST_T-058.json"
assert not outp.exists(), outp
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-058"] = {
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
    "new_note": str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
    "do_not_lock_or_encode": True,
    "do_not_rewrite_t056": True,
    "continues": "T-057",
    "l42_wording_loop": "STOPPED",
    "requires_gate": ["REFEREE"],
}
w["last_orch_dispatch_cst"] = now_cst
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T057-INGEST-T058",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t056": "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_AWAITING_T058",
    "t057": "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED",
    "t058": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": "Heartbeat W2-HB-022 recorded spend 13.8247 before T-057 receipt was independently ingested. This cycle verifies T-057 and dispatches T-058. Does not lock or encode R-W, S1, S2, or anything else. Does not rewrite T-042/T-050/T-052/T-054/T-055/T-056/T-057/W1. Mid-run gold_count is rejected SAT models, not CEs. ORCH RW rerun not a proof.",
}
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"

assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, nled, esh)
print("state", sha(src))
print("ckpt", ckpt)
