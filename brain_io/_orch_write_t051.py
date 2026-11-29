import json, os, time, hashlib
from pathlib import Path
ws = Path("/workspace/erdos64_workspace")
now_cst = time.strftime("%Y-%m-%d %H:%M:%S CST")
now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

spend = 0.0
for line in open(ws / "api_cost_ledger.jsonl"):
    if line.strip():
        spend += float(json.loads(line).get("estimated_usd") or 0)
spend = round(spend, 5)

src = ws / "research_state.json"
raw = src.read_text()
assert "indents" not in raw
d = json.loads(raw)
w = d["window2"]
w["authoritative_spend_usd_sum_estimated"] = spend

repair = ws / "proofs/W2_THEO_T-050_L42_repair.md"
selftest = ws / "proofs/W2_THEO_T-050_selftest.py"
w["tasks"]["T-050"].update({
    "status": "INGESTED_CANDIDATE_REPAIR_AWAITING_REFEREE",
    "orch_confirm_cst": now_cst,
    "receipt_sha256": sha(ws / "inbox/ORCH_T-050_receipt.json"),
    "note_sha256": sha(repair),
    "selftest_sha256": sha(selftest),
    "brain_sha256": sha(ws / "brain_io/T050_gpt62sol_high_out.md"),
    "t042_sha_unchanged": sha(ws / "proofs/W2_THEO_T-042_lemma_attempt.md") == "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9",
    "t042_selftest_unchanged": sha(ws / "proofs/W2_THEO_T-042_selftest.py") == "e0a3d6f22c08f819cfc331252d88c9d912790b174d4027db3174c0041900db90",
    "orch_selftest": "taskset 6-7 ALL_ASSERTIONS_PASSED exit 0. Boundary only. nx Graph.remove_edge only. No file writes, no signals.",
    "orch_read": "D0 defines bridge as deletion strictly increasing the number of components. Status paragraph rewrites S10 as delta(H)>=3. L42 remains CANDIDATE. NOT CLOSED kept. Call 1 CLOSED not adopted.",
    "brain": "1 gpt-6.2-sol high $0.08899 OK. Call 2 unused.",
    "promoted": False,
    "encoded": False,
})

jp = ws / "runs/g420_lowmem_exact/T-049_audit/independent_t049_lowmem_audit.json"
t049 = json.loads(jp.read_text())
w["tasks"]["T-049"]["status"] = "AUDIT_JSON_ON_DISK_NO_RECEIPT"
w["tasks"]["T-049"]["orch_note"] = (
    now_cst
    + " json on disk, live/copy sha match. Do NOT ingest. Do NOT run g420. Wait for receipt. "
    + "Peek notes: MITM global stored vs per-start docstring (claimed not false UNSAT because cap returns completed=False and falls back to DFS); "
    + "pinned find_cycle_dfs agreement AttributeError; CLI --lengths ValueError on non-2^k; load_graph_json checks Path.name only. "
    + "failures=" + json.dumps(t049.get("failures"), ensure_ascii=False)
)

t47 = json.loads((ws / "inbox/REFEREE_T-047.json").read_text())
env = {
    "protocol_version": "2.0",
    "msg_id": "W2R10-REF-T-051",
    "round": 10,
    "research_window": 2,
    "timestamp_utc": now_utc,
    "timestamp_asia_shanghai": now_cst,
    "from": "ORCH",
    "to": "REFEREE",
    "task_id": "T-051",
    "continues": "T-047",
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
        "note": "One opus-high line-check of the NEW T-050 repair against T047-G1..G5 and R1. Do not retry the T-043 Track 2 prompt. If EMPTY_CONTENT, do not loop; record it and still give a local adversarial check clearly labeled as not opus-backed.",
    },
    "timeout_min": 40,
    "requires_gate": [],
    "user_authorization": t47["user_authorization"],
    "summary": "Adversarial review of THEORIST T-050 L42 repair. Do not lock. Do not encode. Do not rewrite T-042 or T-050.",
    "payload": {
        "repair_note": str(repair),
        "repair_note_sha256": sha(repair),
        "addendum_selftest": str(selftest),
        "addendum_selftest_sha256": sha(selftest),
        "t050_receipt": str(ws / "inbox/ORCH_T-050_receipt.json"),
        "t042_note": str(ws / "proofs/W2_THEO_T-042_lemma_attempt.md"),
        "t042_note_sha256": "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9",
        "t047_receipt": str(ws / "inbox/ORCH_T-047_receipt.json"),
        "t047_report": str(ws / "reports/W2_REF_T-047_t042_L42.md"),
        "brain_out_not_authority": str(ws / "brain_io/T050_gpt62sol_high_out.md"),
        "orch_selftest": "ORCH reran addendum on taskset 6-7: ALL_ASSERTIONS_PASSED, exit 0. Not a proof.",
        "check": [
            "T047-G1: does the repair actually replace delta(H)=delta(G) with delta(H)>=3, and is the connectedness argument then sound? Still candidate?",
            "T047-G2: D0 bridge = deletion strictly increases number of components. Is L42.1 S4 sound under D0? Any remaining hole, including disconnected graphs, bridgeless disconnected graphs, and whether A,B in S1 are well-defined?",
            "T047-G3 G4 G5 wording. Keep NOT CLOSED. Call 1 CLOSED must not be adopted.",
            "Do not rubber-stamp gpt. Do not adopt previously rejected opus claims.",
            "Selftest is a boundary check. It does not prove L42.",
            "approved_statement_wording only if you would actually PASS the repaired L42 as stated, word for word. Otherwise null.",
            "Do not write verified_results. Do not encode.",
        ],
        "do_not_signal_tracks": True,
        "spend_at_dispatch_sum_estimated_usd": spend,
        "hard_stop_usd": 85.0,
    },
    "acceptance_criteria": [
        "Verdict PASS / GAP_REPAIRABLE / REJECT / FATAL_FLAW on the repair, with blocking_issues if not PASS.",
        "L42 not locked unless a precise approved_statement_wording is given AND you would PASS it. Even then ORCH will not self-promote and SCOUT originality is still required.",
        "T-042 and T-050 files not rewritten. No Track signal. One opus call. No --emergency.",
        "Receipt inbox/ORCH_T-051_receipt.json. Report reports/W2_REF_T-051_t050_L42_repair.md.",
    ],
    "standing": t47["standing"],
    "receipt_to": str(ws / "inbox/ORCH_T-051_receipt.json"),
}
s = json.dumps(env, ensure_ascii=False, indent=2) + "\n"
assert "indents" not in s
p = ws / "inbox/REFEREE_T-051.json"
tmp = p.with_suffix(".tmp")
tmp.write_text(s)
os.replace(tmp, p)
esh = sha(p)
w["tasks"]["T-051"] = {
    "status": "DISPATCHED",
    "to": "REFEREE",
    "envelope": str(p),
    "envelope_sha256": esh,
    "allow_external_brain": True,
    "api_budget_hint_usd": 8.0,
    "brain_required": True,
    "model": "claude-opus-5-5",
    "reasoning_effort": "high",
    "max_calls": 1,
    "dispatched_cst": now_cst,
    "do_not_lock_or_encode": True,
}
d["updated_cst"] = now_cst
d["this_cycle"] = {
    "id": "W2-R10-T050-INGEST-T051",
    "cst": now_cst,
    "spend_usd_sum_estimated": spend,
    "tracks_untouched": True,
}
ss = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
assert "indents" not in ss
tmp = ws / "research_state.json.tmp"
tmp.write_text(ss)
os.replace(tmp, src)
print("ok", spend, esh)
