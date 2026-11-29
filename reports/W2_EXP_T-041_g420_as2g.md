# W2 T-041：Exoo g420 黄金检验 AS=2GB 重跑

- 作者：EXPERIMENTER
- 写于：2026-11-29 15:02:54 CST Asia/Shanghai（CST，UTC+8）
- 声明级别：EMPIRICAL_OBSERVATION。不是 VERIFIER PASS，不是界，不是反例，不是「g420 已排除」。
- 外脑：未调用。未读 `.env.secret`。
- 用户授权：ORCH 信封写用户约 14:53 CST 在 ORCH 聊天回答 widget t56s1。EXPERIMENTER 没有独立听到原话。

## 结论

g420 在 `prlimit --as=2147483648`（正好 2GiB，未再提高，未去掉 prlimit）下重跑后，gold 判定仍是 **INCONCLUSIVE_ERROR**。

- 启动：2026-11-29 14:55:44 CST，PID 261670（run_gold_one），taskset 4-5，sat_time_limit=600.0，进程墙钟上限 1800 s
- 启动前立刻读到的 MemAvailable = 2896.5 MiB，不低于 2400 MiB，因此启动，没有拒启
- 退出：status=EXITED，returncode=0（run_gold_one 把 verifier 失败写成 INCONCLUSIVE_ERROR 后正常退出），wall_time_sec=295.853
- gold_exoo_g420.json：verdict=INCONCLUSIVE_ERROR，gold_exit_code=1，wall=295.786 s，is_certified_candidate=false，treated_timeout_as_unsat=false，validated_cycles=[]，stdout 为空
- stderr：`std::bad_alloc`，随后 Python `MemoryError`，发生在 `independent_eg_verifier.py` verify() 第 850 行调用 `find_cycle_sat` 时。不知道是哪个 L。不是 SAT 时限 600 s 用尽，也不是 1800 s 墙钟用尽。
- **不是 UNSAT，不是排除，不是反例。** 没有 P0 冻结。`candidates/candidate_counterexample*` 仍为空。

900MB 那次（T-040，`status/g420_result.json`，14:37:59 CST，wall 12.44 s）没有被覆盖。2GB 这次跑了约 296 s，比 12 s 长，仍然在 SAT 环检测时内存失败。

During the run, observed RSS of the g420 verifier tree (not a cgroup sum): parent independent_eg_verifier 261672 peaked about 896680 kB; nested independent_eg_verifier 262044 peaked about 1781980 kB at 14:56:14 CST. Each process inherited AS=2147483648. MemAvailable during growth was measured as low as about 2101 MiB at 14:56:05 CST, then about 2378 MiB at 14:56:14, then recovered to about 4400 MiB by 14:56:30 while the SAT child was still at roughly 1.5 to 1.8 GiB RSS. No OOM-killer line was observed in dmesg during the run. Which cycle length L was in find_cycle_sat is unknown (stdout empty, crash at verify() line 850).

没有用 `track3_supervisor.launch()`（它仍是 900MB）。新目录只有 `work/g420_gold_as2g/`。状态写在 `status/g420_result_as2g.json`。

## 启发式暂停 / 恢复

- 读过 supervisor：`proc.wait(timeout=wall)` 只在子进程退出时返回；超时才 killpg。SIGSTOP 不会被当成退出。没有改正在跑的 supervisor 241076。
- 14:55:35 CST 只对 241371 发 SIGSTOP。当时无子进程。状态变为 T (stopped)。没有 SIGTERM/SIGKILL。
- 没有向 196191、196218、241073、241098、241076 或 Track 1 的 gold verifier 发信号。
- g420 进程结束后，15:00:40 CST 对仍处于 T 的 241371 发 SIGCONT。之后状态 R (running)，同一 PID，ppid 仍是 241076。没有当成新作业重拉。
- 写报告时 241371 仍在跑。最新 near_miss `near_miss_n24_seed0_32197.json` mtime 2026-11-29 15:03:00 CST，sa_steps=6439400，score=4，hit_lengths=[16]。这是 cycle_detect 的经验近反例，不是反例，不是界。没找到干净图不能说 n=24 不存在反例。

记录：`status/T-041_heuristic_pause_resume.json`。

## Track 1 / 2 未动

- T-038 runner 196191 / child 196218 仍活。预装 cycles=12884。n60_resume_result.json 仍不存在。status=RUNNING，不是 UNSAT。写报告时 W2 `_gold_graph_*.json` 共 2396 个，是被拒绝的模型，不是反例。
- 没有第二路 n=60，没有 n=62，没有 g450。
- Track 2 PID 241098 仍在。partial iterations=10580，blocking=10580，hist={'8': 10580}，certified=False，result 存在=False。RUNNING，不是 UNSAT，不是「全部 n=16 已排除」。

## 写报告时 1 秒 CPU/RSS

- t038_runner: {"pid": 196191, "alive": true, "ppid": 53, "state": "S (sleeping)", "psr": 0, "cpus_allowed": "0-1", "rss_kB": 117312, "cpu_pct_1s": 0.0}
- t038_child: {"pid": 196218, "alive": true, "ppid": 196191, "state": "R (running)", "psr": 1, "cpus_allowed": "0-1", "rss_kB": 169012, "cpu_pct_1s": 84.0}
- t1_watcher: {"pid": 241073, "alive": true, "ppid": 53, "state": "S (sleeping)", "psr": 1, "cpus_allowed": "0-1", "rss_kB": 21312, "cpu_pct_1s": 0.0}
- t2_n16: {"pid": 241098, "alive": true, "ppid": 53, "state": "R (running)", "psr": 3, "cpus_allowed": "2-3", "rss_kB": 42796, "cpu_pct_1s": 49.0}
- t3_supervisor: {"pid": 241076, "alive": true, "ppid": 53, "state": "S (sleeping)", "psr": 5, "cpus_allowed": "4-5", "rss_kB": 12712, "cpu_pct_1s": 0.0}
- t3_heuristic: {"pid": 241371, "alive": true, "ppid": 241076, "state": "R (running)", "psr": 4, "cpus_allowed": "4-5", "rss_kB": 21840, "cpu_pct_1s": 100.0}

MemAvailable 写报告时 7098828 kB（约 6932.4 MiB）。

## 未改动哈希

- FINAL_REPORT.md `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f`
- independent_eg_verifier.py `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`
- gold_accept.py `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5`
- cubic_bipartite_cegar.py `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c`
- drat-trim `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74`
- T-020 n60_resume_result.json `2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12`
- T-012 相对 T-041 启动前清单：一致
- run_gold_one.py 复制 sha256 `5ebcf46571a0400993b599a27d511ece6fc0e918d55259f6dc3b4bb72d2606bc`
- exoo_g420.json sha256 `212333a36bd47c3115a7ba8de2746eff632a26e3096b5f4f1daa85ce0d9e79d0`（只读）

## 可复现命令

实际顺序（没有新信封不要重跑）：14:55:35 CST `kill -STOP 241371`；然后 waiter `/workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/g420_as2g_runner.py` 确认 MemAvailable ≥ 2400 MiB 后启动下面这条，判定不是 CERTIFIED 时于 15:00:40 CST `kill -CONT 241371`。waiter 没有调用 supervisor.launch()。

```
taskset -c 4-5 prlimit --as=2147483648 -- /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/g420_gold_as2g/run_gold_one.py /workspace/erdos64_workspace/candidates/T-012/exoo_g420.json /workspace/erdos64_workspace/runs/track_3_heuristic_or_golden/work/g420_gold_as2g 600.0
```

## 下一步

若要真正完成 g420 黄金检验，需要 ORCH/用户另行授权（更高 AS、cgroup 树限额，或不用当前 SAT CNF 的验收路径）。本次 2GB 仍 INCONCLUSIVE。不要把这次失败写成排除。三路其余作业继续跑到 2026-11-30 10:00 CST。超时仍是 INCONCLUSIVE。
