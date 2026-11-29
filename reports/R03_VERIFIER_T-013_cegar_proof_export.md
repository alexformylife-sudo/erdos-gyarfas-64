# T-013 独立复验 T-010 CEGAR 累积 CNF+DRAT 导出

- 任务：T-013（P1）。不是 T-011，也不是重跑 T-007。
- 声明级别：EMPIRICAL_OBSERVATION。**n=6 的两次零点即使 drat-trim 报告 VERIFIED，也不得作为提交下界。**
- 实测时间：2026-11-29 00:03:47 CST（Asia/Shanghai）
- Python：`/workspace/erdos64_workspace/venv/bin/python`
- 检查器：`/workspace/erdos64_workspace/tools/checkers/drat-trim`
- 未调用外脑；未修改黄金验证器；未启动 n=62 或第二个 n=60；未停、未重启 T-011 的 n=60 作业（PID 753859 / 753862 在本任务结束后仍在运行）。
- 未改写 `code/runs/T-010/`（原件 mtime 仍为 2026-11-28 23:52 CST）。
- 黄金验证器 SHA256 仍为 `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`（与信封登记值一致）。

## 1. 独立重跑 `code/run_t010_cegar_proof.py`

将 `run_t010_cegar_proof.RUNS` 重定向到 `verifiers/t013_repro/proof_runs/` 后实测 `main()`。EXPERIMENTER 回执与 `code/runs/T-010/` 只作事后对照，不是本任务结果。

- 退出码：0；`all_ok=True`；`failures=[]`
- `n60_n62_started=False`；`gold_verifier_modified=False`；`gold_sat_time_limit_sec_used=None`
- n=60 护栏：`run_cegar(60, allow_large_n=False)` 抛出 `ValueError: refusing to start n=60 without allow_large_n; n=60/62 is not authorized in T-004`，未启动求解
- 脚本注释写明：C2 细化、C4 等式、Ducoffe 严格 >2/3 **没有**作为硬约束加入。审查 `cubic_bipartite_cegar.py` 的编码，确认只有立方度数约束、可选 C4 2×2 截断与可选 `--sb-pin-n0`，没有上述三类约束。
- 独立报告：`verifiers/t013_repro/proof_runs/cegar_proof_smoke_report.json`
  SHA256：`edfdebd7dd9bfcc013e3cb32546d4e0e1312dd64e2a26565382b2f0201b97d14`

两个作业（判定字段与 T-010 快照一致，仅墙钟/路径不同）：

- `n6_allowc4_sbpin`：`solver_status=UNSAT`，迭代 2，加入 1 条阻断子句；第一模型 `REJECTED_HAS_POWER_OF_TWO_CYCLE`，见证 C4 `[0, 3, 1, 4]`；`base_clauses=21`，`accumulated_clauses=22`；证明求解器 UNSAT，脚本内嵌 drat-trim `verified=True`。`treated_timeout_as_unsat=False`。
- `n6_forbidc4`：单次 `UNSAT`，0 条阻断子句，0 个模型；`base_clauses=accumulated_clauses=27`；证明求解器 UNSAT，`verified=True`。`treated_timeout_as_unsat=False`。

独立导出的 CNF/DRAT 与 T-010 原件字节相同：

- allowc4 CNF `ee4ccbdc1398267043506b9fc511ab110d8c5c265b4ecd4b8269ecf6b67d9c07`
- allowc4 DRAT `5fea4a17eddcb380451e24e145a7c77093345da6afaa72d9e99b0a52944c4b80`
- forbidc4 CNF `32c7fffa593932cd045b8613d4f7a594c2c9b67f2d101a8763fddfd6b6a99ece`
- forbidc4 DRAT `9e1db9f6f1bab78d601ec67550a7f4257b6ce254d076222ec448ebd1ef887c8c`

## 2. 独立回放 drat-trim（`-I -t 30`）

对 T-010 原件与本次独立导出各回放一次，命令均为
`tools/checkers/drat-trim <cnf> <drat> -I -t 30`。日志：`verifiers/t013_repro/independent_drat_trim.log`
SHA256：`bc463b53322acd92e3637aa6e870be66a9e493399996b0a6454a9acae437e416`。

四次均 exit 0，输出 `s VERIFIED`（backward 模式对伪单位子句删除有 WARNING，不影响 VERIFIED）。这只说明**该累积公式**的 DRAT 可被检查器验证，**不是提交下界**。

## 3. 导出路径健全性（源码审查 + 公式审计）

审查 `export_unsat_proof` / `run_cegar`：

1. 仅在 CEGAR 循环给出完全 `UNSAT` 时导出；写入的是当时的累积子句集 `clauses`（基底编码加上已加入的全部阻断子句），不是基底单独一份。
2. 用 `Cadical195(bootstrap_with=clauses, with_proof=True).solve()` 重新求解，**不传** `time_limit`。本机构建的签名是 `solve(self, assumptions=[])`。
3. 若这次重解返回 `True`（SAT），则 `inconsistent_with_cegar_unsat=True`，外层把状态降为 `INCONCLUSIVE_PROOF_INCONSISTENCY`，**不保留 UNSAT，也不声称证书**。
4. 重解返回非 bool（记为 TIMEOUT）或检查器未验证：不把超时写成 UNSAT；未验证的证明不作为证书。CEGAR 循环的 UNSAT 在未验证时只保留为经验观察。
5. 黄金预言机 TIMEOUT / ERROR / 无合法 2^k 见证 / 模型数用尽：停止并记 INCONCLUSIVE，不写 UNSAT。`treated_timeout_as_unsat` 在导出、CEGAR 与 `gold_accept` 中均为 False。`accept_graph_subprocess` 在黄金进程退出码不属于 `{0, 2}` 时返回 `INCONCLUSIVE_ERROR`，不是 UNSAT。杀死或静默失败的子进程不会被改写成 UNSAT（若进程挂起，包装器本身没有 timeout 杀进程，循环会卡住，仍然不会得到假 UNSAT）。
6. 长作业的墙钟依赖进程级 nohup+kill，返回 TIMEOUT；`_solve_with_wall_limit` 把 `None` 与非 bool 都当 TIMEOUT，不把它们强制改成 `False`。

独立公式审计（`verifiers/t013_repro/cnf_audit.log`，SHA256：`93dfd14e6b191032fd837b88abeab47e90499a0b66ddde7d4e6c137aee8f496b`）：

- 用同一编码重建 n=6 allow-C4 + `--sb-pin-n0` 基底，得到 21 条子句；导出 CNF 为这 21 条再追加阻断子句 `[-1, -4, -5, -2]`，与见证环 `[0, 3, 1, 4]` 经 `cycle_blocking_clause` 重建的子句完全一致。
- n=6 禁 C4、无 pin 的导出 CNF 与重建基底 27 条子句完全一致，阻断日志为空。
- 对两份累积 CNF 用 `Cadical195(..., with_proof=True).solve()`（无 `time_limit`）独立重解，均得到 `False`（真 UNSAT）。
- 阳性对照：去掉 allow-C4 那条阻断子句后，同一求解器返回 `True`（SAT）。说明该 UNSAT 依赖 CEGAR 阻断，而不是基底在允许 C4 时就已不可满足。

## 4. 结论与边界

导出路径与任务描述一致：累积公式 + 无 `time_limit` 的带证明重解 + SAT 则降为 INCONCLUSIVE + 未验证不声称证书 + TIMEOUT/杀进程/异常子进程不写成 UNSAT。C2 / C4 等式 / Ducoffe 严格 >2/3 未加入硬约束。

n=6 禁 C4 的 UNSAT 与「6 点不存在 C4-free 立方二分图、最小 (3,6)-cage 是 14 点 Heawood 图」一致；n=6 允许 C4 并钉 N(0) 后，在挡住 K_{3,3} 的 C4 后公式不可满足。这些都只是小规模经验观察，**不得作为提交下界**。

未发现需要签发 REJECT 的导出漏洞。本回执的 `verdict=PASS` 只针对「导出路径与独立回放」，不是下界验收。

## 5. 一键复现

独立重跑（不覆盖 `code/runs/T-010`）：

```
cd /workspace/erdos64_workspace/code && /workspace/erdos64_workspace/venv/bin/python -c 'import run_t010_cegar_proof as s; from pathlib import Path; s.RUNS = Path("/workspace/erdos64_workspace/verifiers/t013_repro/proof_runs"); raise SystemExit(s.main())'
```

独立回放（以 allow-C4 为例；禁 C4 将路径换成 `n6_forbidc4/cegar_n6_forbidc4_acc.cnf/.drat`）：

```
/workspace/erdos64_workspace/tools/checkers/drat-trim /workspace/erdos64_workspace/verifiers/t013_repro/proof_runs/n6_allowc4_sbpin/cegar_n6_allowc4_sbpin_acc.cnf /workspace/erdos64_workspace/verifiers/t013_repro/proof_runs/n6_allowc4_sbpin/cegar_n6_allowc4_sbpin_acc.drat -I -t 30
```
