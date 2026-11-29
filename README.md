# Erdős–Gyárfás 猜想（erdosproblems.com/64）通宵研究打包

研究对象：[Erdős Problem #64](https://www.erdosproblems.com/64)。任意有限无向简单图若最小度 δ(G) ≥ 3，是否必然含有长度为 2^k（k ≥ 2，即 4, 8, 16, …）的简单圈。

本仓库是 2026-11-28 23:15 至 2026-11-29 11:30（Asia/Shanghai, UTC+8）通宵研究窗口的整理打包，对应 `alexformylife-sudo` 账号下的公开归档。完整叙述见 [`reports/FINAL_REPORT.md`](reports/FINAL_REPORT.md)（定稿 2026-11-29 10:45 CST；sha256 `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f`）。

## 结果（请按字面理解，不要拔高）

- Phase 4 状态仍是 **CANDIDATE_RESULT**，不是已证明、也不是已否证。
- **没有得到完整证明，也没有得到经黄金验证器认证的反例。**
- `verified_results.theorems_and_lemmas` 为空。ACCEPT_WITH_CAVEATS、CANDIDATE_RESULT 以及 2026 预印本上的论证补全，都不是已锁定定理，不得当定理引用。
- 立方二分 n=60：原任务 T-011 与续跑 T-020 的终态都是 **TIMEOUT / INCONCLUSIVE**。TIMEOUT 不得读成 UNSAT，也不是下界。T-020 结果文件中 `treated_timeout_as_unsat=false`，`certified_candidate=null`。
- T-012（Exoo g420 黄金检验）因箱体刷新中断、未重启，按收场规则记为 INCONCLUSIVE，不得写成“已排除”，也不得写成反例。
- 外脑花费以 `api_cost_ledger.jsonl` 最后一行 `cumulative_usd` 为准，核对为 **$5.1165**（14 条记录）。

文献锁定与官方页状态以 FINAL_REPORT 和 SCOUT 任务（T-022 / T-036）为准；T-036 结论为 NO_MATERIAL_CHANGE，问题在官方页仍显示开放。本 README 不另作原创性声明。

## 仓库里有什么

- `reports/`：最终报告与各轮审稿、验证、侦察回执
- `proofs/`、`verifiers/`：候选文稿、自测与独立验证器
- `code/`：求解与检验源码、fixtures、各次运行的元数据；T-020 终态见 `code/runs/T-020_n60_resume/work/n60_resume_result.json`（sha256 `2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12`）
- `tools/`、`checkpoints/`、`inbox/`：脚本、状态检查点、任务回执
- `literature_registry.json`、`research_state.json`、`experiment_ledger.jsonl`、`api_cost_ledger.jsonl` 等账本与登记
- `papers/`、`candidates/`：文献与 T-012 相关候选图资料（候选图未经认证，不是反例）

## 故意未收入的内容

- `.env.secret` 以及任何 `.env*`：密钥，不上传
- `venv/`、`__pycache__/`、`*.pyc`
- `_gold_graph_*.json` 共 12898 个（约数十 MB）：立方二分搜索里被拒绝的 SAT 模型，**不是反例**。未收入 git；完整性清单见 [`EXCLUDED_GOLD_GRAPHS.sha256`](EXCLUDED_GOLD_GRAPHS.sha256)
