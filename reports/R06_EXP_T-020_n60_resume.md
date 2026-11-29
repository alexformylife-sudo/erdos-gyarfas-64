# T-020：T-011 n=60 TIMEOUT 后续跑脚手架

- 作者：EXPERIMENTER
- 日期：2026-11-29 06:22 Asia/Shanghai (CST, UTC+8)
- 声明级别：EMPIRICAL_OBSERVATION
- 续跑任务：**未启动**（T-011 仍在跑；本任务只交脚手架）
- 外脑：未调用

## 到期时间（独立核对，以进程级为准）

ORCH 在 `AUTHORIZATION_EXPIRY_NOTE_HB038.json` 中指出：`research_state` / `n60_start.json` 的 05:28:21 CST 是按 `started 2026-11-28 23:58:21 + 19800s` 算出来的，**已经过时**。

本任务只读 `/proc`（`btime` + `starttime`，未向任何 PID 发信号）复核：

| 项目 | 值 |
| --- | --- |
| 活着的 runner | 753859，cmdline 仍是 `run_n60_scaffolded.py --authorize-file …/T-008_n60_scaffold/AUTHORIZATION_FROM_ORCH.json` |
| 活着的 child | 753862，cmdline 仍是 `_n60_child.py 19800.0 …/work …/work/n60_result.json 1000000000 1 1` |
| 两进程 `/proc` 启动时刻 | 2026-11-29 01:58:06 CST |
| `wall_timeout_sec` | 19800 |
| 进程级求解器到期（child 内部 `perf_counter` 截止） | **2026-11-29 07:28:06 CST** |
| 包装器 `wait(timeout)+120s` SIGKILL | **2026-11-29 07:30:06 CST** |
| `work/n60_result.json`（06:22 CST 检查） | 不存在 |
| 同期 T-012 G420 黄金验证 | 769199 / 769202 仍在跑，本任务未触碰，也未开 G′450 或新的黄金作业 |

若 child 在 07:28:06 前走出当前 `solve()`，编码器会以 `TIMEOUT` 写出 `n60_result.json`（绝不会把超时写成 UNSAT）。若卡在一次无中断的 `Cadical195.solve()` 里直到 07:30:06，包装器会 SIGKILL，可能**没有**结果文件；续跑启动器必须把这种情况记为 TIMEOUT / INCONCLUSIVE，**不得**记为 UNSAT。

## 阻断子句如何落盘，能否无损恢复

只读检查了哈希锁定的 `code/cubic_bipartite_cegar.py`（sha256 `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c`，未修改）和现场工作目录。

1. **不是增量检查点。** 阻断子句只活在内存里的 `clauses` / `models_seen`。`<proof_stem>_blocking_clauses.jsonl` **只在完整 UNSAT 时**根据 `models_seen` 一次性重写。现场 `work/` 里没有该 jsonl，也没有其它 clause/checkpoint 文件。
2. **`_gold_graph_*.json` 是 SAT 模型快照**，在每次调用黄金验证器**开始时**写入，字段只有 `n` / `vertices` / `edges`，**不含**被阻断的圈。子进程 stdout/stderr 目前仍是空的，因此超时被杀时，精确的 `blocked_cycle` 只有在 child 来得及写出 `n60_result.json` 时才还在。
3. **可以从黄金图做存在性无损（existence-sound）重建，但不是位级等同。** 任意一条已验证的 2^k 圈都会给出合法阻断子句（该圈至少缺一条边）。这不会误伤真正的候选反例，但圈的选择、子句顺序、以及 Cadical 的学习子句都不必与现场内存一致。
4. 若 07:28 左右写出的 `n60_result.json` 里带有 `models_seen[*].blocked_cycle`，续跑会**优先使用这些精确子句**（子句集合可位级恢复）。否则退回到对黄金图的快速 2^k 圈搜索。

预超时试跑（只读 T-011 工作目录，不调用官方黄金验证器，不启动求解器；2026-11-29 06:22:15 CST）：

- 见到 7353 个黄金图文件，7353 个互异边集，全部恢复出 C8，无无法恢复、无候选反例。
- 耗时 1.516809 秒。
- 结果写在 `code/runs/T-020_n60_resume/work/reconstructed_blocking_cycles.jsonl`（这是预超时快照；T-011 仍在写入新图，启动续跑时会重新扫描终态目录）。

## 续跑路径（尚未使用）

全部写在 `code/runs/T-020_n60_resume/`，**没有**覆盖现场 `AUTHORIZATION_FROM_ORCH.json`（该文件 mtime 仍为 2026-11-28 23:56:14 CST，sha256 仍为 `96bfb192a283d47c1898de90bd83ba8515d7fd594e1f22a76a7c9c7f122e57df`）。

| 路径 | 作用 |
| --- | --- |
| `AUTHORIZATION_FOR_RESUME.json` | 新授权。`authorization_n60=ALLOW`，范围仅限 `RESUME_AFTER_T011_TIMEOUT_ONLY`；`authorization_n62=DENY`。`hard_end_cst=2026-11-29 10:00:00`，启动时按剩余秒数计算墙钟（上限 9000 秒），包装器宽限 120 秒约到 10:02，仍早于 Phase 4 的 10:20。未通过的引理 / C2 细化 / C4 等号 / Ducoffe 严格 >2/3 均不得写入硬约束。 |
| `reconstruct_blocking_clauses.py` | 从 `n60_result.json` 或黄金图重建阻断圈。 |
| `resume_cegar.py` | 在不改锁定编码器的前提下，导入其编码与求解辅助函数，用「基础编码 + 重建子句」重建 Cadical 并继续 CEGAR。 |
| `run_n60_resume.py` | 启动器：校验哈希、检查守卫、重建子句，然后才求解。 |
| `launch_n60_resume.sh` | 超时之后才应运行的入口。`set -e` 下若 `--dry-guards` 失败（T-011 仍活着等），不会走到 `nohup`。 |

启动守卫（已用 `--dry-check-auth` / `--dry-guards` 核实，当前 `ok_to_launch=false`）：

- T-011 的 runner/child 仍在，或扫描到其它 T-011 命令：拒绝（禁止第二个并发 n=60）。
- 已出现 `SAT_CERTIFIED_CANDIDATE` 或 `candidates/` 下已有 n=60 冻结图：拒绝，并按 P0 升级，不续跑。
- 已记录 `UNSAT`：拒绝自动续跑（那是需要审计的结果，不是超时续跑）。
- 两 PID 已死且没有结果文件：视为 TIMEOUT / INCONCLUSIVE，允许续跑，**不得**写成 UNSAT。
- 剩余墙钟不足 120 秒：拒绝启动。
- 现场哈希必须与授权中的 `required_live_sha256` 一致（与 T-011 销钉相同）。

超时之后（且仅在守卫通过时）的启动命令：

```bash
/workspace/erdos64_workspace/code/runs/T-020_n60_resume/launch_n60_resume.sh
```

本任务没有执行上述脚本，也没有启动续跑、第二个 n=60、n=62，或任何与 T-012 争用资源的新黄金作业。没有修改 `independent_eg_verifier.py` 或 `cubic_bipartite_cegar.py`。

## 诚实性

- TIMEOUT / SIGKILL / 预算耗尽 = TIMEOUT 或 INCONCLUSIVE，永远不是 UNSAT。
- 未验证的 DRAT 不是证书。
- 黄金图重建是存在性可靠，不是现场子句集合的位级副本，除非后来有带 `blocked_cycle` 的 `n60_result.json`。
- 截至本报告写就，尚未出现 δ≥3 的候选反例；没有宣布猜想被推翻。
