# Erdős–Gyárfás 猜想（Problem #64）第二窗口最终报告

- 状态：**COMPLETED_EARLY（紧急收尾，仍为 CANDIDATE_RESULT）**。用户于 2026-11-29 19:03–19:07 CST 要求安全收尾（t81u / t82u），随后以 t83u [EMERGENCY_WINDDOWN: GROK_QUOTA_95_PERCENT] 指令立即停止新任务、优雅终止三路计算，并由 ORCH 直接写入本报告。未再派发任何 Bot，未再调用外脑。
- 窗口：原计划 2026-11-29 约 12:26 CST 开启，至 2026-11-30 11:30 CST 结束；Phase 4 原触发 2026-11-30 10:20 CST。实际于 **2026-11-29 19:07 CST** 提前终止。
- 本文件是窗口 2 终稿。**未修改**窗口 1 终稿 `reports/FINAL_REPORT.md`（sha256 `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f`，写本报告前后均核过）。
- 花费口径：`api_cost_ledger.jsonl` 各行 `estimated_usd` 求和（**不要**用 EMPTY_CONTENT 行上的 `cumulative_usd` 字段）。核对为 **$16.06314**（32 行）。软剩余约 $78.94（相对 $95）；硬上限 $85 剩余约 $68.94。最后一次外脑是 THEORIST T-060，gpt-6.2-sol high，$0.34931，无 `--emergency`、无重试、无换模型。REFEREE T-061 已派发信封，**截至本报告尚未交回**，因此没有对应花费。
- 硬规则仍然有效：TIMEOUT / ERROR / 杀进程 / 未跑完 **≠ UNSAT**，也不是下界；未锁定引理不得编进求解器；CANDIDATE_RESULT / ACCEPT_WITH_CAVEATS / OVERCLAIM_ONLY / Choice (i) / Choice (b) / GAP_REPAIRABLE 都不是已锁定定理；无 P0 认证反例时不得宣布反例；不得打印或回显密钥。

---

## 1. 研究摘要

研究对象是 [Erdős Problem #64](https://www.erdosproblems.com/64)：任意有限无向简单图若 δ(G) ≥ 3，是否必然含有长度为 2^k（k ≥ 2，即 4, 8, 16, …）的简单圈。

截至 2026-11-29 19:09:51 CST（紧急提前终止）：

- **没有得到完整证明，也没有得到经黄金验证器认证的反例。** p0_candidate_counterexample = false。`verified_results.theorems_and_lemmas` 为空。`dead_ends.json` 仍为 `[]`。不得粉饰。
- 三路计算均被 SIGTERM 优雅终止，一律记为 **提前终止 / 尚无结论（EARLY_STOP / INCONCLUSIVE）**。不是无解，不是 UNSAT，不是下界。
- 理论侧在窗口 2 得到一组关于 D0-桥 / 类 F3（最大度不超过 3）/ 收缩范围的**候选**结构陈述，全部未经锁定，也未编进任何求解器。最新一环 T-060 选 (b)：作为候选，**禁不了** F3 中 V-极小反例的 D0-桥。T-061 REFEREE 审稿尚未交回。
- T-039（SCOUT，12:35 CST，未用外脑）对官方页与已锁定文献的刷新结论为 **NO_MATERIAL_CHANGE**，不是新的文献锁定。

---

## 2. 已核实的最新文献

窗口 1 已锁定条目见 `reports/FINAL_REPORT.md` 第 2 节与 `literature_registry.json`（该文件在窗口 2 未被改写）。窗口 2 只做了 T-039 刷新：

- 报告 `reports/W2_SCOUT_T-039_lit_refresh.md`（sha256 `e1514f886e007bb4792d68bc7b3d4894122894ba7621954ad183e3c8992252a5`）。结论 NO_MATERIAL_CHANGE。官方页、修订历史、论坛可见正文与 T-036 保存的 HTML 在数学内容上一致。
- 补充文件 `literature_registry_w2_supplement.json` 明确 **不是锁定**。
- 不得把 2026 预印本、论坛主张、Zenodo 声明写成已核实定理；不得把立方反例下界从 30 提高；不得把一般图下界从 16 提高。Markström N≤52「未找到」仍带 3-连通限定，不提高立方下界。
- 紧急收尾时 **没有**再做一次联网 SCOUT，也没有对 T-060 做原创性终审。本报告不宣称任何原创性。

---

## 3. 已取得的已验证数学结论（verified_results 为空；本窗口无锁定定理）

verified_results.theorems_and_lemmas 截至本报告 **仍为空**。ORCH 不得自行签发 PASS。下列全部最高只到 CANDIDATE_RESULT，禁止当定理引用，禁止编进求解器。

| 对象 | 状态 | 凭证 | 限制 |
|---|---|---|---|
| L42 / T-042→T-053 措辞与修补链 | 候选；REFEREE 多次 OVERCLAIM_ONLY 或 GAP_REPAIRABLE | `proofs/W2_THEO_T-042_*`、T-050、T-052；reports/W2_REF_T-047 至 T-053 | 收缩范围 **NOT CLOSED**。Call 1 CLOSED 未采纳。L42 措辞循环已停止。不得引用未修补的 T-042 S10。 |
| T-054 桥障碍 | 候选；REFEREE OVERCLAIM_ONLY | `proofs/W2_THEO_T-054_bridge_from_AB.md` sha256 `89b6703c9d931b4b16cef3bf6e92efb48a424b08ba669465c1462bac2a8e47f5` | 不是禁止所有 D0-桥的定理。 |
| T-055 / T-056 S1、S2（遗传、3-核 / 2-退化侧） | 候选。T-056 在 D-H 下 S1/S2 作为候选成立，**本身禁不了桥**，包括在 F3 中 | T-056 note sha256 `936daa1250830c090086a4babfa25621d0de5b9c20976455e294e895c21deb11`；T-057 REFEREE GAP_REPAIRABLE | 未锁定。未改写。 |
| T-058 Choice (i) + T-059 OVERCLAIM_ONLY | 作为候选：在全体简单图 F0 中，V-极小反例不能带 D0-桥。三处措辞过强均为 MINOR | T-058 note sha256 `bb74e28dec4ae2bb9b8f8f282757e3cedc089437a915709e6315ae6500cb86a1`；T-059 report sha256 `6b1225d5a315cf9a089b74fbaea2c032baa5b68aebfcc6a5f79538e25aa3f52e` | 不是每个反例，不是存在性，不是猜想，不是 Corollary 2.2，不等于每个反例都 2-边连通。R-W 在 δ≥3 下会离开 F3，不能当 F3 的缩减。T-058 绝对「R-W 不是 G 的导出子图」不成立（n=11 非反例，R-W 可同构于 G[B]）。 |
| T-060 Choice (b) | CANDIDATE_RESULT，**等待 T-061**，未锁定 | `proofs/W2_THEO_T-060_f3_d0_bridge.md` sha256 `eb4305aa4fe3aabf25d0ecf37652fa2a43dacf16ae62c39d5a25cb1d754449c1`；回执 `inbox/ORCH_T-060_receipt.json` | 见第 4 节。不是引理。 |
| 窗口 1 遗留 ACCEPT_WITH_CAVEATS（C1–C4、Lemma 2.1 / Cor 2.2、Thm 2.3 / 2.5、PC1–PC4 等） | 仍未锁定 | W1 FINAL | 不得编进求解器。 |

T-061（REFEREE，claude-opus-5-5 high ×1，信封 `inbox/REFEREE_T-061.json`）在紧急终止时 **尚未交回**。本报告不把 T-060 写成已审过，也不再追问 REFEREE。若其之后自然写入磁盘，只能按候选处理，仍不得锁定。

---

## 4. 完整证明或候选反例

**未获得完整证明，也未获得认证反例。**

T-060 作为候选给出的结构（选择 (b)，**不禁止** F3 中 V-极小反例的 D0-桥）：若这样一个反例带 D0-桥，则图是立方且连通的；桥两侧阶数相等且为奇数，故 n=2a ≡ 2 (mod 4)；桥唯一；去掉桥端点后每一侧连通；两侧 3-核为空（2-退化）。R-D 仍在 F3 中、不缩小阶数，禁不了桥。S9 把一侧去掉端点复制两份再连两条新边，得到 n−2 阶立方图且在 F3 中；若原图是 V-极小反例则该图不是反例，只多出某些 r+s+2=2^k 的路长条件，**不是更小的反例，也禁不了桥**。这不是 Corollary 2.2，不是每个反例都 2-边连通，不是存在性，不是猜想。收缩范围仍 NOT CLOSED。T059-W1/W2/W3 只记在新笔记里。T-056 与 T-058 原文未改。ORCH 本地复跑 T-060 / T-058 / T-059 / T-057 检查脚本分别为 37/0、23/0、228/0、24/0，**没有一张测试图是反例，不是证明**。

运行中的 `_gold_graph_*.json` 与 Track 3 `near_misses/*.json` **都不是反例**。黄金图是被黄金验证器拒绝的 SAT 模型。近反例标签为 `near_miss_not_a_counterexample`，所用 cycle_detect **不是**黄金验证器。T-046 抽样结论同样不是反例。

---

## 5. 实验代码清单及云电脑实际执行结果

终止信号于 **2026-11-29 19:07:44 CST** 发出，均为 SIGTERM，未使用 SIGKILL。发信号前核对了各 PID 命令行。约 19:07:55 CST 起相关进程均已退出。分类文件：

- `checkpoints/w2_emergency_stop_20261129_1907/orch_early_stop_classification.json`
- `runs/track_1_n60_bipartite/status/EARLY_STOP_INCONCLUSIVE.json`
- `runs/track_2_targeted_search/status/EARLY_STOP_INCONCLUSIVE.json`
- `runs/track_3_heuristic_or_golden/status/EARLY_STOP_INCONCLUSIVE.json`

**Track 1 = T-038 立方二分 n=60 CEGAR**（`code/runs/W2_T-038_n60_resume/`，继承已在跑的唯一 n=60，未开第二路，未开 n=62）

- 预装阻断子句 12884 条（T-011 黄金 8689 + T-020 黄金 4195，均为 C8）。
- 子进程结果 `n60_resume_result.json` **不存在**。
- 包装结果 `work/n60_resume_wrapper_result.json`：`solver_status` 为 `ERROR`，`returncode` −15（SIGTERM），`treated_timeout_as_unsat=false`，`certified_unsat=false`，墙钟约 19001.5 秒，结束于 19:07:44 CST。ORCH 分类：**提前终止 / INCONCLUSIVE**。ERROR 不是 UNSAT。
- 终止后 W2 新黄金图 **9577** 张。这些是被拒绝的 SAT 模型，不是反例。日志与黄金图文件均保留在原目录。
- 原硬截止 2026-11-30 10:00 CST 未到。

**Track 2 = 一般 δ≥3 n=16 SAT CEGAR**（`runs/track_2_targeted_search/work/general_n16_cegar.py`，sha256 终止前多次核为 `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94`）

- `n16_cegar_result.json` **不存在**。未改写 `n16_cegar_partial.json`。
- 终止后读到的 partial：`status` 仍为 `RUNNING`；iterations / blocking_clauses_added = **83160**；阻断圈长直方图仅 C8；`certified_candidate=false`；wall 约 15655.071 秒。
- 终止后 Track 2 黄金图 **83179** 张，不是反例。
- 分类：**提前终止 / INCONCLUSIVE**。不是 n=16 无反例的证明，不是下界。完全 C4 截断 + `sb_pin_maxdeg_n0` 的无损性仍未锁定。opus 对 Track 2 的两次审计均为 EMPTY（T-043、T-043B），按约未第三次调用。T-044 为经验代码测试，不是 n=16 证明。

**Track 3 = g420 黄金检验后转 n=24 启发式**（`runs/track_3_heuristic_or_golden/`）

- g420 SAT 黄金检验在 AS 900MB 与用户授权的一次 AS 2GB 下均 **INCONCLUSIVE**（2GB 那次为 `std::bad_alloc` / `MemoryError`）。不是“已排除”，也不是反例。未再提高 AS，未再跑 SAT g420。未打开 g450。
- T-045 / T-049：低内存精确 2^k 圈查找代码只做了单元测试与经验审计，`authorization_to_run_n420=false`。**未在 n=420 上运行**。用户也未再口头授权试跑。
- 启发式 `heuristic_near_miss.py`（n=24, seed 0）被 SIGTERM。`heuristic_result.json` **不存在**。`work/near_misses/` 终止后有 **462828** 个 json。文件名索引可超过 5 位，不是在 99999 处覆盖。标签为 `near_miss_not_a_counterexample`。分类：**提前终止 / INCONCLUSIVE**。这些文件不是反例。

未启动第二个 n=60。未启动 n=62。未打开 g450。未把未锁定引理编进上述求解器。

---

## 6. 独立验证报告（VERIFIER 实测证据摘要）

- T-044：Track 2 代码测试，经验观察，不是 n=16 证明。报告 `reports/W2_VER_T-044_track2_sb_code_test.md`。
- T-049：g420 低内存代码独立审计为经验 PASS，明确 **不得**据此运行 n=420。不是 g420 判定。
- T-037 及窗口 1 验证器仍在 `verifiers/`。本窗口黄金 7 项验真路径未对任何候选反例触发，因为没有候选反例。
- ORCH 在核 6–7、prlimit AS 900MB 下复跑的局部检查脚本（T-057 R-W 24/0，T-058 23/0，T-059 228/0，T-060 37/0）**不是** VERIFIER 签发，不是证明，也不是 opus 背书。

---

## 7. 研究成果的原创性评估（SCOUT 终审结论）

- 窗口 2 唯一 SCOUT 任务是 T-039：NO_MATERIAL_CHANGE，不是对窗口 2 理论候选的原创性终审。
- **没有** SCOUT 终审声称 T-054–T-060 为原创。本报告明确：**原创性未评估，不得对外宣称原创。**

---

## 8. 失败路径与原因分析

- `dead_ends.json` 仍为 `[]`。没有一条理论任务因被打回超过 2 次而写入死路。
- Track 2 opus 审计 EMPTY ×2 后停止，未第三次调用。本地与 T-044 代码测试不能代替 REFEREE。
- g420 两次 SAT 黄金检验均 INCONCLUSIVE（内存）。低内存精确搜索未获运行授权。
- R-W 不能留在 F3，因此不能用它禁止 F3 中的 D0-桥。T-060 选择 (b)，尚未被 REFEREE 审完。
- 收缩范围（Lemma 2.1 / Corollary 2.2 一类论证）仍然 NOT CLOSED。
- n=60 / n=16 / n=24 三条搜索都因用户紧急收尾被 SIGTERM，没有终态求解结果。不得把中途黄金图数量或迭代数读成“快无解了”或“无解”。

---

## 9. 尚未解决的核心问题

1. 猜想本身：仍开放。无证明，无认证反例。
2. 一般图 n≥16、立方图 n≥30 的反例是否存在，本窗口没有新的已验证下界。
3. 立方二分 n=60 是否无反例：INCONCLUSIVE。
4. 一般 δ≥3 n=16 在 C4+SB 编码下是否无反例：INCONCLUSIVE；该编码无损性未锁定。
5. Exoo g420 是否为反例：INCONCLUSIVE。
6. F0 中 V-极小反例无 D0-桥（T-058/T-059）以及 F3 中带桥 V-极小反例的候选结构（T-060）均未锁定，T-060 还在等 T-061。
7. 收缩范围 NOT CLOSED。

---

## 10. 后续可执行研究建议与双资源消耗

建议（若以后再开窗口，且不把本报告写成定理）：

- 不要把本窗口任何候选编进求解器。不要把 ERROR / SIGTERM / RUNNING partial / INCONCLUSIVE 当成 UNSAT。
- 若继续 n=60 或 n=16，应从保留的黄金图与阻断子句做可复现续跑，并先独立审计编码。
- g420 在未通过 VERIFIER 且用户当面同意之前，不要跑 n=420 低内存或再提高 AS 的 SAT。
- T-061 若稍后落到磁盘，只做哈希核对与候选记录，不得锁定。
- GitHub：用户 t81u/t82u 要求按窗口 1 同一配置上传。窗口 1 仓库为 https://github.com/alexformylife-sudo/erdos-gyarfas-64 ，排除 `.env.secret` / venv / `__pycache__` / `_gold_graph_*.json`（只上传哈希清单）。**本次紧急收尾为节省额度，没有执行窗口 2 的 git 推送。** 资产仍在 `/workspace/erdos64_workspace/`。窗口 1 终稿未被覆盖。

双资源（截至 2026-11-29 19:09:51 CST）：

- 外脑 API：SUM estimated_usd **$16.06314**，32 行。无 `--emergency`。T-061 未产生新花费。
- 计算：三路已停。Track 1 包装墙钟约 19001.5 s；Track 2 partial 墙钟约 15655.071 s；Track 3 启发式自 14:37 CST 起至 19:07 CST SIGTERM。
- 心跳例程「HEARTBEAT_CYCLE 第二窗口心跳」已按用户停止新任务的要求暂停，避免再消耗 Grok 额度。

分类与花费的机器可读副本见 `checkpoints/w2_emergency_stop_20261129_1907/`。
