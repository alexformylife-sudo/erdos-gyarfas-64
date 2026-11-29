# Erdős–Gyárfás 猜想（Problem #64）通宵研究最终报告

- 状态：**Phase 4 定稿（仍为 CANDIDATE_RESULT）**。ORCH 于 2026-11-29 10:26:19 CST 切入 PHASE_4_WINDDOWN；已并入 T-037、T-020 自然结束分类、T-036，以及 T-035 REFEREE 终审（判决 OVERCLAIM_ONLY，未晋升、未锁定）。已按 T-035 回执改正 B-03（第 10 节第 2 条）、B-02（n≤15 / n≤28 归因）、B-04（第 3 节标题）；B-01（Markström「未找到」）已在 10:38 CST 草稿闭合。T-035 审查的是 10:26:19 CST 快照；本定稿在其后按回执 required_fix 只改报告措辞，**不是**第二次外脑审稿，也不得把候选结论写成已锁定定理。
- 窗口：2026-11-28 23:15 至 2026-11-29 11:30 CST。Phase 4 已由时间触发（10:20 CST）；外脑累计花费 **$5.1165**，未达 $85 花费触发线。
- 花费口径：以 api_cost_ledger.jsonl 最新 cumulative_usd 为准。2026-11-29 10:44 CST 核对为 **$5.1165**（14 行；最后一行：REFEREE T-035，claude-opus-5-5 high 流式，$2.69136，无 `--emergency`、无 `--no-stream`、无重试；此前累计 $2.4252）。软剩余约 $89.88（相对 $95 软上限）；相对 $100 总预算剩余约 $94.88。T-036 / T-037 未调用外脑。除已授权的 T-035 一次外，不再试 opus。
- 硬规则：TIMEOUT ≠ UNSAT；未锁定引理不得编进求解器；不得把 ACCEPT_WITH_CAVEATS 或经验观察写成已验证定理；无 P0 候选反例时不得宣布反例；不得打印或回显密钥。

---

## 1. 研究摘要

研究对象是 [Erdős Problem #64](https://www.erdosproblems.com/64)：任意有限无向简单图若 δ(G) ≥ 3，是否必然含有长度为 2^k（k ≥ 2，即 4, 8, 16, …）的简单圈。

截至 2026-11-29 10:45 CST（Phase 4 定稿；已并入 T-036 / T-037 / T-020 终态 / T-035）：

- **没有得到完整证明，也没有得到经黄金验证器认证的反例。** p0_candidate_counterexample = false。不得粉饰。
- 官方页在 T-022（06:19 CST）与 T-036（2026-11-29 10:31:08 CST）两次刷新中均仍显示问题开放（奖金 $1000，证明解说 0 篇，最后官方编辑 2026-04-10）；T-036 结论为 **NO_MATERIAL_CHANGE**。
- 理论侧得到若干候选结构条件与对 2026 预印本论证的补全，最高只到 ACCEPT_WITH_CAVEATS / CANDIDATE_RESULT，**均未写入** verified_results.theorems_and_lemmas，也未编进立方二分 n=60 搜索。T-033 将定理 2.3 在 q=2 之后“至少两个邻点”的残项候选关闭（有条件，未锁定）；定理 2.5 的三项 MAJOR 保留意见仍然成立。
- 计算侧：黄金验证器已独立复现。立方二分 n=60 的原任务 T-011 在 07:06 箱体刷新中被中断，已记为 TIMEOUT/INCONCLUSIVE，**绝不是 UNSAT**。续跑 T-020 于 07:12:09 CST 启动，在硬截止后继续运行，并于 2026-11-29 10:33:08 CST 自然结束。结果文件 status 与 solver_status 均为 TIMEOUT，treated_timeout_as_unsat=false，certified_candidate=null，墙钟 9001.1 秒；分类为 TIMEOUT/INCONCLUSIVE，**绝不是 UNSAT**，也不是下界。T-037 在结束前的只读快照（10:29:26 CST）曾记录仍在运行、黄金图 4088 张；结束时新黄金图 4195 张、累计阻断子句 12884 条（含预装 8689 条）。这些黄金图是被拒绝的 SAT 模型，不是反例。结果 sha256 2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12，已由无杀伤归档监视写入 natural_end_archive/。未启动第二个 n=60。
- T-012 Exoo g420 黄金检验同样在 07:06 刷新中被中断且未重启；至 10:20 仍无结果文件，按既定收场规则记为 INCONCLUSIVE，不得写成“已排除”，也不得写成反例。n=62 与 g450 均未启动。
- 已停止开辟新假设。T-035 REFEREE 终审已完成：回执 `inbox/ORCH_T-035_receipt.json`（sha256 `34035eb4f6046ddc4c1c91fe6dfe510d9d86a860fc668571c595406b0dc6adeb`），报告 `reports/R06_REF_T-035_phase4_final_audit.md`（sha256 `51939fa4fb7affb46a8cd15d33fb35bbda66681fc35c7db1b47efc5f15018bba`），ORCH 已独立核对比特。总判决 **OVERCLAIM_ONLY**，claim_level 仍为 CANDIDATE_RESULT；未晋升、未锁定、未写入 verified_results。opus 提出的 B-11（质疑 Carr arXiv:2605.22844v1）未被 REFEREE 采纳：登记表同时有 carr-4-7-2026（arXiv:2605.22844）与直径 2 论文 arXiv:2508.19302，本报告引用的是前者。

---

## 2. 已核实的最新文献

本节标题沿用交付清单第 2 项的固定名称。下列条目是 literature_registry 的 LOCKED_FROM_PRIMARY_TEXT / LOCKED_FROM_PRIMARY_METADATA，或明确标为预印本 / 未锁定的登记，**不是本团队独立复算或核验的定理**。

以 T-001 锁定（2026-11-28 23:26:46 CST）为准，T-022（2026-11-29 06:19 CST）与 T-036（2026-11-29 10:31:08 CST）两次刷新结论均为 **无实质新事实（NO_MATERIAL_CHANGE）**。ORCH 随后独立复检官方页、修订历史、论坛、已登记 arXiv 编号，以及按 lastUpdatedDate 排序的 Gyárfás 检索，结论一致。登记表未被 T-036 改写，内容戳 updated_utc 仍为 2026-11-28T15:26:46Z。T-026 只追加 Dowden，未改写已锁定条目。

**问题状态（官方，T-036 于 2026-11-29 10:31:08 CST 再核）**

- 入口：[https://www.erdosproblems.com/64](https://www.erdosproblems.com/64)，T-036 再核时仍开放，奖金显示 $1000，证明解说 0 篇，最后编辑 2026-04-10。页面推荐引用的访问日期为 2026-11-29。
- 修订历史仅有 2025-10-20 与 2026-04-10 两个快照（后者为排版性改动）。T-036 核对 HTML 大小与 T-022 一致，无 2026-11 新快照。
- 论坛可见的最新评论仍是 sallerk（2026-08-31）；其立方二分 n≤62 / 反例≥64 的说法为论坛主张，**未锁定**。T-036 核对论坛 HTML 大小与 T-022 一致，无新评论。

**已锁定或按一手文献登记的事实（不是本团队新定理）**

- 一般 δ≥3 图：Markström, *Congressus Numerantium* 171 (2004), §4，引用 Gordon Royle 的计算搜索，报告在少于 16 个顶点的相关图中未找到反例，故按该登记任何反例至少 16 阶（即 n≤15）。这是作者自报的无证书检索，`peer_reviewed: false`，审稿情况未独立确认，本团队未复核。LOCKED_FROM_PRIMARY_TEXT 只锁定“该文献如此陈述”。**不要锁定 17。**
- 立方图：同一篇 Markström §4 报告用 minibaum 生成并检查了少于 29 个顶点的全部立方图，未找到避开 {C4, C8, C16} 的反例；立方图只有偶数阶，故按该登记立方反例至少 30 阶（即通过 n≤28）。同样是作者自报、无证书、`peer_reviewed: false`，本团队未复核。
- Markström（数据页，LOCKED_FROM_PRIMARY_TEXT）：在 N≤52 的检索中**未找到**避开 {C4, C8, C16} 的 3-连通立方图，因而在该 3-连通限定下 f(4)≥54。这不是“每个阶≤52 的立方图都有某个 2^k-圈”的验证，也**并不把立方反例下界从 30 提高**，因为阶 32–52 的图仍可能有 C32。页面正文有一处写 “cubic graphs”，归档约定写 “3-connected cubic”，不得去掉 3-连通限定。无证书。Exoo 后来给出 78 顶点的例子。工作草稿曾误写为“存在避开”；已按 literature_registry 锁定文本改正，并与 T-036 的必改要求一致。
- Heckman–Krakovski, *Electron. J. Combin.* 20(2) (2013), #P7：[https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i2p7](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i2p7)。3-连通立方平面图有 2^k-圈。登记为 LOCKED_FROM_PRIMARY_METADATA（本通宵未逐页重做 discharging），**不得去掉 3-连通假设**，也不得使用 aixiv.261126.000002。
- Dowden, *J. Graph Theory* 83(3) (2016), 213–230，doi:10.1002/jgt.21991；arXiv:1512.04385。T-026 已保存 papers/dowden.pdf（sha256 1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf）。Theorem 2：对所有 n≥4，ex_P(n, C₄) ≤ 15/7 (n−2)。登记为 LOCKED_FROM_PRIMARY_TEXT。这是平面 C₄-free 边数上界，**不是平面 EG 猜想的证明**，也不是本团队定理。Wiley 正式出版 PDF 因 403 未取得。

**预印本 / 论坛 / 未锁定（不得当定理用）**

- Carr arXiv:2605.22844v1；Ducoffe–Dumitru arXiv:2609.28594v1（一般 / 二分 / 立方的计算边界与结构命题均为预印本主张）。
- Balaji、Tranquilli、Garcia、Culus 等 2026 预印本边界：PREPRINT_CLAIM。
- 两篇 2026 全文证明主张已撤回。
- aixiv.261126.000002：UNVERIFIED_AI_CLAIM，未锁定。
- arXiv:2611.30718（2026-11-23）是另一个边着色意义下的 Erdős–Gyárfás 问题，不是 δ≥3 的 2^k-圈猜想，未写入锁定条目（T-022）。

---

## 3. 已取得的已验证数学结论（verified_results 为空；本团队无锁定定理）

verified_results.theorems_and_lemmas 截至 2026-11-29 10:26:19 CST **仍为空**。本团队**没有**经 REFEREE 与 VERIFIER 共同晋升的锁定引理或定理。

以下只能作为候选或审稿状态，禁止写入“已验证数学结论”，也禁止编进求解器：

| 对象 | 状态 | 凭证 | 限制 |
|---|---|---|---|
| C1–C3 与弱 C4 | PASS_WITH_CAVEATS，未晋升 | T-003-RETRY / T-005 / T-005B | 不得把 C2 精细化、C4 等式、严格 >2/3 编进二分搜索 |
| Ducoffe–Dumitru Lemma 2.1 / Cor 2.2 及定理 2.3 核心 | 预印本 ACCEPT_WITH_CAVEATS，未锁定 | T-014–T-017 | 收缩论证对立方 / 二分限制极小反例不必可迁移 |
| 定理 2.3 在 q=2 之后 (d₁,d₂)=(2,2) 残项 | CANDIDATE_LEMMA，候选关闭，未锁定 | T-032 / T-033（ACCEPT_WITH_CAVEATS）；T-034 仅一致性通过 | 依赖 Cor 2.2 / Lemma 2.1 的收缩范围，以及 T-016/T-017 导入的 q=2；不得迁移到立方或二分限制极小反例 |
| 定理 2.5 省略证明的重构 | CANDIDATE_RESULT_RECONSTRUCTION | T-018 / T-019；独立 opus high：T-023；T-033 Part B 接受 MINOR 修补 | 三项 MAJOR 保留意见仍 LEFT_STANDING（重构、编码范围、不是锁定定理）；S8C 不可与 S8F 互换 |
| 平面候选 PC1 | CANDIDATE_LEMMA，未锁定 | T-027 / T-028 | T-024 的 S2 缺口已由二分法修补；这是经典 Euler 事实，不是本团队新定理 |
| 平面候选 PC2、PC3.P、PC4 | ACCEPT_WITH_CAVEATS，未锁定 | T-028；Dowden 已对 arXiv:1512.04385v1 一手核对 | 非锁定；PC4 不是新定理；PC2 只把 C1/C2 迁到 Model P |
| 平面候选 PC3.CP | HYPOTHESIS_PACKAGING_ACCEPTED | T-028 | 不得把 Corollary 2.2 用到 Model CP |

T-035 已对 10:26:19 CST 草稿做 Phase 4 学术终审，判决 OVERCLAIM_ONLY。上表各项仍不得把 ACCEPT_WITH_CAVEATS 晋升为 verified_results。定理 2.5 三项 MAJOR 保留意见（THM25-RECONSTRUCTION、THM25-SCOPE、NOT-A-LOCKED-THEOREM）仍 LEFT_STANDING。q=2 之后残项仅为有条件的候选关闭，并不单独闭合定理 2.3 的其余部分。

---

## 4. 完整证明或候选反例

**未获得完整证明，也未获得认证反例。** 截至 2026-11-29 10:26:19 CST p0_candidate_counterexample = false。不得把正在跑或已中断的 CEGAR 中间模型（_gold_graph_*.json）当作反例或科学图表：那些是被黄金验证器拒绝、并用于添加阻断子句的 SAT 模型。

T-020 在硬截止后仍继续产生此类被拒绝的模型，并于 10:33:08 CST 以 TIMEOUT 自然结束（终态 4195 张；T-037 结束前快照为 4088 张）。这只说明搜索在超时前枚举并排除了带 2^k-圈的立方二分图，**不构成** n=60 无反例的证明。

本节终稿保持本声明，不得粉饰。

---

## 5. 实验代码清单及云电脑实际执行结果

**代码与工具（2026-11-29 10:26:19 CST 由 ORCH 复核哈希；T-037 须独立再核）**

- 黄金验证器 verifiers/independent_eg_verifier.py，sha256 3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef
- code/gold_accept.py，sha256 a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5
- 编码器 code/cubic_bipartite_cegar.py，sha256 bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c
- tools/checkers/drat-trim，sha256 b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74

**已完成的经验性实验（不是定理，也不是 n=60 下界）**

- 黄金验证器自检与超时补丁已独立复现（T-002 / T-007；超时记 TIMEOUT，永不改写为 ERROR 或 UNSAT）。
- T-004 小型认证冒烟：PASS_SMOKE，不是下界。近例为带 C8 的立方二分模型，被黄金验证器拒绝。
- T-008 / T-010：证明日志与 CEGAR 累积 CNF+DRAT 导出路径在 n=6 上跑通；T-013 独立四次 drat-trim 均为 VERIFIED。n=6 的零模型是经验观察，不是提交下界。未验证的 DRAT 不是证书。
- T-020 / T-025：n=60 续跑脚手架与护栏通过（PASS 只覆盖脚手架，不是认证 UNSAT）。续跑预装从黄金图重建的 8689 条阻断子句。
- n=62 未启动。未开第二个并发 n=60。未启动 g450。

**终局或仍在跑的任务**

- T-011：立方二分 n=60 CEGAR，禁止 C4，sb_pin_n0，种子 0。在 2026-11-29 07:06 CST 箱体刷新中被杀死，无 n60_result.json。分类为 TIMEOUT/INCONCLUSIVE，**绝不是 UNSAT**，也不得据此提交“不存在反例”的下界。保留的黄金图用于 T-020 预装 8689 条阻断子句。
- T-020 续跑：2026-11-29 07:12:09 CST 启动，pids 11428/11450，墙钟 9000 秒，官方进程级截止 09:42:09 / 包装器 09:44:09，硬截止 10:00。T-037 只读快照（10:29:26 CST）时仍在运行、黄金图 4088 张、尚无结果文件。作业于 2026-11-29 10:33:08 CST 自然结束（pids 11428/11450/94717 已退出，ORCH 未发信号）。结果文件与包装器均记 solver_status=TIMEOUT，treated_timeout_as_unsat=false，certified_unsat=false；子进程 returncode=0，墙钟约 9001 秒，注释为全局墙钟预算在给出明确 SAT/UNSAT 之前耗尽。终态：新黄金图 4195 张留在 work/，blocking_clauses_added=12884（预装 8689）。结果 sha256 2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12，与 natural_end_archive/ 副本一致；包装器 sha256 de43b6a952406fa9cf7ae6058881a2131bc489ab60c2cc2ef8963d143b06dadd。分类：**TIMEOUT/INCONCLUSIVE**，永不记 UNSAT，也不得据此提交下界。未启动第二个 n=60 或 n=62。
- T-012：Exoo g420 黄金检验在刷新前仅记录启动（stdout：黄金验证器哈希核对通过，然后 START .../exoo_g420.json），随后进程被杀（历史 pid 769199，当前 已死亡），未重启，至 10:20 无结果文件（额外结果文件数 0）。按既定规则记 INCONCLUSIVE，不能写成“已排除”，也不能写成反例。刷新前已完成的对照：Markström n=24 含 C16；Exoo g78_correct 含 C32 与 C64；两者都不是反例。

---

## 6. 独立验证报告（VERIFIER 实测证据摘要）

- 黄金验证器与小型对照：已独立复现（T-002 / T-007）。自检通过不是引理 PASS。
- T-006：C1–C4 抽查仅为经验观察；S1 并非对所有 δ≥3 图成立（例如 K_{3,4}）。
- T-013（报告 reports/R03_VERIFIER_T-013_cegar_proof_export.md）：独立重跑 T-010 导出并四次 drat-trim 均 VERIFIED。不是提交下界。超时从未被改写为 UNSAT。
- T-025（2026-11-29 06:45 CST，reports/R06_VER_T-025_n60_resume.md）：对 T-020 续跑脚手架与护栏判决 PASS，claim_level=EMPIRICAL_OBSERVATION，不是 n=60 认证 UNSAT。
- T-029：T-027 自检一致性通过，仅经验观察，不是引理 PASS。
- T-031：箱体刷新后对 T-011/T-020 分类的一致性通过；T-011 记 TIMEOUT/INCONCLUSIVE。
- T-034（reports/R06_VER_T-034_t032_selftest.md，sha256 4ba679179b472ebcd0c3b7b7ad333a32fad38f7d93a34e47148cb73a5459970f）：T-032 自检一致性 PASS，仅经验观察，不能把定理 2.3 / 2.5 写入 verified_results。数学线审以 T-033 为准。
- T-037（reports/R06_VER_T-037_phase4_inventory.md，sha256 37a0d7df9c89e27bf95ea8a8d4d8e289cb5e8decc7eb42bdd4c73ff0657abc13；回执 sha256 232fbe29b23d475d1b8d65498e5d7393d1e1b7b18b3bc66c55a1cb9be8e5f6c7）：Phase 4 清单与分类审计 PASS，claim_level=EMPIRICAL_OBSERVATION，lemma_verdict=NONE，submitted_bound=False。四份工具哈希与信封及本草稿全部 MATCH。该任务在 10:29:26 CST 快照中确认 T-011=TIMEOUT/INCONCLUSIVE，T-012=INCONCLUSIVE，当时 T-020=STILL_RUNNING_NO_RESULT。其后 T-020 于 10:33:08 CST 自然结束，ORCH 根据结果文件将其记为 TIMEOUT/INCONCLUSIVE（不得写成 UNSAT 或下界）。Markström n=24 与 Exoo g78_correct 均为 REJECTED_HAS_POWER_OF_TWO_CYCLE，不是反例。本 PASS 不是引理通过，也不是 n=60 提交下界。

---

## 7. 研究成果的原创性评估（SCOUT 终审）

- T-036（reports/R06_SCOUT_T-036_originality.md，sha256 b18a50441196d3a5e5de7069cd98b6abb4cc89b50d3ac18bb307cca3adc9be0d；回执 sha256 6823a470d6fc75eed5270583de2fb18bf27d168d1f7c615fe823facba3ffa1c1；2026-11-29 10:31:08 CST）是 Phase 4 正式原创性终审。官方页、修订历史、论坛与已登记 arXiv 自 T-022 以来 **NO_MATERIAL_CHANGE**；猜想仍开放，奖金 $1000，证明解说 0 篇，最后官方编辑 2026-04-10。ORCH 独立复检：官方页 HTTP 200、奖金 $1000、证明解说 0、最后编辑 10 April 2026；历史仅有 2025-10-20 00:00:00 与 2026-04-10 07:13:03 两个快照（28804 字节）；论坛最新评论仍为 sallerk（06:10 on 31 Aug 2026，48601 字节）；已登记 arXiv 无新版本；Gyárfás 检索在 T-022 之后无新的 #64 正文；三个相关 GitHub 仓库自 T-022 起无新提交。登记表未被改写。
- T-026：补登记 Dowden 2016 一手文本，属于把已发表外部定理写入工作区，不是本团队原创定理。T-036 维持该判断。
- 今晚的 C1–C4、定理 2.3 残项补全、定理 2.5 重构、PC1–PC4 都不是新的锁定团队定理，须保持候选 / ACCEPT_WITH_CAVEATS。PC1 是经典 Euler 事实；Dowden Theorem 2 是 2016 已发表文献；Heckman–Krakovski 不得去掉 3-连通假设；不得使用 aixiv.261126.000002。预印本与论坛计算边界（含 sallerk n≤62）不得锁定。T-036 未授予任何 PROVISIONAL_NOVEL 锁定。
- 不得把论坛主张、预印本边界或未锁定候选写成“本团队已证”。§2 Markström N≤52 的“未找到”表述已与 T-001 锁定及 T-036 必改要求一致。
- 以上为 T-036 终审结论，不是待完成的占位声明。

---

## 8. 失败路径与原因分析

截至 2026-11-29 10:26:19 CST，dead_ends.json 仍为 []，没有被记入死路清单的已关闭轨道。应记录、但不是“证伪猜想”的路径包括：

- T-005 两次 claude-opus-5-5 调用出现 EMPTY_CONTENT / 代理失败，账本记 $0（来源侧计费未知）；其后一度暂停重试 opus。用户授权的 T-023 与 T-033 opus high 已成功。除已授权的 Phase 4 终审 T-035 外，不得再试 opus。
- T-003 初次外脑调用遭遇 HTTP 524，由 T-003-RETRY 取代。
- 2026-11-29 07:06 CST 共享箱体刷新：T-011 n=60、T-012 g420，以及相关监视进程被中途杀死；venv 缺失后按钉扎源重建（pysat 1.9.dev25）。T-011 无结果文件，记 TIMEOUT/INCONCLUSIVE，从未改写为 UNSAT。T-012 未重启。T-020 于 07:12:09 续跑启动。
- T-011 与 T-020 均以 TIMEOUT/INCONCLUSIVE 结束，不得记为“n=60 无反例”，也不得提交下界。
- T-021 PC1 S2 被 T-024 判为 GAP_REPAIRABLE，已由 T-027 / T-028 修补为候选引理（经典 Euler，非新定理），不是死路。
- 两篇外部 2026 全文证明主张此前已撤回，见文献登记，不是本团队失败。

---

## 9. 尚未解决的核心问题

- 猜想本身仍然开放：既无证明，也无认证反例。
- 立方二分 n=60（以及未授权的 n=62）是否存在反例，计算上尚未闭合：T-011 与 T-020 均为 TIMEOUT/INCONCLUSIVE，不是 UNSAT。
- 定理 2.5 的重构仍未锁定，三项 MAJOR 保留意见仍在；立方 / 二分限制搜索中的收缩范围问题仍在，Corollary 2.2 不得编进这些搜索。
- 平面情形：Heckman–Krakovski 覆盖 3-连通立方平面图；非 3-连通与非立方平面最小反例的候选条件（PC2 / PC3 / PC4）均未锁定。
- Exoo g420 黄金检验未完成（INCONCLUSIVE）；g450 未开始。

---

## 10. 后续可执行研究建议与资源消耗

**建议**

1. T-020 已以 TIMEOUT/INCONCLUSIVE 自然结束：结果文件、日志、4195 张黄金图与累计 12884 条阻断子句已保存在 work/ 与 natural_end_archive/。后续新窗口可续跑或做证明导出认证，但不得把本次 TIMEOUT 宣布为下界，也不得在本窗口启动第二个 n=60。
2. PC1–PC4 均为未锁定候选。本报告不建议把它们编进任何求解器，包括未来的平面限制搜索；是否使用须待将来的锁定审查另行决定。它们也不得编进立方二分 n=60。
3. T-012 g420 已按规则记 INCONCLUSIVE；g450 等未来新窗口再考虑，且不要与新的 n=60 续跑并行开黄金检验。
4. 不要把定理 2.5 或 Corollary 2.2 硬编码进限制搜索，除非将来有新的锁定审查。
5. 本窗口不再开辟新假设，也不启动第二个 n=60。T-036、T-037、T-020 终态与 T-035 终审已并入本定稿。用户另要求定稿后把成果整理上传到 GitHub；上传尚未执行（仍待仓库链接），且不得上传 `.env.secret`、venv 或密钥。

**双资源（2026-11-29 10:45 CST 快照，账本 14 行）**

- 外脑账本累计：**$5.1165** / $100（软上限 $95，软剩余约 $89.88；应急 $5 仅用于 P0 认证反例或已授权的 Phase 4 终审，且须 `--emergency`）。主要条目：T-003-RETRY gpt-6.2-sol high $0.24367；T-023 opus high $0.8324；T-032 gpt-6.2-sol high $0.19389；T-033 opus high $1.13194；T-035 opus high 流式 $2.69136（已授权，未使用 `--emergency`，未重试）；其余为连通性探测。失败的 T-005 两次调用记 $0，来源侧计费未知。
- Grok Bot：通宵编排与心跳（至本轮为 HB-056），以及云电脑检索、续跑与验证。Phase 4 不再开新研究轨道。
- 除已授权的 T-035 一次 claude-opus-5-5 high 外，禁止再试 opus，除非用户再次当面授权。

---

*本文件由 ORCH 在 2026-11-29 10:20 CST Phase 4 触发后改写；其后并入 T-037、T-020 终态（TIMEOUT/INCONCLUSIVE，不是 UNSAT，不是下界）、T-036。T-035 于 10:43:00 CST 出具 OVERCLAIM_ONLY；ORCH 于 2026-11-29 10:45:40 CST 独立核对比特后，按回执应用 B-02 / B-03 / B-04，并将花费更新为 $5.1165。B-01 已在 10:38 CST 草稿闭合。这不是第二次外脑审稿。不得把候选结论或本次 TIMEOUT 写成已证、已排除或下界。verified_results.theorems_and_lemmas 仍为空。无完整证明，无认证反例。*
