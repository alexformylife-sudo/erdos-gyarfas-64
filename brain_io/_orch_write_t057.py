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
known = json.loads((ws / "brain_io/T057_known_hashes.json").read_text())
files = known["files"]
for k, spec in files.items():
    assert sha(ws / spec["path"]) == spec["sha256"], k
spend_exp = float(known["spend_expected"])
nled_exp = int(known["nled_expected"])
assert abs(spend - spend_exp) < 1e-9, spend
assert nled == nled_exp, nled

h_receipt = files["receipt"]["sha256"]
h_note = files["note"]["sha256"]
h_gpt = files["gpt"]["sha256"]
h_env056 = files["env056"]["sha256"]
h_sys = files["sys"]["sha256"]
h_prompt = files["prompt"]["sha256"]
h_t042 = files["t042"]["sha256"]
h_t042st = files["t042st"]["sha256"]
h_t050 = files["t050"]["sha256"]
h_t050st = files["t050st"]["sha256"]
h_t052 = files["t052"]["sha256"]
h_t054 = files["t054"]["sha256"]
h_t055r = files["t055r"]["sha256"]
h_t055rec = files["t055rec"]["sha256"]
h_w1 = files["w1"]["sha256"]
h_t2 = files["t2"]["sha256"]
h_local = files["local"]["sha256"]
h_localout = files["localout"]["sha256"]

assert h_receipt.startswith("404f9e3c")
assert h_note.startswith("936daa12")
assert h_gpt.startswith("3ad9eb7c")
assert h_env056.startswith("b7611006")
assert h_t042.startswith("55051f23")
assert h_t050.startswith("8cf64179")
assert h_t052.startswith("abefa325")
assert h_t054.startswith("89b6703c")
assert h_t055r.startswith("f0039b7b")
assert h_w1.startswith("97c0e8cf")
assert h_t2.startswith("37140090")
assert not (ws / "reports/FINAL_REPORT_W2.md").exists()

note = (ws / "proofs/W2_THEO_T-056_hereditary_3core.md").read_text()
gpt = (ws / "brain_io/T056_gpt62sol_high_out.md").read_text()
assert "PART1_OK_PART2_OBSTRUCTION" in gpt
assert "CANDIDATE_RESULT" in note
assert "does **not** forbid" in note.lower() or "does not forbid" in note.lower()
assert "NOT CLOSED" in note
assert "Call 1 CLOSED" in note
assert "never unrepaired T-042 S10" in note
assert "The cubic class is not hereditary" in note
assert "**S1.**" in note and "**S2.**" in note and "**S8." in note
assert "**Boundary 3.**" in note
assert "**S7.**" not in note

src = ws / "research_state.json"
raw = src.read_text()
assert bad not in raw
ckpt = ws / "checkpoints" / ("research_state_pre_T057_" + time.strftime("%Y%m%d_%H%M%S") + ".json")
ckpt.write_text(raw)
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend
d["dual_budget"]["ext_api_spent_usd"] = spend
d["dual_budget"]["ext_api_remaining_soft_usd"] = round(95.0 - spend, 5)
d["dual_budget"]["ext_api_remaining_hard_usd"] = round(85.0 - spend, 5)
assert d.get("current_phase") == "WINDOW2_PHASE_2_THREE_TRACK_PLUS_BRAIN"
assert w["tasks"]["T-056"]["status"] == "DISPATCHED"
assert w["tasks"]["T-056"]["envelope_sha256"] == h_env056

orch_read = (
    "NOT AUTHORITY. Do not put in the opus prompt. "
    "Part 1 S1: under D-H, every proper induced subgraph of a V-minimal CE is in F and has no 2^k-cycle, so cannot have delta>=3. "
    "S2: A and B are proper, so the 3-core of each side is empty / the side is 2-degenerate. Does not forbid a D0-bridge. "
    "S3: T-042 S6 stands. Boundary 2 {H,J} locally checked, both closures, 3-core of H is K4 not in F, not CEs. "
    "Cubic class is not hereditary; Part 1 does not apply to cubic-restricted minimality. "
    "Part 2 uses T-055 S7 and T-055 S8 inside S5. T-056 has no heading S7. T-056 S8 is cycle-cannot-use-e (T-054 S9), not the T-055 S8 degree lead. "
    "Under D-H plus S1, deg_G(u)=3 may already follow without (A), because only u drops degree in G[A]; THEORIST still uses (A) in S4. "
    "S4 also says or by L42.1 once a bridge is assumed. Attack that phrase. "
    "Boundary 3 written argument is a candidate and is not locally constructed; not a CE; has a cycle of length 16; does not prove every such graph has a 2^k-cycle. "
    "Local NetworkX ALL_LOCAL True, 79 OK, cores 6-7, AS 900MB, gold 7-check not run, no tested graph is a CE. Not locked. Not encoded."
)

w["tasks"]["T-056"].update({
    "status": "INGESTED_CANDIDATE_PART1_OK_PART2_OBSTRUCTION_AWAITING_REFEREE",
    "orch_confirm_cst": now_cst,
    "receipt": str(ws / "inbox/ORCH_T-056_receipt.json"),
    "receipt_sha256": h_receipt,
    "note_sha256": h_note,
    "gpt_out_sha256": h_gpt,
    "system_sha256": h_sys,
    "prompt_sha256": h_prompt,
    "brain": "one gpt-6.2-sol high OK, 86.88s, $0.19421, prompt 2473 completion 4237, not EMPTY, not retried, no emergency, no model switch. Timestamp 2026-11-29T09:17:34.324447+00:00 (17:17:34 CST).",
    "verdict_theorist": "PART1_OK_PART2_OBSTRUCTION",
    "claim_level": "CANDIDATE_RESULT",
    "requires_gate": ["REFEREE"],
    "orch_read": orch_read,
    "part1_forbids_bridge": False,
    "t042_unchanged": True,
    "t050_unchanged": True,
    "t052_unchanged": True,
    "t054_unchanged": True,
    "t055_report_unchanged": True,
    "w1_unchanged": True,
    "l42_wording_loop": "STOPPED",
    "promoted": False,
    "locked": False,
    "encoded": False,
    "verified_results_written": False,
    "not_closed_kept": True,
    "call1_closed_adopted": False,
    "local_checks": str(ws / "brain_io/T057_orch_local_checks.py"),
    "local_checks_sha256": h_local,
    "local_out": str(ws / "brain_io/T057_orch_local_out.txt"),
    "local_out_sha256": h_localout,
    "local_all_true": True,
    "gold_7_check_run": False,
})

w["l42_candidate"]["t056"] = (
    "THEORIST PART1_OK_PART2_OBSTRUCTION still CANDIDATE_RESULT, not locked, not encoded, not verified_results. "
    "Part 1 candidate under D-H only, including F0: S1 no proper induced subgraph of a V-minimal CE has delta>=3; S2 both sides of a D0-bridge have empty 3-core / are 2-degenerate. Does not forbid a bridge. Does not apply to the cubic class. T-042 S6 stands. "
    "Part 2 obstruction, not a proof. Under D-H, T-055 S8 gives delta(X)=2. 3-core process ends empty. Cycle cannot use the bridge. C4 not forced (Boundary 4 local). C8 not proved forced or avoidable among CEs. Boundary 3 existence schematic not locally constructed, not a CE, has C16. Exhaustiveness not proved (T055-W3). Not a proof a bridged CE exists or that none exists."
)
w["l42_candidate"]["status"] = "CANDIDATE_RESULT"
w["l42_candidate"]["not_locked"] = True
w["l42_candidate"]["not_encoded"] = True
w["l42_candidate"]["contraction_scope"] = "NOT CLOSED"
w["l42_candidate"]["call1_closed_adopted"] = False

prev = json.loads((ws / "inbox/REFEREE_T-055.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R12-REF-T-057",
    "round": 12,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "REFEREE",
    "task_id": "T-057",
    "continues": "T-056",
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
        "note": "One opus-high adversarial line-check of NEW T-056. Zero-bias prompt: Doc A full T-056 note; Doc B T-050 D0-D3 and R1-R17; Doc C T-052 D0-D3 and Statement (A)/(B) hypothesis plus conclusion only; Doc D T-054 section 0 and S1-S10 plus T-055 approved S7/S8 leads and T055-W3/W4. Label the gpt file as not authority; where the note replaces the brain Boundary 3 reason, the note is what you audit. Do not include ORCH commentary in the opus prompt. Do not retry Track 2. Do not reopen the stopped L42 wording loop. If EMPTY_CONTENT, do not retry, do not switch model; local check must be labeled not opus-backed.",
    },
    "timeout_min": 45,
    "requires_gate": [],
    "user_authorization": prev["user_authorization"],
    "summary": "Adversarial review of THEORIST T-056 PART1_OK_PART2_OBSTRUCTION. Do not lock. Do not encode. Do not rewrite T-042, T-050, T-052, T-054, T-055 report, T-056 note, or W1 FINAL.",
    "payload": {
        "note": str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
        "note_sha256": h_note,
        "t056_receipt": str(ws / "inbox/ORCH_T-056_receipt.json"),
        "t056_receipt_sha256": h_receipt,
        "gpt_out": str(ws / "brain_io/T056_gpt62sol_high_out.md"),
        "gpt_out_sha256": h_gpt,
        "gpt_out_not_authority": True,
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
        "t055_receipt": str(ws / "inbox/ORCH_T-055_receipt.json"),
        "t055_receipt_sha256": h_t055rec,
        "naming": "T-055 S7 and S8 are the approved degree leads still CANDIDATE. T-056 has no heading S7. T-056 S8 is the observation that a simple cycle cannot use the D0-bridge (same as T-054 S9), not the T-055 S8 degree lead. Do not conflate them.",
        "orch_local_not_opus": {
            "path_script": str(ws / "brain_io/T057_orch_local_checks.py"),
            "sha256_script": h_local,
            "path_out": str(ws / "brain_io/T057_orch_local_out.txt"),
            "sha256_out": h_localout,
            "result": "ALL_LOCAL True, 79 OK, taskset 6-7, prlimit AS 900MB. Boundary 1, 2, 4, 5 and the K4/prism/Petersen degree-drop supporting check. Boundary 3 not constructed. Gold 7-check not run. No tested graph is a CE. Not authority. You may ignore it.",
        },
        "check": [
            "Is Part 1 S1 SOUND as candidate under D-H (ordinary vertex deletion / hereditary, including F0)?",
            "Is Part 1 S2 SOUND as candidate? Does it forbid a D0-bridge? THEORIST says it does not.",
            "Is S3 / Boundary 2 a valid membership-gap witness that weak plus strong closure need not put the 3-core in F? Is T-042 S6 still not contradicted?",
            "Did any step silently use contraction, suppression that adds an edge, Lemma 2.1, or Corollary 2.2?",
            "Part 2: is the obstruction accurate for the reductions written, or did THEORIST miss a non-contraction ordinary reduction from D-H plus candidate (A), (B), T-055 S7, T-055 S8, S1, S2, delta>=3, and V-minimality that would forbid a D0-bridge or force a simple 2^k-cycle?",
            "Is T-056 S5 correct that under D-H, X is in F, so T-055 S8 gives delta(X)=2, and that this does not forbid e and is not Corollary 2.2?",
            "S4: connectedness cites T-050 R1-R5, never unrepaired T-042 S10? Is the phrase or by L42.1 once a bridge is assumed a gap or a silent appeal? T-042 S12 not cited as closing 2-edge-connectivity?",
            "Boundary 3 written argument: both sides empty 3-core? Cycle list (no C4, no C8, has C16) complete? Treated as a CE? Does it prove every such graph has a 2^k-cycle? Brain reason was replaced; audit the note, not the brain reason.",
            "Boundary 1, 4, 5 not treated as CEs? Vacuity Boundary 6 not treated as a proof?",
            "Cubic class explicitly outside Part 1?",
            "Non-claims adequate? List of ordinary reductions not proved exhaustive (T055-W3)? Not a proof a bridged CE exists, that none exists, or that no other non-contraction proof exists?",
            "NOT CLOSED kept. Call 1 CLOSED not adopted. L42 wording loop STOPPED.",
            "approved_statement_wording only for any sentence you would PASS word for word. Otherwise null. Still CANDIDATE. Do not write verified_results. Do not lock or encode S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, Lemma 2.1, or Corollary 2.2.",
        ],
        "do_not_signal_tracks": True,
        "do_not_rewrite": [
            str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
            str(ws / "proofs/W2_THEO_T-050_L42_repair.md"),
            str(ws / "proofs/W2_THEO_T-052_L42_wording.md"),
            str(ws / "proofs/W2_THEO_T-054_bridge_from_AB.md"),
            str(ws / "reports/W2_REF_T-055_t054_bridge_obstruction.md"),
            str(ws / "proofs/W2_THEO_T-056_hereditary_3core.md"),
            str(ws / "reports/FINAL_REPORT.md"),
        ],
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
        "l42_wording_loop": "STOPPED. T053-W2 not in scope.",
    },
    "acceptance_criteria": [
        "Verdict PASS / OVERCLAIM_ONLY / GAP_REPAIRABLE / REJECT / FATAL_FLAW on the T-056 note, with blocking_issues if not PASS.",
        "T-042, T-050, T-052, T-054, T-055 report, T-056 note, W1 FINAL not rewritten. No Track signal. One opus call. No --emergency. No retry. No model switch.",
        "Receipt inbox/ORCH_T-057_receipt.json. Report reports/W2_REF_T-057_t056_hereditary_3core.md.",
        "Do not lock or encode S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, Lemma 2.1, or Corollary 2.2. Do not write verified_results.",
        "Do not treat PART1_OK as a locked lemma. Do not treat the obstruction as a proof that a bridged CE exists or that none exists.",
    ],
    "standing": prev["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-057_receipt.json"),
}
assert env["api_budget_hint_usd"] == 8.0

s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert bad not in s
outp = ws / "inbox/REFEREE_T-057.json"
assert not outp.exists(), outp
tmp = outp.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, outp)
esh = sha(outp)
w["tasks"]["T-057"] = {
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
    "continues": "T-056",
    "l42_wording_loop": "STOPPED",
}
w["last_orch_dispatch_cst"] = now_cst
d["round"] = 12
d["updated_cst"] = now_cst
d["updated_utc"] = now_utc
d["previous_cycle"] = d.get("this_cycle")
d["this_cycle"] = {
    "id": "W2-R12-T056-INGEST-T057",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "ledger_lines": nled,
    "t055": "INGESTED_OVERCLAIM_ONLY_CANDIDATE_NOT_LOCKED",
    "t056": "INGESTED_CANDIDATE_PART1_OK_PART2_OBSTRUCTION_AWAITING_REFEREE",
    "t057": "DISPATCHED",
    "tracks_untouched": True,
    "p0": False,
    "g420_run": False,
    "l42_wording_loop": "STOPPED",
    "verified_results_theorems_and_lemmas": [],
    "note": "Heartbeat W2-HB-020 recorded spend 11.2798 and the T-056 envelope before the receipt existed. This cycle independently verifies and ingests T-056. Does not lock or encode. Does not rewrite T-042/T-050/T-052/T-054/T-055/T-056/W1. Mid-run gold_count is rejected SAT models, not CEs. Local NetworkX not opus-backed.",
}
assert d["verified_results"]["theorems_and_lemmas"] == []
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"

assert bad not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, nled, esh)
print("state", sha(src))
