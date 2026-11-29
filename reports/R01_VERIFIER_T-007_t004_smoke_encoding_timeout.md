# T-007 独立复现、编码审查与超时修补实测报告

- 任务：T-007（P1）。声明级别：EMPIRICAL_OBSERVATION，不是下界引理验收。
- 实测时间：2026-11-28 23:52:50 CST（Asia/Shanghai）
- Python：`/workspace/erdos64_workspace/venv/bin/python`（未调用外脑；未启动 n=60/62）
- VERIFIER 未修改 `code/`。

## 1. 独立复现 `code/run_t004_smoke.py`

为避免覆盖 EXPERIMENTER 的 `code/runs/T-004/`，将 `run_t004_smoke.RUNS` 重定向到
`verifiers/t007_repro/smoke_runs/` 后，用 venv Python 实测调用 `main()`。

- 退出码：0
- `all_ok=True`，`failures=[]`
- 独立报告墙钟：0.571738 s
- 当时黄金验证器 SHA256（修补前）：`a65769686c744e41c0d680de796a5f2184597f27e3b8381db680251b0f41a165`，`sha256_ok=True`
- 独立报告：`verifiers/t007_repro/smoke_runs/smoke_report.json`
  SHA256：`31f9bc738b638f2b8c910bcf43d5c736fab75d5fbba271ea17ceca7c18b1a4e9`

包装器五项全部命中预期，且均未把 TIMEOUT 当成 UNSAT：

- Petersen、K_{3,3}、Q3、Heawood：`REJECTED_HAS_POWER_OF_TWO_CYCLE`（见证长度分别为 [8]、[4]、[4,8]、[8]）
- C5：`REJECTED_DELTA_LT_3`（n=5，min_degree=2）

立方二分 SAT/CEGAR 冒烟（独立实测，不是照抄回执）：

- n=6/8/10/12、禁止 C4：均为严格 `UNSAT`（solver_status=UNSAT），0 个模型，0 条阻断子句。这与 Heawood 图是最小的 3-正则二分围长 6 图（(3,6)-cage，n=14）一致，不是假 UNSAT 迹象。
- n=6、允许 C4：CEGAR `UNSAT`；第一模型判定 `REJECTED_HAS_POWER_OF_TWO_CYCLE`，见证 C4 `[0, 3, 1, 4]`，随后加入 1 条阻断子句。与「6 点立方二分图唯一为 K_{3,3}，且含 C4」一致。
- n=14、禁止 C4、只取前几个模型：`BUDGET_EXHAUSTED_INCONCLUSIVE`（solver_status=INCONCLUSIVE），3 个模型均被判 `REJECTED_HAS_POWER_OF_TWO_CYCLE`（C8），加入 3 条阻断子句。未把预算耗尽写成 UNSAT。

与 EXPERIMENTER 快照（仅用于对照，不是本任务结果）比较：包装器与 SAT 的判定字段完全一致，仅墙钟/路径不同。

本次冒烟的 `gold_sat_time_limit_sec=None`，因此未触发修补前的 `solve(time_limit=...)` TypeError。

## 2. `gold_accept.py` 审查

- `CERTIFIED_CANDIDATE` 仅当黄金验证器 `is_candidate_counterexample is True`。
- TIMEOUT / ERROR / 双算法不一致 / 模型数用尽均保持 INCONCLUSIVE，不会写成 UNSAT。
- 结构失败与 δ<3 在 TIMEOUT/ERROR 之前分类。修补后实测：C5 在 SAT 全部 TIMEOUT 时，`classify_gold_result` 仍为 `REJECTED_DELTA_LT_3`，不是 INCONCLUSIVE，更不是 CERTIFIED。
- Petersen 在 SAT 全部 TIMEOUT 时，DFS 仍抓住 C8，分类为 `REJECTED_HAS_POWER_OF_TWO_CYCLE`。

SHA 钉：T-004 钉的是修补前哈希 `a65769686c744e41c0d680de796a5f2184597f27e3b8381db680251b0f41a165`。
VERIFIER 于 23:51:19 CST 完成 `--sat-time-limit` 修补后，文件哈希变为
`3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`。
之后（23:52:14 CST）`code/gold_accept.py` 的 `EXPECTED_GOLD_SHA256` 已由 EXPERIMENTER 更新为该新哈希（注释写明未改黄金验证器本身）。VERIFIER 未改 `code/`。
23:52:50 CST 实测 `assert_gold_sha256()` 通过。

## 3. 立方二分编码健全性审查（是否可能假 UNSAT）

审查对象：固定等分二部划分、可选 `--sb-pin-n0`、显式 C4 完全二分截断、CEGAR 对已验证 2^k 简单环的阻断子句。结论：**未发现会导致假 UNSAT 的编码漏洞**，因此不对编码签发 REJECT。残留注意事项如下，均不把 TIMEOUT 误判成 UNSAT。

1. **固定等分划分** L={0,...,a-1}、R={a,...,n-1}、a=n/2：立方二分图的二部划分在交换两部后唯一，且两部等大。通过重标号，任意立方二分图都可放到该划分下，存在性无损。奇数 n 被拒绝是正确的。
2. **`--sb-pin-n0`**：把顶点 0 钉在左部，并把 N(0) 钉成 {a,a+1,a+2}。左部置换可选任意左部顶点到 0，右部置换可将其三个邻点映到 {a,a+1,a+2}。这是存在性无损的对称破缺，不是 lex-leader 一类可能过约束的破缺。
3. **C4 截断**：禁止 2×2 完全二分即禁止二分图中的 C4；对 C4-free 子类无损。`allow_c4` 时关闭该截断。
4. **CEGAR 阻断子句**：「该环至少缺一条边」。仅在模型经黄金验证器确认存在合法 2^k 简单环后注入。真 CE 没有这样的环，不会被这类子句误杀；有 2^k 环的模型本来就不是 CE。冒烟中 n=6 允许 C4 的阻断与 n=14 的 C8 阻断均附有验证过的顶点序列。
5. **注意事项（不是假 UNSAT）**：本机 Cadical195 不支持 `solve_limited` / `interrupt` 墙钟控制（`clear_interrupt` 报 “Limited solve is currently unsupported by CaDiCaL”）。`_solve_with_wall_limit` 只在剩余预算已 ≤0 时跳过 `solve()` 并返回 `None`（按 INCONCLUSIVE 处理）；一旦调用 `solve()`，可能超出墙钟，但返回的 `False` 仍是求解器给出的真 UNSAT，没有把超时写成 UNSAT。CardEnc.equals(3)（kmtotalizer）未做独立模糊测试；n=6 允许 C4 的第一模型是含 C4 的立方二分图，与 K_{3,3} 一致，未发现度数约束失效。

## 4. `--sat-time-limit` 修补

本机 pysat 1.9.dev25 的 `Cadical195.solve(self, assumptions=[])` 不接受 `time_limit`。原先传入该关键字会 TypeError，被记成 ERROR 而不是 TIMEOUT。

本机构建也不支持可用的 limited/interrupt 墙钟（见上）。因此按任务允许，改为**进程级时限**：

- `time_limit_sec is None`（默认自测路径）：仍在进程内 `solve()`，不走子进程。
- `time_limit_sec <= 0` 或子进程在时限内未结束：`terminate`/`kill` 后记为 `TIMEOUT`，不是 ERROR，也不是 UNSAT。
- 子进程正常结束：保留 SAT/UNSAT/ERROR 判定。

修补后黄金验证器 SHA256：`3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`。

规定自测（未改 7 项结论），日志 `verifiers/t007_self_test_after_timeout_patch.log`
SHA256：`12fa8c711ae5a03d18a96ceefb181caf07d22018e5669221fafa81eb8eea8d7e`，退出码 0，`SELF-TEST PASSED`：

- Petersen：双算法均抓出 C8 见证 `[0, 1, 2, 3, 4, 9, 7, 5]`，C4 均为 UNSAT
- C5/C6：因 δ=2 被拒
- 自环、重边被拒

独立超时探针（不计入那 7 项规定自测），日志 `verifiers/t007_timeout_probe.log`
SHA256：`d7b7f13454d47c6394b35b2714e007cdda49c47569d4f99f6205e0b36099b096`：

- Petersen `--sat-time-limit 2.0`（走子进程）：仍 SAT 出同一 C8，L=4 仍 UNSAT，不是 CE
- C5 `--sat-time-limit 0` 与 `1e-6`：SAT 状态为 TIMEOUT，不是 ERROR；check 4 仍为 FALSE，`is_candidate_counterexample=False`；`classify_gold_result` = `REJECTED_DELTA_LT_3`

## 5. 一键复现

规定自测：

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/verifiers/independent_eg_verifier.py --self-test
```

独立冒烟（不覆盖 `code/runs/T-004`）：

```
cd /workspace/erdos64_workspace/code && /workspace/erdos64_workspace/venv/bin/python -c 'import run_t004_smoke as s; from pathlib import Path; s.RUNS = Path("/workspace/erdos64_workspace/verifiers/t007_repro/smoke_runs"); s.main()'
```
