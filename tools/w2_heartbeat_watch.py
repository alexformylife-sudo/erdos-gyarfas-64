# W2 heartbeat intake + persist helper. Invoked by the HEARTBEAT_CYCLE saved script.
# Mid-run _gold_graph_*.json are rejected SAT models, never counterexamples.
# TIMEOUT/ERROR/empty/kill/max_models are never UNSAT and never a bound.
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Shanghai")
WS = pathlib.Path("/workspace/erdos64_workspace")
EXPECTED_W1_SHA = "97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f"
PHASE4 = datetime(2026, 11, 30, 10, 20, tzinfo=TZ)
DEADLINE = datetime(2026, 11, 30, 11, 45, tzinfo=TZ)
N60_HARD_END = datetime(2026, 11, 30, 10, 0, tzinfo=TZ)
RUN = WS / "code/runs/W2_T-038_n60_resume"
WORK = RUN / "work"
PID_FILE = RUN / "logs/n60_resume.pid"
RESULT = WORK / "n60_resume_result.json"
LEDGER = WS / "api_cost_ledger.jsonl"
INBOX = WS / "inbox"
STATE_PATH = WS / "research_state.json"
W1_REPORT = WS / "reports/FINAL_REPORT.md"
LOG_PATH = WS / "checkpoints/w2_heartbeat_log.jsonl"


def now() -> datetime:
    return datetime.now(TZ)


def cst_str(dt: datetime | None = None) -> str:
    return (dt or now()).strftime("%Y-%m-%d %H:%M:%S CST")


def utc_str(dt: datetime | None = None) -> str:
    return (dt or now()).astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pid_alive(pid) -> bool:
    if not pid:
        return False
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False
    if pathlib.Path(f"/proc/{pid}").exists():
        return True
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False


def cmd_of(pid) -> str:
    p = pathlib.Path(f"/proc/{int(pid)}/cmdline")
    if not p.exists():
        return ""
    try:
        return p.read_bytes().replace(b"\x00", b" ").decode("utf-8", "replace").strip()
    except OSError:
        return ""


def etime_of(pid):
    try:
        ticks = os.sysconf("SC_CLK_TCK")
        uptime = float(pathlib.Path("/proc/uptime").read_text().split()[0])
        stat = pathlib.Path(f"/proc/{int(pid)}/stat").read_text()
        rest = stat[stat.rfind(")") + 2 :].split()
        startticks = int(rest[19])
        secs = max(0, int(uptime - startticks / ticks))
        h, rem = divmod(secs, 3600)
        m, s = divmod(rem, 60)
        return f"{h:02d}:{m:02d}:{s:02d}", secs
    except Exception:
        return None, None


def pgrep_n60_n62():
    r = subprocess.run(["ps", "-eo", "pid,cmd"], capture_output=True, text=True)
    n60, n62, other = [], [], []
    for line in r.stdout.splitlines():
        if "W2_T-038_n60_resume" in line:
            n60.append(line.strip())
        elif re.search(r"n62|n=62", line) and "python" in line and "w2_heartbeat" not in line:
            n62.append(line.strip())
        elif ("n60_resume" in line or "run_n60_resume" in line) and "w2_heartbeat" not in line:
            other.append(line.strip())
    return n60, n62, other


def intake():
    now_dt = now()
    events = []
    facts = {}

    rows = []
    if LEDGER.exists():
        for line in LEDGER.read_text().splitlines():
            if line.strip():
                rows.append(json.loads(line))
    cum = float(rows[-1]["cumulative_usd"]) if rows and "cumulative_usd" in rows[-1] else 0.0
    sum_est = 0.0
    for r in rows:
        try:
            sum_est += float(r.get("estimated_usd") or 0)
        except (TypeError, ValueError):
            pass
    facts["ledger_rows"] = len(rows)
    facts["ledger_cumulative_usd"] = cum
    facts["ledger_sum_estimated_usd"] = round(sum_est, 6)
    facts["ledger_last_task"] = rows[-1].get("task_id") if rows else None
    if abs(cum - sum_est) > 0.0001:
        events.append({"type": "LEDGER_CUMULATIVE_MISMATCH", "cum": cum, "sum_est": sum_est})
    if cum >= 85.0:
        events.append({"type": "SPEND_PHASE4_TRIGGER", "usd": cum})

    if W1_REPORT.exists():
        w1sha = sha256(W1_REPORT)
    else:
        w1sha = "MISSING"
        events.append({"type": "W1_FINAL_REPORT_MISSING"})
    facts["final_report_w1_sha256"] = w1sha
    if w1sha != EXPECTED_W1_SHA:
        events.append({"type": "ALERT_W1_FINAL_REPORT_SHA_CHANGED", "got": w1sha, "expected": EXPECTED_W1_SHA})
    facts["final_report_w2_exists"] = (WS / "reports/FINAL_REPORT_W2.md").exists()

    inbox_snap = {}
    if INBOX.exists():
        for p in INBOX.iterdir():
            if p.is_file():
                stt = p.stat()
                inbox_snap[p.name] = f"{int(stt.st_mtime * 1000)}:{stt.st_size}"
    facts["inbox_count"] = len(inbox_snap)

    golds = list(WORK.glob("_gold_graph_*.json")) if WORK.exists() else []
    facts["gold_count"] = len(golds)
    if golds:
        last_gold = max(golds, key=lambda p: p.stat().st_mtime)
        facts["last_gold_mtime_cst"] = datetime.fromtimestamp(last_gold.stat().st_mtime, TZ).strftime("%Y-%m-%d %H:%M:%S CST")
        facts["last_gold_name"] = last_gold.name

    result_present = RESULT.exists()
    facts["result_present"] = result_present
    result_obj = None
    if result_present:
        try:
            result_obj = json.loads(RESULT.read_text())
            facts["result_sha256"] = sha256(RESULT)
            facts["result_status"] = result_obj.get("status") or result_obj.get("raw_status")
            facts["treated_timeout_as_unsat"] = result_obj.get("treated_timeout_as_unsat")
            facts["certified_candidate"] = result_obj.get("certified_candidate")
            facts["result_keys"] = list(result_obj.keys())[:40]
        except Exception as e:
            events.append({"type": "RESULT_JSON_UNREADABLE", "error": str(e)})
            facts["result_sha256"] = sha256(RESULT)

    st = json.loads(STATE_PATH.read_text())
    t038 = ((st.get("window2") or {}).get("tasks") or {}).get("T-038") or {}
    runner_pid = t038.get("runner_pid")
    child_pid = t038.get("child_pid")
    if PID_FILE.exists():
        try:
            pf = int(PID_FILE.read_text().strip())
            facts["pid_file"] = pf
            if runner_pid and pf != int(runner_pid):
                events.append({"type": "T038_PID_FILE_MISMATCH", "state_pid": runner_pid, "pid_file": pf})
            if not runner_pid:
                runner_pid = pf
        except (TypeError, ValueError, OSError):
            pass

    runner_alive = pid_alive(runner_pid)
    child_alive = pid_alive(child_pid)
    facts["t038_runner_pid"] = runner_pid
    facts["t038_child_pid"] = child_pid
    facts["t038_runner_alive"] = runner_alive
    facts["t038_child_alive"] = child_alive
    if runner_alive:
        facts["t038_runner_cmd"] = cmd_of(runner_pid)
        facts["t038_runner_etime"], facts["t038_runner_etime_sec"] = etime_of(runner_pid)
    if child_alive:
        facts["t038_child_cmd"] = cmd_of(child_pid)
        facts["t038_child_etime"], facts["t038_child_etime_sec"] = etime_of(child_pid)

    n60_lines, n62_lines, other_n60 = pgrep_n60_n62()
    facts["n60_ps_lines"] = n60_lines
    facts["n62_ps_lines"] = n62_lines
    facts["other_n60_ps_lines"] = other_n60
    if n62_lines:
        events.append({"type": "ALERT_N62_PROCESS", "lines": n62_lines})
    foreign = [ln for ln in other_n60 if "W2_T-038_n60_resume" not in ln]
    if foreign:
        events.append({"type": "ALERT_FOREIGN_OR_SECOND_N60", "lines": foreign})

    if st.get("p0_candidate_counterexample"):
        events.append({"type": "P0_FLAG_IN_STATE", "value": st.get("p0_candidate_counterexample")})

    facts["now_cst"] = cst_str(now_dt)
    facts["now_utc"] = utc_str(now_dt)
    if now_dt >= DEADLINE:
        events.append({"type": "DEADLINE_PASSED", "now_cst": facts["now_cst"], "deadline": "2026-11-30 11:45"})
    if now_dt >= PHASE4:
        events.append({"type": "PHASE4_STARTED", "now_cst": facts["now_cst"], "phase4": "2026-11-30 10:20"})
    if now_dt >= N60_HARD_END and (runner_alive or child_alive) and not result_present:
        events.append({"type": "T038_PAST_HARD_END_STILL_RUNNING", "now_cst": facts["now_cst"]})
    if result_present and result_obj and result_obj.get("certified_candidate"):
        events.append({"type": "CERTIFIED_CANDIDATE_IN_RESULT", "value": result_obj.get("certified_candidate")})

    return {
        "facts": facts,
        "events_unconditional": events,
        "inbox_snap": inbox_snap,
        "current_this_cycle_id": (st.get("this_cycle") or {}).get("id"),
        "current_phase": st.get("current_phase"),
        "research_window": st.get("research_window"),
        "state_spent": (st.get("dual_budget") or {}).get("ext_api_spent_usd"),
        "t038_state": {k: t038.get(k) for k in ["status", "runner_pid", "child_pid", "started_cst", "hard_end_cst", "result_json_present", "certified_candidate", "n62_started", "preloaded_blocking_clauses"]},
        "t039_status": (((st.get("window2") or {}).get("tasks") or {}).get("T-039") or {}).get("status"),
    }


def apply_cursor(snap, prev):
    ev = list(snap["events_unconditional"])
    facts = snap["facts"]
    inbox_snap = snap["inbox_snap"]
    if not prev:
        return ev
    if prev.get("ledger_cumulative_usd") != facts["ledger_cumulative_usd"]:
        ev.append({"type": "LEDGER_SPEND_CHANGED", "from": prev.get("ledger_cumulative_usd"), "to": facts["ledger_cumulative_usd"]})
    if (not prev.get("result_present")) and facts["result_present"]:
        ev.append({"type": "T038_RESULT_APPEARED", "result_status": facts.get("result_status")})
    if prev.get("t038_runner_alive") and not facts["t038_runner_alive"]:
        ev.append({"type": "T038_RUNNER_DIED", "pid": prev.get("t038_runner_pid")})
    if prev.get("t038_child_alive") and not facts["t038_child_alive"]:
        ev.append({"type": "T038_CHILD_DIED", "pid": prev.get("t038_child_pid")})
    if prev.get("t038_runner_pid") and facts.get("t038_runner_pid") and prev.get("t038_runner_pid") != facts.get("t038_runner_pid"):
        ev.append({"type": "T038_RUNNER_PID_CHANGED", "from": prev.get("t038_runner_pid"), "to": facts.get("t038_runner_pid")})
    prev_inbox = prev.get("inbox_snapshot") or {}
    new_or_changed = [f"{name}={sig}" for name, sig in inbox_snap.items() if prev_inbox.get(name) != sig]
    disappeared = [name for name in prev_inbox if name not in inbox_snap]
    if new_or_changed:
        ev.append({"type": "NEW_OR_CHANGED_INBOX", "files": new_or_changed})
    if disappeared:
        ev.append({"type": "INBOX_FILES_DISAPPEARED", "files": disappeared})
    return ev


def next_cycle_id(prev):
    last = (prev or {}).get("last_cycle_id") or ""
    m = re.fullmatch(r"W2-HB-(\d+)", str(last))
    n = int(m.group(1)) + 1 if m else 1
    return f"W2-HB-{n:03d}"


def persist(snap, events, cycle_id, material):
    facts = snap["facts"]
    st = json.loads(STATE_PATH.read_text())
    now_cst = facts["now_cst"]
    now_utc = facts["now_utc"]
    w2 = st.setdefault("window2", {})
    if (st.get("this_cycle") or {}).get("id") == "HB-061-DEADLINE":
        arch = st.setdefault("window1_archive", {})
        arch.setdefault("closeout_this_cycle", st["this_cycle"])
        st["previous_cycle"] = st["this_cycle"]
    elif st.get("this_cycle"):
        st["previous_cycle"] = st["this_cycle"]

    st["this_cycle"] = {
        "id": cycle_id,
        "kind": "scheduled_heartbeat_w2_event" if material else "scheduled_heartbeat_w2_watch",
        "window": 2,
        "cst": now_cst,
        "utc": now_utc,
        "new_dispatch": [],
        "new_verified_results": [],
        "new_dead_ends": [],
        "spent_usd": facts.get("ledger_cumulative_usd"),
        "p0_candidate_counterexample": False,
        "t038_runner_alive": facts.get("t038_runner_alive"),
        "t038_child_alive": facts.get("t038_child_alive"),
        "t038_runner_pid": facts.get("t038_runner_pid"),
        "t038_child_pid": facts.get("t038_child_pid"),
        "t038_gold_graphs": facts.get("gold_count"),
        "t038_result_present": facts.get("result_present"),
        "final_report_w1_sha256": facts.get("final_report_w1_sha256"),
        "w1_sha_unchanged": facts.get("final_report_w1_sha256") == EXPECTED_W1_SHA,
        "event_types": [e.get("type") for e in events],
        "note": (
            "W2 heartbeat observed material event(s); see event_types. Mid-run gold graphs are never CEs. TIMEOUT/ERROR/empty/kill/max_models are never UNSAT."
            if material
            else "Quiet W2 watch: T-038 n=60 status recorded, mid-run _gold_graph_*.json are rejected SAT models not CEs. No dispatch, no external-brain call, no user ping."
        ),
    }
    st["updated_cst"] = now_cst
    st["updated_utc"] = now_utc
    st["research_window"] = 2

    tasks = w2.setdefault("tasks", {})
    if "T-038" in tasks:
        t = tasks["T-038"]
        t["runner_pid"] = facts.get("t038_runner_pid")
        t["child_pid"] = facts.get("t038_child_pid")
        t["result_json_present"] = facts.get("result_present")
        t["tmp_gold_graphs"] = facts.get("gold_count")
        t["last_gold_mtime_cst"] = facts.get("last_gold_mtime_cst")
        t["last_observed_cst"] = now_cst
        t["runner_alive"] = facts.get("t038_runner_alive")
        t["child_alive"] = facts.get("t038_child_alive")
        if facts.get("result_present"):
            t["result_status"] = facts.get("result_status")
            t["certified_candidate"] = facts.get("certified_candidate")
            t["treated_timeout_as_unsat"] = facts.get("treated_timeout_as_unsat")
        else:
            if facts.get("t038_runner_alive") or facts.get("t038_child_alive"):
                t["status"] = "RUNNING_ORCH_INDEPENDENT_CONFIRM"
            t["certified_candidate"] = None
        t["n62_started"] = False
        t["note"] = "RUNNING is not UNSAT and not a bound. New _gold_graph_*.json under W2 work are rejected models, not CEs. Receipt is not VERIFIER PASS."

    w2["last_heartbeat_id"] = cycle_id
    w2["last_heartbeat_cst"] = now_cst
    w2.setdefault("gold_graph_series", {})[cycle_id] = {
        "gold": facts.get("gold_count"),
        "cst": now_cst,
        "runner_alive": facts.get("t038_runner_alive"),
        "child_alive": facts.get("t038_child_alive"),
        "result_present": facts.get("result_present"),
    }
    st["w2_hb_strategy"] = {
        "phase": st.get("current_phase"),
        "focus": "Watch the single W2 n=60 job under code/runs/W2_T-038_n60_resume. Do not start n=62 or a second n=60. Do not encode unlocked lemmas. Quiet if no new event.",
        "final_report_path": "/workspace/erdos64_workspace/reports/FINAL_REPORT_W2.md",
        "phase4_cst": "2026-11-30 10:20",
        "final_report_due_cst": "2026-11-30 11:30",
        "heartbeat_end_cst": "2026-11-30 11:45",
        "n60_hard_end_cst": "2026-11-30 10:00",
        "spent_usd": facts.get("ledger_cumulative_usd"),
        "human_action": "NONE",
    }
    db = st.setdefault("dual_budget", {})
    spent = float(facts.get("ledger_cumulative_usd") or 0)
    db["ext_api_spent_usd"] = spent
    db["ext_api_remaining_soft_usd"] = round(95.0 - spent, 6)

    text = json.dumps(st, ensure_ascii=False, indent=2) + "\n"
    tmp = STATE_PATH.with_suffix(".json.tmp_w2hb")
    tmp.write_text(text)
    os.replace(tmp, STATE_PATH)

    log_row = {
        "cycle_id": cycle_id,
        "cst": now_cst,
        "material": material,
        "event_types": [e.get("type") for e in events],
        "gold": facts.get("gold_count"),
        "runner_alive": facts.get("t038_runner_alive"),
        "child_alive": facts.get("t038_child_alive"),
        "result_present": facts.get("result_present"),
        "spent_usd": facts.get("ledger_cumulative_usd"),
        "w1_sha_ok": facts.get("final_report_w1_sha256") == EXPECTED_W1_SHA,
    }
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as f:
        f.write(json.dumps(log_row, ensure_ascii=False) + "\n")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "intake"
    if mode == "intake":
        snap = intake()
        prev = None
        raw = sys.stdin.read().strip()
        if raw:
            prev = json.loads(raw)
        events = apply_cursor(snap, prev)
        cycle_id = next_cycle_id(prev)
        material = len(events) > 0
        sys.stdout.write(json.dumps({"snap": snap, "events": events, "cycle_id": cycle_id, "material": material}, ensure_ascii=False))
        return
    if mode == "persist":
        payload = json.loads(sys.stdin.read())
        persist(payload["snap"], payload["events"], payload["cycle_id"], bool(payload["material"]))
        sys.stdout.write("PERSIST_OK " + payload["cycle_id"] + " material=" + str(bool(payload["material"])).lower())
        return
    raise SystemExit("unknown mode: " + mode)


if __name__ == "__main__":
    main()
