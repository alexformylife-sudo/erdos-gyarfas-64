# T-025 独立审查 T-020 的 n=60 续跑脚手架

- 任务：T-025（P1）。审查对象是 T-020 续跑脚手架，不是启动续跑，也不是对 n=60 的 UNSAT / 提交下界做 PASS。
- 声明级别：EMPIRICAL_OBSERVATION。lemma_verdict=NONE，submitted_bound=False。**脚手架审查通过不得晋升为 n=60 数学下界或已认证 UNSAT。**
- 实测时间：2026-11-29 06:40–06:44 CST（Asia/Shanghai）
- Python：`/workspace/erdos64_workspace/venv/bin/python`
- 未调用外脑；未修改黄金验证器或锁定编码器；未启动续跑、n=62 或第二个 n=60；未停、未重启、未改写 T-011 / T-012 及其现场授权。
- 本任务结束时 T-011 PID 753859 / 753862 与 T-012 PID 769199 / 769202 仍在运行。
- EXPERIMENTER 的 T-020 回执与报告只作事后对照，不是本任务结果。

## 1. 授权文件与现场哈希

独立计算 SHA256（与信封 / 续跑授权中的 `required_live_sha256` 逐项一致）：

| 文件 | SHA256 | 备注 |
| --- | --- | --- |
| `code/runs/T-008_n60_scaffold/AUTHORIZATION_FROM_ORCH.json` | `96bfb192a283d47c1898de90bd83ba8515d7fd594e1f22a76a7c9c7f122e57df` | 现场 T-011 授权。inode=451435，mtime 仍为 2026-11-28 23:56:14 CST，未被覆盖 |
| `code/runs/T-020_n60_resume/AUTHORIZATION_FOR_RESUME.json` | `6ea9e046a9ab1bdbbcc4a7676d4a1081006df5aa8ac69f17539eb29a9bda6fce` | 独立文件（inode=458865，mtime 2026-11-29 06:22:08 CST），内容与现场授权不同 |
| `verifiers/independent_eg_verifier.py` | `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef` | 与 T-007 登记值一致；mtime 仍为 2026-11-28 23:51:19 CST |
| `code/gold_accept.py` | `a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5` | 未改 |
| `code/cubic_bipartite_cegar.py` | `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c` | 未改 |
| `tools/checkers/drat-trim` | `b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74` | 未改 |

续跑授权范围是 `RESUME_AFTER_T011_TIMEOUT_ONLY`，`authorization_n62=DENY`，`hard_end_cst=2026-11-29 10:00:00`，`grace_sec=120`，`wall_timeout_sec_cap=9000`。诚实字段写明：TIMEOUT 不得写成 UNSAT；未验证的 DRAT 不是证书；证明重解为 SAT 则降为 INCONCLUSIVE；从黄金图重建只是存在性可靠、不是位级同一集合。

## 2. 独立重跑 `--dry-check-auth` / `--dry-guards`

命令（均未启动求解）：

```
/workspace/erdos64_workspace/venv/bin/python \
  /workspace/erdos64_workspace/code/runs/T-020_n60_resume/run_n60_resume.py \
  --authorize-file /workspace/erdos64_workspace/code/runs/T-020_n60_resume/AUTHORIZATION_FOR_RESUME.json \
  --dry-check-auth
```

以及同样授权文件下的 `--dry-guards`。输出存于 `verifiers/t025_repro/`，未写入官方 `T-020_n60_resume/work/`。

- `--dry-check-auth` 退出码 0：`authorized=true`，`will_solve=false`，`ok_to_launch=false`。原因：`T-011 still running: 753859, 753862; do not start a concurrent n=60`。现场哈希与授权钉死值一致。
- `--dry-guards` 退出码 3：`ok_to_launch=false`，同一条原因。`launch_n60_resume.sh` 在 `set -euo pipefail` 下先跑 `--dry-check-auth` 再跑 `--dry-guards`，因此 T-011 仍活着时该启动脚本会在 `nohup` 之前退出。
- 真实启动路径在 `main()` 里若 `ok_to_launch` 为假会 `refuse(...)`，不会进入 `reconstruct` 后的子进程求解。
- 当时 `n60_result.json` / `n60_wrapper_result.json` 均不存在，未发现 n=60 冻结候选。

未执行 `launch_n60_resume.sh`，未带无 dry 旗标调用 runner，未使用 `--dry-reconstruct`（该旗标会覆盖官方 06:22 快照）。本任务结束后没有 T-020 续跑进程。

## 3. 启动护栏源码审查

已独立阅读 `launch_n60_resume.sh`、`run_n60_resume.py`、`resume_cegar.py`。要点：

- **禁止并发第二个 n=60：** `/proc` 只读检查 T-011 的指定 PID 与命令行标记，并扫描其它 `T-008_n60_scaffold` / `T-020_n60_resume` 进程。T-011 仍活着则拒绝。
- **n=62 拒绝：** 授权若 `authorization_n62=ALLOW` 则拒绝；子进程写死 `n=60`。脚本中无 `--emergency`。
- **仅在 T-011 为 TIMEOUT / INCONCLUSIVE（含预算耗尽、证明不一致等）后才允许启动。** 若出现 `SAT_CERTIFIED_CANDIDATE` 或冻结文件，拒绝续跑并按 P0 升级。若已记录 `solver_status=UNSAT`，也拒绝自动续跑。T-011 进程已死且没有结果文件时，按 TIMEOUT / INCONCLUSIVE 处理，不得写成 UNSAT。
- **墙钟：** 启动时按剩余到 `hard_end_cst=2026-11-29 10:00:00` 计算，且不超过 9000 秒；剩余不足 120 秒则拒绝启动（不会把即将发生的超时写成 UNSAT）。包装器 `wait(timeout+grace_sec)`，到期 `kill`，记为 `TIMEOUT`，`treated_timeout_as_unsat=False`，`certified_unsat=False`。
- **TIMEOUT / 杀进程 / 预算耗尽不得写成 UNSAT：** `resume_cegar.py` 把 `solve() is None`、墙钟耗尽、黄金验证 INCONCLUSIVE / 无 2^k 见证、`max_models` 耗尽都记为 TIMEOUT 或 INCONCLUSIVE。`_solve_with_wall_limit` 不把非布尔返回值改写成 False。证明导出仅在完整 UNSAT 后进行；重解为 SAT 则降为 `INCONCLUSIVE_PROOF_INCONSISTENCY`；未验证的 DRAT 不作为证书（`certified_unsat` 要求 `verified=True` 且无不一致）。
- **编码：** 续跑只导入锁定的 `CubicBipartiteEncoding` / `_solve_with_wall_limit` / `export_unsat_proof`，参数为 `forbid_c4=True`、`sb_pin_n0=True`，另加重建或后续 CEGAR 阻断子句。未见 C2 细化、C4 等式、Ducoffe 严格 >2/3 或未通过引理作为硬约束。
- **启动时会重新扫描** 阻断子句（`limit=None`），不以 06:22 快照为最终集合。默认不启用 `--gold-fallback`；若 T-012 黄金进程仍在，即使请求了 fallback 也不会在启动路径打开。
- **零环拒绝：** 若重建得到 0 条阻断子句，拒绝从零开始第二个 n=60，并记为 INCONCLUSIVE，不是 UNSAT。

残余（不构成假 UNSAT，不阻止对本脚手架的 PASS）：

- `--dry-guards` 调用 `launch_guards(may_launch=False)`，因此在 T-011 已死后，dry 模式可能漏报一条仍活着的杂散续跑进程。真实启动路径 `may_launch=True`，仍会拒绝。`launch_n60_resume.sh` 若 dry-guards 误放行，`nohup` 会拉起 runner，但 runner 会在求解前拒绝。
- `_solve_with_wall_limit` 仍不能在 `solve()` 中途打断 CaDiCaL；超时靠进程级 kill。返回的 False 仍是求解器 UNSAT；被杀记为 TIMEOUT。
- 黄金验证子进程若挂起，续跑循环不会把它改写成 UNSAT，但可能空转直到包装器到期。

## 4. 阻断子句重建：存在性可靠，不是位级同一集合

已独立阅读 `reconstruct_blocking_clauses.py`。锁定编码器不会增量落盘阻断子句；`*_blocking_clauses.jsonl` 只在完整 UNSAT 后由内存 `models_seen` 写出。`_gold_graph_*.json` 只含 `n` / `vertices` / `edges`，不含被阻断的圈。

优先顺序与信封要求一致：若 `work/n60_result.json` 写出 `models_seen[*].blocked_cycle`，使用这些精确圈；否则对黄金图做快速 2^k 圈搜索（存在性可靠，不是与现场内存子句集或 Cadical 学习子句位级同一）。06:22 快照自己也标记 `bit_identical_to_live_clause_set=false`。

官方预超时快照（mtime 仍为 2026-11-29 06:22:14 CST，本任务未覆盖）：7353 个黄金图、7353 条重建圈，全部为 C8，`fast_dfs`，无失败、无候选反例。

独立复核（脚本 `verifiers/t025_repro/audit_reconstruct.py`，不导入 `code/`，不启动求解器，只写 `verifiers/t025_repro/`）：

- 对官方 jsonl 中全部 7353 条圈，在对应 `_gold_graph_*.json` 上独立验证：7353/7353 都是该图上的简单 C8。源文件均存在。
- 2026-11-29 06:44:11 CST 现场黄金图为 **8023** 个（最新 mtime 同秒），比 06:22 快照多 **670** 个。这 670 张新图上独立搜索也全部找到 C8，无无法恢复、无候选反例。
- 当时 `n60_result.json` 仍不存在，因此启动时若 T-011 被杀且来不及写出带 `blocked_cycle` 的结果文件，只能做存在性重建，不能声称与现场子句集逐位相同。
- **06:22 快照不是启动时集合。** 启动路径会在 T-011 结束后重新扫描；不得用这份过时快照直接续跑。

阻断子句语义（只读审查锁定编码器）：`cycle_blocking_clause` 对圈上每条边加入负文字，即“至少缺一条该圈上的边”。对真实 2^k 圈这是合法阻断，不会把真正的无 2^k 圈候选误杀。快速搜索选出的圈可能与 CEGAR 当时阻断的那一条不同，故不是位级同一集合。

## 5. 结论

对 T-020 续跑脚手架及其护栏，独立审查结论为 **PASS**（仅限脚手架 / 护栏 / 重建语义，不是 n=60 的认证 UNSAT 或提交下界）。在 T-011 仍活着时，dry-check 拒绝启动；现场 T-011 授权未被覆盖；锁定文件哈希一致；TIMEOUT / 杀进程 / 未验证 DRAT 不会被写成证书式 UNSAT。启动必须发生在 T-011 以 TIMEOUT 或 INCONCLUSIVE 结束后，并在启动时重新扫描阻断子句。

建议：T-011 到期后，仅当结果为 TIMEOUT / INCONCLUSIVE（不是认证候选，也不是已宣布的 UNSAT 下界）时，由后续心跳启动续跑；必须启动时重扫，不要用 06:22 的 7353 条快照当最终子句集。n=62 仍禁止。本审查不得晋升为提交下界。
