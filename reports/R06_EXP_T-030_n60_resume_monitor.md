# T-030：T-020 立方二部 n=60 续跑监护快照

- 作者：EXPERIMENTER
- 日期：2026-11-29 07:20:02 CST Asia/Shanghai (CST, UTC+8)
- 声明级别：EMPIRICAL_OBSERVATION
- 求解器状态：**RUNNING**（尚未写出结果；这不是 UNSAT，也不是可提交下界）
- 外脑：未调用

## 结论

T-020 续跑健康，仍在推进。runner PID 11428（睡眠）与 child PID 11450（运行）均活着，命令行与启动记录一致。启动于 2026-11-29 07:12:09 CST，预装 8689 条存在性可靠的阻断子句（全部为 C8）。监护时刻已新写出 221 张 `_gold_graph_*.json`（n=60、m=90、立方），速率约 28.326 张/分钟，与 T-011 被盒子刷新打断前的节奏相近。`n60_resume_result.json` 与包装器结果均不存在。没有认证候选反例，没有第二份 n=60，没有 n=62，没有重启 T-011 / T-012，没有启动 G′450。TIMEOUT 仍不会记成 UNSAT。本任务只做只读监护，没有向任何 PID 发信号，也没有改锁定编码器或黄金验证器。

## 现场进程（只读 `/proc`，未发信号）

盒子在 2026-11-29 07:06 CST 刷新过（`/proc` btime = 2026-11-29 07:06:11 CST）。T-011 的 753859 / 753862 与 T-012 G420 的 769199 / 769202 均已死亡且未被重启。ORCH HB-042 将 T-011 记为 `TIMEOUT_INCONCLUSIVE`（当时与现在都没有 `n60_result.json`）；T-012 G420 仍无官方黄金结果文件，应按中断 / 无结论处理，不得写成已排除或反例。

| 项目 | 值 |
| --- | --- |
| runner 11428 | 活着，S (sleeping)，启动 2026-11-29 07:12:08 CST，已运行 474.3 s，VmRSS 73916 kB，VmPeak 181752 kB |
| child 11450 | 活着，R (running)，启动 2026-11-29 07:12:10 CST，已运行 472.5 s，VmRSS 157324 kB，VmPeak 182808 kB，ppid=11428 |
| pid 文件 | `logs/n60_resume.pid` = 11428 |
| 启动记录 | `logs/n60_resume_start.json`：07:12:09 CST，预装 8689 条，墙钟 9000 s，硬截止 10:00:00，`treated_timeout_as_unsat=false`，`n62_started=false` |
| child 命令行 | `_n60_resume_child.py 9000.0 …/work …/work/n60_resume_result.json 1000000000 1 1 …/work/resume_initial_cycles.json` |
| 标准输出 | 仅一条启动横幅（runner_pid 11428，preloaded 8689）；stderr 为空；child stdout/stderr 仍为 0 字节（与 T-011 运行中相同，结果要到结束才写） |
| `n60_resume_result.json` | 不存在 |
| `n60_resume_wrapper_result.json` | 不存在 |
| 进程级求解器到期（07:12:09 + 9000 s） | **2026-11-29 09:42:09 CST** |
| 包装器宽限 120 s 的 SIGKILL 约 | **2026-11-29 09:44:09 CST** |
| 授权硬截止 | **2026-11-29 10:00:00 CST** |
| 监护时刻已运行 / 剩余墙钟 | 473.7 s / 8526.3 s |
| 盒子内存（监护时刻） | 15 Gi 总量，无交换分区；available 仍约 6.7 Gi。child RSS 约 130–160 MiB，健康 |

若 child 在 09:42:09 前走出当前 `solve()`，编码器应以 `TIMEOUT` 写出结果（绝不会把超时写成 UNSAT）。若卡在一次无中断的 `Cadical195.solve()` 里直到约 09:44:09 被包装器杀掉，可能没有结果文件；这种情况必须记为 TIMEOUT / INCONCLUSIVE，**不得**记为 UNSAT。

## 进度

启动时对 T-011 终态工作目录做了存在性可靠重建（`n60_result.json` 始终未出现，因此不是位级等同的现场子句集，也不含 Cadical 学习子句）：

- 见到 8689 个黄金图文件、8689 个互异边集，全部用快速 DFS 恢复出 C8；无法读取 0，无圈 0，官方黄金回退 0，认证候选 0。
- 耗时 1.650313 s。`existence_lossless=true`，`bit_identical_to_live_clause_set=false`。
- `resume_initial_cycles.json` 含 8689 条圈，长度直方图为 C8 × 8689。

续跑开始后新写出的黄金图（写在 T-020 工作目录，不覆盖 T-011 的 8689 张）：

| 项目 | 值 |
| --- | --- |
| 新黄金图数量 | 221 |
| 首张 / 末张写出时刻 | 2026-11-29 07:12:13 CST / 2026-11-29 07:20:01 CST |
| 平均速率 | 约 28.326 张/分钟 |
| 抽样（首、中、末） | 均为 n=60、60 顶点、90 边、度数全为 3；字段只有 `edges` / `n` / `vertices` |

按分钟计数：

| 分钟 | 新图 |
| --- | --- |
| 07:12 CST | 29 |
| 07:13 CST | 31 |
| 07:14 CST | 26 |
| 07:15 CST | 27 |
| 07:16 CST | 25 |
| 07:17 CST | 27 |
| 07:18 CST | 29 |
| 07:19 CST | 26 |
| 07:20 CST | 1 |

这些新图同样只在完整 UNSAT 时才会被增量以外的方式写入阻断子句检查点；当前仍无结果文件。把预装 8689 与新图 221 相加，得到监护时刻已见到的 SAT 模型数 8689+221=8910，这只是经验观察，不是下界。

监护期间曾见到 child 短暂拉起官方黄金验证器子进程（例如曾对 `_gold_graph_680836257.json`），这是 CEGAR 的正常 `accept_graph` 步骤，不是第二份 n=60 作业。本任务没有启动、没有杀死该子进程。

## 未触碰、未启动

- 未开第二份 n=60，未开 n=62，未杀 T-020，未重启 T-011 / T-012，未启动 `garcia_g450_fixed` 的黄金作业。
- T-011 工作目录仍有 8689 张黄金图，仍无 `n60_result.json`。
- T-012：`gold_exoo_g420.json` 仍不存在；`gold_garcia_g450_fixed.json` 仍不存在。
- `candidates/` 下没有新的 `candidate_counterexample_*.json`；既有文件仍是 T-012 近反例清单，不是本续跑的认证反例。
- 现场哈希与授权销钉一致（盒子刷新后 mtime 聚在 07:06，但内容哈希未变）：

| 文件 | sha256 | 核对 |
| --- | --- | --- |
| `AUTHORIZATION_FOR_RESUME.json` | `6ea9e046a9ab1bdbbcc4a7676d4a1081006df5aa8ac69f17539eb29a9bda6fce` | 匹配 |
| 现场 `AUTHORIZATION_FROM_ORCH.json`（未覆盖） | `96bfb192a283d47c1898de90bd83ba8515d7fd594e1f22a76a7c9c7f122e57df` | 匹配 |
| `verifiers/independent_eg_verifier.py` | `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef` | 匹配 |
| `code/gold_accept.py` | `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5` | 匹配 |
| `code/cubic_bipartite_cegar.py` | `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c` | 匹配 |
| `tools/checkers/drat-trim` | `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74` | 匹配 |

## 诚实性

- 正在运行或将来超时 / 被杀 / 预算耗尽 = RUNNING、TIMEOUT 或 INCONCLUSIVE，永远不是 UNSAT，也不是可提交下界。
- 未验证的 DRAT 不是证书。
- 预装阻断子句是存在性可靠重建，不是 T-011 被刷新杀死时内存子句集的位级副本。
- 截至本快照，没有 δ≥3 的认证候选反例；没有宣布猜想被推翻。
- 若随后出现 `SAT_CERTIFIED_CANDIDATE`，必须立即冻结到 `candidates/candidate_counterexample_*.json`，以 P0 / `CANDIDATE_COUNTEREXAMPLE` 上报，停止继续搜索，且不得自行宣布猜想已被推翻。
