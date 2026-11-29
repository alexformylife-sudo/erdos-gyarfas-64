# W2 T-045：低内存精确 2^k 环查找器（仅小图单元测试）

- 作者：EXPERIMENTER
- 写于：2026-11-29 16:01:47 CST Asia/Shanghai（CST，UTC+8）
- 声明级别：EMPIRICAL_OBSERVATION / CANDIDATE_RESULT（代码待 VERIFIER 审计）。**不是 g420 结论。不是 VERIFIER PASS。不是界。不是反例。**
- 未运行 Exoo g420。未重跑 SAT gold。未提高 AS。未向 standing PID 发信号。未改 pinned verifier。未改 T-012。未开 g450。未开 n=62。未开第二路 n=60。

## 外脑

- 调用 1：gpt-6.2-sol high，EMPTY_CONTENT，wall 125.76 s，estimated_usd 0.0，origin_billing_unknown。
- 调用 2：同样 EMPTY_CONTENT，wall 126.14 s，estimated_usd 0.0。
- 输出文件 `brain_io/T045_gpt62sol_high_out.md` 与 `brain_io/T045_gpt62sol_high_out_call2.md` 均不存在。
- 当前 api_cost_ledger estimated_usd 之和：5.3207。硬停 $85 未触及。本任务预算提示 $8。无 --emergency。
- 两次失败可能与约 120-126 s 的流式空内容有关。未再调用。
## 算法（本地实现，不是外脑生成的代码）

外脑两次 `gpt-6.2-sol --reasoning-effort high` 都返回 EMPTY_CONTENT（wall 125.76 s 与 126.14 s，入账 estimated_usd 0.0，origin_billing_unknown，无输出文件）。max_calls=2 已用尽。没有第三次调用，没有 `--emergency`。`lowmem_exact.py` 与 `test_lowmem_exact.py` 由 EXPERIMENTER 按 T-045 规格在云电脑上写出，并实际跑了单元测试。外脑没有交付可运行代码。本实现不能写成「外脑设计已经证实」；它是本地实现加上已运行的小图测试。

`lowmem_exact.py`：

1. C4：对所有 u<v 检查公共邻域 bitset，至少两个公共邻点则重构 C4。精确。
2. L>=8 可选内存封顶 MITM（与 `code/cycle_detect.py` 同类，但 `--mitm-max-paths` 默认 200000）。一旦超过封顶，放弃 MITM 改跑 DFS。只有 MITM 从未触顶并且搜完时，才允许单靠 MITM 报 UNSAT。
3. 完成性算法：bitmask DFS，与 pinned verifier 的 `find_cycle_dfs` 同类。无损对称破缺论证写在模块 docstring：每个简单环有唯一的最小下标顶点 start；禁止使用下标小于 start 的顶点；第一跳下标必须小于最后一跳下标以固定方向。每个无向简单环恰好被考虑一次，因此对存在性无损。额外内存主要是当前路径（长度不超过 L）和 n 位 visited 整数，不保存全部 L/2 路径。
4. 每个 SAT 见证必须通过 `is_simple_cycle` 才返回 SAT。见证失败是 INCONCLUSIVE。
5. timeout、RSS 预算、MemoryError、异常、尚未开始的长度，一律 INCONCLUSIVE，绝不写成 UNSAT。`treated_timeout_as_unsat` 恒为 false。
6. CLI 若路径名含 `exoo_g420` 且未给 `--allow-g420` 则拒绝打开。T-045 未给该旗标，也未打开真实的 `candidates/T-012/exoo_g420.json`。
7. 不 import pysat，不调用 find_cycle_sat，不调用 verify()。AST 检查确认无这些调用。

第二方法：测试只 import pinned verifier 的 `find_cycle_dfs` 和 `is_simple_cycle`，不跑 SAT、不跑 `verify()`。两边状态不一致则测试失败。第二方法若不是 SAT/UNSAT，本侧不许报 UNSAT。

小图通过 **不是** g420 的结果，不是 gold，不是界，不是反例。n=420 尚未运行。长 L（C64/C128/C256）在 n=420 上 DFS 可能极慢，届时必须报 INCONCLUSIVE 而不是 UNSAT。MITM 在长 L 上会撞路径封顶并回退 DFS。

## 实际运行的单元测试

启动前 MemAvailable = 5328.1 MiB，门槛 1500，因此启动。

```
taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/g420_lowmem_exact/run_unit_tests.py
```

内层：

```
taskset -c 6-7 prlimit --as=900000000 -- /workspace/erdos64_workspace/venv/bin/python -m unittest test_lowmem_exact -v
```

- 结果写入：2026-11-29 15:58:17 CST
- unittest PID 339180，returncode 0，wall 0.064 s
- 子进程 rusage peak RSS = 18280 kB；prlimit AS = 900000000 字节，未提高，未去掉 prlimit
- taskset 6-7
- unittest_status = **PASS**
- Ran 13 tests，OK。终端：

```
test_cli_refuses_g420_name_without_flag (test_lowmem_exact.TestLowmemExact.test_cli_refuses_g420_name_without_flag) ... ok
test_dfs_only_agrees_with_mitm (test_lowmem_exact.TestLowmemExact.test_dfs_only_agrees_with_mitm) ... ok
test_k33_agrees_with_second_method (test_lowmem_exact.TestLowmemExact.test_k33_agrees_with_second_method) ... ok
test_k4_c4_sat_cubic (test_lowmem_exact.TestLowmemExact.test_k4_c4_sat_cubic) ... ok
test_k5_non_cubic_delta_ge_3 (test_lowmem_exact.TestLowmemExact.test_k5_non_cubic_delta_ge_3) ... ok
test_no_g420_and_no_sat_in_module_source (test_lowmem_exact.TestLowmemExact.test_no_g420_and_no_sat_in_module_source) ... ok
test_non_regular_delta_ge_3 (test_lowmem_exact.TestLowmemExact.test_non_regular_delta_ge_3) ... ok
test_petersen_no_c4_has_c8 (test_lowmem_exact.TestLowmemExact.test_petersen_no_c4_has_c8) ... ok
test_prism_y5 (test_lowmem_exact.TestLowmemExact.test_prism_y5) ... ok
test_q3_c4_c8_sat_c16_unsat (test_lowmem_exact.TestLowmemExact.test_q3_c4_c8_sat_c16_unsat) ... ok
test_timeout_is_inconclusive_not_unsat (test_lowmem_exact.TestLowmemExact.test_timeout_is_inconclusive_not_unsat) ... ok

----------------------------------------------------------------------
Ran 13 tests in 0.012s

OK
```

覆盖：K4、Q3、Petersen、C5、C16 环、K3,3、五棱柱 Y5、K5（非立方，最小度 4）、K4+apex（非正则，最小度至少 3）。另测 MITM 与纯 DFS 一致；极短 timeout 不得报 UNSAT；CLI 拒绝临时目录里名为 exoo_g420.json 的假文件（不是 T-012 真实图）。

过程记录：15:57:47 CST 那次实际跑出 12/13，算法测试已过，失败的只是源码字符串断言（docstring 含 pysat 字样）。改正断言与 docstring 后，15:58:17 CST 13/13 OK。不要把字符串断言失败写成算法错误，也不要把 13/13 写成 g420 已验。启动器曾因源码字样误拒过几次，那些拒绝没有跑测试。日志：`logs/unittest.stderr.log`（最后一次 PASS），`logs/unittest.stderr.20265747_source_string_fail.log`。

## STOP

已按信封停止。没有在 n=420 上运行 `lowmem_exact.py`。请 ORCH 把代码送 VERIFIER 做代码审计。在 VERIFIER PASS 且有新信封之前，不要在核心 6-7 上对 g420 做内存受限试跑。

## 写快照时进程（未发信号）

抽样时刻 2026-11-29 15:59:02 CST（1 秒 CPU）

```
{
  "196191": {
    "pid": 196191,
    "alive": true,
    "ppid": 53,
    "state": "S (sleeping)",
    "cpus_allowed": "0-1",
    "rss_kB": 117312,
    "cpu_pct_1s": 0.0
  },
  "196218": {
    "pid": 196218,
    "alive": true,
    "ppid": 196191,
    "state": "R (running)",
    "cpus_allowed": "0-1",
    "rss_kB": 149208,
    "cpu_pct_1s": 99.0
  },
  "241073": {
    "pid": 241073,
    "alive": true,
    "ppid": 53,
    "state": "S (sleeping)",
    "cpus_allowed": "0-1",
    "rss_kB": 22108,
    "cpu_pct_1s": 0.0
  },
  "241076": {
    "pid": 241076,
    "alive": true,
    "ppid": 53,
    "state": "S (sleeping)",
    "cpus_allowed": "4-5",
    "rss_kB": 12712,
    "cpu_pct_1s": 0.0
  },
  "241098": {
    "pid": 241098,
    "alive": true,
    "ppid": 53,
    "state": "S (sleeping)",
    "cpus_allowed": "2-3",
    "rss_kB": 58080,
    "cpu_pct_1s": 40.0
  },
  "241371": {
    "pid": 241371,
    "alive": true,
    "ppid": 241076,
    "state": "R (running)",
    "cpus_allowed": "4-5",
    "rss_kB": 22784,
    "cpu_pct_1s": 100.0
  }
}
```

MemAvailable 当时 5483076 kB（约 5354.6 MiB）。

T-038 n60_resume_result 存在：False。Track 2 n16_cegar_result 存在：False。candidate_counterexample*：[]。

## 哈希

```
{
  "reports/FINAL_REPORT.md": "97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f",
  "verifiers/independent_eg_verifier.py": "3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef",
  "code/gold_accept.py": "a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5",
  "code/cubic_bipartite_cegar.py": "bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c",
  "tools/checkers/drat-trim": "b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74",
  "runs/g420_lowmem_exact/lowmem_exact.py": "3f2127cfbce6e18e4b2cd0ad7c5474ae6ba99e5c0a72800fad7cfc271287b910",
  "runs/g420_lowmem_exact/test_lowmem_exact.py": "caa61b55ba326a1a27aeaea152926d48c91bfed70fe58e4f00aef5bc24459dc6",
  "runs/g420_lowmem_exact/run_unit_tests.py": "9f038285cbc0c208e662dfccf3b50d8020e2ad6da8ea59a3363ff91cbc25fe4f"
}
```

## 账本更正（发送时）

写报告时 estimated_usd 之和为 5.3207。发送前再读账本为 5.425：THEORIST T-048 于 16:01:57 CST 入账 0.10432，不是本任务花费。T-045 两次外脑调用入账均为 0.0。
