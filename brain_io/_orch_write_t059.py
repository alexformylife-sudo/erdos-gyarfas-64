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

known = json.loads((ws / "brain_io/T059_known_hashes.json").read_text())
files = known["files"]
for k, spec in files.items():
    assert sha(ws / spec["path"]) == spec["sha256"], k
spend_exp = float(known["spend_expected"])
nled_exp = int(known["nled_expected"])
assert abs(spend - spend_exp) < 1e-9, spend
assert nled == nled_exp, nled

h_t058note = files["t058note"]["sha256"]
h_t058rec = files["t058rec"]["sha256"]
h_t058env = files["t058env"]["sha256"]
h_t058gpt = files["t058gpt"]["sha256"]
h_t056note = files["t056note"]["sha256"]
h_t057rep = files["t057rep"]["sha256"]
h_t057rec = files["t057rec"]["sha256"]
h_t057env = files["t057env"]["sha256"]
h_t042 = files["t042"]["sha256"]
h_t042st = files["t042st"]["sha256"]
h_t050 = files["t050"]["sha256"]
h_t050st = files["t050st"]["sha256"]
h_t052 = files["t052"]["sha256"]
h_t054 = files["t054"]["sha256"]
h_t055r = files["t055rep"]["sha256"]
h_w1 = files["w1"]["sha256"]
h_t2 = files["t2"]["sha256"]
h_t058loc = files["t058loc"]["sha256"]
h_t058locout = files["t058locout"]["sha256"]
h_rws = files["t057rws"]["sha256"]

assert h_t058note.startswith("bb74e28d")
assert h_t058rec.startswith("a8e29ab8")
assert h_t058env.startswith("28cdd3fa")
assert h_t056note.startswith("936daa12")
assert h_t057rep.startswith("a95274d3")
assert h_t042.startswith("55051f23")
assert h_t050.startswith("8cf64179")
assert h_t052.startswith("abefa325")
assert h_t054.startswith("89b6703c")
assert h_t055r.startswith("f0039b7b")
assert h_w1.startswith("97c0e8cf")
assert h_t2.startswith("37140090")
assert not (ws / "reports/FINAL_REPORT_W2.md").exists()
assert not (ws / "inbox/REFEREE_T-059.json").exists()
assert not (ws / "inbox/ORCH_T-059_receipt.json").exists()
assert not (ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md").exists()

note = (ws / "proofs/W2_THEO_T-058_rw_f0_f3.md").read_text()
gpt = (ws / "brain_io/T058_gpt62sol_high_out.md").read_text()
rec = json.loads((ws / "inbox/ORCH_T-058_receipt.json").read_text())
assert gpt.splitlines()[0].strip() == "CHOICE_I"
assert rec["claim_level"] == "CANDIDATE_RESULT"
assert rec["payload"]["choice"] == "i"
assert rec["payload"]["note_sha256"] == h_t058note
assert rec["payload"]["t056_rewritten"] is False
assert "CANDIDATE_RESULT" in note
assert "Choice **(i)**" in note or "choice **(i)**" in note.lower() or "Choice **(i)**" in note
assert "NOT CLOSED" in note
assert "Call 1 CLOSED" in note
assert "does **not** rewrite" in note.lower() or "does not rewrite" in note.lower()
assert "no V-minimal CE" in note or "no V-minimal CE in" in note
assert "Part 1 does not apply when" in note
assert "Part 1 does apply when" in note
assert "F_3" in note or "mathcal{F}_3" in note

for pth in [
    "proofs/W2_THEO_T-058_rw_f0_f3.md",
    "inbox/ORCH_T-058_receipt.json",
    "inbox/THEORIST_T-058.json",
]:
    t = (ws / pth).read_text()
    for h in [" ind0", " ind2", " ind3", " ind4", " ind6", " ind8"]:
        assert h not in t, (pth, h)

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
ckpt = ws / "checkpoints" / ("research_state_pre_T059_" + time.strftime("%Y%m%d_%H%M%S") + ".json")
ckpt.write_text(raw)
d = json.loads(raw)
w = d["window2"]
assert w["last_heartbeat_id"] == "W2-HB-023"
assert w["tasks"]["T-056"]["status"] == "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_AWAITING_T058"
assert w["tasks"]["T-057"]["status"] == "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED"
assert w["tasks"]["T-058"]["status"] == "DISPATCHED"
assert w["tasks"]["T-058"]["envelope_sha256"] == h_t058env
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"

w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)

orch_read = (
    "NOT AUTHORITY. Do not put in the opus prompt. "
    "T-058 Choice (i), still CANDIDATE_RESULT. "
    "S1-S5 candidate in F0: W is simple, delta(W)>=3, every simple cycle of W is a cycle of H hence of G, "
    "|V(W)|=2a-1 < a+b <= n if a<=b, so W is a strictly smaller CE in F0, hence no V-minimal CE in F0 has a D0-bridge. "
    "Not every CE. Not that a CE exists. Not the conjecture. Not Corollary 2.2. Not 2-edge-connectivity of every CE. Does not close contraction-scope. "
    "R-W is not ordinary vertex deletion and not an induced subgraph of G. Auxiliary contraction of the R-D joining edge is not declared the forbidden contraction. "
    "S8 R-D forces a=b and n=a+b=2a for a hypothetical bridged V-minimal CE in F0; does not forbid the bridge. "
    "R-W always leaves F3. R-D of a cubic side stays cubic/F3. Remaining ordinary-deletion obstruction restricted to classes where R-W need not lie in F, and to F3. "
    "F0 reading of T-056 status withdrawn in the new note only. T-056 not rewritten. S1/S2 still do not themselves forbid, including in F3. "
    "G2: Part 1 does not apply to the cubic class; Part 1 S1 and S2 do apply when F=F3. (A) applies when F=F3; does not apply to the cubic class. T-052 not reworded. "
    "ORCH independently reran T057_ref_rw_check.py ALL_RW True 24/0 and T058_theo_local_checks.py ALL_LOCAL True 23/0 on cores 6-7 AS 900MB. Not a proof. No tested graph is a CE. Gold not run. "
    "Do not lock. Do not encode. Do not self-promote."
)

w["tasks"]["T-056"]["status"] = "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_T058_CHOICE_I_AWAITING_T059"
w["tasks"]["T-056"]["t056_unchanged"] = True
w["tasks"]["T-056"]["locked"] = False
w["tasks"]["T-056"]["encoded"] = False

w["tasks"]["T-058"].update({
    "status": "INGESTED_CANDIDATE_CHOICE_I_AWAITING_T059",
    "orch_confirm_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-058_receipt.json"),
    "receipt_sha256": h_t058rec,
    "note_sha256": h_t058note,
    "gpt_out_sha256": h_t058gpt,
    "system_sha256": files["t058sys"]["sha256"],
    "prompt_sha256": files["t058prompt"]["sha256"],
    "brain": "one gpt-6.2-sol high OK, 78.11s, $0.25197, prompt 3189 completion 5502, not EMPTY, not retried, no emergency, no model switch. Timestamp 2026-11-29T10:05:25.600556+00:00 (18:05:25 CST).",
    "verdict_theorist": "CHOICE_I / G1_CANDIDATE_RW_F0 / G2_F3_APPLIES",
    "choice": "i",
    "claim_level": "CANDIDATE_RESULT",
    "requires_gate": ["REFEREE"],
    "orch_read": orch_read,
    "t056_unchanged": True,
    "t057_report_unchanged": True,
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t052_unchanged": True,
    "t054_unchanged": True,
    "t055_report_unchanged": True,
    "w1_unchanged": True,
    "t2_unchanged": True,
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "local_rw_rerun_by_orch": "taskset -c 6-7 prlimit AS 900MB venv/bin/python brain_io/T057_ref_rw_check.py ; 24 OK ALL_RW True; not a proof; no tested graph is a CE; gold not run",
    "local_t058_rerun_by_orch": "taskset -c 6-7 prlimit AS 900MB venv/bin/python brain_io/T058_theo_local_checks.py ; 23 OK ALL_LOCAL True; not a proof; no tested graph is a CE; gold not run",
    "gold_7_check_run": False,
    "referee_retry_count_on_t058": 0,
    "max_referee_retries_before_dead_end": 2,
})

w["l42_candidate"]["t058"] = (
    "THEORIST T-058 Choice (i) still CANDIDATE_RESULT. Not locked. Not encoded. Not verified_results. "
    "R-W candidate in F0: if a<=b then W is a CE in F0 of order 2a-1 < a+b <= n, so no V-minimal CE in F0 has a D0-bridge. "
    "Not every CE. Not that a CE exists. Not the conjecture. Not Corollary 2.2. Not 2-edge-connectivity of every CE. Does not close contraction-scope. "
    "R-D forces a=b and n=a+b=2a for a hypothetical bridged V-minimal CE in F0; does not forbid the bridge. "
    "R-W always leaves F3. Remaining ordinary-deletion obstruction restricted to classes where R-W need not lie in F, and to F3. "
    "F0 reading of T-056 status withdrawn in T-058 note only. T-056 not rewritten. S1/S2 still do not themselves forbid, including in F3. "
    "G2: Part 1 does not apply to the cubic class; Part 1 does apply when F=F3. (A) applies when F=F3, not to the cubic class. "
    "NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop STOPPED. Awaiting REFEREE T-059."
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

prev = json.loads((ws / "inbox/REFEREE_T-057.json").read_text())
assert prev["standing"]
assert prev["user_authorization"]

env = {
    "protocol_version": "2.0",
    "msg_id": "W2R12-REF-T-059",
    "round": 12,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "REFEREE",
    "task_id": "T-059",
    "continues": "T-058",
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
        "note": (
            "One opus-high adversarial line-check of NEW T-058. Zero-bias prompt: "
            "Doc A full T-058 note proofs/W2_THEO_T-058_rw_f0_f3.md; "
            "Doc B T-057 report reports/W2_REF_T-057_t056_hereditary_3core.md (T057-G1 and T057-G2 that T-058 answers); "
            "Doc C T-050 D0-D3, R1-R5, R15; "
            "Doc D T-056 section 0, S1, S2, status paragraph, and the cubic-restricted sentence, only to audit whether T-058 restricts without rewriting T-056. "
            "Label brain_io/T058_gpt62sol_high_out.md and brain_io/T057_opus_high_out.md as not authority. Where the T-058 note tightens the gpt file (including K33 R-D Delta=4), audit the note. "
            "Do not include ORCH commentary in the opus prompt. Do not retry Track 2. Do not reopen the stopped L42 wording loop. "
            "If EMPTY_CONTENT, do not retry, do not switch model; local check must be labeled not opus-backed."
        ),
    },
    "timeout_min": 45,
    "requires_gate": [],
    "user_authorization": prev["user_authorization"],
    "summary": (
        "Adversarial review of THEORIST T-058 CHOICE_I / CANDIDATE_RESULT. "
        "Do not lock. Do not encode. Do not rewrite T-042, T-050, T-052, T-054, T-055 report, T-056 note, T-057 report, T-058 note, or W1 FINAL."
    ),
    "payload": {
        "note": str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md"),
        "note_sha256": h_t058note,
        "t058_receipt": str(ws / "inbox/ORCH_T-058_receipt.json"),
        "t058_receipt_sha256": h_t058rec,
        "t058_envelope_sha256": h_t058env,
        "gpt_out": str(ws / "brain_io/T058_gpt62sol_high_out.md"),
        "gpt_out_sha256": h_t058gpt,
        "gpt_out_not_authority": True,
        "t057_report": str(ws / "reports/W2_REF_T-057_t056_hereditary_3core.md"),
        "t057_report_sha256": h_t057rep,
        "t057_opus_not_authority": str(ws / "brain_io/T057_opus_high_out.md"),
        "t056_note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
        "t056_sha256_must_remain": h_t056note,
        "t050_note": str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
        "t050_sha256": h_t050,
        "t052_note": str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
        "t052_sha256": h_t052,
        "t042_note": str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
        "t042_sha256": h_t042,
        "t054_note": str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
        "t054_sha256": h_t054,
        "t055_report": str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
        "t055_report_sha256": h_t055r,
        "w1_sha256_must_remain": h_w1,
        "t2_sha256_must_remain": h_t2,
        "naming": (
            "T-055 S7 and S8 are the approved degree leads still CANDIDATE. "
            "T-056 has no heading S7. T-056 S8 is the observation that a simple cycle cannot use the D0-bridge (same as T-054 S9), not the T-055 S8 degree lead. "
            "T-058 S1-S10 are this note's own steps, not T-056 S1/S2. "
            "F0 = all finite simple undirected graphs. F3 = maximum degree at most 3. Cubic class = 3-regular graphs. "
            "R-W and R-D are defined in T-058 section 0."
        ),
        "orch_local_not_opus": {
            "rw_script": str(ws / "brain_io/T057_ref_rw_check.py"),
            "rw_script_sha256": h_rws,
            "rw_orch_rerun": "ALL_RW True, N_OK 24, N_FAIL 0, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it.",
            "t058_script": str(ws / "brain_io/T058_theo_local_checks.py"),
            "t058_script_sha256": h_t058loc,
            "t058_out": str(ws / "brain_io/T058_theo_local_out.txt"),
            "t058_out_sha256": h_t058locout,
            "t058_orch_rerun": "ALL_LOCAL True, N_OK 23, N_FAIL 0, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it.",
            "gold_7_check_run": False,
            "none_tested_is_ce": True,
            "v_minimality_of_a_ce_exercised": False,
        },
        "check": [
            "Is Choice (i) justified? Line-check T-058 S1-S5. Is W simple? Is delta(W)>=3 without (A)? Is every simple cycle of W a simple cycle of H of the same length? Is |V(W)|=2a-1 < a+b <= n when a<=b, without needing connectedness of G? Does V-minimality then forbid a D0-bridge of a V-minimal CE in F0, as a candidate?",
            "Did any step silently use contraction of an edge of G, suppression that adds an edge, Lemma 2.1, Corollary 2.2, (A), T-055 S7, T-055 S8, T-056 S1, T-056 S2, or the 3-core process?",
            "Does admitting R-W silently close contraction-scope, Corollary 2.2, or 2-edge-connectivity of every CE? THEORIST says no. Attack that. Keep NOT CLOSED. Do not adopt Call 1 CLOSED.",
            "Is R-W correctly not ordinary vertex deletion and not an induced subgraph of G? Is the equivalent R-D-plus-contract-new-edge description accurate, and is it honest that this auxiliary contraction is not declared the forbidden contraction?",
            "S8 R-D: is a=b and n=a+b=2a SOUND as candidate for a hypothetical bridged V-minimal CE in F0? Does R-D forbid the bridge? Is the derived connectedness a substitute for (B) / T-042 S12 / Corollary 2.2? THEORIST says no.",
            "S9: does R-W always leave F3? Does R-D of a cubic side stay cubic and in F3? Is the bipartite S1-S5 extension only a candidate? Is Delta<=4 a class where R-W need not stay, not never stays? Did THEORIST overclaim R-W in every D-H class?",
            "Is the remaining ordinary-deletion obstruction correctly restricted to classes where R-W need not lie in F, and to F3? Is withdrawing the F0 reading only in the new note, without rewriting T-056, adequate? Do T-056 S1 and S2 still not themselves forbid, including in F3?",
            "G2.1-G2.4: is F3 hereditary, and are CEs in F3 exactly the cubic CEs? Do Part 1 S1 and S2 apply when F=F3 and not when F is the cubic class? Does (A) apply when F=F3, with L42.2 tautological on a CE in F3 rather than vacuous, and not apply to the cubic class? Was T-052 reworded? Is Boundary 1 a CE in either reading? Were Lemma 2.1 or Corollary 2.2 transferred?",
            "Break attempts B1-B6: any treated as a CE? Any treated as exercising V-minimality of a CE? Vacuity treated as a proof?",
            "Optional T057-W1 through W5 recorded only in the new note, T-056 not rewritten?",
            "Non-claims adequate? Not a proof a CE exists, that none exists, that every CE is 2-edge-connected, or that no other non-contraction proof exists? List of constructions not proved exhaustive?",
            "Cite T-050 R1-R5, never unrepaired T-042 S10? T-042 S12 not cited as closing 2-edge-connectivity? T-042 S6 not claimed contradicted?",
            "NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop STOPPED.",
            "approved_statement_wording only for any sentence you would PASS word for word. Otherwise null. Still CANDIDATE. Do not write verified_results. Do not lock or encode R-W, R-D, S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2.",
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
            str(ws / "reports/FINAL_REPORT.md"),
            str(ws / "runs/track_2_targeted_search/work/general_n16_cegar.py"),
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "l42_wording_loop": "STOPPED",
        "referee_retry_count_on_t058": 0,
        "max_referee_retries_before_dead_end": 2,
        "do_not": [
            "Do not lock R-W, R-D, S1, S2, or anything else.",
            "Do not treat R-W as Corollary 2.2, as 2-edge-connectivity of every CE, or as closing contraction-scope.",
            "Do not adopt Call 1 CLOSED. Keep NOT CLOSED.",
            "Do not rewrite T-056. Do not rewrite T-058. Write a new report only.",
            "Do not reopen L42 wording.",
            "Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1-R5.",
            "Do not encode any unlocked statement into any solver.",
            "Do not write verified_results. Do not claim originality.",
            "Do not signal Track PIDs.",
            "Do not treat T-038 / Track 2 / Track 3 as UNSAT or a bound.",
            "Do not run g420. Do not pass --allow-g420.",
            "Do not run the gold 7-check as if something were a CE.",
            "Local NetworkX only on cores 6-7, prlimit AS 900MB, if used. Do not modify T057_ref_rw_check.py or T058_theo_local_checks.py.",
        ],
    },
    "acceptance_criteria": [
        "Verdict PASS / OVERCLAIM_ONLY / GAP_REPAIRABLE / REJECT / FATAL_FLAW on the T-058 note, with blocking_issues if not PASS.",
        "T-042, T-050, T-052, T-054, T-055 report, T-056 note, T-057 report, T-058 note, W1 FINAL, Track 2 script sha unchanged. No Track signal. One opus call. No --emergency. No retry. No model switch.",
        "Receipt inbox/ORCH_T-059_receipt.json. Report reports/W2_REF_T-059_t058_rw_f0_f3.md.",
        "Do not lock or encode R-W, R-D, S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2. Do not write verified_results.",
        "Do not treat Choice (i) as a locked lemma. Do not treat R-W as Corollary 2.2 or as closing contraction-scope. Keep NOT CLOSED.",
        "If EMPTY_CONTENT, do not retry, do not switch model; label any local check not opus-backed.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-059_receipt.json"),
}

# Fix any accidental hazard ternary that snuck in: the t054 path and two acceptance/orch_local strings
# must equal the intended literals. Re-assign from clear literals.
env["payload"]["t054_note"] = str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md")
env["payload"]["orch_local_not_opus"]["t058_orch_rerun"] = (
    "ALL_LOCAL True, N_OK 23, N_FAIL 0, taskset 6-7, prlimit AS 900MB. Not authority. You may ignore it."
)
env["acceptance_criteria"][3] = (
    "Do not lock or encode R-W, R-D, S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2. Do not write verified_results."
)

assert env["api_budget_hint_usd"] == 8.0
assert env["brain_policy"]["model"] == "claude-opus-5-5"
assert env["payload"]["t054_note"].endswith("T-054_bridge_from_AB.md")
assert "S2" in env["acceptance_criteria"][3]
assert "6-7" in env["payload"]["orch_local_not_opus"]["t058_orch_rerun"]
assert env["payload"]["note_sha256"] == h_t058note
assert str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md") in env["payload"]["do_not_rewrite"]
assert str(ws / "proofs/W2_THEO_T-058_rw_f0_f3.md") in env["payload"]["do_not_rewrite"]

s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
for h in [" ind0", " ind2", " ind3", " ind4", " ind6", " ind8"]:
    assert h not in s, h

outp = ws / "inbox/REFEREE_T-059.json"
assert not outp.exists(), outp
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)

w["tasks"]["T-059"] = {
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
    "report": str(ws / "reports/W2_REF_T-059_t058_rw_f0_f3.md"),
    "receipt": str(ws / "inbox/ORCH_T-059_receipt.json"),
    "do_not_lock_or_encode": True,
    "do_not_rewrite_t056": True,
    "do_not_rewrite_t058": True,
    "continues": "T-058",
    "l42_wording_loop": "STOPPED",
    "target_note_sha256": h_t058note,
    "referee_retry_count_on_t058": 0,
    "max_referee_retries_before_dead_end": 2,
}
w["last_orch_dispatch_cst"] = now_cst
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T058-INGEST-T059",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t056": "INGESTED_CANDIDATE_REFEREE_GAP_REPAIRABLE_T058_CHOICE_I_AWAITING_T059",
    "t057": "INGESTED_GAP_REPAIRABLE_CANDIDATE_NOT_LOCKED",
    "t058": "INGESTED_CANDIDATE_CHOICE_I_AWAITING_T059",
    "t059": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": (
        "Heartbeat W2-HB-023 recorded spend 13.8247 before T-058 receipt. "
        "This cycle independently verifies T-058 Choice (i) as CANDIDATE and dispatches REFEREE T-059. "
        "Does not lock or encode R-W, R-D, S1, S2, or anything else. Does not rewrite T-042/T-050/T-052/T-054/T-055/T-056/T-057/T-058/W1. "
        "Mid-run gold_count is rejected SAT models, not CEs. ORCH local reruns are not a proof. "
        "Keep last_heartbeat_id W2-HB-023."
    ),
}
assert w["last_heartbeat_id"] == "W2-HB-023"
assert d["verified_results"]["theorems_and_lemmas"] == []
assert d["current_phase"] == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"

ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert bad not in ss
for h in [" ind0", " ind2", " ind3", " ind4", " ind6", " ind8"]:
    assert h not in ss, h

tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, nled, esh)
print("state", sha(src))
print("ckpt", ckpt)
print("env", outp, esh)
