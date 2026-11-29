
w["l42_candidate"]["do_not_encode"] = (ws / "brain_io/_t061_encode.txt").read_text()
assert "Theorem 2.3" in w["l42_candidate"]["do_not_encode"]
assert "T-060 Choice (b)" in w["l42_candidate"]["do_not_encode"]

prev = json.loads((ws / "inbox/REFEREE_T-059.json").read_text())
assert prev["standing"]
assert prev["user_authorization"]
ol59 = prev["payload"]["orch_local_not_opus"]

env = json.loads(json.dumps(prev))
env["msg_id"] = "W2R12-REF-T-061"
env["timestamp_utc"] = now_utc
env["timestamp_asia_shanghai"] = now_cst
env["from"] = "ORCH"
env["to"] = "REFEREE"
env["task_id"] = "T-061"
env["continues"] = "T-060"
env["msg_type"] = "TASK_DISPATCH"
env["priority"] = "P1"
env["claim_level_cap"] = "CANDIDATE_RESULT"
env["allow_external_brain"] = True
env["api_budget_hint_usd"] = prev["api_budget_hint_usd"]
env["timeout_min"] = prev["timeout_min"]
env["requires_gate"] = []
env["user_authorization"] = prev["user_authorization"]
env["standing"] = prev["standing"]
env["receipt_to"] = str(ws / "inbox/ORCH_T-061_receipt.json")
env["brain_policy"] = {
    "required": True,
    "model": "claude-opus-5-5",
    "reasoning_effort": "high",
    "max_calls": prev["brain_policy"]["max_calls"],
    "emergency": False,
    "note": (
        "One opus-high adversarial line-check of NEW T-060. Zero-bias prompt: "
        "Doc A full T-060 note proofs/W2_THEO_T-060_f3_d0_bridge.md; "
        "Doc B T-059 report reports/W2_REF_T-059_t058_rw_f0_f3.md (the remaining F3 D0-bridge question T-060 answers, and T059-W1 through W8); "
        "Doc C T-058 note proofs/W2_THEO_T-058_rw_f0_f3.md section 0, S2, S7, S8, S9, S10, G2, only to audit T-060 against it, do not rewrite T-058; "
        "Doc D T-050 D0-D3, R1-R5, R15; "
        "Doc E T-056 opening definitions, S1, and S2, only to audit whether T-060 cites them as still CANDIDATE and does not rewrite T-056. "
        "Label brain_io/T060_gpt62sol_high_out.md, brain_io/T059_opus_high_out.md, brain_io/T058_gpt62sol_high_out.md, and brain_io/T057_opus_high_out.md as not authority. "
        "Where the T-060 note tightens the gpt file, audit the note. "
        "Do not include ORCH commentary in the opus prompt. Do not retry Track 2. Do not reopen the stopped L42 wording loop. "
        "If EMPTY_CONTENT, do not retry, do not switch model; local check must be labeled not opus-backed."
    ),
}

env["summary"] = (
    "Adversarial review of THEORIST T-060 CHOICE_B / CANDIDATE_RESULT. "
    "Do not lock. Do not encode. Do not rewrite T-042, T-050, T-052, T-054, T-055 report, T-056 note, T-057 report, T-058 note, T-059 report, T-060 note, or W1 FINAL."
)
env["payload"] = {
    "note": str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md"),
    "note_sha256": h_t060note,
    "t060_receipt": str(ws / "inbox/ORCH_T-060_receipt.json"),
    "t060_receipt_sha256": h_t060rec,
    "t060_envelope_sha256": h_t060env,
    "gpt_out": str(ws / "brain_io/T060_gpt62sol_high_out.md"),
    "gpt_out_sha256": h_t060gpt,
    "gpt_out_not_authority": True,
    "t059_report": str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
    "t059_report_sha256": h_t059rep,
    "t059_opus_not_authority": str(ws / "brain_io/T059_opus_high_out.md"),
    "t058_note": str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
    "t058_sha256_must_remain": h_t058note,
    "t056_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
    "t056_sha256_must_remain": h_t056note,
    "t057_report": str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
    "t057_report_sha256": h_t057rep,
    "t050_note": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
    "t050_sha256": h_t050,
    "t052_note": str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
    "t052_sha256": h_t052,
    "t042_note": str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
    "t042_sha256": h_t042,
    "t054_note": str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
    "t054_sha256": h_t054,
    "t055_report": str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
    "t055_report_sha256": h_t055rep,
    "w1_sha256_must_remain": files["w1"]["sha256"],
    "t2_sha256_must_remain": h_t2,
    "naming": (
        "T-055 S7 and S8 are the approved degree leads still CANDIDATE. "
        "T-056 has no heading S7. T-056 S8 is the observation that a simple cycle cannot use the D0-bridge, not the T-055 S8 degree lead. "
        "T-058 S1-S10 are that note's own steps, not T-056 S1/S2. T-060 S1-S18 are this new note's own steps. "
        "F0 = all finite simple undirected graphs. F3 = maximum degree at most 3. Cubic class = 3-regular graphs. "
        "R-W and R-D are defined in T-058 section 0 and repeated in T-060 section 0."
    ),
    "orch_read_not_authority": orch_read,
    "orch_local_not_opus": {
        "t060_script": str(ws / "brain_io/T060_theo_local_checks.py"),
        "t060_script_sha256": h_t060loc,
        "t060_out": str(ws / "brain_io/T060_theo_local_out.txt"),
        "t060_out_sha256": h_t060locout,
        "t060_orch_rerun": "ALL_LOCAL True, N_OK 37, N_FAIL 0, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it.",
        "rw_script": str(ws / "brain_io/T057_ref_rw_check.py"),
        "rw_script_sha256": h_t057rws,
        "rw_orch_rerun": ol59["rw_orch_rerun"],
        "t058_script": str(ws / "brain_io/T058_theo_local_checks.py"),
        "t058_script_sha256": h_t058loc,
        "t058_orch_rerun": ol59["t058_orch_rerun"],
        "t059_script": str(ws / "brain_io/T059_ref_local_checks.py"),
        "t059_script_sha256": h_t059loc,
        "t059_orch_rerun": "ALL_LOCAL True, N_OK 228, N_FAIL 0, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it.",
        "t059_s7_script": str(ws / "brain_io/T059_ref_s7_induced.py"),
        "t059_s7_script_sha256": h_t059s7,
        "t059_s7_orch_rerun": "n=11 non-CE, R-W iso to induced G[B] True, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it.",
        "gold_7_check_run": False,
        "none_tested_is_ce": True,
        "v_minimality_of_a_ce_exercised": False,
    },
    "check": [
        "Is Choice (b) justified, and not (a) or (c)? Line-check T-060 S1 through S18. Does the written structure actually follow? Does it forbid a D0-bridge of a V-minimal CE in F3? THEORIST says it does not.",
        "S1: is every CE in F3 cubic by definition only, without V-minimality?",
        "S2: is connectedness of a V-minimal CE in F3 SOUND as candidate from T-050 R1-R5 with degree step delta(C)>=3, never unrepaired T-042 S10? Is the T-056 S1 route also valid as still CANDIDATE? Quantifier every V-minimal CE in F3, with or without a bridge?",
        "S3-S4: for every D0-bridge of every cubic graph, is deg_H(u)=2 and other degrees 3, 2|E(H)|=3a-1, a and b odd, a,b>=5, without V-minimality or connectedness of G?",
        "S5-S6: does R-D of a cubic side stay cubic and in F3, preserve the CE cycle restriction, have order 2a, and not forbid? Does V-minimality force a=b odd and n=a+b=2a equiv 2 mod 4? Is the derived connectedness not a substitute for (B), T-042 S12, or Corollary 2.2?",
        "S7: is uniqueness of the D0-bridge SOUND as candidate? Is H-u connected SOUND as candidate from H having no bridge? Does this prove 2-edge-connectivity or 2-connectedness of every CE, or of this G beyond exactly one D0-bridge? THEORIST says no. Attack that.",
        "S8: is empty 3-core / 2-degenerate of each side a direct ordinary-deletion check under S3? Does it agree with T-056 S2 still CANDIDATE without using S2 as a bridge-forbidding step?",
        "S9: is R from two copies of H-u plus two fresh edges, either pairing, simple, cubic, in F3, order n-2, connected if H-u is? Is the claim that a simple cycle using a fresh edge must use both, of length r+s+2, accurate? If G is a V-minimal CE, is R therefore not a CE, forcing some r+s+2=2^k? Is that a shrinking CE construction, or further structure that does not forbid? Does the fresh-edge reading silently close contraction-scope or use a forbidden suppression?",
        "S10-S12: is refusing (a) and (c) honest? Are dependencies and non-uses accurate? Was any forbidden step used: contraction of an edge of G, suppression adding an edge, Lemma 2.1, Corollary 2.2, (A), T-055 S7, T-055 S8, T-056 S1 or S2 as a forbidding step, unrepaired T-042 S10, T-042 S12, R-W as an F3 reduction?",
        "S13-S18: ordinary deletion drops delta to at most 2 and stays in F3; 3-core process ends empty; suppression forbidden and also not CE-preserving; R-W leaves F3 under delta>=3 and is not used as an F3 reduction; R-D does not shrink; S9 does not shrink a CE. Any error? Any overclaim that the list of constructions is exhaustive?",
        "Section 0 last sentence: does it avoid claiming 2-connectedness? Helper first write is not the on-disk note. Audit the on-disk note.",
        "G2: T059-W1, W2, W3 recorded in the new note only, not a new proof, T-058 not rewritten? Optional W4-W8 accurate?",
        "Boundary B1-B5: any treated as a CE? Any treated as exercising V-minimality of a CE? Vacuity treated as a proof?",
        "Non-claims adequate? Not a proof a CE exists, that none exists, that every CE is 2-edge-connected, that no V-minimal CE in F3 has a D0-bridge, or that Corollary 2.2 is closed? Keep NOT CLOSED. Do not adopt Call 1 CLOSED. L42 wording loop STOPPED.",
        "Cite T-050 R1-R5, never unrepaired T-042 S10? T-042 S12 not cited as closing 2-edge-connectivity?",
        "approved_statement_wording only for any sentence you would PASS word for word. Otherwise null. Still CANDIDATE. Do not write verified_results. Do not lock or encode R-W, R-D, T-060 S1-S18, T-056 S1, T-056 S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2.",
    ],
    "do_not_signal_tracks": True,
    "do_not_rewrite": [
        str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
        str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
        str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
        str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
        str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
        str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
        str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
        str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
        str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md"),
        str(ws / "reports/FINAL_REPORT.md"),
        str(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py"),
    ],
    "spend_at_dispatch_sum_estimated_usd": spend,
    "hard_stop_usd": prev["payload"]["hard_stop_usd"],
    "l42_wording_loop": "STOPPED",
    "referee_retry_count_on_t060": 0,
    "max_referee_retries_before_dead_end": prev["payload"]["max_referee_retries_before_dead_end"],
    "do_not": [
        "Do not lock R-W, R-D, T-060 S1-S18, Choice (b), or anything else.",
        "Do not treat T-060 as forbidding a D0-bridge in F3, as Corollary 2.2, as 2-edge-connectivity of every CE, or as closing contraction-scope.",
        "Do not adopt Call 1 CLOSED. Keep NOT CLOSED.",
        "Do not rewrite T-056, T-058, T-059, or T-060. Write a new report only.",
        "Do not reopen L42 wording.",
        "Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1-R5.",
        "Do not encode any unlocked statement into any solver.",
        "Do not write verified_results. Do not claim originality.",
        "Do not signal Track PIDs.",
        "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
        "Do not run g420. Do not pass --allow-g420.",
        "Do not run the gold 7-check as if something were a CE.",
        "Local NetworkX only on cores 6-7, prlimit AS 900MB, if used. Do not modify T057_ref_rw_check.py, T058_theo_local_checks.py, T059_ref_local_checks.py, T059_ref_s7_induced.py, or T060_theo_local_checks.py.",
    ],
}
env["acceptance_criteria"] = [
    "Verdict PASS / OVERCLAIM_ONLY / GAP_REPAIRABLE / REJECT / FATAL_FLAW on the T-060 note, with blocking_issues if not PASS.",
    "T-042, T-050, T-052, T-054, T-055 report, T-056 note, T-057 report, T-058 note, T-059 report, T-060 note, W1 FINAL, Track 2 script sha unchanged. No Track signal. One opus call. No --emergency. No retry. No model switch.",
    "Receipt inbox/ORCH_T-061_receipt.json. Report reports/W2_REF_T-061_t060_f3_d0_bridge.md.",
    "Do not lock or encode R-W, R-D, T-060 S1-S18, T-056 S1, T-056 S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2. Do not write verified_results.",
    "Do not treat Choice (b) as a locked lemma. Do not treat it as forbidding the F3 bridge, as Corollary 2.2, or as closing contraction-scope. Keep NOT CLOSED.",
    "If EMPTY_CONTENT, do not retry, do not switch model; label any local check not opus-backed.",
]

assert env["api_budget_hint_usd"] == prev["api_budget_hint_usd"]
assert env["brain_policy"]["model"] == "claude-opus-5-5"
assert env["brain_policy"]["max_calls"] == 1
assert env["brain_policy"]["emergency"] is False
assert env["task_id"] == "T-061"
assert env["payload"]["note_sha256"] == h_t060note
assert env["payload"]["t058_sha256_must_remain"] == h_t058note
assert env["payload"]["t056_sha256_must_remain"] == h_t056note
assert str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md") in env["payload"]["do_not_rewrite"]
assert str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md") in env["payload"]["do_not_rewrite"]
assert str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md") in env["payload"]["do_not_rewrite"]
assert env["receipt_to"].endswith("ORCH_T-061_receipt.json")
assert env["standing"] is prev["standing"] or env["standing"] == prev["standing"]

outp = ws / "inbox/REFEREE_T-061.json"
assert not outp.exists()
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
for h in haz:
    assert h not in s, h
assert ".env.secret" not in s or "secret_rule" in s
tmp = ws / "inbox/REFEREE_T-061.json.tmp"
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
print("env", esh)

w["tasks"]["T-061"] = {
    "status": "DISPATCHED",
    "to": "REFEREE",
    "envelope": str(outp),
    "envelope_sha256": esh,
    "allow_external_brain": True,
    "brain_required": True,
    "model": "claude-opus-5-5",
    "reasoning_effort": "high",
    "max_calls": 1,
    "api_budget_hint_usd": prev["api_budget_hint_usd"],
    "dispatched_cst": now_cst,
    "report": str(ws / "reports/W2_REF_T-061_t060_f3_d0_bridge.md"),
    "receipt": str(ws / "inbox/ORCH_T-061_receipt.json"),
    "do_not_lock_or_encode": True,
    "do_not_rewrite_t056": True,
    "do_not_rewrite_t058": True,
    "do_not_rewrite_t059": True,
    "do_not_rewrite_t060": True,
    "continues": "T-060",
    "l42_wording_loop": "STOPPED",
    "target_note_sha256": h_t060note,
    "referee_retry_count_on_t060": 0,
    "max_referee_retries_before_dead_end": prev["payload"]["max_referee_retries_before_dead_end"],
}
w["last_orch_dispatch_cst"] = now_cst
assert w["last_heartbeat_id"] == hb_keep
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T060-INGEST-T061",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t056": w["tasks"]["T-056"]["status"],
    "t057": "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED",
    "t058": "INGESTED_CANDIDATE_REFEREE_OVERCLAIM_ONLY_NOT_LOCKED",
    "t059": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "t060": "INGESTED_CANDIDATE_CHOICE_B_AWAITING_T061_NOT_LOCKED",
    "t061": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": (
        "Independently verified THEORIST T-060 Choice (b) CANDIDATE_RESULT. Did not lock or encode. "
        "Did not rewrite T-056, T-058, or T-060. Structure of a hypothetical bridged V-minimal CE in F3 does not forbid the bridge. "
        "Dispatched REFEREE T-061 claude-opus-5-5 high x1, zero-bias, max 1, no emergency, no retry, no model switch. "
        "Keep last_heartbeat_id as loaded. Mid-run gold_count is rejected SAT models, not CEs. Local reruns are not a proof. "
        "HB-026 spend display corrected: authoritative SUM estimated_usd."
    ),
}
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
for h in haz:
    assert h not in ss, h
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, nled, esh)
print("state", sha(src))
print("ckpt", ckpt)
print("hb_keep", hb_keep)
