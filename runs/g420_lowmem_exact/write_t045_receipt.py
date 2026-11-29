#!/usr/bin/env python3
import json, hashlib, os, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
WD = ROOT / "runs/g420_lowmem_exact"

def now_cst():
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")

def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def pidinfo(pid):
    if not Path("/proc/%d" % pid).is_dir():
        return {"pid": pid, "alive": False}
    stt = Path("/proc/%d/status" % pid).read_text()
    def f(k):
        for l in stt.splitlines():
            if l.startswith(k + ":"):
                return l.split(":", 1)[1].strip()
    st = open("/proc/%d/stat" % pid).read().split()
    hz = os.sysconf("SC_CLK_TCK")
    c1 = int(st[13]) + int(st[14])
    time.sleep(1.0)
    if not Path("/proc/%d" % pid).is_dir():
        return {"pid": pid, "alive": False}
    st2 = open("/proc/%d/stat" % pid).read().split()
    c2 = int(st2[13]) + int(st2[14])
    return {
        "pid": pid, "alive": True, "ppid": int(f("PPid")),
        "state": f("State"), "cpus_allowed": f("Cpus_allowed_list"),
        "rss_kB": int(f("VmRSS").split()[0]),
        "cpu_pct_1s": round((c2 - c1) / hz * 100.0, 1),
    }

live = {}
for p in (196191, 196218, 241073, 241076, 241098, 241371):
    live[str(p)] = pidinfo(p)

ut = json.loads((WD / "status/unit_test_result.json").read_text())
errlog = (WD / "logs/unittest.stderr.log").read_text()
ledger_lines = [json.loads(l) for l in (ROOT / "api_cost_ledger.jsonl").read_text().splitlines() if l.strip()]
t045_calls = [r for r in ledger_lines if r.get("task_id") == "T-045" and r.get("caller") == "EXPERIMENTER"]
sum_est = round(sum(float(r.get("estimated_usd", 0) or 0) for r in ledger_lines), 4)
last_cum_field = ledger_lines[-1].get("cumulative_usd")

hashes = {
    "runs/g420_lowmem_exact/lowmem_exact.py": sha(WD / "lowmem_exact.py"),
    "runs/g420_lowmem_exact/test_lowmem_exact.py": sha(WD / "test_lowmem_exact.py"),
    "runs/g420_lowmem_exact/run_unit_tests.py": sha(WD / "run_unit_tests.py"),
    "verifiers/independent_eg_verifier.py": sha(ROOT / "verifiers/independent_eg_verifier.py"),
    "code/gold_accept.py": sha(ROOT / "code/gold_accept.py"),
    "code/cubic_bipartite_cegar.py": sha(ROOT / "code/cubic_bipartite_cegar.py"),
    "reports/FINAL_REPORT.md": sha(ROOT / "reports/FINAL_REPORT.md"),
    "tools/checkers/drat-trim": sha(ROOT / "tools/checkers/drat-trim"),
}

mema = 0
for line in Path("/proc/meminfo").read_text().splitlines():
    if line.startswith("MemAvailable:"):
        mema = int(line.split()[1])

t038_result = (ROOT / "code/runs/W2_T-038_n60_resume/work/n60_resume_result.json").is_file()
t2_result = (ROOT / "runs/track_2_targeted_search/work/n16_cegar_result.json").is_file()
ces = sorted(str(p) for p in (ROOT / "candidates").rglob("candidate_counterexample*"))
g420_ran = False

repro = (
    "taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python "
    "/workspace/erdos64_workspace/runs/g420_lowmem_exact/run_unit_tests.py"
)
# inner cmd actually executed
inner = " ".join(ut["cmd"])

ts = now_cst()

design = """
## 算法（本地实现，不是外脑生成）

外脑两次 gpt-6.2-sol high 均 EMPTY_CONTENT（wall 125.76 s 与 126.14 s，入账 estimated_usd 0.0，origin_billing_unknown）。max_calls=2 已用尽。没有第三次，没有 --emergency。代码由 EXPERIMENTER 按 T-045 规格在云电脑上写出并实际跑了单元测试。

`lowmem_exact.py`：

1. C4：对所有 u<v 检查公共邻域 bitset，至少 2 个公共邻点则重构 C4。完全精确。
2. L>=8：可选内存封顶 MITM（与 `code/cycle_detect.py` 同类，但 `--mitm-max-paths` 默认 200000，超额则放弃 MITM，改跑 DFS）。MITM 只有在封顶从未触发且搜完时，才允许单独给出 UNSAT。
3. 完成性算法：bitmask DFS。与 pinned verifier 的 `find_cycle_dfs` 同类：起点必须是环上最小下标，禁止更小下标顶点，第一跳下标 < 最后一跳下标以固定方向。每个无向简单环恰好被考虑一次，因此对「存在性」无损。额外内存主要是当前路径（长度 ≤ L）和 n 位 visited mask，不保存全部 L/2 路径。
4. 每个 SAT 见证必须通过 `is_simple_cycle` 才返回 SAT。见证失败是 INCONCLUSIVE。
5. timeout、RSS 预算、MemoryError、异常、未开始的长度，一律 INCONCLUSIVE，绝不写成 UNSAT。`treated_timeout_as_unsat` 恒为 false。
6. CLI 若路径名含 `exoo_g420` 且未给 `--allow-g420` 则拒绝打开。T-045 未给该旗标，也未打开 `candidates/T-012/exoo_g420.json`。
7. 不 import pysat，不调用 find_cycle_sat，不调用 verify()。

第二方法：测试只 import pinned verifier 的 `find_cycle_dfs` 和 `is_simple_cycle`，不跑 SAT、不跑 `verify()`。两边状态不一致则测试失败。第二方法若不是 SAT/UNSAT，本侧不许报 UNSAT。

这套小图通过 **不是** g420 的结果，不是 gold，不是界，不是反例。n=420 尚未运行。长 L（C64/C128/C256）在 n=420 上 DFS 可能极慢，届时应报 INCONCLUSIVE 而不是 UNSAT。MITM 在长 L 上会撞路径封顶并回退 DFS。
"""

report = """# W2 T-045：低内存精确 2^k 环查找器（仅小图单元测试）

- 作者：EXPERIMENTER
- 写于：%s Asia/Shanghai（CST，UTC+8）
- 声明级别：EMPIRICAL_OBSERVATION / CANDIDATE_RESULT（代码待 VERIFIER 审计）。**不是 g420 结论。不是 VERIFIER PASS。不是界。不是反例。**
- 未运行 Exoo g420。未重跑 SAT gold。未提高 AS。未向 standing PID 发信号。未改 pinned verifier。未改 T-012。未开 g450。未开 n=62。未开第二路 n=60。

## 外脑

- 调用 1：gpt-6.2-sol high，EMPTY_CONTENT，wall 125.76 s，estimated_usd 0.0，origin_billing_unknown。无输出文件。
- 调用 2：同上，EMPTY_CONTENT，wall 126.14 s，estimated_usd 0.0。无输出文件。
- 调用前累计（estimated 之和）约 5.1165 然后 5.2121。当前 estimated 之和 %s。硬停 $85 未触及。预算提示 $8。无 --emergency。
- 外脑没有交付任何可运行代码。下面的实现是本地写出的，不是外脑结果。

%s

## 实际运行的单元测试

启动前 MemAvailable = %.1f MiB ≥ 1500，因此启动。

命令：

```
%s
```

内层：

```
%s
```

- 写于：%s
- unittest PID %s，returncode %s，wall %.3f s
- 子进程 rusage peak RSS = %s kB（AS 上限 900000000 字节）
- taskset 6-7
- unittest_status = **%s**
- 13 tests OK。终端摘录：

```
%s
```

测试图只含小图：K4、Q3、Petersen、C5、C16、K3,3、五棱柱、K5（非立方 δ=4）、K4+apex（非正则 δ≥3）。另测：MITM 与纯 DFS 一致；极短 timeout 不得报 UNSAT；CLI 拒绝名为 exoo_g420.json 的临时文件（不是 T-012 那份）。

中间一次 15:57:47 CST 的运行是 12/13：算法测试已过，失败的只是源码字符串断言（docstring 里写了 "pysat" 字样）。已改正断言与 docstring 后，15:58:17 CST 13/13 OK。不要把那次字符串失败说成算法错误，也不要把 13/13 说成 g420 已验。

## 未做 / 停止

已按信封 **STOP**。未在 n=420 上跑 `lowmem_exact.py`。等 VERIFIER 代码审计。审计 PASS 且有新信封之前，不要在 6-7 上对 g420 做内存受限试跑。

## 写报告时进程（未发信号）

%s

MemAvailable 现在 %s kB（约 %.1f MiB）。

T-038 n60_resume_result 存在：%s。Track 2 n16_cegar_result 存在：%s。candidate_counterexample*：%s。

## 哈希

%s

T-012 / FINAL / verifier / gold_accept / encoder / drat-trim 应与锁定值一致。
""" % (
    ts, sum_est, design,
    ut["mem_available_mib_before"], repro, inner,
    ut["written_cst"], ut["pid"], ut["returncode"], ut["wall_time_sec"],
    ut["peak_rss_kb_rusage_children"], ut["unittest_status"],
    "\n".join(errlog.strip().splitlines()[-16:]),
    json.dumps(live, ensure_ascii=False, indent=2),
    mema, mema / 1024.0,
    t038_result, t2_result, ces,
    json.dumps(hashes, indent=2),
)

# The above has a stupid 1024. ind if False. rewrite report without it.
print("skip, rewrite cleanly")
print("sum_est", sum_est, "live", {k: v.get("alive") for k,v in live.items()})
print("hashes_ok", hashes["verifiers/independent_eg_verifier.py"].startswith("3a0da8d3"))
(WD / "status" / "_t045_live_snapshot.json").write_text(json.dumps({
    "cst": ts, "live": live, "sum_est": sum_est, "mema_kB": mema,
    "t038_result": t038_result, "t2_result": t2_result, "ces": ces,
    "hashes": hashes, "t045_calls": t045_calls, "ut": {k: ut[k] for k in ut if k not in ("stdout_tail","stderr_tail")},
    "errlog_tail": "\n".join(errlog.strip().splitlines()[-16:]),
}, ensure_ascii=False, indent=2) + "\n")
print("snapshot written", ts)
