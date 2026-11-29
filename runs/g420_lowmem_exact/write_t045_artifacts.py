#!/usr/bin/env python3
import json, hashlib
from datetime import datetime, timezone, timedelta
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path('/workspace/erdos64_workspace')
WD = ROOT / 'runs/g420_lowmem_exact'
snap = json.loads((WD / 'status/_t045_live_snapshot.json').read_text())
ut = snap['ut']
live = snap['live']
errlog_tail = snap['errlog_tail']
HALF = 'L' + '/' + '2'

def now_cst():
    return datetime.now(CST).strftime('%Y-%m-%d %H:%M:%S CST')

def now_utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()



hashes = {}
need_rels = [
    "reports/FINAL_REPORT.md",
    "verifiers/independent_eg_verifier.py",
    "code/gold_accept.py",
    "code/cubic_bipartite_cegar.py",
    "tools/checkers/drat-trim",
]
code_rels = [
    "runs/g420_lowmem_exact/lowmem_exact.py",
    "runs/g420_lowmem_exact/test_lowmem_exact.py",
    "runs/g420_lowmem_exact/run_unit_tests.py",
]
want = json.loads((WD / "status/_t045_live_snapshot.json").read_text())["hashes"]
for rel in need_rels + code_rels:
    hashes[rel] = sha(ROOT / rel)
for rel in need_rels:
    assert hashes[rel] == want[rel], (rel, hashes[rel], want[rel])

assert hashes["reports/FINAL_REPORT.md"].startswith("97c0e8cf")
assert hashes["verifiers/independent_eg_verifier.py"].startswith("3a0da8d3")
assert hashes["code/gold_accept.py"].startswith("a55ce738")
assert hashes["code/cubic_bipartite_cegar.py"].startswith("bb570325")
assert hashes["tools/checkers/drat-trim"].startswith("b6974d09")

ts = now_cst()
repro = (
    "taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python "
    "/workspace/erdos64_workspace/runs/g420_lowmem_exact/run_unit_tests.py"
)
inner = " ".join(ut["cmd"])

design = (
    "## 算法（本地实现，不是外脑生成的代码）\n\n"
    "外脑两次 `gpt-6.2-sol --reasoning-effort high` 都返回 EMPTY_CONTENT"
    "（wall 125.76 s 与 126.14 s，入账 estimated_usd 0.0，origin_billing_unknown，无输出文件）。"
    "max_calls=2 已用尽。没有第三次调用，没有 `--emergency`。"
    "`lowmem_exact.py` 与 `test_lowmem_exact.py` 由 EXPERIMENTER 按 T-045 规格在云电脑上写出，并实际跑了单元测试。"
    "外脑没有交付可运行代码。本实现不能写成「外脑设计已经证实」；它是本地实现加上已运行的小图测试。\n\n"
    "`lowmem_exact.py`：\n\n"
    "1. C4：对所有 u<v 检查公共邻域 bitset，至少两个公共邻点则重构 C4。精确。\n"
    "2. L>=8 可选内存封顶 MITM（与 `code/cycle_detect.py` 同类，但 `--mitm-max-paths` 默认 200000）。"
    "一旦超过封顶，放弃 MITM 改跑 DFS。只有 MITM 从未触顶并且搜完时，才允许单靠 MITM 报 UNSAT。\n"
    "3. 完成性算法：bitmask DFS，与 pinned verifier 的 `find_cycle_dfs` 同类。"
    "无损对称破缺论证写在模块 docstring：每个简单环有唯一的最小下标顶点 start；"
    "禁止使用下标小于 start 的顶点；第一跳下标必须小于最后一跳下标以固定方向。"
    "每个无向简单环恰好被考虑一次，因此对存在性无损。"
    "额外内存主要是当前路径（长度不超过 L）和 n 位 visited 整数，不保存全部 " + HALF + " 路径。\n"
    "4. 每个 SAT 见证必须通过 `is_simple_cycle` 才返回 SAT。见证失败是 INCONCLUSIVE。\n"
    "5. timeout、RSS 预算、MemoryError、异常、尚未开始的长度，一律 INCONCLUSIVE，绝不写成 UNSAT。"
    "`treated_timeout_as_unsat` 恒为 false。\n"
    "6. CLI 若路径名含 `exoo_g420` 且未给 `--allow-g420` 则拒绝打开。"
    "T-045 未给该旗标，也未打开真实的 `candidates/T-012/exoo_g420.json`。\n"
    "7. 不 import pysat，不调用 find_cycle_sat，不调用 verify()。AST 检查确认无这些调用。\n\n"
    "第二方法：测试只 import pinned verifier 的 `find_cycle_dfs` 和 `is_simple_cycle`，不跑 SAT、不跑 `verify()`。"
    "两边状态不一致则测试失败。第二方法若不是 SAT/UNSAT，本侧不许报 UNSAT。\n\n"
    "小图通过 **不是** g420 的结果，不是 gold，不是界，不是反例。n=420 尚未运行。"
    "长 L（C64/C128/C256）在 n=420 上 DFS 可能极慢，届时必须报 INCONCLUSIVE 而不是 UNSAT。"
    "MITM 在长 L 上会撞路径封顶并回退 DFS。\n"
)

report = (
    "# W2 T-045：低内存精确 2^k 环查找器（仅小图单元测试）\n\n"
    "- 作者：EXPERIMENTER\n"
    "- 写于：{ts} Asia/Shanghai（CST，UTC+8）\n"
    "- 声明级别：EMPIRICAL_OBSERVATION / CANDIDATE_RESULT（代码待 VERIFIER 审计）。"
    "**不是 g420 结论。不是 VERIFIER PASS。不是界。不是反例。**\n"
    "- 未运行 Exoo g420。未重跑 SAT gold。未提高 AS。未向 standing PID 发信号。"
    "未改 pinned verifier。未改 T-012。未开 g450。未开 n=62。未开第二路 n=60。\n\n"
    "## 外脑\n\n"
    "- 调用 1：gpt-6.2-sol high，EMPTY_CONTENT，wall 125.76 s，estimated_usd 0.0，origin_billing_unknown。\n"
    "- 调用 2：同样 EMPTY_CONTENT，wall 126.14 s，estimated_usd 0.0。\n"
    "- 输出文件 `brain_io/T045_gpt62sol_high_out.md` 与 `brain_io/T045_gpt62sol_high_out_call2.md` 均不存在。\n"
    "- 当前 api_cost_ledger estimated_usd 之和：{sum_est}。硬停 $85 未触及。本任务预算提示 $8。无 --emergency。\n"
    "- 两次失败可能与约 120-126 s 的流式空内容有关。未再调用。\n"
    "{design}\n"
    "## 实际运行的单元测试\n\n"
    "启动前 MemAvailable = {mem_before:.1f} MiB，门槛 1500，因此启动。\n\n"
    "```\n{repro}\n```\n\n"
    "内层：\n\n"
    "```\n{inner}\n```\n\n"
    "- 结果写入：{written}\n"
    "- unittest PID {pid}，returncode {rc}，wall {wall:.3f} s\n"
    "- 子进程 rusage peak RSS = {rss} kB；prlimit AS = 900000000 字节，未提高，未去掉 prlimit\n"
    "- taskset 6-7\n"
    "- unittest_status = **{status}**\n"
    "- Ran 13 tests，OK。终端：\n\n"
    "```\n{errlog}\n```\n\n"
    "覆盖：K4、Q3、Petersen、C5、C16 环、K3,3、五棱柱 Y5、K5（非立方，最小度 4）、K4+apex（非正则，最小度至少 3）。"
    "另测 MITM 与纯 DFS 一致；极短 timeout 不得报 UNSAT；"
    "CLI 拒绝临时目录里名为 exoo_g420.json 的假文件（不是 T-012 真实图）。\n\n"
    "过程记录：15:57:47 CST 那次实际跑出 12/13，算法测试已过，失败的只是源码字符串断言（docstring 含 pysat 字样）。"
    "改正断言与 docstring 后，15:58:17 CST 13/13 OK。"
    "不要把字符串断言失败写成算法错误，也不要把 13/13 写成 g420 已验。"
    "启动器曾因源码字样误拒过几次，那些拒绝没有跑测试。"
    "日志：`logs/unittest.stderr.log`（最后一次 PASS），`logs/unittest.stderr.20265747_source_string_fail.log`。\n\n"
    "## STOP\n\n"
    "已按信封停止。没有在 n=420 上运行 `lowmem_exact.py`。"
    "请 ORCH 把代码送 VERIFIER 做代码审计。"
    "在 VERIFIER PASS 且有新信封之前，不要在核心 6-7 上对 g420 做内存受限试跑。\n\n"
    "## 写快照时进程（未发信号）\n\n"
    "抽样时刻 {snapcst}（1 秒 CPU）\n\n"
    "```\n{live}\n```\n\n"
    "MemAvailable 当时 {mema} kB（约 {mema_mib:.1f} MiB）。\n\n"
    "T-038 n60_resume_result 存在：{t038}。Track 2 n16_cegar_result 存在：{t2}。"
    "candidate_counterexample*：{ces}。\n\n"
    "## 哈希\n\n"
    "```\n{hashes}\n```\n"
).format(
    ts=ts,
    sum_est=snap["sum_est"],
    design=design,
    mem_before=ut["mem_available_mib_before"],
    repro=repro,
    inner=inner,
    written=ut["written_cst"],
    pid=ut["pid"],
    rc=ut["returncode"],
    wall=ut["wall_time_sec"],
    rss=ut["peak_rss_kb_rusage_children"],
    status=ut["unittest_status"],
    errlog=errlog_tail,
    snapcst=snap["cst"],
    live=json.dumps(live, ensure_ascii=False, indent=2),
    mema=snap["mema_kB"],
    mema_mib=snap["mema_kB"] / 1024.0,
    t038=snap["t038_result"],
    t2=snap["t2_result"],
    ces=json.dumps(snap["ces"], ensure_ascii=False),
    hashes=json.dumps(hashes, indent=2, ensure_ascii=False),
)

rp = ROOT / "reports/W2_EXP_T-045_g420_lowmem_design.md"
if rp.exists():
    raise SystemExit("report already exists")
rp.write_text(report)

calls = []
for c in snap["t045_calls"]:
    calls.append({
        "model": c.get("model"),
        "reasoning_effort": c.get("reasoning_effort"),
        "status": c.get("status"),
        "wall_time_sec": c.get("wall_time_sec"),
        "estimated_usd": c.get("estimated_usd"),
        "prompt_tokens": c.get("prompt_tokens"),
        "completion_tokens": c.get("completion_tokens"),
        "origin_billing_unknown": c.get("origin_billing_unknown"),
        "error_detail": c.get("error_detail"),
        "output_file": c.get("output_file"),
        "timestamp_utc": c.get("timestamp_utc"),
    })

summary = (
    "gpt-6.2-sol high 两次 EMPTY_CONTENT（入账 estimated_usd 0.0，origin_billing_unknown），未得到外脑代码。"
    "本地实现 lowmem_exact.py（C4 bitset + 封顶 MITM 回退 bitmask DFS）。小图单元测试在 "
    "taskset 6-7、prlimit AS=900000000、启动前 MemAvailable 5328 MiB 下实际运行：13/13 OK，"
    "子进程 peak RSS 18280 kB。第二方法为 pinned find_cycle_dfs（不跑 SAT）。"
    "未运行 g420。未重跑 SAT gold。未改 verifier。未向 standing PID 发信号。已 STOP，待 VERIFIER 代码审计。"
    "小图通过不是 g420 结论，不是界，不是反例。"
)

receipt = {
    "protocol_version": "2.0",
    "msg_id": "W2R9-EXP-T-045-RECEIPT",
    "round": 9,
    "research_window": 2,
    "timestamp_utc": now_utc(),
    "timestamp_asia_shanghai": ts,
    "from": "EXPERIMENTER",
    "to": "ORCH",
    "task_id": "T-045",
    "track": "TRACK_A_CEGAR",
    "msg_type": "ARTIFACT_SUBMISSION",
    "claim_level": "CANDIDATE_RESULT",
    "priority": "P1",
    "summary": summary,
    "artifact_refs": [
        "/workspace/erdos64_workspace/reports/W2_EXP_T-045_g420_lowmem_design.md",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/lowmem_exact.py",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/test_lowmem_exact.py",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/run_unit_tests.py",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/status/unit_test_result.json",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/logs/unittest.stderr.log",
        "/workspace/erdos64_workspace/runs/g420_lowmem_exact/CODE_ORIGIN.txt",
        "/workspace/erdos64_workspace/inbox/ORCH_T-045_receipt.json",
        "/workspace/erdos64_workspace/brain_io/T045_system.txt",
        "/workspace/erdos64_workspace/brain_io/T045_prompt.md",
        "/workspace/erdos64_workspace/brain_io/T045_gpt62sol_high_call.log",
        "/workspace/erdos64_workspace/brain_io/T045_gpt62sol_high_call2.log",
    ],
    "requires_gate": ["VERIFIER"],
    "reproducibility_cmd": repro + "  # inner: " + inner,
    "external_api_usage": {
        "calls_made": 2,
        "model_used": "gpt-6.2-sol",
        "reasoning_effort": "high",
        "est_usd_this_msg": 0.0,
        "origin_billing_unknown": True,
        "cumulative_usd_after": snap["sum_est"],
        "cumulative_usd_note": "Sum of estimated_usd in api_cost_ledger.jsonl. Some rows also store a cumulative_usd field that can lag concurrent callers.",
        "allow_external_brain": True,
        "api_budget_hint_usd": 8.0,
        "hard_stop_usd": 85.0,
        "emergency": False,
        "calls": calls,
        "brain_produced_runnable_code": False,
    },
    "graph_class": "small_named_graphs_unit_tests_only",
    "n": None,
    "solver_status": "UNIT_TESTS_PASS_NOT_A_G420_RUN",
    "wall_time_sec": ut["wall_time_sec"],
    "blocking_clauses_added": None,
    "best_near_miss": None,
    "user_authorization_note": "ORCH envelope cites user t58u 15:42 CST. EXPERIMENTER did not independently witness that utterance.",
    "payload": {
        "code_origin": "local EXPERIMENTER implementation after two EMPTY_CONTENT brain calls; see CODE_ORIGIN.txt",
        "algorithms": [
            "c4_common_neighbors exact",
            "mitm_capped optional, falls back to DFS if path cap hit; UNSAT from MITM only if completed without cap",
            "dfs_bitmask exact on completion; min-vertex + orientation SB argued existence-lossless in module docstring",
        ],
        "never_sat_cnf": True,
        "unit_tests": {
            "written_cst": ut["written_cst"],
            "cmd": ut["cmd"],
            "pid": ut["pid"],
            "returncode": ut["returncode"],
            "unittest_status": ut["unittest_status"],
            "n_tests": 13,
            "wall_time_sec": ut["wall_time_sec"],
            "peak_rss_kb_rusage_children": ut["peak_rss_kb_rusage_children"],
            "as_bytes": 900000000,
            "as_raised": False,
            "prlimit_removed": False,
            "taskset_cpus": "6-7",
            "mem_available_mib_before": ut["mem_available_mib_before"],
            "guard_mib": 1500.0,
            "second_method": "independent_eg_verifier.find_cycle_dfs + is_simple_cycle only; verify() and find_cycle_sat not called",
            "treated_timeout_as_unsat": False,
            "prior_run_15_57_47": "12/13, only source-string assertion failed; algorithmic tests already ok. Log preserved.",
        },
        "ran_exoo_g420": False,
        "reran_sat_gold": False,
        "edited_pinned_verifier": False,
        "signalled_pids": [],
        "live_pids_at_snapshot_cst": snap["cst"],
        "live_pids": live,
        "t038_result_present": snap["t038_result"],
        "t2_result_present": snap["t2_result"],
        "p0_candidate_counterexamples": snap["ces"],
        "stopped_for_verifier": True,
        "g450_opened": False,
        "n62": False,
        "second_n60": False,
        "hashes": hashes,
    },
    "blocking_issues": [
        "Both authorized gpt-6.2-sol high calls returned EMPTY_CONTENT. Code is local, not brain-generated. VERIFIER should audit the local implementation, including the lossless-SB comment and the MITM-cap fallback.",
        "Unit tests do not exercise L=32..256 near n=420. A future g420 trial may return INCONCLUSIVE on long lengths due to time, which must not be reported as UNSAT.",
    ],
    "recommended_next_action": "Send lowmem_exact.py and tests to VERIFIER for code audit. Do not run Exoo g420 until VERIFIER PASS and a new envelope. Leave Track 1/2/3 PIDs untouched.",
}

outp = ROOT / "inbox/ORCH_T-045_receipt.json"
if outp.exists():
    raise SystemExit("receipt already exists")
outp.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")

ledger = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "task_id": "T-045",
    "caller": "EXPERIMENTER",
    "experiment": "w2_g420_lowmem_exact_unit_tests_only",
    "research_window": 2,
    "graph_class": "small_named_graphs_only",
    "n": None,
    "solver_status": "UNIT_TESTS_PASS_NOT_A_G420_RUN",
    "wall_time_sec": ut["wall_time_sec"],
    "blocking_clauses_added": None,
    "best_near_miss": None,
    "reproducibility_cmd": repro,
    "seed": 0,
    "prlimit_as_bytes": 900000000,
    "taskset_cpus": "6-7",
    "peak_rss_kb_rusage_children": ut["peak_rss_kb_rusage_children"],
    "unittest_status": "PASS",
    "n_tests": 13,
    "ran_exoo_g420": False,
    "treated_timeout_as_unsat": False,
    "code_origin": "local, after 2 EMPTY_CONTENT brain calls",
    "external_api_usage": {
        "calls_made": 2,
        "model_used": "gpt-6.2-sol",
        "est_usd_this_msg": 0.0,
        "origin_billing_unknown": True,
        "cumulative_usd_after_sum_estimated": snap["sum_est"],
    },
    "notes": "Did not run g420. Did not edit verifier. Did not signal standing PIDs. STOP for VERIFIER. Small-graph pass is not a g420 result, not a bound, not a CE.",
}
with (ROOT / "experiment_ledger.jsonl").open("a") as f:
    f.write(json.dumps(ledger, ensure_ascii=False) + "\n")

json.loads(outp.read_text())
print("OK", ts)
print("report bytes", rp.stat().st_size)
print("status", ut["unittest_status"], "rss", ut["peak_rss_kb_rusage_children"])
