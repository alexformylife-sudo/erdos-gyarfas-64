# T-037 — Phase 4 实验清单与 T-020 只读快照（分类审计，不是界，也不是 UNSAT）

- 任务：T-037（continues T-031，P1，claim_level_cap = EMPIRICAL_OBSERVATION）
- 角色：VERIFIER
- 独立快照时间：2026-11-29 10:29:26 CST（Asia/Shanghai）
- 结论：`verdict=PASS`，`lemma_verdict=NONE`，`submitted_bound=False`
- 本 PASS 只覆盖工具哈希核对、T-020 只读快照，以及 T-011 / T-012 的分类确认。不是引理通过，不是 n=60 提交下界，也不得把 TIMEOUT 写成 UNSAT。

## 1. 范围与红线

按信封 `inbox/VERIFIER_T-037.json` 执行。全程只读：未向 T-020 的 PID 11428 / 11450 或归档监视 94717 发任何信号（包括未使用 `kill -0`），未杀进程，未调参，未重启。未重启 T-011 / T-012。未启动第二个 n=60、n=62 或 g450。未调用外脑，未读取 `.env.secret`。未改黄金验证器或锁定编码器。

## 2. 四份工具哈希（独立重算）

在云电脑上对文件内容重算 SHA-256，并与信封中的 ORCH 快照以及草稿 `reports/FINAL_REPORT.md` 第 5 节所列哈希对照。四份全部 MATCH，无错配。

| 文件 | 期望（ORCH 信封与 FINAL_REPORT 草稿） | 实测 | 结果 |
| --- | --- | --- | --- |
| `verifiers/independent_eg_verifier.py` | `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef` | 同上 | MATCH |
| `code/gold_accept.py` | `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5` | 同上 | MATCH |
| `code/cubic_bipartite_cegar.py` | `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c` | 同上 | MATCH |
| `tools/checkers/drat-trim` | `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74` | 同上 | MATCH |

mtime 仍落在 2026-11-29 07:06 簇，来自箱体刷新，不是本次内容被改写。内容哈希才是完整性判据。

## 3. T-020 只读快照（2026-11-29 10:29:26 CST）

| 项 | 独立实测 |
| --- | --- |
| runner PID 11428 | 存活。命令为 `run_n60_resume.py --authorize-file …/AUTHORIZATION_FOR_RESUME.json` |
| child PID 11450 | 存活。命令为 `_n60_resume_child.py`，结果路径仍指向 `work/n60_resume_result.json` |
| 归档监视 PID 94717 | 存活。命令为 `archive_on_natural_end.py`。官方状态文件 `logs/T020_ARCHIVE_STATUS.json` 在 09:45:46 记为 `ARMED`，注明不杀、不启第二份 n=60，等待自然结束或结果文件 |
| `_gold_graph_*.json` 张数 | **4088**（最旧 07:12:13，最新 10:29:24 CST） |
| `n60_resume_result.json` | **不存在**；`n60_wrapper_result.json` / `n60_result.json` 也不存在 |
| 官方启动记录 | 2026-11-29 07:12:09 CST，预装 8689 条阻断子句，`wall_timeout_sec=9000`，`hard_end_cst=2026-11-29 10:00:00`，`treated_timeout_as_unsat=false`，`n62_started=false` |

ORCH 信封在 10:26:19 CST 记到 3996 张黄金图且无结果文件。两者并不矛盾：作业仍在写入新图，约两分钟后独立计数已增至 4088。这些黄金图是被拒绝的 SAT 模型，**不是反例**。

官方进程级截止为 09:42:09 CST（包装器约 09:44:09），硬截止为 10:00:00。快照时作业已越过这些截止仍在运行并继续写出黄金图。本任务按信封要求不杀、不重启。若此后自然结束时仍无结果文件，唯一允许的终态分类是 **INCONCLUSIVE 或 TIMEOUT**，绝不能写成 UNSAT，也不得提交为下界。

附带观察（不改变上述分类）：`ps` 显示的 lstart 在多次箱体时钟/刷新后与官方启动记录 07:12:09 不一致（本次见到 08:03:05 / 08:03:07），但 PID 仍是 11428 / 11450，`/proc/11450` 目录时间仍为 07:12:11，与官方启动记录一致。这不是重启证据，也不是发信号的理由。

## 4. T-011 分类确认

独立确认：历史 PID 753859 / 753862 已死；`code/runs/T-008_n60_scaffold/work/n60_result.json` 与 `n60_wrapper_result.json` 均不存在；该目录仍有 8689 张 `_gold_graph_*.json`；`candidates/` 下没有本次 n=60 的认证候选或冻结文件。官方终止记录 `logs/T011_BOX_REFRESH_TERMINATION_HB042.json`（07:12:00 CST）记为 `TIMEOUT_INCONCLUSIVE`，`never_unsat=true`。

**T-011 保持 TIMEOUT/INCONCLUSIVE**（箱体刷新、无结果文件）。绝不是 UNSAT，也不是界。本任务未重启 T-011。

## 5. T-012 分类确认

独立确认：历史 PID 769199 / 769202 已死；`code/runs/T-012/` 中没有 g420 结果 JSON。仅有 `gold_exoo_g420.pid`（内容 769199）、空的 stderr，以及 stdout 两行（黄金验证器哈希核对通过，然后 `START …/candidates/T-012/exoo_g420.json`）。至本快照（已过 10:20 CST）仍无结果文件。本任务未重启 T-012。

按信封规则：**T-012（Exoo g420）记为 INCONCLUSIVE**。不得写成“已排除”，也不得写成反例。

刷新前已完成的对照，读取已有黄金结果即可，未新开黄金检验：

- Markström n=24（`code/runs/T-012/gold_markstrom_n24_planar_hog51419.json`）：`REJECTED_HAS_POWER_OF_TWO_CYCLE`，`is_certified_candidate=false`。双算法均给出 C16，顶点序列分别为 `[0, 1, 18, 15, 9, 5, 6, 4, 10, 8, 17, 20, 3, 23, 22, 2]`（dfs_bitmask）与 `[3, 20, 17, 8, 7, 13, 14, 19, 18, 15, 9, 11, 16, 21, 22, 23]`（pysat_cadical195）。**不是反例。**
- Exoo g78_correct（`code/runs/T-012/gold_exoo_g78_correct.json`）：同样 `REJECTED_HAS_POWER_OF_TWO_CYCLE`，`is_certified_candidate=false`。双算法均给出 C32 与 C64。**不是反例。**

g450 未由本任务启动。

## 6. 既有 VERIFIER PASS 清点（仅经验观察）

下列既有回执均在位。它们的 PASS 只是经验观察，不得提升为已锁定引理或提交下界。

| 任务 | 回执 | 回执 sha256 | 判决 |
| --- | --- | --- | --- |
| T-007 | `inbox/ORCH_T-007_receipt.json` | `85f5c4a9ec4fb725c0d62d4066cd0b30b36ef409e0ec6e8121d942251de1fe9d` | PASS；超时补丁与烟雾复现；`lemma_verdict=NONE` |
| T-013 | `inbox/ORCH_T-013_receipt.json` | `ff5d1715c7b4810001bbc38d9af267693f87980cbc9440ecd852014c2207bad2` | PASS；CEGAR 导出路径与独立 drat-trim；不是提交下界 |
| T-025 | `inbox/ORCH_T-025_receipt.json` | `1bf367595b8f05b72b89fdfd4e965c7eae1a1c6a377fd1d1aceff4c48c10a96e` | PASS；只覆盖 T-020 脚手架与护栏，不是认证 UNSAT |
| T-029 | `inbox/ORCH_T-029_receipt.json` | `645b2495aca0f431dad7cf0940e2b268378f7f568a9fac77beca8b54386ca6d3` | PASS；T-027 一致性抽检；不锁定 PC1–PC4 |
| T-031 | `inbox/ORCH_T-031_receipt.json` | `71d55231bbe227083df20afa356810431d8e0777ccc4c0ba262137b0e2b2ae62` | PASS；刷新后状态与 T-011 分类审计；T-011 为 TIMEOUT/INCONCLUSIVE |
| T-034 | `inbox/ORCH_T-034_receipt.json` | `10cf70333f970d05967d92eeb16c4af819c11aa9ba25142a20cec6ab7e6910f6` | PASS；T-032 哈希与自测一致性；不替代 T-033，不锁定定理 2.3 / 2.5 |

对应报告：`reports/R01_VERIFIER_T-007_t004_smoke_encoding_timeout.md`，`reports/R03_VERIFIER_T-013_cegar_proof_export.md`，`reports/R06_VER_T-025_n60_resume.md`，`reports/R06_VER_T-029_t027_selftest.md`，`reports/R06_VER_T-031_box_refresh_t020.md`，`reports/R06_VER_T-034_t032_selftest.md`。

## 7. 给 FINAL_REPORT 第 5–6 节的独立结论

草稿中四份工具哈希与 T-011 = TIMEOUT/INCONCLUSIVE、T-012 = INCONCLUSIVE（10:20 规则）、TIMEOUT 不得写成 UNSAT 的表述，与本次独立核对一致。T-020 的活计数应以本报告快照为准：2026-11-29 10:29:26 CST，pids 11428 / 11450 / 94717 均存活，黄金图 **4088** 张，无 `n60_resume_result.json`。草稿里 10:26:19 的 3996 张是更早的 ORCH 快照，已被后续写入刷新。T-020 尚未结束，不得写成已证或已排除。

独立快照 JSON：`verifiers/t037_repro/independent_phase4_inventory.json`（sha256 `2f470db93ca09775a8353b51da534df983ff2c87631ec5ad836cd2ecd8b70f94`）。

回执：`inbox/ORCH_T-037_receipt.json`。
