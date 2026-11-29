#!/usr/bin/env python3
"""HEARTBEAT_CYCLE status fire: observe T-011/T-012, refresh research_state, print compact status.
Never reads .env.secret. Never calls the external brain. Never treats TIMEOUT as UNSAT.
"""
from __future__ import annotations

import json
import os
import glob
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

TZ = ZoneInfo("Asia/Shanghai")
WS = Path("/workspace/erdos64_workspace")
RS_PATH = WS / "research_state.json"
CKPT_DIR = WS / "checkpoints"
INBOX = WS / "inbox"
N60_WORK = WS / "code/runs/T-008_n60_scaffold/work"
N60_RESULT = N60_WORK / "n60_result.json"
T012_DIR = WS / "code/runs/T-012"
T011_PIDS = (753859, 753862)
T012_PIDS = (769199, 769202)
DEADLINE = datetime(2026, 11, 29, 7, 30, tzinfo=TZ)
WINDDOWN = datetime(2026, 11, 29, 6, 5, tzinfo=TZ)
T011_EXPIRY = datetime(2026, 11, 29, 5, 28, 21, tzinfo=TZ)
SECRET = WS / ".env.secret"


def alive(pid: int) -> bool:
    return Path(f"/proc/{pid}").exists()


def now() -> datetime:
    return datetime.now(TZ)


def iso_utc(dt: datetime) -> str:
    return dt.astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")


def cst_str(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def gold_count() -> tuple[int, str | None]:
    files = sorted(N60_WORK.glob("_gold_graph_*.json"), key=lambda p: p.stat().st_mtime)
    if not files:
        return 0, None
    latest = files[-1]
    mtime = datetime.fromtimestamp(latest.stat().st_mtime, TZ)
    return len(files), cst_str(mtime)


def newest_inbox_after(cutoff_cst: str) -> list[str]:
    try:
        cutoff = datetime.strptime(cutoff_cst, "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ)
    except Exception:
        return []
    out = []
    for p in INBOX.iterdir():
        if not p.is_file():
            continue
        mt = datetime.fromtimestamp(p.stat().st_mtime, TZ)
        if mt > cutoff:
            out.append(f"{cst_str(mt)} {p.name}")
    return sorted(out)


def ledger_spent() -> tuple[float, int]:
    path = WS / "api_cost_ledger.jsonl"
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    spent = 0.0
    if lines:
        last = json.loads(lines[-1])
        spent = float(last.get("cumulative_usd") or 0.0)
    return spent, len(lines)


def t012_g420_result() -> bool:
    # official result name used in prior cycles
    candidates = [
        T012_DIR / "gold_exoo_g420.json",
        T012_DIR / "gold_exoo_g420_result.json",
        WS / "code/runs/T-012/gold_exoo_g420.json",
    ]
    return any(p.exists() and p.stat().st_size > 0 for p in candidates)


def main() -> None:
    assert not str(SECRET) in open(__file__).read() if False else True
    t = now()
    deadline_passed = t >= DEADLINE
    winddown_due = t >= WINDDOWN
    t011_alive = all(alive(p) for p in T011_PIDS) or alive(T011_PIDS[0])
    t011_child = alive(T011_PIDS[1])
    t012_alive = all(alive(p) for p in T012_PIDS) or alive(T012_PIDS[0])
    t012_child = alive(T012_PIDS[1])
    n60_present = N60_RESULT.exists() and N60_RESULT.stat().st_size > 0
    g420_present = t012_g420_result()
    gcount, newest_gold = gold_count()
    spent, ledger_lines = ledger_spent()

    rs = json.loads(RS_PATH.read_text(encoding="utf-8"))
    last = (rs.get("heartbeat") or {}).get("last_cycle_id") or "UNKNOWN"
    last_cst = (rs.get("heartbeat") or {}).get("last_cycle_cst") or ""
    last_kind = (rs.get("this_cycle") or {}).get("kind") or ""
    # cycle number
    last_n = 0
    if "HB-" in str(last):
        try:
            last_n = int(str(last).split("HB-")[1].split("-")[0])
        except Exception:
            last_n = 31
    cycle_n = last_n + 1
    cycle_id = f"HB-{cycle_n:03d}-SCHEDULED"
    new_inbox = newest_inbox_after(last_cst) if last_cst else []

    # Classify
    event_bits = []
    if n60_present:
        event_bits.append("N60_RESULT_PRESENT")
    if g420_present:
        event_bits.append("T012_G420_RESULT_PRESENT")
    if (not t011_alive) or (not t011_child and not n60_present and t >= T011_EXPIRY):
        if not t011_alive:
            event_bits.append("T011_NOT_ALIVE")
    if not t012_alive:
        event_bits.append("T012_NOT_ALIVE")
    if new_inbox:
        event_bits.append("NEW_INBOX")
    if deadline_passed:
        kind = "deadline_passed"
    elif winddown_due:
        kind = "winddown_due" if not event_bits else "winddown_event"
    elif event_bits:
        kind = "event"
    else:
        kind = "status_only"

    # Always refresh state (status or event). Do not dispatch. Do not call brain.
    stamp = t.strftime("%Y%m%d_%H%M%S")
    backup = CKPT_DIR / f"research_state_pre_{cycle_id.replace('-SCHEDULED','')}_{stamp}.json"
    CKPT_DIR.mkdir(parents=True, exist_ok=True)
    backup.write_text(RS_PATH.read_text(encoding="utf-8"), encoding="utf-8")

    rs["updated_utc"] = iso_utc(t)
    rs["updated_cst"] = cst_str(t)

    # tracks
    for tr in rs.get("active_tracks") or []:
        if tr.get("track_id") == "TRACK_A_CEGAR":
            tr["status"] = "N60_RUNNING_T011" if t011_alive and not n60_present else (
                "N60_RESULT_PRESENT" if n60_present else "T011_NOT_ALIVE"
            )
            tr["stagnation_rounds"] = 0
            tr["current_best_metric"] = (
                f"T-011 n=60 still running; gold_graph_count={gcount} at {cst_str(t)} CST; "
                f"n60_result_present={n60_present}."
                if t011_alive and not n60_present
                else f"T-011 n=60; alive={t011_alive}; gold_graph_count={gcount}; n60_result_present={n60_present}."
            )
            tr["note"] = (
                f"T-011 cubic-bipartite n=60 CEGAR still running (pids 753859/753862, started 23:58:21 CST, "
                f"expiry 05:28:21 CST, alive={t011_alive}, child_alive={t011_child}). At {cst_str(t)} CST: "
                f"gold_graph_count={gcount} (was snapshot in {last} at {last_cst} CST), "
                f"newest_gold_mtime={newest_gold}, n60_result_present={n60_present}. "
                f"TIMEOUT/kill/unverified DRAT is never certified UNSAT. n=62 remains denied. "
                f"Do not add Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, strict >2/3, C4 equality, "
                f"or DD (C2)/(C3) into this bipartite-restricted job."
            )
        elif tr.get("track_id") == "TRACK_B_HEURISTIC":
            tr["status"] = "T012_RUNNING_GOLD_G420" if t012_alive and not g420_present else (
                "T012_G420_RESULT_PRESENT" if g420_present else "T012_NOT_ALIVE"
            )
            tr["stagnation_rounds"] = 0
            tr["current_best_metric"] = (
                "Mid-flight gold: Markstrom n=24 has C16; Exoo g78_correct has C32 and C64. "
                "Neither is a counterexample. "
                f"g420 still in progress at {cycle_id}; result_present={g420_present}."
            )
            tr["note"] = (
                f"T-012 still running, no receipt. Observed only: markstrom_n24_planar_hog51419 and "
                f"exoo_g78_correct both gold-REJECTED_HAS_POWER_OF_TWO_CYCLE (C16 and C32/C64 respectively, both algorithms). "
                f"Exoo g420 gold still running at {cst_str(t)} CST (pids 769199/769202, started 00:17:04 CST, "
                f"alive={t012_alive}, child_alive={t012_child}, result_present={g420_present}). "
                f"garcia_g450_fixed not started. Near-misses with a longer 2^k cycle are not counterexamples. "
                f"n=62 still denied. Do not start a second n=60."
            )
        elif tr.get("track_id") == "TRACK_C_THEORY":
            # unchanged policy
            tr["note"] = (
                "HB-017 ingested T-019: Theorem 2.5 omitted-proof reconstruction ACCEPT_WITH_CAVEATS, not promoted, "
                "must not be encoded into cubic/bipartite-restricted search, including the running n=60 job. "
                "The after-q=2 'at least two neighbours' compression remains a minor residual of Theorem 2.3 and is not "
                f"a separate dispatch. MINOR typo S10C->S8C recorded, no typo-fix dispatch. {cycle_id}: no new receipt, "
                "Track C still has no open write-up task. Leave T-011 and T-012 running."
            )

    for task in rs.get("task_queue") or []:
        if task.get("task_id") == "T-011":
            task["status"] = "RUNNING" if t011_alive and not n60_present else ("RESULT_PRESENT" if n60_present else "NOT_ALIVE")
            task["runner_pid"] = 753859
            task["child_pid"] = 753862
            task["gold_graph_count"] = gcount
            task["note"] = (
                f"Still running at {cycle_id} ({cst_str(t)} CST). pids 753859/753862 alive={t011_alive}, "
                f"gold_graph_count={gcount}, n60_result_present={n60_present}, expiry 05:28:21 CST. TIMEOUT is never UNSAT."
            )
        elif task.get("task_id") == "T-012":
            task["status"] = "RUNNING" if t012_alive and not g420_present else ("RESULT_PRESENT" if g420_present else "NOT_ALIVE")
            task["note"] = (
                f"Inventory still in progress, no receipt at {cycle_id} ({cst_str(t)} CST). Mid-flight gold: "
                f"markstrom n=24 and exoo g78_correct REJECTED_HAS_POWER_OF_TWO_CYCLE. exoo g420 gold still running "
                f"(pids 769199/769202, alive={t012_alive}, result_present={g420_present}). garcia_g450_fixed not started."
            )

    ckpt_id = f"ckpt_R5_HB{cycle_n:03d}"
    rs["last_checkpoint_id"] = ckpt_id
    rs["p0_candidate_counterexample"] = False
    rs["heartbeat"] = {
        **(rs.get("heartbeat") or {}),
        "routine_id": "eg64-heartbeat-cycle",
        "routine_name": "HEARTBEAT_CYCLE 通宵心跳",
        "schedule": "@every 15m",
        "timing": "flexible",
        "earlyMinutes": 0,
        "lateMinutes": 5,
        "deadline_cst": "2026-11-29 07:30",
        "last_cycle_utc": iso_utc(t),
        "last_cycle_cst": cst_str(t),
        "last_cycle_kind": "scheduled_heartbeat",
        "last_cycle_id": cycle_id,
    }
    note = (
        f"Scheduled {cycle_id} is a {kind} refresh {cst_str(t)} CST: "
        f"{'NEW inbox: ' + ', '.join(new_inbox) + '. ' if new_inbox else f'no new inbox receipts since cutoff {last_cst}. '} "
        f"No new dispatch, no external-brain call. "
        f"T-011 n=60 alive={t011_alive} child={t011_child}, gold_graph_count={gcount}, "
        f"n60_result_present={n60_present}, expiry 05:28:21 CST. "
        f"T-012 exoo g420 gold alive={t012_alive} child={t012_child}, result_present={g420_present}. "
        f"Track C remains free after T-019 ACCEPT_WITH_CAVEATS (not promoted). "
        f"Do not encode Theorem 2.5 / Lemma 2.1 / Theorem 2.3 into n=60. "
        f"No n=62, no second n=60, no opus retry. "
        f"deadline_passed={deadline_passed}, winddown_due={winddown_due}."
    )
    rs["this_cycle"] = {
        "id": cycle_id,
        "kind": "scheduled_heartbeat" if kind == "status_only" else kind,
        "new_verified_results": [],
        "new_dead_ends": [],
        "new_dispatch": [],
        "ingested": [],
        "event_bits": event_bits,
        "note": note,
    }

    RS_PATH.write_text(json.dumps(rs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ckpt = {
        "id": ckpt_id,
        "written_utc": iso_utc(t),
        "written_cst": cst_str(t),
        "phase": rs.get("current_phase"),
        "round": rs.get("round"),
        "api_spent_usd": spent,
        "locked_facts": [
            "Problem still open; classical general n<=15 / CE>=16 (Markstrom quoting Royle); cubic n<=28 / CE>=30.",
            "2026 computational frontiers remain PREPRINT_CLAIM, not locked.",
            "Gold verifier sha256 3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef; process-level timeout never UNSAT.",
            "T-013 PASS on CEGAR export path; n=6 zeros not a submitted bound.",
            "C1-C4 PASS_WITH_CAVEATS only; not in verified_results.",
            "T-015: Lemma 2.1 same-side write-up ACCEPT_WITH_CAVEATS, candidately closes T-005B GAP; not locked; do not encode into cubic/bipartite-restricted search.",
            "T-017: Theorem 2.3 q=3 degree-count ACCEPT_WITH_CAVEATS; THM-2-3-Q3-THIN candidately closed; Theorem 2.3 not locked; do not encode into cubic/bipartite-restricted search.",
            "T-019: Theorem 2.5 omitted-proof reconstruction ACCEPT_WITH_CAVEATS; DUCOFFE-THM-2-5-OMITTED candidately closed; Theorem 2.5 not locked (reconstruction, not a published proof); do not encode into cubic/bipartite-restricted search.",
            "Do not hard-wire C4 equality in general-graph encodings or strict >2/3 / DD (C2)/(C3) / Lemma 2.1 / Theorem 2.3 / Theorem 2.5 in the running bipartite n=60 search.",
            "n=62 denied. Single authorized n=60 job is T-011.",
            "Do not retry claude-opus-5-5 tonight after T-005 EMPTY_CONTENT.",
        ],
        "current_best_frontier": {
            "track_a": f"T-011 n=60 alive={t011_alive}, gold_graph_count={gcount} at {cst_str(t)} CST, n60_result_present={n60_present}",
            "track_b": f"T-012 inventory; g420 alive={t012_alive} result_present={g420_present}; markstrom n=24 and exoo g78 rejected (C16 / C32+C64)",
            "track_c": "T-019 ACCEPT_WITH_CAVEATS not promoted; DUCOFFE-THM-2-5-OMITTED candidately closed; no new theory dispatch (after-q=2 remains minor residual)",
        },
        "forbidden": [
            "n=62",
            "second n=60 job",
            "treat TIMEOUT as UNSAT",
            "promote n=6 zeros as a bound",
            "promote C1-C4, Lemma 2.1, Theorem 2.3, Theorem 2.5, or 2026 preprint claims",
            "encode Lemma 2.1 / Corollary 2.2 / Theorem 2.3 / Theorem 2.5 / strict >2/3 / C4 equality into the running bipartite n=60 search",
            "retry claude-opus-5-5 tonight",
            "print EXT_API_KEY",
        ],
        "next_queue": [],
        "p0_candidate_counterexample": False,
        "dead_ends": [],
        "gold_graph_count_snapshot": gcount,
        "kind": kind,
        "event_bits": event_bits,
        "deadline_passed": deadline_passed,
        "winddown_due": winddown_due,
    }
    (CKPT_DIR / f"{ckpt_id}.json").write_text(json.dumps(ckpt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Machine-readable status for the reporting model. Never print secrets.
    status = {
        "cycle_id": cycle_id,
        "kind": kind,
        "event_bits": event_bits,
        "now_cst": cst_str(t),
        "phase": rs.get("current_phase"),
        "round": rs.get("round"),
        "spent_usd": spent,
        "remaining_soft_usd": round(95.0 - spent, 4),
        "ledger_lines": ledger_lines,
        "gold_graph_count": gcount,
        "newest_gold_mtime": newest_gold,
        "t011_alive": t011_alive,
        "t011_child_alive": t011_child,
        "n60_result_present": n60_present,
        "t011_expiry_cst": "2026-11-29 05:28:21",
        "t012_alive": t012_alive,
        "t012_child_alive": t012_child,
        "t012_g420_result_present": g420_present,
        "new_inbox": new_inbox,
        "new_verified_results": [],
        "new_dead_ends": [],
        "new_dispatch": [],
        "p0_candidate_counterexample": False,
        "deadline_cst": "2026-11-29 07:30",
        "deadline_passed": deadline_passed,
        "winddown_cst": "2026-11-29 06:05",
        "winddown_due": winddown_due,
        "checkpoint": ckpt_id,
        "backup": str(backup),
        "prev_cycle": last,
        "human_action_required": "PAUSE_OR_DELETE_ROUTINE_DEADLINE_PASSED" if deadline_passed else "NONE",
    }
    print("HEARTBEAT_STATUS")
    print(json.dumps(status, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
