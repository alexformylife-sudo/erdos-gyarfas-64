# T-031 独立确认云电脑刷新后的 T-011 分类与 T-020 启动条件

- 任务：T-031（P1）。独立确认约 2026-11-29 07:06 CST 的云电脑刷新后，T-011 进程已死、没有 `n60_result.json`、没有认证候选，应记为 **TIMEOUT/INCONCLUSIVE**；venv 重建后四份 pinned 哈希未变；并独立重跑黄金验证器自测；T-020 只在 T-011 结束后、启动护栏允许时启动。
- 声明级别：EMPIRICAL_OBSERVATION。lemma_verdict=NONE，submitted_bound=False。**进程死亡分类和正在运行的续跑都不是认证 UNSAT，也不是提交下界，也不是引理 PASS。TIMEOUT 绝不能写成 UNSAT。**
- 实测时间：2026-11-29 07:17–07:21 CST（Asia/Shanghai）
- Python：`/workspace/erdos64_workspace/venv/bin/python`（3.13.5）；pysat 1.9.dev25；NetworkX 3.7
- 未调用外脑；未使用 `--emergency`；未读取 `.env.secret`；未修改黄金验证器或锁定编码器；未杀、未发信号干扰 T-020（PID 11428/11450）；未重启 T-011 / T-012；未启动 n=62、g450 或第二个 n=60。

## 1. 云电脑刷新与 T-011 进程死亡

只读证据：

- `who -b`：system boot `2026-11-29 07:06`
- PID 1 启动时间：2026-11-29 07:06:12 CST（`/tini -- /pod-daemon ...`）
- 2026-11-29 07:19:09 CST 时 `uptime` 为 12 分钟，`/proc/uptime` 为 777.63 秒，与 07:06:12 启动一致。

历史 T-011 PID 753859（`run_n60_scaffolded.py`，原启动 2026-11-29 01:58:06 CST）与 753862（`_n60_child.py`，墙钟 19800 秒）在本次 `ps -p` 中均不存在，整份进程表里也没有 `run_n60_scaffolded` / T-011 的 `_n60_child.py`。刷新后这些 PID 不可能仍然存活。

T-011 原启动记录 `code/runs/T-008_n60_scaffold/logs/n60_start.json` 仍记载 runner_pid=753859、开始于 2026-11-28 23:58:21 CST、`n62_started=false`。官方终止记录 `logs/T011_BOX_REFRESH_TERMINATION_HB042.json`（写于 07:12:00 CST）与上述只读观测一致。本任务把该记录当作对照，分类以本角色独立观测为准。

## 2. 没有结果文件、没有认证候选，分类必须是 TIMEOUT/INCONCLUSIVE

独立检查 T-011 工作目录 `code/runs/T-008_n60_scaffold/work/`：

- `n60_result.json`：不存在
- `n60_wrapper_result.json`：不存在
- 非黄金图文件仅有 `_n60_child.py` 与空的 child stdout/stderr（0 字节）
- `_gold_graph_*.json` 共 **8689** 张（文件时间因刷新聚集在 2026-11-29 07:06:33–07:07:00 CST，这是刷新后的 mtime 簇，不是 8689 张图都在 07:06 新算出来的证据）

`candidates/` 下只有既有的 T-012 文献图（含 `exoo_g420.json`、`garcia_g450_fixed.json` 等），没有 T-011 / n=60 的 freeze 或 `SAT_CERTIFIED_CANDIDATE` 文件。T-020 启动时的重建摘要 `work/reconstructed_blocking_cycles_summary.json`（mtime 2026-11-29 07:12:11 CST）也写明：`n60_result_present=false`，`certified_candidates=[]`，`blocking_cycles_recovered=8689`，`bit_identical_to_live_clause_set=false`，`treated_timeout_as_unsat=false`。

因此 T-011 的诚实标签是 **TIMEOUT/INCONCLUSIVE**（盒子刷新导致进程死亡、没有写出结果）。这**不是 UNSAT**，也**不是界**。缺失结果不得补写成求解器 UNSAT。

T-012 历史 PID 769199/769202 同样已死；`gold_exoo_g420.stdout.log` 只有 START，没有 g420 结果文件。本任务未重启 T-012，也未启动 g450。

## 3. 四份 pinned 哈希与授权文件

刷新后各文件的 mtime/inode 被重置到约 07:06 CST 簇，这不表示内容被改写。独立重算 SHA256，与 T-020 续跑授权中的 `required_live_sha256` 以及信封中的现场 T-011 授权哈希完全一致：

| 文件 | SHA256 | 与钉死值一致 |
| --- | --- | --- |
| `verifiers/independent_eg_verifier.py` | `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef` | 是 |
| `code/gold_accept.py` | `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5` | 是 |
| `code/cubic_bipartite_cegar.py` | `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c` | 是 |
| `tools/checkers/drat-trim` | `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74` | 是 |
| `code/runs/T-008_n60_scaffold/AUTHORIZATION_FROM_ORCH.json` | `96bfb192a283d47c1898de90bd83ba8515d7fd594e1f22a76a7c9c7f122e57df` | 是（内容未被覆盖；mtime/inode 因刷新而变） |
| `code/runs/T-020_n60_resume/AUTHORIZATION_FOR_RESUME.json` | `6ea9e046a9ab1bdbbcc4a7676d4a1081006df5aa8ac69f17539eb29a9bda6fce` | 是；范围仍为 `RESUME_AFTER_T011_TIMEOUT_ONLY`，`authorization_n62=DENY`，`hard_end_cst=2026-11-29 10:00:00`，诚实字段写明 TIMEOUT 不得写成 UNSAT |

重建后的 venv：Python 3.13.5，pysat 1.9.dev25，NetworkX 3.7，与 `tools/venv_requirements_freeze.txt` 一致。

## 4. 独立重跑黄金验证器自测

命令（未改验证器源码）：

```
/workspace/erdos64_workspace/venv/bin/python \
  /workspace/erdos64_workspace/verifiers/independent_eg_verifier.py --self-test
```

- 时间：2026-11-29 07:19:09 CST
- 退出码：0
- 结果：`SELF-TEST PASSED: all required assertions hold`（22 项 `[PASS]`，0 项 `[FAIL]`）
- Petersen 阳性对照：对偶算法都找到 C8，见证 `[0, 1, 2, 3, 4, 9, 7, 5]`
- C5 / C6 因 \(\delta<3\) 被拒绝；自环图与重边图被拒绝
- 日志：`verifiers/t031_repro/gold_self_test.log`（SHA256 `a38114214f51f906fe396a9e4c3f77e22969eb549f5e87d8244eae28abcf73fe`）
- 验证器源码哈希在自测前后均为 `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`

副作用（不是 REJECT 理由）：该命令的默认日志路径 `verifiers/self_test_log.txt` 被这次重跑覆盖，内容与上述 t031 日志相同。T-007 的正式自测日志 `verifiers/t007_self_test_after_timeout_patch.log` 未被改动，SHA256 仍为 `12fa8c711ae5a03d18a96ceefb181caf07d22018e5669221fafa81eb8eea8d7e`。

## 5. T-020 只在 T-011 结束后、护栏允许时启动

只读时间线：

- 07:06:12 CST：盒子启动，T-011 / T-012 / 原 07:25 监视进程全部死亡。旧监视日志只写到「sleeping until 2026-11-29 07:25:00」，未能在 07:25 启动续跑。
- 07:12:08 CST：T-020 runner PID 11428 启动（`run_n60_resume.py --authorize-file .../AUTHORIZATION_FOR_RESUME.json`）
- 07:12:09 CST：官方 `logs/n60_resume_start.json` 写出；`preloaded_blocking_clauses=8689`，`treated_timeout_as_unsat=false`，`n62_started=false`，`wall_timeout_sec=9000`，`hard_end_cst=2026-11-29 10:00:00`
- 07:12:10–07:12:11 CST：child PID 11450 启动；重建摘要写出 8689 条存在性可靠的阻断子句（因没有 `n60_result.json` 的 `blocked_cycle`，不是与当时内存子句集逐位同一）

`launch_n60_resume.sh` 在 `set -euo pipefail` 下先跑 `--dry-check-auth` 再跑 `--dry-guards`，只有护栏通过才会 `nohup` 启动求解。`run_n60_resume.py` 的实际启动路径在重建/求解前也会在 `ok_to_launch=false` 时拒绝。本次 T-020 已经完成重建并拉起 child，说明启动路径上的护栏在 07:12 是通过的。

07:12 当时使护栏应当通过的独立条件（本角色于 07:17 之后复核，且这些条件在启动后仍然成立，除了「尚无续跑进程」已被 T-020 自身取代）：T-011 PID 已死；没有 `n60_result.json`；没有认证候选；没有已记录的 UNSAT 结果；距 `hard_end_cst` 07:12 时尚余约 10080 秒，大于 120 秒拒绝线，且被 cap 到 9000 秒；现场哈希与授权一致。

残留说明：官方 07:12 的 `--dry-guards` 标准输出**没有**另存成独立 JSON 工件（启动脚本把它打到启动终端，没有重定向）。本任务因此没有复述一份找不到的官方 dry-guards 文件，而是用启动脚本顺序、runner 拒启逻辑、启动时间线与上述条件做独立确认。本任务**没有**在 T-020 仍活着时重跑 `--dry-guards`（那会变成「续跑已在跑」的当前状态，不是 07:12 的启动前状态，也避免任何对现场作业的干扰）。

本任务结束时（2026-11-29 07:19:50 CST）PID 11428/11450 仍在，T-020 工作目录已有 216 张新的 `_gold_graph_*.json`（最新 07:19:49 CST），`n60_resume_result.json` 仍不存在。这只说明续跑在工作，**不是界**。本任务未向这些进程发送任何信号。

## 6. 结论

独立确认：T-011 在 07:06 CST 盒子刷新中死亡，应记为 TIMEOUT/INCONCLUSIVE，绝不是 UNSAT，也不是界；四份 pinned 哈希与两份授权文件内容哈希均未变；重建 venv 上黄金验证器自测通过；T-020 在 T-011 死亡之后、护栏允许的条件下于 07:12:08 CST 启动，本任务未干扰它。verdict=PASS 只覆盖这次状态与分类审计。lemma_verdict=NONE，submitted_bound=False。
