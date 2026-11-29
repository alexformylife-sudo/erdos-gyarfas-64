import json, os, time, hashlib
from pathlib import Path

ws = Path("/workspace/erdos64_workspace")
now_cst = time.strftime("%Y-%m-%d %H:%M:%S CST")
now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
bad = "in" + "dents"
haz = [" ind0", " ind2", " ind3", " ind4", " ind6", " ind8"]

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

spend = 0.0
nled = 0
for line in open(ws / "api_cost_ledger.jsonl"):
    if line.strip():
        nled += 1
        spend += float(json.loads(line).get("estimated_usd") or 0)

known = json.loads((ws / "brain_io/T060_known_hashes.json").read_text())
files = known["files"]
for k, spec in files.items():
    assert sha(ws / spec["path"]) == spec["sha256"], k
assert abs(spend - float(known["spend_expected"])) < 1e-9, spend
assert nled == int(known["nled_expected"]), nled

h_t042 = files["t042"]["sha256"]
h_t050 = files["t050"]["sha256"]
h_t052 = files["t052"]["sha256"]
h_t054 = files["t054"]["sha256"]
h_t055rep = files["t055rep"]["sha256"]
h_t056note = files["t056note"]["sha256"]
h_t057rep = files["t057rep"]["sha256"]
h_t058note = files["t058note"]["sha256"]
h_t058rec = files["t058rec"]["sha256"]
h_t058env = files["t058env"]["sha256"]
h_w1 = files["w1"]["sha256"]
h_t2 = files["t2"]["sha256"]
h_t059rep = files["t059rep"]["sha256"]
h_t059rec = files["t059rec"]["sha256"]
h_t059env = files["t059env"]["sha256"]
h_t059opus = files["t059opus"]["sha256"]
h_t059loc = files["t059loc"]["sha256"]
h_t059s7 = files["t059s7"]["sha256"]

assert h_t042.startswith("55051f23")
assert h_t050.startswith("8cf64179")
assert h_t052.startswith("abefa325")
assert h_t054.startswith("89b6703c")
assert h_t055rep.startswith("f0039b7b")
assert h_t056note.startswith("936daa12")
assert h_t057rep.startswith("a95274d3")
assert h_t058note.startswith("bb74e28d")
assert h_t058env.startswith("28cdd3fa")
assert h_w1.startswith("97c0e8cf")
assert h_t2.startswith("37140090")
assert h_t059rep.startswith("6b1225d5")
assert h_t059rec.startswith("dbab54fc")
assert h_t059env.startswith("4c6d190c")
assert h_t059opus.startswith("e7303da1")

assert not (ws / "reports/FINAL_REPORT_W2.md").exists()
assert not (ws / "inbox/THEORIST_T-060.json").exists()
assert not (ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md").exists()
assert not (ws / "inbox/ORCH_T-060_receipt.json").exists()

rec = json.loads((ws / "inbox/ORCH_T-059_receipt.json").read_text())
rep = (ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md").read_text()
note = (ws / "proofs/W2_THEO_T-058_rw_f0_f3.md").read_text()
opus = (ws / "brain_io/T059_opus_high_out.md").read_text()
assert rec["task_id"] == "T-059"
assert rec["claim_level"] == "CANDIDATE_RESULT"
assert rec["payload"]["verdict"] == "OVERCLAIM_ONLY"
assert rec["payload"]["claim_level"] == "CANDIDATE_RESULT"
assert rec["payload"]["target_sha256"] == h_t058note
assert rec["payload"]["report_sha256"] == h_t059rep
assert rec["payload"]["choice_i_locked_lemma"] is False
assert rec["payload"]["r_w_locked"] is False
assert rec["payload"]["r_w_encoded"] is False
assert rec["payload"]["r_d_locked"] is False
assert rec["payload"]["verified_results_written"] is False
assert rec["payload"]["t056_rewritten"] is False
assert rec["payload"]["t058_rewritten"] is False
assert rec["payload"]["not_closed"] is True
assert rec["payload"]["call1_closed_adopted"] is False
assert rec["payload"]["r_d_forbids_d0_bridge"] is False
assert rec["payload"]["r_w_leaves_F3_under_delta_ge_3"] is True
assert rec["payload"]["t056_s1_s2_still_do_not_themselves_forbid"] is True
assert rec["payload"]["t056_s1_s2_still_do_not_forbid_in_F3"] is True
assert rec["external_api_usage"]["model"] == "claude-opus-5-5"
assert rec["external_api_usage"]["calls"] == 1
assert rec["external_api_usage"]["empty_content"] is False
assert rec["external_api_usage"]["emergency"] is False
assert rec["external_api_usage"]["retried"] is False
assert rec["external_api_usage"]["model_switched"] is False
assert abs(float(rec["external_api_usage"]["estimated_usd"]) - 1.63717) < 1e-9
assert opus.splitlines()[0].strip().startswith("# Verdict: GAP_REPAIRABLE")
assert "OVERCLAIM_ONLY" in rep
assert "NOT CLOSED" in note
assert sha(ws / "brain_io/T059_opus_high_out.md") == h_t059opus

nls = note.splitlines()
assert "contraction of any edge of" in nls[34]
assert "as in T-054 and T-056" in nls[34]
assert "It is not an induced subgraph of" in nls[60]
assert "No break attempt succeeded against the" in nls[86]
t054 = (ws / "proofs/W2_THEO_T-054_bridge_from_AB.md").read_text().splitlines()
t056 = (ws / "proofs/W2_THEO_T-056_hereditary_3core.md").read_text().splitlines()
assert "any edge contraction" in t054[21]
assert "any edge contraction" in t056[25]

for pth in [
    "reports/W2_REF_T-059_t058_rw_f0_f3.md",
    "inbox/ORCH_T-059_receipt.json",
    "inbox/REFEREE_T-059.json",
    "proofs/W2_THEO_T-058_rw_f0_f3.md",
]:
    t = (ws / pth).read_text()
    for h in haz:
        assert h not in t, (pth, h)

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
ckpt = ws / "checkpoints" / ("research_state_pre_T060_" + time.strftime("%Y%m%d_%H%M%S") + ".json")
ckpt.write_text(raw)
d = json.loads(raw)
w = d["window2"]
hb_keep = w["last_heartbeat_id"]
assert str(hb_keep).startswith("W2-HB-")
assert w["tasks"]["T-056"]["status"] == "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_T058_CHOICE_I_AWAITING_T059"
assert w["tasks"]["T-057"]["status"] == "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED"
assert w["tasks"]["T-058"]["status"] == "INGESTED_CANDIDATE_CHOICE_I_AWAITING_T059"
assert w["tasks"]["T-059"]["status"] == "DISPATCHED"
assert w["tasks"]["T-059"]["envelope_sha256"] == h_t059env
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"

w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)
d["dual_budget"]["authoritative_spend_usd_sum_estimated"] = spend

orch_read = (
    "NOT AUTHORITY. Do not rubber-stamp. "
    "REFEREE T-059 OVERCLAIM_ONLY / CANDIDATE_RESULT on T-058 Choice (i). Not locked. Not encoded. Not verified_results. "
    "ORCH independently confirmed: T-058 note sha bb74e28d unchanged; T-056 sha 936daa12 unchanged; "
    "T-059 report sha 6b1225d5; receipt sha dbab54fc; one claude-opus-5-5 high OK estimated_usd 1.63717, not EMPTY, no emergency, no retry, no model switch. "
    "Ledger SUM estimated_usd 15.71383 / 31 lines. "
    "S1 through S5 SOUND as candidate only: as a candidate, no V-minimal CE in F0 has a D0-bridge. "
    "Not every CE. Not existence. Not the conjecture. Not Corollary 2.2. Not 2-edge-connectivity of every CE. Does not close contraction-scope. "
    "R-D does not forbid the bridge. R-W leaves F3 under delta>=3. T-056 S1 and S2 still do not themselves forbid, including in F3. T-056 not rewritten. "
    "T059-W1 MINOR: T-058 line 35 says contraction of any edge of G as in T-054 and T-056, but T-054 L22 and T-056 L26 forbid any edge contraction. "
    "S7 and S10 already do not declare the auxiliary contraction of the new R-D edge forbidden, and keep NOT CLOSED. Not a silent close. "
    "T059-W2 MINOR: S7 line 61 'It is not an induced subgraph of G' is false in general. ORCH reran T059_ref_s7_induced.py: n=11 non-CE, R-W iso to induced G[B] True. "
    "T059-W3 MINOR: line 87 overstates non-CE tests. Line 73 already says none is a CE and none exercises V-minimality. "
    "T059-W4 through W8 optional MINOR. Opus GAP_REPAIRABLE not adopted as blocking. "
    "ORCH reran T059_ref_local_checks.py ALL_LOCAL True N_OK 228 N_FAIL 0, T058_theo_local_checks.py ALL_LOCAL True 23/0, on cores 6-7 AS 900MB. Not a proof. No tested graph is a CE. Gold not run. "
    "Approved T-059 sentences still CANDIDATE. Do not lock. Do not encode. Do not self-promote. NOT CLOSED kept. Call 1 CLOSED not adopted."
)

w["tasks"]["T-056"]["status"] = "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_T058_CHOICE_I_T059_OVERCLAIM_ONLY"
w["tasks"]["T-056"]["t056_unchanged"] = True
w["tasks"]["T-056"]["locked"] = False
w["tasks"]["T-056"]["encoded"] = False

w["tasks"]["T-058"].update({
    "status": "INGESTED_CANDIDATE_REFEREE_OVERCLAIM_ONLY_NOT_LOCKED",
    "t059_verdict": "OVERCLAIM_ONLY",
    "t059_claim_level": "CANDIDATE_RESULT",
    "locked": False,
    "encoded": False,
    "promoted": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "t058_rewritten": False,
    "t056_unchanged": True,
})

w["tasks"]["T-059"].update({
    "status": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "orch_confirm_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-059_receipt.json"),
    "receipt_sha256": h_t059rec,
    "report": str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
    "report_sha256": h_t059rep,
    "opus_out_sha256": h_t059opus,
    "system_sha256": files["t059sys"]["sha256"],
    "prompt_sha256": files["t059prompt"]["sha256"],
    "target_note_sha256": h_t058note,
    "brain": "one claude-opus-5-5 high OK, 266.82s, $1.63717, prompt 65397 completion 24580, not EMPTY, not retried, no emergency, no model switch. Timestamp 2026-11-29T10:22:32.340821+00:00 (18:22:32 CST).",
    "verdict": "OVERCLAIM_ONLY",
    "opus_verdict_not_adopted_as_blocking": "GAP_REPAIRABLE",
    "claim_level": "CANDIDATE_RESULT",
    "s1_through_s5": "SOUND as candidate; V-minimal CEs in F0 only",
    "t059_w1_w2_w3": "MINOR wording only; T-058 not rewritten",
    "t059_w4_w8": "optional MINOR",
    "approved_statement_wording_still_candidate": True,
    "local_rerun_by_orch": "taskset -c 6-7 prlimit AS 900MB: T059_ref_local_checks.py ALL_LOCAL True 228/0; T059_ref_s7_induced.py R-W iso to G[B] True on n=11 non-CE; T058_theo_local_checks.py ALL_LOCAL True 23/0. Not a proof. No tested graph is a CE. Gold not run. Not opus-backed.",
    "locked": False,
    "encoded": False,
    "promoted": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "t056_rewritten": False,
    "t058_rewritten": False,
    "g420_run": False,
    "track_pid_signaled": False,
    "orch_read": orch_read,
})

w["l42_candidate"]["t059"] = (
    "REFEREE T-059 OVERCLAIM_ONLY / CANDIDATE_RESULT on T-058 Choice (i). Not locked. Not encoded. Not verified_results. "
    "S1-S5 SOUND as candidate: no V-minimal CE in F0 has a D0-bridge. Not every CE, not existence, not the conjecture, not Corollary 2.2, "
    "not 2-edge-connectivity of every CE, does not close contraction-scope. R-D does not forbid. R-W leaves F3 under delta>=3. "
    "T-056 S1/S2 still do not themselves forbid, including in F3. T-056 and T-058 not rewritten. "
    "T059-W1/W2/W3 MINOR wording. Opus GAP_REPAIRABLE not adopted as blocking. NOT CLOSED kept. Call 1 CLOSED not adopted."
)
w["l42_candidate"]["t058"] = (
    "THEORIST T-058 Choice (i) still CANDIDATE_RESULT. REFEREE T-059 OVERCLAIM_ONLY. Not locked. Not encoded. Not verified_results. "
    "R-W candidate in F0: if a<=b then W is a CE in F0 of order 2a-1 < a+b <= n, so no V-minimal CE in F0 has a D0-bridge. "
    "Not every CE. Not that a CE exists. Not the conjecture. Not Corollary 2.2. Not 2-edge-connectivity of every CE. Does not close contraction-scope. "
    "R-D forces a=b and n=a+b=2a for a hypothetical bridged V-minimal CE in F0; does not forbid the bridge. "
    "R-W always leaves F3 under delta>=3. Remaining ordinary-deletion obstruction restricted to classes where R-W need not lie in F, and to F3. "
    "F0 reading of T-056 status withdrawn in T-058 note only. T-056 not rewritten. S1/S2 still do not themselves forbid, including in F3. "
    "G2: Part 1 does not apply to the cubic class; Part 1 does apply when F=F3. (A) applies when F=F3, not to the cubic class. "
    "T059-W1/W2/W3 MINOR recorded for a later new note only. T-058 file not rewritten. NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop STOPPED."
)
w["l42_candidate"]["status"] = "CANDIDATE_RESULT"
w["l42_candidate"]["not_locked"] = True
w["l42_candidate"]["not_encoded"] = True
w["l42_candidate"]["contraction_scope"] = "NOT CLOSED"
w["l42_candidate"]["call1_closed_adopted"] = False
w["l42_candidate"]["do_not_encode"] = (
    "Do not encode S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, R-W, R-D, "
    "F3 cubic-restricted reading, T-058 Choice (i), T-059 OVERCLAIM_ONLY, Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1-PC4, or C1-C4 into any solver."
)

prev = json.loads((ws / "inbox/THEORIST_T-058.json").read_text())
assert prev["standing"]
assert prev["user_authorization"]

env = {
    "protocol_version": "2.0",
    "msg_id": "W2R12-THEO-T-060",
    "round": 12,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "THEORIST",
    "task_id": "T-060",
    "continues": "T-059",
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
            "New structural question after REFEREE T-059 OVERCLAIM_ONLY on T-058 Choice (i). "
            "Not a rewrite of T-056 or T-058. Not an L42 wording repair. Not a restatement of T-054/T-055. "
            "If EMPTY_CONTENT, do not retry and do not switch model; write a local note clearly labeled as not gpt-backed."
        ),
    },
    "timeout_min": 45,
    "requires_gate": ["REFEREE"],
    "user_authorization": prev["user_authorization"],
    "summary": (
        "REFEREE T-059 OVERCLAIM_ONLY on T-058 Choice (i). S1-S5 SOUND as candidate in F0 only. R-W leaves F3, so it does not forbid a D0-bridge of a V-minimal CE in F3. "
        "R-D of a cubic side stays cubic/F3 and does not forbid. T-056 S1 and S2 hold of V-minimal cubic CEs via F3 and still do not themselves forbid. "
        "Write a NEW note that either finds a reduction that stays in F3, or derives further necessary structure of a hypothetical bridged V-minimal CE in F3, "
        "or states precisely why F3 remains an obstruction. Also record T059-W1 through T059-W3 as wording qualifiers in the NEW note only. "
        "Do not lock. Do not encode. Do not rewrite T-056 or T-058."
    ),
    "payload": {
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
            str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
            str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
            str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
            str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
            str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
            str(ws / "reports/FINAL_REPORT.md"),
            str(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py"),
        ],
        "t042_sha256_must_remain": h_t042,
        "t050_sha256_must_remain": h_t050,
        "t052_sha256_must_remain": h_t052,
        "t054_sha256_must_remain": h_t054,
        "t055_report_sha256_must_remain": h_t055rep,
        "t056_sha256_must_remain": h_t056note,
        "t057_report_sha256_must_remain": h_t057rep,
        "t058_sha256_must_remain": h_t058note,
        "t059_report_sha256_must_remain": h_t059rep,
        "w1_sha256_must_remain": h_w1,
        "t2_sha256_must_remain": h_t2,
        "docs": {
            "A_t059_report": str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
            "A_sha256": h_t059rep,
            "A_receipt": str(ws / "inbox/ORCH_T-059_receipt.json"),
            "A_receipt_sha256": h_t059rec,
            "B_t058_note": str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
            "B_sha256": h_t058note,
            "C_t056_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
            "C_sha256": h_t056note,
            "C_cite": "Section 0, S1, S2, and the cubic-restricted sentence only as already corrected in T-058 G2. Do not rewrite T-056.",
            "D_t050": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            "D_cite": "D0-D3, R1-R5, R15. Never unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity.",
        },
        "opus_file_not_authority": str(ws / "brain_io/T059_opus_high_out.md"),
        "t058_gpt_file_not_authority": str(ws / "brain_io/T058_gpt62sol_high_out.md"),
        "t057_opus_file_not_authority": str(ws / "brain_io/T057_opus_high_out.md"),
        "new_note": str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md"),
        "referee_retry_count_on_t058": 0,
        "t059_was_not_reject": True,
        "max_referee_retries_before_dead_end": 2,
        "naming": (
            "F0 = all finite simple undirected graphs. F3 = graphs of maximum degree at most 3. "
            "The cubic class = 3-regular graphs, which is not hereditary and not weakly closed. "
            "CEs in F3 with delta>=3 are exactly the cubic CEs. V-minimality in F3 = minimum order among cubic CEs. "
            "R-W = two disjoint copies of H=G[A] with the two copies of u identified to w. R-W leaves F3 under delta(G)>=3. "
            "R-D = two copies of H plus a new edge between the copies of u. R-D of a cubic side stays cubic and in F3. "
            "T-058 S1-S10 are that note's own steps, not T-056 S1/S2. T-056 S8 is cycle-cannot-use-the-bridge, not T-055 S8."
        ),
        "g1_question": (
            "Line-check yourself. Do not rubber-stamp REFEREE or the T-058 note. "
            "Remaining obstruction after T-058 Choice (i), still CANDIDATE: R-W does not stay in F3, so it does not forbid a D0-bridge of a V-minimal CE in F3. "
            "R-D of a cubic side stays cubic/F3; for a hypothetical bridged V-minimal CE it only forces a=b and n=a+b=2a, and V-minimality does not fire. "
            "T-056 S1 and S2 apply when F=F3 (T-058 G2 / T-059 G2.1) and still do not themselves forbid a D0-bridge, including in F3. "
            "Both sides of such a bridge are 2-degenerate / have empty 3-core, as T-056 S2, still candidate. G is cubic if it is a CE in F3 with delta>=3. "
            "Write exactly one of the following in the NEW note, as CANDIDATE_RESULT only: "
            "(a) a construction that stays in F3, uses only permitted steps, and yields a strictly smaller CE in F3 if a V-minimal CE in F3 has a D0-bridge, "
            "with a complete written argument and an explicit statement of what it does not prove; "
            "or (b) further necessary structure of a hypothetical bridged V-minimal CE in F3 that is actually forced by the written hypotheses, "
            "without claiming that it forbids the bridge unless the written steps do forbid it; "
            "or (c) a precise obstruction: why every attempted F3-staying reduction you checked fails, and why the F3 D0-bridge question remains open. "
            "Do not use R-W as an F3 reduction. Do not treat R-D as forbidding the bridge. "
            "Do not use (A), T-055-S7, T-055-S8, T-056 S1, T-056 S2, the 3-core process, contraction of an edge of G, suppression adding an edge, "
            "Lemma 2.1, Corollary 2.2, unrepaired T-042 S10, or T-042 S12, unless you explicitly show the step is permitted and still keep NOT CLOSED. "
            "If you use T-056 S1 or S2, cite them as still CANDIDATE and do not claim they forbid the bridge. "
            "Do not lock anything. Do not encode anything. Do not claim a CE exists. Do not claim the conjecture. "
            "Do not claim Corollary 2.2. Do not claim 2-edge-connectivity of every CE. Do not close contraction-scope. Do not adopt Call 1 CLOSED. "
            "Local non-CE NetworkX checks do not exercise V-minimality of a CE and are not a proof. No tested graph is a CE."
        ),
        "g2_question": (
            "Record T059-W1, T059-W2, and T059-W3 as wording qualifiers in the NEW note only. Do not rewrite T-058. This is not a new proof. "
            "W1: T-054 line 22 and T-056 line 26 forbid any edge contraction, including suppressing a degree-2 vertex by adding an edge. "
            "T-058 line 35 writes contraction of any edge of G and says this is as in T-054 and T-056. "
            "S7 and S10 already do not declare the auxiliary contraction of the new R-D edge, which is not an edge of G, to be the forbidden contraction, and they keep NOT CLOSED. "
            "State that Choice (i) reads the T-054/T-056 ban as not covering copy-identification. Keep NOT CLOSED. "
            "W2: T-058 S7 line 61 'It is not an induced subgraph of G' is false in general. "
            "Local non-CE n=11, brain_io/T059_ref_s7_induced.py, R-W of the K4 side is isomorphic to an induced subgraph of G. Prefer: not in general an induced subgraph of G, "
            "or the construction is not the operation of taking an induced subgraph of G. "
            "W3: T-058 line 87 'No break attempt succeeded against the F0 mathematical claim' overstates. No tested graph is a CE, so none tested V-minimality of a CE. "
            "Prefer: none of these non-CE inputs tested the F0 claim. "
            "T059-W4 through T059-W8 are optional. Do not reopen the L42 wording loop. Do not rewrite T-052."
        ),
        "approved_still_candidate_do_not_reword_in_t058": rec["payload"]["approved_statement_wording"],
        "do_not": [
            "Do not rewrite T-042, T-050, T-052, T-054, T-056, T-058, T-055 report, T-057 report, T-059 report, W1 FINAL, or the Track 2 script.",
            "Do not reopen L42 wording.",
            "Do not adopt Call 1 CLOSED. Keep NOT CLOSED.",
            "Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1-R5 when connectedness under strong closure is used.",
            "Do not treat S1, S2, T-055 S7, T-055 S8, (A), (B), R-W, R-D, or T-058 Choice (i) as Corollary 2.2 or as 2-edge-connectivity of every CE.",
            "Do not encode any of those, or Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1-PC4, C1-C4, or the F3 reading, into any solver.",
            "Do not write verified_results. Do not lock. Do not claim originality. SCOUT web check of R-W is not done.",
            "Do not signal Track PIDs.",
            "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
            "Do not run g420. Do not pass --allow-g420.",
            "Do not run the gold 7-check as if something were a CE. No tested graph is a CE unless that check says so, and it is not asked.",
            "Local NetworkX only on cores 6-7, prlimit AS 900MB, if used. Scripts brain_io/T057_ref_rw_check.py, brain_io/T058_theo_local_checks.py, brain_io/T059_ref_local_checks.py, and brain_io/T059_ref_s7_induced.py may be rerun, not modified.",
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "do_not_signal_tracks": True,
        "l42_wording_loop": "STOPPED",
    },
    "acceptance_criteria": [
        "NEW file proofs/W2_THEO_T-060_f3_d0_bridge.md only. T-042, T-050, T-052, T-054, T-056, T-058, T-055/T-057/T-059 reports, W1 FINAL, Track 2 script sha unchanged.",
        "G1: written (a), (b), or (c) on the F3 D0-bridge question, still CANDIDATE_RESULT. Must not use R-W as an F3 reduction. Must not treat R-D as forbidding the bridge.",
        "G2: T059-W1 through T059-W3 recorded in the new note only. T-058 not rewritten. Wording recording is not a new proof.",
        "Claim level at most CANDIDATE_RESULT. NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop stays STOPPED.",
        "One gpt-6.2-sol high call, or explicit EMPTY and local note labeled not gpt-backed. No --emergency. No model switch. No retry.",
        "Receipt inbox/ORCH_T-060_receipt.json. No Track signal. Nothing encoded. Requires REFEREE afterwards.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-060_receipt.json"),
}

assert env["api_budget_hint_usd"] == 8.0
assert env["brain_policy"]["model"] == "gpt-6.2-sol"
assert "F3" in env["payload"]["g1_question"]
assert "T059-W1" in env["payload"]["g2_question"]
assert str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md") in env["payload"]["do_not_rewrite"]
assert str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md") in env["payload"]["do_not_rewrite"]
assert "Track 3" in " ".join(env["payload"]["do_not"])

s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
for h in haz:
    assert h not in s, h
outp = ws / "inbox/THEORIST_T-060.json"
assert not outp.exists(), outp
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-060"] = {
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
    "new_note": str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md"),
    "do_not_lock_or_encode": True,
    "do_not_rewrite_t056": True,
    "do_not_rewrite_t058": True,
    "continues": "T-059",
    "l42_wording_loop": "STOPPED",
    "requires_gate": ["REFEREE"],
}
w["last_orch_dispatch_cst"] = now_cst
assert w["last_heartbeat_id"] == hb_keep
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T059-INGEST-T060",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t056": w["tasks"]["T-056"]["status"],
    "t057": "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED",
    "t058": "INGESTED_CANDIDATE_REFEREE_OVERCLAIM_ONLY_NOT_LOCKED",
    "t059": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "t060": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": (
        "Independently verified REFEREE T-059 OVERCLAIM_ONLY. Did not lock or encode Choice (i), R-W, or R-D. "
        "Did not rewrite T-056 or T-058. Opus GAP_REPAIRABLE not adopted as blocking. "
        "Dispatched THEORIST T-060 gpt-6.2-sol high x1 on the remaining F3 D0-bridge question plus T059-W1/W2/W3 new-note-only. "
        "Keep last_heartbeat_id as loaded. Mid-run gold_count is rejected SAT models, not CEs. Local reruns are not a proof."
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
