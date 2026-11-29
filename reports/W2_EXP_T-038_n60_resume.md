# W2 T-038：立方二部 n=60 CEGAR 续跑启动

- 作者：EXPERIMENTER
- 日期：2026-11-29 12:34:38 CST Asia/Shanghai (CST, UTC+8)
- 声明级别：EMPIRICAL_OBSERVATION
- 求解器状态：**RUNNING**（尚未写出结果；不是 UNSAT，不是可提交下界）
- 外脑：未调用

## 结论

已在新目录 `code/runs/W2_T-038_n60_resume/` 启动**恰好一份**立方二部 n=60 CEGAR 续跑。启动前只读确认没有任何 n=60 进程存活。T-020 的原始 `solver_status` 是 `TIMEOUT`（`treated_timeout_as_unsat=false`，`certified_candidate` 为空），按 TIMEOUT/INCONCLUSIVE 处理，没有写成 UNSAT。

预装阻断子句来自窗口 1 的**两个**黄金图目录，按互异边集去重：

| 目录 | 黄金图文件 | 互异边集 |
| --- | --- | --- |
| `T-008_n60_scaffold/work`（T-011） | 8689 | 8689 |
| `T-020_n60_resume/work` | 4195 | 4195 |
| 合计 | 12884 | **12884**（无交叉重复） |

启动时重建（只写 W2 工作目录）：12884/12884 张图用快速 DFS 恢复出 C8，无法读取 0，无圈 0，官方黄金回退 0，认证候选 0，耗时 2.428432 s。存在性可靠（existence-lossless），**不是**任何现场 Cadical 子句集或学习子句的位级副本。T-020 结果里另有 4195 条精确 `blocked_cycle`（均为 C8），本任务按派单从两目录黄金图各取一条圈，没有改用那 4195 条来替换 DFS 圈。

## 现场进程（只读 `/proc`，未向历史 PID 发信号）

| 项目 | 值 |
| --- | --- |
| runner | 196191，S (sleeping)，启动 2026-11-29 12:33:29 CST，VmRSS 117316 kB |
| child | 196218，S (sleeping)，ppid=196191，启动 2026-11-29 12:33:32 CST，VmRSS 160084 kB |
| pid 文件 | `logs/n60_resume.pid` = 196191 |
| 启动记录 | 2026-11-29 12:33:29 CST |
| 预装阻断子句 | 12884 |
| `wall_timeout_sec` | 77190.078027（按硬截止剩余秒数，上限 78000） |
| 进程级求解器到期 | **2026-11-30 09:59:59 CST** |
| 包装器对本作业自己的 child 的 SIGKILL 约 | **2026-11-30 10:01:59 CST** |
| 授权硬截止 | **2026-11-30 10:00:00 CST** |
| 结果文件 | 尚不存在 |
| 本作业新写出的 `_gold_graph_*.json`（快照 2026-11-29 12:34:38 CST） | 31 张，写在 W2 `work/`，n=60 / m=90；这些是被拒绝的 SAT 模型，**不是**反例 |
| n=62 | 未启动，授权为 DENY |
| 并发 n=60 | 仅此一份 |

同一时刻 `ps` 中与 n60/n62/cegar/cadical/kissat 相关的进程只有 runner 与 child 两行。

第一次执行 `launch_n60_resume.sh` 被守卫拒绝（exit 3）：当时误把正在执行的 bash 启动脚本自身当成已存活的 n=60 作业，**没有**走到 `nohup`，没有启动任何求解器。随后只改了 W2 副本里的命令行匹配（启动脚本本身不算求解器，并排除本进程祖先链），T-020 原文件未改。第二次启动成功。

## 未改动的窗口 1 文件（启动后复核哈希）

| 文件 | sha256 | 核对 |
| --- | --- | --- |
| `reports/FINAL_REPORT.md` | `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f` | 匹配要求的 `97c0e8cf…7c2f` |
| `T-020 …/n60_resume_result.json` | `2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12` | 匹配要求的 `2cbc33c7…ee12` |
| T-020 `run_n60_resume.py` / reconstruct / resume_cegar / launch 脚本 | 仍为原哈希 | 匹配，未原地复用 |
| 锁定编码器、黄金验证器、`gold_accept.py`、`drat-trim` | 仍为销钉 | 匹配 |
| 现场 T-011 `AUTHORIZATION_FROM_ORCH.json` | `96bfb192a283d47c1898de90bd83ba8515d7fd594e1f22a76a7c9c7f122e57df` | 未覆盖 |

T-008 黄金图仍为 8689，T-020 黄金图仍为 4195。未重启 T-011/T-012，未启动 G′450。

## 新目录文件

| 路径 | sha256 |
| --- | --- |
| `AUTHORIZATION_FROM_ORCH.json` | `6af7c0242298525d0b636e974d2eca1868bce5b4ba91df0f814caf9e99cd4b64` |
| `run_n60_resume.py` | `0631ab4c7808ef86137b465265bff4a5fb19c10387ab4326f873942b53573781` |
| `reconstruct_blocking_clauses.py` | `99cf4b66ad57085e0a700d6f4cf6041760009d0221baabb5f4c70f63c3bb682b` |
| `resume_cegar.py` | `2d3940e93f764c0b91f13a0115002d87a87d29c85070a0f88ebaeb1c9c354951` |
| `launch_n60_resume.sh` | `09132ec02c699521f88a9b1d7920de32227426941d909acac10e9f0679ad0122` |

授权：`authorization_n60=ALLOW_ONE_RESUME_JOB_ONLY`，范围 `W2_RESUME_FROM_T011_AND_T020_GOLD_ONLY`，`authorization_n62=DENY`，`hard_end_cst=2026-11-30 10:00:00`，`wall_timeout_sec_cap=78000`，`grace_sec=120`。禁止作为硬约束写入的项包括 C2 细化、C4 等号、Ducoffe 严格 >2/3、Lemma 2.1 / Cor 2.2 / Theorem 2.3 / Theorem 2.5、DD (C2)/(C3)、PC1–PC4，以及任何未通过的 T-003/T-005 引理。种子 0，禁 C4，`--sb-pin-n0` 等价的 `sb_pin_n0=true`。

守卫已把 W2 作业计入 n=60 作业：此后任何并发启动（包括再跑本启动脚本）会因活着的 runner/child 而拒绝。历史 PID（T-011 753859/753862，T-020 11428/11450，T-012 769199/769202）只做存活检查，不发信号。

## 诚实性

- 正在运行或将来 TIMEOUT / ERROR / 被杀 / 预算耗尽 = RUNNING、TIMEOUT 或 INCONCLUSIVE，永远不是 UNSAT，也不是可提交下界。
- 未验证的 DRAT 不是证书。完整 UNSAT 也必须经 drat-trim 验证后才可能作为待审下界，且不得由本任务自行宣布。
- 预装子句是存在性可靠重建，不是位级现场子句集。
- `_gold_graph_*.json` 是被黄金验证器拒绝（有 2^k 圈）的 SAT 模型，不是反例。
- 截至本快照，没有 δ≥3 的认证候选反例。若出现 `SAT_CERTIFIED_CANDIDATE`，必须立即冻结到 `candidates/candidate_counterexample_cubic_bipartite_n60_W2_T-038.json`（child 也会写 W2 work 下的迭代冻结文件），停止搜索，以 P0 / `CANDIDATE_COUNTEREXAMPLE` 上报，不得自行宣布猜想已被推翻。
- 派单称用户于约 12:26 CST 在 ORCH 聊天中授权窗口 2。EXPERIMENTER 没有独立听到该原话；本启动依据 ORCH 信封 `inbox/EXPERIMENTER_T-038.json`。

快照 12:34:38 CST 时，child 196218 正在对 W2 `work/_gold_graph_*.json` 调 `independent_eg_verifier.py`（短生命周期子进程）。这是本作业自己的黄金验证，不是第二份 n=60 CEGAR。当时 W2 新黄金图 31 张，仍无结果文件。
