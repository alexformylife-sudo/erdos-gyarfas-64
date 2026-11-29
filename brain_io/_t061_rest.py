
known = json.loads((ws / "brain_io/T061_known_hashes.json").read_text())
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
h_t057rws = files["t057rws"]["sha256"]
h_t058note = files["t058note"]["sha256"]
h_t058rec = files["t058rec"]["sha256"]
h_t058env = files["t058env"]["sha256"]
h_t058loc = files["t058loc"]["sha256"]
h_w1 = files["w1"]["sha256"]
h_t2 = files["t2"]["sha256"]
h_t059rep = files["t059rep"]["sha256"]
h_t059rec = files["t059rec"]["sha256"]
h_t059env = files["t059env"]["sha256"]
h_t059opus = files["t059opus"]["sha256"]
h_t059loc = files["t059loc"]["sha256"]
h_t059s7 = files["t059s7"]["sha256"]
h_t060note = files["t060note"]["sha256"]
h_t060rec = files["t060rec"]["sha256"]
h_t060env = files["t060env"]["sha256"]
h_t060gpt = files["t060gpt"]["sha256"]
h_t060sys = files["t060sys"]["sha256"]
h_t060prompt = files["t060prompt"]["sha256"]
h_t060loc = files["t060loc"]["sha256"]
h_t060locout = files["t060locout"]["sha256"]

assert h_t042.startswith("55051f23")
assert h_t050.startswith("8cf64179")
assert h_t052.startswith("abefa325")
assert h_t054.startswith("89b6703c")
assert h_t055rep.startswith("f0039b7b")
assert h_t056note.startswith("936daa12")
assert h_t057rep.startswith("a95274d3")
assert h_t058note.startswith("bb74e28d")
assert h_w1.startswith("97c0e8cf")
assert h_t2.startswith("37140090")
assert h_t059rep.startswith("6b1225d5")
assert h_t059rec.startswith("dbab54fc")
assert h_t059env.startswith("4c6d190c")
assert h_t060note.startswith("eb4305aa")
assert h_t060rec.startswith("c2ebaccd")
assert h_t060env.startswith("0332df78")
assert h_t060gpt.startswith("9144bed9")

assert not (ws / "reports/FINAL_REPORT_W2.md").exists()
assert (ws / "inbox/THEORIST_T-060.json").exists()
assert (ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md").exists()
assert (ws / "inbox/ORCH_T-060_receipt.json").exists()
assert not (ws / "inbox/REFEREE_T-061.json").exists()
assert not (ws / "reports/W2_REF_T-061_t060_f3_d0_bridge.md").exists()
assert not (ws / "inbox/ORCH_T-061_receipt.json").exists()

rec = json.loads((ws / "inbox/ORCH_T-060_receipt.json").read_text())
note = (ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md").read_text()
gpt = (ws / "brain_io/T060_gpt62sol_high_out.md").read_text()
locout = (ws / "brain_io/T060_theo_local_out.txt").read_text()
assert rec["task_id"] == "T-060"
assert rec["claim_level"] == "CANDIDATE_RESULT"
assert rec["payload"]["note_sha256"] == h_t060note
assert rec["payload"]["envelope_sha256"] == h_t060env
assert rec["payload"]["choice"] == "b"
assert rec["payload"]["choice_a_taken"] is False
assert rec["payload"]["choice_c_taken"] is False
g1 = rec["payload"]["g1"]
assert g1["does_not_forbid_bridge"] is True
assert g1["rw_used_as_f3_reduction"] is False
assert g1["rd_treated_as_forbidding"] is False
assert g1["is_corollary_22"] is False
assert g1["is_2_edge_connectivity_of_every_ce"] is False
assert g1["closes_contraction_scope"] is False
assert rec["payload"]["g2"]["t058_rewritten"] is False
assert rec["payload"]["g2"]["wording_recording_is_new_proof"] is False
assert rec["payload"]["locked"] is False
assert rec["payload"]["encoded"] is False
eu = rec["external_api_usage"]
assert eu["model_used"] == "gpt-6.2-sol"
assert eu["calls_made"] == 1
assert eu["empty_content"] is False
assert eu["emergency"] is False
assert eu["retried"] is False
assert eu["model_switched"] is False
assert abs(float(eu["est_usd_this_msg"]) - 0.34931) < 1e-9
assert "CHOICE_B" in gpt
i = gpt.find("</think>")
assert i >= 0
assert gpt[i:].lstrip().startswith("</think>")
ans = gpt[i + len("</think>"):].lstrip()
assert ans.startswith("CHOICE_B")
assert locout.strip().endswith("ALL_LOCAL True") or "ALL_LOCAL True" in locout
assert "N_OK 37" in locout
assert "N_FAIL 0" in locout

nls = note.splitlines()
assert "Choice **(b)**" in nls[12]
assert "does **not** forbid the bridge" in nls[12]
assert "any edge contraction" in nls[34]
assert "S7 does not prove 2-edge-connectivity or 2-connectedness" in nls[34]
assert "S1 proves that every CE in" in nls[34]
assert "**S1. Cubicity.**" in note
assert "**S6. Equal sides" in note
assert "**S7. Unique bridge" in note
assert "**S9. A smaller cubic copy-and-glue" in note
assert "R-W leaves" in note
assert "NOT CLOSED" in note
assert "Call 1 CLOSED" in note
assert "T059-W1." in note
assert "T059-W2." in note
assert "T059-W3." in note

for pth in [
    "proofs/W2_THEO_T-060_f3_d0_bridge.md",
    "inbox/ORCH_T-060_receipt.json",
    "inbox/THEORIST_T-060.json",
    "proofs/W2_THEO_T-056_hereditary_3core.md",
    "proofs/W2_THEO_T-058_rw_f0_f3.md",
    "reports/W2_REF_T-059_t058_rw_f0_f3.md",
]:
    t = (ws / pth).read_text()
    assert bad not in t
    for h in haz:
        assert h not in t, (pth, h)

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
ckpt = ws / "checkpoints" / ("research_state_pre_T061_write_" + time.strftime("%Y%m%d_%H%M%S") + ".json")
ckpt.write_text(raw)
d = json.loads(raw)
w = d["window2"]
hb_keep = w["last_heartbeat_id"]
assert str(hb_keep).startswith("W2-HB-")
assert w["tasks"]["T-056"]["status"] == "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_T058_CHOICE_I_T059_OVERCLAIM_ONLY"
assert w["tasks"]["T-057"]["status"] == "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED"
assert w["tasks"]["T-058"]["status"] == "INGESTED_CANDIDATE_REFEREE_OVERCLAIM_ONLY_NOT_LOCKED"
assert w["tasks"]["T-059"]["status"] == "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED"
assert w["tasks"]["T-060"]["status"] == "DISPATCHED"
assert w["tasks"]["T-060"]["envelope_sha256"] == h_t060env
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"

w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)
d["dual_budget"]["authoritative_spend_usd_sum_estimated"] = spend

orch_read = (
    "NOT AUTHORITY. Do not rubber-stamp. "
    "THEORIST T-060 CHOICE_B / CANDIDATE_RESULT. Not locked. Not encoded. Not verified_results. "
    "ORCH independently confirmed: note sha eb4305aa; receipt sha c2ebaccd; envelope sha 0332df78 unchanged; "
    "T-056 sha 936daa12 unchanged; T-058 sha bb74e28d unchanged; T-059 report sha 6b1225d5 unchanged; "
    "W1 FINAL and Track 2 script unchanged. One gpt-6.2-sol high OK estimated_usd 0.34931, not EMPTY, no emergency, no retry, no model switch. "
    "Ledger SUM estimated_usd 16.06314 / 32 lines. Answer first line CHOICE_B after discarded think block. "
    "Choice (b) only. Does not forbid a D0-bridge of a V-minimal CE in F3. (a) not taken. (c) not taken. "
    "Candidate structure if a V-minimal CE in F3 has a D0-bridge: G cubic; G connected via T-050 R1-R5 (degree step delta(C)>=3, never unrepaired T-042 S10) or T-056 S1 still CANDIDATE; "
    "every D0-bridge of every cubic graph has deg_H(u)=2 and other degrees 3, so 2|E(H)|=3a-1, a and b odd, a,b>=5; "
    "R-D of a cubic side stays cubic/F3, order 2a, does not forbid; V-minimality forces a=b odd and n=a+b=2a equiv 2 mod 4; "
    "unique D0-bridge; H-u and G[B]-v connected; both sides empty 3-core / 2-degenerate by ordinary deletion under the degree list, agrees with T-056 S2 still CANDIDATE. "
    "S9 two copies of H-u plus two fresh edges, either pairing, order n-2, cubic, in F3; if G is a V-minimal CE then that graph is not a CE, so some paths satisfy r+s+2=2^k. Further structure, not a shrinking CE, does not forbid. "
    "Ordinary deletion stays in F3 and drops delta to at most 2. Suppression forbidden. R-W leaves F3, not used as an F3 reduction. "
    "Not Corollary 2.2. Not 2-edge-connectivity of every CE. NOT CLOSED kept. Call 1 CLOSED not adopted. "
    "G2: T059-W1, W2, W3 recorded in the new note only, plus optional W4-W8. Not a new proof. T-058 not rewritten. T-056 not rewritten. "
    "ORCH reran T060_theo_local_checks.py ALL_LOCAL True 37/0, T058 23/0, T059 228/0, T057 ALL_RW 24/0, T059 s7 induced n=11 R-W iso to G[B] True, on cores 6-7 AS 900MB. "
    "Not a proof. No tested graph is a CE. Gold not run. Do not lock. Do not encode. Do not self-promote."
)

w["tasks"]["T-060"].update({
    "status": "INGESTED_CANDIDATE_CHOICE_B_AWAITING_T061_NOT_LOCKED",
    "orch_confirm_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-060_receipt.json"),
    "receipt_sha256": h_t060rec,
    "note": str(ws / "proofs/W2_THEO_T-060_f3_d0_bridge.md"),
    "note_sha256": h_t060note,
    "note_sha256_helper_first_write": "e7ac52c5adf74e0fd5edc90adb035b17c1e625163fd5c89fa23b32c4c2ce0bd5",
    "gpt_out_sha256": h_t060gpt,
    "system_sha256": h_t060sys,
    "prompt_sha256": h_t060prompt,
    "local_script_sha256": h_t060loc,
    "local_out_sha256": h_t060locout,
    "brain": "one gpt-6.2-sol high OK, 154.97s, $0.34931, prompt 4243 completion 7672, not EMPTY, not retried, no emergency, no model switch. Timestamp 2026-11-29T10:42:19.538939+00:00 (18:42:19 CST).",
    "verdict_theorist": "CHOICE_B / G1_CANDIDATE_STRUCTURE_DOES_NOT_FORBID / G2_W1_W3_RECORDED",
    "choice": "b",
    "choice_a_taken": False,
    "choice_c_taken": False,
    "does_not_forbid_bridge": True,
    "locked": False,
    "encoded": False,
    "promoted": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "t056_rewritten": False,
    "t058_rewritten": False,
    "t059_rewritten": False,
    "t060_rewritten": False,
    "local_rerun_by_orch": "taskset -c 6-7 prlimit AS 900MB: T060_theo_local_checks.py ALL_LOCAL True 37/0; T058_theo_local_checks.py 23/0; T059_ref_local_checks.py 228/0; T057_ref_rw_check.py ALL_RW 24/0; T059_ref_s7_induced.py R-W iso to G[B] True on n=11 non-CE. Not a proof. No tested graph is a CE. Gold not run. Not gpt-backed as a proof.",
    "requires_gate": ["REFEREE"],
    "referee_retry_count_on_t060": 0,
    "max_referee_retries_before_dead_end": 2,
})

w["l42_candidate"]["t060"] = (
    "THEORIST T-060 Choice (b) still CANDIDATE_RESULT. Awaiting REFEREE T-061. Not locked. Not encoded. Not verified_results. "
    "If a V-minimal CE in F3 has a D0-bridge, then as a candidate: G cubic; connected; sides equal odd order, n=2a equiv 2 mod 4; unique D0-bridge; H-u and G[B]-v connected; both sides empty 3-core / 2-degenerate. "
    "R-D stays in F3 and does not forbid. S9 copy-and-glue of H-u is further structure of order n-2, not a shrinking CE, does not forbid. "
    "R-W leaves F3, not used as an F3 reduction. Not Corollary 2.2. Not 2-edge-connectivity of every CE. Does not close contraction-scope. "
    "T059-W1/W2/W3 recorded in the new note only. T-056 and T-058 not rewritten. NOT CLOSED kept. Call 1 CLOSED not adopted."
)
w["l42_candidate"]["status"] = "CANDIDATE_RESULT"
w["l42_candidate"]["not_locked"] = True
w["l42_candidate"]["not_encoded"] = True
w["l42_candidate"]["contraction_scope"] = "NOT CLOSED"
w["l42_candidate"]["call1_closed_adopted"] = False
w["l42_candidate"]["do_not_encode"] = (
    "Do not encode S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, R-W, R-D, "
    "F3 cubic-restricted reading, T-058 Choice (i), T-059 OVERCLAIM_ONLY, T-060 Choice (b), T-060 S1-S18, "
    "Lemma 2.1, Corollary 2.2, Theorem  ind3". # PLACEHOLDER
)
