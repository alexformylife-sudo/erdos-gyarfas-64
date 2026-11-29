# W2 T-040 三路隔离并行：启动记录

- 作者：EXPERIMENTER
- 写于：2026-11-29 14:41:20 CST Asia/Shanghai（CST，UTC+8）
- 声明级别：EMPIRICAL_OBSERVATION。这是启动与现场观测，不是 VERIFIER PASS，不是下界，不是反例。
- 外脑：未调用（calls_made=0）。未读 `.env.secret`。
- 用户授权：ORCH 信封写的是用户于 2026-11-29 14:28 CST 在 ORCH 聊天 t55u 授权三路并行。EXPERIMENTER 没有独立听到原话，按 ORCH 转述执行。

硬截止仍是 2026-11-30 10:00:00 CST。任何轨道超时、中断、内存错误或 UNKNOWN 都记为 INCONCLUSIVE，不是 UNSAT，也不是上界。

## 进程快照

1 秒 CPU% 与 RSS 取样于 2026-11-29 14:39:39 CST（`runs/track_1_n60_bipartite/status/T040_launch_snapshot.json`）。ps 行取样于约 14:40 CST。

| 轨道 | PID | 作用 | 亲和 | AS | 1s CPU% | RSS | 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Track 1 | 196191 | T-038 runner | 0-1 | unlimited（未改原作业） | 0.0 | 117316 kB | RUNNING |
| Track 1 | 196218 | T-038 CEGAR child | 0-1 | unlimited（未改原作业） | 63.0 | 167040 kB | RUNNING |
| Track 1 | 241073 | 只读 gold 快照 watcher | 0-1（14:38:19 由 0-7 改过来，仅 taskset -cp） | unlimited | 0.0 | 18856 kB | RUNNING，休眠时 psr 可能仍显示 5 |
| Track 2 | 241098 | 一般 δ≥3 n=16 CEGAR | 2-3 | 900000000 | 38.0 | 35416 kB | RUNNING |
| Track 3 | 241076 | supervisor | 4-5 | 900000000 | 0.0 | 12716 kB | RUNNING |
| Track 3 | 241079 | g420 run_gold_one | 4-5 | 900000000 | — | — | 已于 14:37:59 退出，rc=0，gold 判定 INCONCLUSIVE_ERROR |
| Track 3 | 241371 | heuristic_near_miss n=24 | 4-5 | 900000000 | 100.0 | 21232 kB | RUNNING（g420 进程结束后才启动） |

约 14:40 CST ps：196191 RSS 117316 pcpu 0.1；196218 RSS 167212 pcpu 79.2；241073 RSS 18856 pcpu 0.0；241076 RSS 12716 pcpu 0.0；241098 RSS 36236 pcpu 37.2；241371 RSS 21240 pcpu 99.9。未发现 n=62 进程。未发现第二路 n=60 CEGAR。未发现 g450。

MemAvailable：信封写约 2700 MiB；14:31 实测 2596488 kB（约 2536 MiB）；Track 3 启动前约 4591 MiB；Track 2 启动前 6421 MiB；14:37:54 约 5400 MiB；14:39:39 6656644 kB（约 6501 MiB）；写本报告时 6722604 kB（约 6565.0 MiB）。两次新启动都高于 1200 MiB 拒启线。不解释内存为什么波动，只记测到的数。SwapTotal=0。

## Track 1：继承 T-038，没有另开

- 确认文件：`runs/track_1_n60_bipartite/status/INHERITANCE_CONFIRM.json`（14:37:45 CST）。
- inherited=true。second_n60_started=false。n62_started=false。t038_killed=false。t038_restarted_by_t040=false。
- 只对 196191/196218 做了 `taskset -cp 0-1`，没有 SIGSTOP/SIGTERM/SIGKILL，没有重启。
- 预装仍是 12884：`resume_initial_cycles.json` cycles=12884，mtime 12:33:32 CST；`reconstructed_blocking_cycles.jsonl` 12884 行；unique_edge_sets=12884；直方图 {8: 12884}。matches_12884=true。child argv 仍指向该 json。
- `n60_resume_result.json` 与 wrapper 结果：**不存在**。solver_status=RUNNING。不是 UNSAT。
- W2 `_gold_graph_*.json`：继承确认时 1707；14:39:39 为 1767；写报告时 1811。这些是被拒绝的 SAT 模型，不是反例。
- `/proc` 按当前 btime 算出的启动时刻是 13:42:02/13:42:05 CST。**不把它当成一次重启。** 证据见继承确认里的 proc_btime_artifact_note：日志 FD ctime 仍是 12:33:29–12:33:32；start.json/pid/stdout/resume_initial_cycles 没有在 13:42 重写；13:42 前后黄金边集重叠为 0；PID 仍是 196191/196218。child 墙钟仍是原 77190.078027 s。
- watcher 只写 `track_1/status/clause_snapshot_*.json`，不写 W2_T-038，不发信号。首张快照 14:37:47 CST，preload 12884，gold 1707。

## Track 2：Direction A，一般简单图 δ≥3，n=16

- 启动成功，因此没有改用 Direction B，也没有用平面图兜底。
- 命令：`taskset -c 2-3 prlimit --as=900000000 -- venv/bin/python .../general_n16_cegar.py --n 16 --timeout-sec 69732 --seed 0 --workdir .../track_2_targeted_search/work --json-out .../n16_cegar_result.json`
- 启动 14:37:48 CST，wall=69732，启动前 MemAvailable 6421 MiB。
- 编码：每个顶点 CardEnc.atleast(3)；完全 C4 切割（任两顶点至多一个公共邻点）。C4 本身是 2^k 环，所以禁 C4 对反例搜索是存在性无损，**不是**「所有 n=16 图」的枚举。sb_pin_maxdeg_n0 把 0 号点的度设为最大，并固定 N(0) 含 {1,2,3}。这只在代码头注释里论证为存在性无损，必须经 REFEREE/VERIFIER 审查，不能当界用。
- 第一次冒烟把 deg(0)≥deg(v) 编成了反方向，已在启动前改正。现场 241098 跑的是改正后的脚本。
- 部分结果（`n16_cegar_partial.json`，写报告时）：iterations=1860，blocking_clauses_added=1860，certified_candidate=False，blocked_cycle_len_histogram={'8': 1860}。`n16_cegar_result.json` 尚不存在。solver_status=RUNNING，不是 UNSAT。
- track_2/work 下 `_gold_graph_*.json` 写报告时 1870 个，都是被拒绝的模型，不是反例。

## Track 3：先补 Exoo g420 黄金检验，然后才开启发式

- 输入只读：`candidates/T-012/exoo_g420.json`（n=420，δ=3，正则，630 边）。
- `run_gold_one.py` 字节复制到 `runs/track_3_heuristic_or_golden/work/g420_gold/`，sha256 `5ebcf46571a0400993b599a27d511ece6fc0e918d55259f6dc3b4bb72d2606bc`。T-012 目录相对 `status/T012_sha256_before.txt` 在复制后和启动后都一致。
- 命令：`taskset -c 4-5 prlimit --as=900000000 -- venv/bin/python run_gold_one.py <exoo_g420.json> <g420_gold dir> 600.0`。sat_time_limit=600.0，进程墙钟上限 1800 s，硬截止仍 10:00。未开 g450。未改 T-012。
- 实测结果（14:37:59 CST 写入 `status/g420_result.json` 与 `work/g420_gold/gold_exoo_g420.json`）：
  - verdict=INCONCLUSIVE_ERROR
  - gold_exit_code=1
  - wall_time_sec=12.441037
  - is_certified_candidate=false
  - treated_timeout_as_unsat=false
  - validated_cycles=[]，stdout_head 为空
  - stderr：`std::bad_alloc`，随后 Python `MemoryError`，发生在 `independent_eg_verifier.py` 的 `find_cycle_sat` 构造 CNF 时（`clauses.append([-p(0,u), -p(pos,v)])`）。不知道卡在哪个 L。
- **g420 仍是 INCONCLUSIVE，没有排除，也不是反例。** 没有把这次内存错误写成「不是反例」。没有擅自把 AS 上限从 900MB 调高。若要重跑 g420 需要新授权；当前 Track 3 已按规约转入启发式，不应与启发式并行再开第二路 g420。
- 启发式：supervisor 见到 g420 进程结束后，14:37:59 CST 启动 `heuristic_near_miss.py --n 24 --seed 0 --timeout-sec 69715.242408`，PID 241371，taskset 4-5，AS 900MB。保持度序列的 2-switch 模拟退火，用 cycle_detect 看 C4/C8/C16/C32/C64，不是 gold 判定。写报告时 near_misses 文件数 5995。14:39:39 最新一份 `near_miss_n24_seed0_03183.json`，sa_steps=636600，score=8，hit_lengths=[8]，timed_out=[]，min_degree=3，未调用 gold_accept。这是 EMPIRICAL_OBSERVATION / 近反例，**不是反例，不是界**。启发式没找到干净图，不能说 n=24 不存在反例。

## P0

- `candidates/candidate_counterexample*`：无（写报告时 []）。
- 没有自行宣布猜想被推翻。

## 未改动的哈希（写报告时复核）

- `reports/FINAL_REPORT.md` = `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f`（未改，也没有新建 FINAL_REPORT_W2.md）
- `verifiers/independent_eg_verifier.py` = `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`
- `code/gold_accept.py` = `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5`
- `code/cubic_bipartite_cegar.py` = `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c`
- `tools/checkers/drat-trim` = `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74`
- `code/runs/T-020_n60_resume/work/n60_resume_result.json` = `2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12`
- `code/runs/T-012` 相对启动前清单：一致
- 观测到 `literature_registry.json` sha256 `74f583d223dcd3c1144d85a5cf0e95824f5f521e8fa37c76e1f75aadf4e8c964`。本任务没有写它。

## 性能与下一步

- Track 1 child 约 60–80% 一核，RSS 约 163 MiB，仍在出被拒绝的 n=60 模型。不要重启、不要加线程。
- Track 2 n=16 迭代很快，目前阻断的都是 C8。这只说明当前搜索到的模型都有 C8，不是 n=16 无反例。
- Track 3 g420 在 900MB AS 下构造 SAT CNF 就 MemoryError。要完成 g420 黄金检验，需要 ORCH 明确授权更高内存或改用别的验收路径；在此之前保持 INCONCLUSIVE。
- 启发式每 200 步写一份约 2KB 的 near_miss。按当前速率约数 GB / 到硬截止，磁盘仍有约 113G，未停。若 ORCH 要求降频再改，不杀 T-038。

## 可复现命令

```
# Track 1 is the already-running T-038 job (do not relaunch): /workspace/erdos64_workspace/code/runs/W2_T-038_n60_resume/launch_n60_resume.sh ; # Track 1 read-only watcher: /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_1_n60_bipartite/status/watcher_clauses.py ; # Track 2: /workspace/erdos64_workspace/runs/track_2_targeted_search/work/launch_n16.sh ; # equivalent: taskset -c 2-3 prlimit --as=900000000 -- /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_2_targeted_search/work/general_n16_cegar.py --n 16 --timeout-sec 69732 --seed 0 --workdir /workspace/erdos64_workspace/runs/track_2_targeted_search/work --json-out /workspace/erdos64_workspace/runs/track_2_targeted_search/work/n16_cegar_result.json ; # Track 3 supervisor (g420 then heuristic): taskset -c 4-5 prlimit --as=900000000 -- /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/track3_supervisor.py ; # g420 already ran: /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/g420_gold/run_gold_one.py /workspace/erdos64_workspace/candidates/T-012/exoo_g420.json /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/g420_gold 600.0 ; # heuristic now running under supervisor: /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/heuristic_near_miss.py --workdir /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work --timeout-sec 69715.242408 --seed 0 --n 24
```
