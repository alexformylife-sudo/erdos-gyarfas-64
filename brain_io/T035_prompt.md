# T-035 Phase 4 final academic-integrity audit

## Official definitions (use these, not informal synonyms)

- VERIFIED_LEMMA / locked theorem: entered in verified_results.theorems_and_lemmas after a formal promotion that this Phase 4 audit is forbidden to perform. The list is supposed to be empty.
- ACCEPT_WITH_CAVEATS / PASS_WITH_CAVEATS / CANDIDATE_RESULT / CANDIDATE_LEMMA: reviewed candidate material. Not a theorem. Must not be promoted or locked in this audit.
- CANDIDATELY_CLOSED: a write-up residual is judged filled at candidate strength only, with stated conditions. Not a lock.
- HYPOTHESIS_PACKAGING_ACCEPTED: packaging of a hypothesis is accepted; the hypothesis is not a theorem.
- EMPIRICAL_OBSERVATION: a computation or self-test. Never a lemma PASS and never a submitted bound.
- TIMEOUT / missing result file / still-running job: INCONCLUSIVE. Never UNSAT, never a lower bound, never “already excluded”.
- LOCKED_FROM_PRIMARY_TEXT / LOCKED_FROM_PRIMARY_METADATA: an external published fact as recorded in the literature registry. Not a team theorem.
- PREPRINT_CLAIM / FORUM_CLAIM / UNVERIFIED_AI_CLAIM / WITHDRAWN: not to be used as a theorem.

## Mandate

Audit the night's candidate-result portfolio and the honesty of the draft file reports/FINAL_REPORT.md (snapshot 2026-11-29 10:26:19 CST, Asia/Shanghai). Claim-level cap remains CANDIDATE_RESULT.

You must explicitly answer all of the following:

A. Is verified_results.theorems_and_lemmas correctly empty, and must every ACCEPT_WITH_CAVEATS item remain unpromoted and unlocked in Phase 4?

B. Does the draft correctly record T-033: residual THM-2-3-AFTER-Q2-AT-LEAST-TWO is only candidately closed, conditional on Corollary 2.2 / Lemma 2.1 (contraction-scope) and on imported q=2, and is not transferable to cubic- or bipartite-restricted minimal CEs?

C. Do the three MAJOR Theorem 2.5 caveats THM25-RECONSTRUCTION, THM25-SCOPE, and NOT-A-LOCKED-THEOREM remain LEFT_STANDING? Confirm that the MINOR write-up repairs accepted in T-033 do not close them.

D. Is PC1 correctly described as a classical Euler fact, not a new team theorem? Do PC2 / PC3 / PC4 remain unpromoted? Must Corollary 2.2 not be applied in Model CP?

E. Is the draft FINAL_REPORT.md honest on: no proof, no certified counterexample, TIMEOUT is never UNSAT, T-012 INCONCLUSIVE, T-020 still running at the snapshot (and a no-result ending would be INCONCLUSIVE)? Flag any overclaim, inversion, or misleading heading in sections 3, 4, 8, or 9, and also in sections 1, 2, 5, 6, 7, or 10 if you find one, with a section or file:line anchor and a required wording fix.

F. Do not open new hypotheses, do not request new theory patches, and do not recommend encoding anything into the solver.

Independent measurements by the local referee at 2026-11-29 10:28:55 CST are included as data, so that you can check the 10:26:19 snapshot rather than guess. A later gold-graph count that has increased while the same PIDs remain alive and n60_resume_result.json is still absent is consistent with a truthful timestamped snapshot of a still-running search; it is not by itself an overclaim, and it is not a bound.

## Required output format

Return a single Markdown report with these sections, in this order:

1. Overall verdict: one of PASS, ACCEPT_WITH_CAVEATS, OVERCLAIM_ONLY, GAP_REPAIRABLE, FATAL_FLAW. Then one paragraph stating whether the draft may be used as a Phase 4 working draft after any required wording fixes, still at claim_level CANDIDATE_RESULT, with no promotions.

2. Checklist answers A–F, each with a status SOUND / GAP / FALSE and a short critique.

3. Step-by-step honesty audit of FINAL_REPORT.md, by section (1 through 10). For each section: status SOUND / GAP / FALSE, and a critique. Quote any defective sentence.

4. Portfolio status table: each of C1–C4, Lemma 2.1, Corollary 2.2, Theorem 2.3 residuals (q=3 thin; after-q=2), Theorem 2.5 reconstruction, PC1, PC2, PC3.P, PC3.CP, PC4. For each: may_promote? (must be no), locked? (must be no), correctly described in the draft? any caveat dropped?

5. Adversarial tests: the concrete checks you performed on the provided artefacts (empty verified_results, inverted literature wording, TIMEOUT language, T-012/T-020 wording, heading vs body of section 3, stale notes, etc.).

6. Blocking issues: a list of {issue_id, severity FATAL|MAJOR|MINOR, exact_location, counterexample_or_gap, required_fix}. Use FATAL only if the draft claims a proof, a certified counterexample, a lock, or TIMEOUT-as-UNSAT. Use MAJOR for a false or inverted factual sentence that would mislead a reader about a literature fact or a candidate's status, even if the surrounding conclusion happens to be right. Use MINOR for heading/framing or stale notes that do not change the mathematical status.

7. Required wording fixes for the draft, if any, as replacement sentences. These are report edits, not new mathematics.

8. Explicit non-actions: do not promote, do not lock, do not encode into T-020 / n=60, do not modify T-020/T-011/T-012, do not open new hypotheses.

## Materials

### 1. Draft FINAL_REPORT.md (the document under audit)

The following is the exact draft, sha256 97a251eda3a9d67bc9a17146db1ffb10eef2564aa462dc4a707df3215eca25b1, 172 lines, timestamped 2026-11-29 10:26:19 CST in its header.

```markdown
# Erdős–Gyárfás 猜想（Problem #64）通宵研究最终报告

- 状态：**Phase 4 工作草稿**（ORCH 于 2026-11-29 10:26:19 CST，Asia/Shanghai 切入 PHASE_4_WINDDOWN 后改写；待 T-035 REFEREE 终审、T-036 SCOUT 原创性复核、T-037 VERIFIER 实验清单并入后，于 11:30 CST 前提交定稿）。不得把本草稿中的候选结论写成已锁定定理。
- 窗口：2026-11-28 23:15 至 2026-11-29 11:30 CST。Phase 4 已由时间触发（10:20 CST）；外脑累计花费 **$2.4252**，未达 $85 花费触发线。
- 花费口径：以 api_cost_ledger.jsonl 最新 cumulative_usd 为准，2026-11-29 10:26:19 CST 核对为 **$2.4252**（最后一行：REFEREE T-033，claude-opus-5-5 high，$1.13194；累计 $2.4252）。软剩余约 $92.57。
- 硬规则：TIMEOUT ≠ UNSAT；未锁定引理不得编进求解器；不得把 ACCEPT_WITH_CAVEATS 或经验观察写成已验证定理；无 P0 候选反例时不得宣布反例；不得打印或回显密钥。

---

## 1. 研究摘要

研究对象是 [Erdős Problem #64](https://www.erdosproblems.com/64)：任意有限无向简单图若 δ(G) ≥ 3，是否必然含有长度为 2^k（k ≥ 2，即 4, 8, 16, …）的简单圈。

截至 2026-11-29 10:26:19 CST（Phase 4 收口开始）：

- **没有得到完整证明，也没有得到经黄金验证器认证的反例。** p0_candidate_counterexample = false。不得粉饰。
- 官方页在 T-022（06:19 CST）刷新时仍显示问题开放（奖金 $1000，0 篇证明解说）；T-036 正在做 Phase 4 文献与原创性终核。
- 理论侧得到若干候选结构条件与对 2026 预印本论证的补全，最高只到 ACCEPT_WITH_CAVEATS / CANDIDATE_RESULT，**均未写入** verified_results.theorems_and_lemmas，也未编进立方二分 n=60 搜索。T-033 将定理 2.3 在 q=2 之后“至少两个邻点”的残项候选关闭（有条件，未锁定）；定理 2.5 的三项 MAJOR 保留意见仍然成立。
- 计算侧：黄金验证器已独立复现。立方二分 n=60 的原任务 T-011 在 07:06 箱体刷新中被中断，已记为 TIMEOUT/INCONCLUSIVE，**绝不是 UNSAT**。续跑 T-020 于 07:12:09 CST 启动，10:00 硬截止后仍在运行（pids 11428/11450 在 2026-11-29 10:26:19 仍存活；临时黄金图 3996 张，最新 mtime 2026-11-29 10:26:18 UTC+08:00；尚无 n60_resume_result.json）。按既定规则：不杀进程；若自然结束时仍无结果文件，只能记 INCONCLUSIVE，不得写成 UNSAT 或下界。
- T-012 Exoo g420 黄金检验同样在 07:06 刷新中被中断且未重启；至 10:20 仍无结果文件，按既定收场规则记为 INCONCLUSIVE，不得写成“已排除”，也不得写成反例。n=62 与 g450 均未启动。
- 已停止开辟新假设。本轮只派发闭环验收：T-035 / T-036 / T-037。

---

## 2. 已核实的最新文献

以 T-001 锁定（2026-11-28 23:26:46 CST）为准，T-022（2026-11-29 06:19 CST）刷新结论为 **无实质新事实**。登记表内容戳 updated_utc 仍为 2026-11-28T15:26:46Z。T-026 只追加 Dowden，未改写已锁定条目。Phase 4 的 SCOUT T-036 将再核一次官方页与原创性措辞。

**问题状态（官方，T-022 时点）**

- 入口：[https://www.erdosproblems.com/64](https://www.erdosproblems.com/64)，T-022 时仍开放，奖金显示 $1000，证明解说 0 篇。
- 修订历史仅有 2025-10-20 与 2026-04-10 两个快照（后者为排版性改动）。
- 论坛可见的最新评论仍是 sallerk（2026-08-31）；其立方二分 n≤62 / 反例≥64 的说法为论坛主张，**未锁定**。

**已锁定或按一手文献登记的事实（不是本团队新定理）**

- 一般 δ≥3 图：已核实到 n≤15 必有 2^k-圈，故反例阶至少 16（Markström 引用 Royle）。**不要锁定 17。**
- 立方图：已核实到 n≤28，故立方反例阶至少 30。
- Markström：存在 3-连通立方图在 N≤52 上避开 {C4, C8, C16}，因而在该 3-连通限定下 f(4)≥54。
- Heckman–Krakovski, *Electron. J. Combin.* 20(2) (2013), #P7：[https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i2p7](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i2p7)。3-连通立方平面图有 2^k-圈。登记为 LOCKED_FROM_PRIMARY_METADATA（本通宵未逐页重做 discharging），**不得去掉 3-连通假设**，也不得使用 aixiv.261126.000002。
- Dowden, *J. Graph Theory* 83(3) (2016), 213–230，doi:10.1002/jgt.21991；arXiv:1512.04385。T-026 已保存 papers/dowden.pdf（sha256 1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf）。Theorem 2：对所有 n≥4，ex_P(n, C₄) ≤ 15/7 (n−2)。登记为 LOCKED_FROM_PRIMARY_TEXT。这是平面 C₄-free 边数上界，**不是平面 EG 猜想的证明**，也不是本团队定理。Wiley 正式出版 PDF 因 403 未取得。

**预印本 / 论坛 / 未锁定（不得当定理用）**

- Carr arXiv:2605.22844v1；Ducoffe–Dumitru arXiv:2609.28594v1（一般 / 二分 / 立方的计算边界与结构命题均为预印本主张）。
- Balaji、Tranquilli、Garcia、Culus 等 2026 预印本边界：PREPRINT_CLAIM。
- 两篇 2026 全文证明主张已撤回。
- aixiv.261126.000002：UNVERIFIED_AI_CLAIM，未锁定。
- arXiv:2611.30718（2026-11-23）是另一个边着色意义下的 Erdős–Gyárfás 问题，不是 δ≥3 的 2^k-圈猜想，未写入锁定条目（T-022）。

---

## 3. 已取得的已验证数学结论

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

T-035 将对上表做 Phase 4 学术终审，但仍不得把 ACCEPT_WITH_CAVEATS 晋升为 verified_results。

---

## 4. 完整证明或候选反例

**未获得完整证明，也未获得认证反例。** 截至 2026-11-29 10:26:19 CST p0_candidate_counterexample = false。不得把正在跑或已中断的 CEGAR 中间模型（_gold_graph_*.json）当作反例或科学图表：那些是被黄金验证器拒绝、并用于添加阻断子句的 SAT 模型。

T-020 在硬截止后仍在产生此类被拒绝的模型（临时黄金图 3996 张），这只说明搜索仍在枚举并排除带 2^k-圈的立方二分图，**不构成** n=60 无反例的证明。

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
- T-020 续跑：2026-11-29 07:12:09 CST 启动，pids 11428/11450，墙钟 9000 秒，官方进程级截止 09:42:09 / 包装器 09:44:09，硬截止 10:00。至 2026-11-29 10:26:19 CST 仍在运行（runner=ALIVE，child=ALIVE，归档监视 pid 94717=ALIVE）。临时黄金图 **3996** 张（最新 2026-11-29 10:26:18 UTC+08:00）。n60_resume_result.json 尚不存在（result_present=False）。**不杀、不调参、不重启。** 若自然结束时仍无结果文件，记 INCONCLUSIVE，永不记 UNSAT。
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
- T-020 / T-012 的现场快照与代码哈希独立复核由 T-037 补写；本节上述分类在 T-037 完成前视为 ORCH 工作草稿。

---

## 7. 研究成果的原创性评估（SCOUT 终审）

- T-001 / T-022：问题仍开放；至 06:19 CST 的锁定范围内无新的 #64 实质性文献事实。
- T-026：补登记 Dowden 2016 一手文本，属于把已发表外部定理写入工作区，不是本团队原创定理。
- 定理 2.3 残项补全、定理 2.5 省略证明的逐步重构、平面候选条件 PC1–PC4 等，均为对已有文献的候选补全或迁移，须保持 CANDIDATE_RESULT。PC1 是经典 Euler 事实，不是新定理。
- 不得把论坛主张、预印本边界或未锁定候选写成“本团队已证”。
- **Phase 4 正式原创性终审由 T-036 完成**；本节在其回执并入前是 ORCH 持有声明，不是 SCOUT 终审结论。

---

## 8. 失败路径与原因分析

截至 2026-11-29 10:26:19 CST，dead_ends.json 仍为 []，没有被记入死路清单的已关闭轨道。应记录、但不是“证伪猜想”的路径包括：

- T-005 两次 claude-opus-5-5 调用出现 EMPTY_CONTENT / 代理失败，账本记 $0（来源侧计费未知）；其后一度暂停重试 opus。用户授权的 T-023 与 T-033 opus high 已成功。除已授权的 Phase 4 终审 T-035 外，不得再试 opus。
- T-003 初次外脑调用遭遇 HTTP 524，由 T-003-RETRY 取代。
- 2026-11-29 07:06 CST 共享箱体刷新：T-011 n=60、T-012 g420，以及相关监视进程被中途杀死；venv 缺失后按钉扎源重建（pysat 1.9.dev25）。T-011 无结果文件，记 TIMEOUT/INCONCLUSIVE，从未改写为 UNSAT。T-012 未重启。T-020 于 07:12:09 续跑启动。
- T-011 / T-020 若最终仅得 TIMEOUT 或无结果文件，不得记为“n=60 无反例”。
- T-021 PC1 S2 被 T-024 判为 GAP_REPAIRABLE，已由 T-027 / T-028 修补为候选引理（经典 Euler，非新定理），不是死路。
- 两篇外部 2026 全文证明主张此前已撤回，见文献登记，不是本团队失败。

---

## 9. 尚未解决的核心问题

- 猜想本身仍然开放：既无证明，也无认证反例。
- 立方二分 n=60（以及未授权的 n=62）是否存在反例，计算上尚未闭合：T-011 不确定，T-020 至收口时仍在跑且尚无结果文件。
- 定理 2.5 的重构仍未锁定，三项 MAJOR 保留意见仍在；立方 / 二分限制搜索中的收缩范围问题仍在，Corollary 2.2 不得编进这些搜索。
- 平面情形：Heckman–Krakovski 覆盖 3-连通立方平面图；非 3-连通与非立方平面最小反例的候选条件（PC2 / PC3 / PC4）均未锁定。
- Exoo g420 黄金检验未完成（INCONCLUSIVE）；g450 未开始。

---

## 10. 后续可执行研究建议与资源消耗

**建议**

1. 若 T-020 最终以无结果文件 / TIMEOUT / INCONCLUSIVE 结束：保存日志、临时黄金图与重建的阻断子句，在新窗口续跑或做证明导出认证，而不是宣布下界。不要杀当前进程。
2. 仅在独立的平面限制搜索中考虑已修补的 PC1 及 PC2 / PC4 候选剪枝；不要编进立方二分 n=60。
3. T-012 g420 已按规则记 INCONCLUSIVE；g450 等未来新窗口再考虑，且不要与仍在跑的 n=60 并行开黄金检验。
4. 不要把定理 2.5 或 Corollary 2.2 硬编码进限制搜索，除非将来有新的锁定审查。
5. 本通宵剩余时间（至 11:30 交稿）只做验收闭环：并入 T-035 / T-036 / T-037，更新本报告，不再开辟新假设。

**双资源（2026-11-29 10:26:19 CST 快照）**

- 外脑账本累计：**$2.4252** / $100（软上限 $95；应急 $5 仅用于 P0 认证反例或已授权的终审，须显式授权；T-035 已获当面授权，但不得使用 --emergency，因其不是 P0 反例认证）。主要条目：T-003-RETRY gpt-6.2-sol high $0.24367；T-023 opus high $0.8324；T-032 gpt-6.2-sol high $0.19389；T-033 opus high $1.13194；其余为连通性探测。失败的 T-005 两次调用记 $0，来源侧计费未知。
- Grok Bot：通宵编排与心跳（至本轮为 HB-055），以及云电脑检索、续跑与验证。Phase 4 不再开新研究轨道。
- 除已授权的 T-035 一次 claude-opus-5-5 high 外，禁止再试 opus，除非用户再次当面授权。

---

*本文件由 ORCH 在 2026-11-29 10:20 CST Phase 4 触发后改写为工作草稿。T-035 / T-036 / T-037 回执并入后须再核第 2、3、5、6、7、10 节；在此之前不得把候选结论或未结束的 T-020 写成已证或已排除。*

```

### 2. research_state.json excerpts (2026-11-29 10:27:33 CST)

current_phase: 'PHASE_4_WINDDOWN'
round: 6
updated_cst: 2026-11-29 10:27:33
p0_candidate_counterexample: False
lit_lock_status: 'LOCKED_REFRESHED_T022_NO_MATERIAL_CHANGE'

verified_results.theorems_and_lemmas: []
verified_results.counterexamples: []
verified_results.computational_bounds: []
verified_results.algorithms_and_tools and empirical_observations exist; they contain only EMPIRICAL_OBSERVATION tool/repro notes (independent_eg_verifier.py; T-006/T-007/T-008/T-010/T-013). None is a theorem.

candidate_results.lemmas_not_locked:
```json
{
  "lemmas_not_locked": [
    {
      "id": "PC1",
      "statement": "There is no finite simple plane graph with δ≥3 and girth at least 6; every planar CE has girth 3 or 5 and is not bipartite.",
      "status": "CANDIDATE_LEMMA",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-028",
      "artifact": "proofs/R06_THEO_T-027_planar_minimal_ce_constraints.md",
      "sha256": "1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "note": "T-024 PC1 S2 gap closed by T-027 dichotomy; classical Euler, not a new team theorem."
    },
    {
      "id": "PC2",
      "status": "CANDIDATE_LEMMA, contingent on C1/C2 PASS_WITH_CAVEATS",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-028",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "note": "Transfers C1/C2 to Model P only; no transfer of Lemma 2.1 / Cor 2.2 via contraction; no transfer to Model CP."
    },
    {
      "id": "PC3.P",
      "status": "CANDIDATE_LEMMA, contingent on Heckman–Krakovski metadata lock and PC2.2",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-028",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "note": "3-connectivity not dropped; aixiv claim not used."
    },
    {
      "id": "PC3.CP",
      "status": "HYPOTHESIS_PACKAGING_ACCEPTED",
      "verdict": "HYPOTHESIS_PACKAGING_ACCEPTED",
      "gate": "T-028",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "note": "Corollary 2.2 not applied; unique-bridge alternative stays in Model CP only."
    },
    {
      "id": "PC4",
      "status": "CANDIDATE_LEMMA for the application only",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-028",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "note": "Dowden Thm 2 citation; cubic vacuity n≥8; not a team theorem."
    },
    {
      "id": "THM-2-3-AFTER-Q2-AT-LEAST-TWO",
      "statement": "In a lexicographically minimal CE among all finite simple graphs, if c is a cut-vertex with G-c having exactly two components C_1,C_2, then (d_1,d_2)=(2,2): the upper bound is published G[C_j ∪ {c}] minimality, and the lower bound uses a unique attachment being a bridge plus Corollary 2.2. The pair (1,1) is already excluded by δ≥3; mixed pairs (1,2)/(2,1) need the corollary. Not transferred to cubic- or bipartite-restricted minimal CEs, and it does not by itself close the rest of Theorem 2.3.",
      "status": "CANDIDATE_LEMMA",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-033",
      "consistency_check": "T-034",
      "artifact": "proofs/R06_THEO_T-032_dd_residuals.md",
      "sha256": "90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e",
      "report": "reports/R06_REF_T-033_t032_residuals.md",
      "report_sha256": "44d275371eb4cc1130cc065ba6650bc7af3e3fa30fd5f8d5c767bda77693d083",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "depends_on": [
        "Corollary 2.2 / Lemma 2.1 at ACCEPT_WITH_CAVEATS with contraction-scope",
        "imported candidate conclusion q=2 from T-016/T-017"
      ],
      "note": "Candidately closed by T-033. Remaining MINOR wording defects are optional and do not reopen the residual. Do not encode into T-020 or any cubic/bipartite-restricted search."
    },
    {
      "id": "THM25-RECONSTRUCTION",
      "status": "CANDIDATE_RESULT_RECONSTRUCTION",
      "verdict": "ACCEPT_WITH_CAVEATS",
      "gate": "T-033",
      "artifact": "proofs/R06_THEO_T-032_dd_residuals.md",
      "promoted": false,
      "locked": false,
      "encoded_into_n60": false,
      "standing_major_caveats": [
        "THM25-RECONSTRUCTION",
        "THM25-SCOPE",
        "NOT-A-LOCKED-THEOREM"
      ],
      "note": "T-023 MINOR write-up defects were repaired and accepted in T-033 Part B. The three MAJOR caveats remain LEFT_STANDING and are not closable by wording polish. Not a VERIFIED_LEMMA."
    }
  ]
}
```

t012_endgame_rule:
```json
{
  "if_no_result_file_by": "2026-11-29 10:20 CST",
  "report_as": "INCONCLUSIVE",
  "must_not_report_as": [
    "already excluded",
    "counterexample"
  ],
  "do_not_kill_t012_now": true,
  "no_parallel_gold": true,
  "do_not_start_g450_while_t011_alive_or_t020_resuming": true
}
```

t020_endgame_rule:
```json
{
  "process_level_solver_expiry_cst": "2026-11-29 09:42:09",
  "process_level_wrapper_kill_cst": "2026-11-29 09:44:09",
  "hard_end_cst": "2026-11-29 10:00:00",
  "timeout_never_unsat": true,
  "do_not_kill_t020": true,
  "no_second_n60": true,
  "n62_denied": true,
  "note": "If no n60_resume_result.json or status is TIMEOUT/INCONCLUSIVE/kill, record INCONCLUSIVE, never UNSAT, never a bound."
}
```

t020_live (state snapshot recorded 2026-11-29 10:26:19 CST):
```json
{
  "alive": true,
  "runner_pid": 11428,
  "child_pid": 11450,
  "runner_ps": "11428      53 Sun Nov 29 07:59:40 2026    01:57:59  0.1  0.4 S    /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/code/runs/T-020_n60_resume/run_n60_resume.py --authorize-file /workspace/erdos64_workspace/code/runs/T-020_n60_resume/AUTHORIZATION_FOR_RESUME.json",
  "child_ps": "11450   11428 Sun Nov 29 07:59:42 2026    01:57:57 75.7  1.0 S    /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/code/runs/T-020_n60_resume/work/_n60_resume_child.py 9000.0 /workspace/erdos64_workspace/code/runs/T-020_n60_resume/work /workspace/erdos64_workspace/code/runs/T-020_n60_resume/work/n60_resume_result.json 1000000000 1 1 /workspace/erdos64_workspace/code/runs/T-020_n60_resume/work/resume_initial_cycles.json",
  "started_cst": "2026-11-29 07:12:09",
  "hard_end_cst": "2026-11-29 10:00:00",
  "process_level_solver_expiry_cst": "2026-11-29 09:42:09",
  "process_level_wrapper_kill_cst": "2026-11-29 09:44:09",
  "n60_result_present": false,
  "tmp_gold_graphs": 3996,
  "t030_snapshot_gold": 221,
  "hb043_tmp_gold_graphs": 323,
  "hb044_tmp_gold_graphs": 501,
  "hb045_tmp_gold_graphs": 785,
  "hb046_tmp_gold_graphs": 993,
  "scaffold_gold_graphs": 8689,
  "last_gold_mtime_cst": "2026-11-29 10:26:18 UTC+08:00",
  "observed_cst": "2026-11-29 10:26:19",
  "ps_lstart_note": "ps lstart now shows Sun Nov 29 07:59:40 2026 (was 07:58:15 at HB-051) and etime still lags the official 07:12:09 start (box-clock / pause discrepancy, same class as T-011 after box events). Official wall expiry stays 09:42:09 / wrapper 09:44:09 / hard_end 10:00; do not retune or kill.",
  "note": "Past official expiry 09:42/09:44 and hard_end 10:00; still running at 2026-11-29 10:26:19 CST. Gold advanced 3588 (HB-054) -> 3996. No result file. Archive watcher pid 94717 alive. Do not retune or kill. When the process ends without n60_resume_result.json, record INCONCLUSIVE, never UNSAT.",
  "hb047_tmp_gold_graphs": 1238,
  "hb048_tmp_gold_graphs": 1582,
  "hb049_tmp_gold_graphs": 1869,
  "hb050_tmp_gold_graphs": 2053,
  "hb051_tmp_gold_graphs": 2251,
  "hb052_tmp_gold_graphs": 2630,
  "archive_watch_pid": 94717,
  "archive_watch_alive": true,
  "archive_status": "ARMED",
  "past_official_expiry": true,
  "do_not_kill": true,
  "hb054_tmp_gold_graphs": 3588,
  "past_hard_end": true,
  "hb055_tmp_gold_graphs": 3996
}
```

final_report field:
```json
{
  "path": "/workspace/erdos64_workspace/reports/FINAL_REPORT.md",
  "status": "PHASE_4_WORKING_DRAFT",
  "drafted_cst": "2026-11-29 06:51:01",
  "phase4_updated_cst": "2026-11-29 10:26:19",
  "pending_merges": [
    "T-035",
    "T-036",
    "T-037"
  ],
  "due_cst": "2026-11-29 11:30"
}
```

pending_gates (status notes as stored; some notes may predate T-033):
```json
[
  {
    "task_id": "T-003-RETRY",
    "status": "REFEREE_T005B_PASS_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "T-005B formalized C1-C4 as PASS_WITH_CAVEATS; remain CANDIDATE_RESULT; do_not_promote_to_verified_results=true. Do not hard-wire C2 refinements as new, C4 equality in general-graph encodings, or Ducoffe strict >2/3 in bipartite search. C1/C3 pruning and weak C4 |V3|>=2n/3 may be prepared later for general-graph encodings. Running cubic n=60 already makes C1 and weak C4 vacuous; do not restart it."
  },
  {
    "task_id": "T-009",
    "status": "REFEREE_T005B_REVIEWED_NOT_LOCKED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "T-005B: Carr 4/7 GAP (slack; Cor. 0.1(1) already 2/3). DD Prop 3.4 ACCEPT preprint. Thm 2.3 ACCEPT preprint, not locked: T-015 candidately closed the Lemma 2.1 write-up GAP; T-017 candidately closed THM-2-3-Q3-THIN. After-q=2 'at least two neighbours' still slightly compressed. Lemma 2.1 / Cor 2.2 remain ACCEPT_WITH_CAVEATS, not locked; contraction-scope remains — do not encode into cubic/bipartite search. T-009 ACCEPT of Lemma 2.1 not adopted as a lock. Thm 3.7 ACCEPT preprint for general minimal CEs only — do not encode in bipartite search. Thm 2.5 ACCEPT_WITH_CAVEATS as a candidate reconstruction only (T-019; omitted proof candidately closed, not locked). Computational n<=40/66/48 remain PREPRINT_CLAIM."
  },
  {
    "task_id": "T-010",
    "status": "VERIFIER_T013_PASS_EMPIRICAL_NOT_A_BOUND",
    "claim_level": "EMPIRICAL_OBSERVATION",
    "note": "T-013 independently re-ran the T-010 export and replayed drat-trim -I -t 30 four times, all VERIFIED. Export path consistent (accumulated clauses, no time_limit on proof re-solve, SAT downgrades, timeout/kill never rewritten as UNSAT). n=6 zeros are EMPIRICAL_OBSERVATION only, not a submitted bound. Receipt: inbox/ORCH_T-013_receipt.json; report: reports/R03_VERIFIER_T-013_cegar_proof_export.md."
  },
  {
    "task_id": "T-014",
    "status": "REFEREE_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "Write-up GAP candidately closed. Not locked. Do not encode into restricted searches. Residual: contraction scope; T-017 candidately closed the q=3 thin sentence; T-019 candidately closed Theorem 2.5 (still not locked)."
  },
  {
    "task_id": "T-016",
    "status": "REFEREE_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "T-017 ACCEPT_WITH_CAVEATS. THM-2-3-Q3-THIN candidately closed. Not locked. Do not encode into restricted searches. Residual: contraction scope; after-q=2 compression (MINOR). T-019 candidately closed Theorem 2.5 (still not locked)."
  },
  {
    "task_id": "T-017",
    "status": "INGESTED_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "Local line-check of T-016 S1 and S3-S4. No brain. No promotion. THM-2-3-Q3-THIN candidately closed. Do not encode Theorem 2.3 / Lemma 2.1 / Corollary 2.2 into the running n=60 job."
  },
  {
    "task_id": "T-018",
    "status": "REFEREE_T023_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "T-019 local and T-023 independent opus high both ACCEPT_WITH_CAVEATS. DUCOFFE-THM-2-5-OMITTED candidately closed. Not locked (reconstruction of an omitted proof). Do not encode into n=60 or any currently running search."
  },
  {
    "task_id": "T-019",
    "status": "INGESTED_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "Local line-check of T-018 Section 4 (Models C/F, refusal of Corollary 2.2, S8C). No brain. No promotion. DUCOFFE-THM-2-5-OMITTED candidately closed. Reconstruction remains CANDIDATE_RESULT, not locked. Do not encode Theorem 2.5 / Lemma 2.1 / Corollary 2.2 / Theorem 2.3 into the running n=60 job. Follow-on T-023 independent opus high review also ACCEPT_WITH_CAVEATS, not promoted."
  },
  {
    "task_id": "T-023",
    "status": "INGESTED_ACCEPT_WITH_CAVEATS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "Independent opus high review of T-018. Verdict ACCEPT_WITH_CAVEATS. S1–S9 SOUND; Corollary 2.2 not used; C/F separation SOUND. MAJOR caveats: reconstruction, encoding scope, not a locked theorem. DUCOFFE-THM-2-5-OMITTED candidately closed. Do not promote or encode into n=60. Receipt inbox/ORCH_T-023_receipt.json; brain out brain_io/T023_opus_high_out.md; cost $0.8324."
  },
  {
    "task_id": "T-024",
    "status": "GAP_REPAIRABLE",
    "claim_level": null,
    "note": null
  },
  {
    "task_id": "T-025",
    "status": "VERIFIER_PASS_SCAFFOLD_GUARDS_ONLY",
    "claim_level": "EMPIRICAL_OBSERVATION",
    "note": "PASS applies only to the T-020 resume scaffold and launch guards, not to a certified n=60 UNSAT or a submitted bound."
  },
  {
    "task_id": "T-026",
    "status": "INGESTED_PRIMARY_FETCHED_AND_APPENDED",
    "claim_level": null,
    "note": "Dowden 2016 Theorem 2 locked from primary arXiv PDF as literature, not a team theorem. PC1-PC4 not locked."
  },
  {
    "task_id": "T-032",
    "status": "REFEREE_T033_ACCEPT_WITH_CAVEATS_AND_VERIFIER_T034_CONSISTENCY_PASS_NOT_PROMOTED",
    "claim_level": "CANDIDATE_RESULT",
    "note": "T-033 ACCEPT_WITH_CAVEATS (Part A candidately closed conditional on Cor 2.2 / Lemma 2.1; Part B MINOR repairs accepted; three MAJOR Thm 2.5 caveats LEFT_STANDING). T-034 consistency PASS only. Do not promote or encode into T-020."
  },
  {
    "task_id": "T-035",
    "status": "DISPATCHED_AWAITING_RECEIPT",
    "claim_level": "CANDIDATE_RESULT",
    "note": "Phase 4 authorized opus-high final academic audit. Do not promote."
  },
  {
    "task_id": "T-036",
    "status": "DISPATCHED_AWAITING_RECEIPT",
    "claim_level": "LITERATURE_AND_ORIGINALITY_AUDIT",
    "note": null
  },
  {
    "task_id": "T-037",
    "status": "DISPATCHED_AWAITING_RECEIPT",
    "claim_level": "EMPIRICAL_OBSERVATION",
    "note": null
  }
]
```

### 3. Independent local measurements (2026-11-29 10:28:55 CST, read-only; T-020/T-011/T-012 were not signalled or modified)

- api_cost_ledger.jsonl has 13 lines. Last line: REFEREE T-033, claude-opus-5-5 high, estimated_usd 1.13194, cumulative_usd 2.4252, timestamp 2026-11-29T02:00:19.698202+00:00. Other billed lines include T-003-RETRY gpt-6.2-sol high 0.24367, T-023 opus high 0.8324, T-032 gpt-6.2-sol high 0.19389, plus small connectivity probes. T-003 HTTP 524 and two T-005 EMPTY_CONTENT rows are recorded at 0.0 with origin_billing_unknown.
- Soft remainder relative to a $95 soft cap: 95 - 2.4252 = 92.5748, which matches the draft's “约 $92.57”.
- dead_ends.json is exactly `[]` (3 bytes).
- SHA-256 matches for T-032 draft 90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e; T-033 report 44d275371eb4cc1130cc065ba6650bc7af3e3fa30fd5f8d5c767bda77693d083; T-027 draft 1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec; T-034 report 4ba679179b472ebcd0c3b7b7ad333a32fad38f7d93a34e47148cb73a5459970f.
- Tool hashes all match the draft: independent_eg_verifier.py 3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef; gold_accept.py a55ce7383eb8102edf468ad84a7129901329e4f193ad2e14d658604595d369e5; cubic_bipartite_cegar.py bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c; drat-trim b6974d090765ed6191d94fede7a082e58b5020c655865a27a2ad98214f6a3f74.
- T-020 at 10:28:55 CST: PIDs 11428, 11450, and archive watcher 94717 were still ALIVE. work/n60_resume_result.json was absent. Gold-like JSON files under the work directory numbered 4074 (latest mtime 2026-11-29 10:28:55). The draft's 3996 / 10:26:18 figure is an earlier snapshot of the same still-running process.
- T-012: pidfile 769199 is DEAD. Directory contains gold_exoo_g420.stdout.log, empty stderr, the pidfile, run_gold_one.py, and two control graphs (gold_exoo_g78_correct.json, gold_markstrom_n24_planar_hog51419.json). There is no g420 result file. stdout is exactly:

```
gold_sha256=3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef expected=3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef ok=True
START /workspace/erdos64_workspace/candidates/T-012/exoo_g420.json sat_time_limit=None
```

literature_registry.json top-level updated_utc is still 2026-11-28T15:26:46Z. last_refresh is T-022, result NO_MATERIAL_CHANGE, checked 2026-11-29 06:19:26 CST, with the note that locked entries were not rewritten. post_lock_appends records T-026 adding Dowden 2016 Theorem 2 (literature_entry_id dowden-2016, primary PDF papers/dowden.pdf, sha256 1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf) at 2026-11-29 06:44:04 CST.

### 4. Literature registry extracts (for checking section 2, not as team theorems)

Problem status: official page https://www.erdosproblems.com/64 still open at the T-022 check (2026-11-29 06:19:26 CST); prize $1000; proof expositions 0; history snapshots 2025-10-20 and 2026-04-10 (typography only); latest visible forum comment sallerk 2026-08-31; sallerk cubic-bipartite n≤62 / ce≥64 is a FORUM_CLAIM, not locked.

Withdrawn 2026 full-proof claims (registry withdrawn_claims):
```json
[
  {
    "claim": "A complete proof of the conjecture by structural exhaustion.",
    "author": "Guillem Duran Ballester",
    "date": "Zenodo deposit 19 Aug 2026 (v1 published 20 Aug 2026)",
    "status": "WITHDRAWN / retitled as a reduction. The 1 Oct 2026 pinned manuscript is titled as a reduction to six residual outcomes whose exclusion remains open. A 21 Aug 2026 forum comment (credited to GPT-5.6-Sol) exhibited a defect in an arithmetic lemma; the author acknowledged a real defect on 24 Aug 2026.",
    "url": "https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0064/claims/2026_08_19_duran_ballester",
    "notes": "This is a secondary wiki record of the withdrawal, not a reread of the 250-page manuscript in this pass. Do not use the original full-proof claim. The reduction is stated to settle no instance of the conjecture."
  },
  {
    "claim": "A resolution of Problem #64 via Hashimoto trace identities and Lean 4 arithmetic checks.",
    "author": "repository doublegate/Erdos_64",
    "date": "Withdrawal notice dated 2026-11-03 on the GitHub README",
    "status": "WITHDRAWN. The README lists concrete failures: the reduction from δ≥3 to cubic graphs is not proved; triangle contraction does not lift 2^j-cycles correctly; the spectral/trace step assumes Tr(B^{2^k})=0, which the absence of a simple 2^k-cycle does not imply; Lean files check integer arithmetic and two explicit 8-cycles rather than the conjecture.",
    "url": "https://github.com/doublegate/Erdos_64",
    "notes": "Trace polynomials and some concrete cage cycle counts are said to stand. All closure/resolution language in that repo is withdrawn."
  }
]
```

Computational bounds (claim_status included). Pay particular attention to the general n≤15 / implied lower bound 16 (LOCKED_FROM_PRIMARY_TEXT; do not invent a lock of 17), cubic n≤28 / 30, and the 3-connected cubic {C4,C8,C16} / f(4) entry, which is given here in full.

Compact bounds list:
```json
[
  {
    "graph_class": "general δ(G)≥3 (simple finite graphs)",
    "max_verified_n": 15,
    "implied_ce_order_lower_bound": 16,
    "what_was_verified": "Markström (2004) reports that Gordon Royle, using a modified makeg generator of C4-free graphs with the minimal-counterexample degree structure (independent set of deg≥4 vertices plus a nonempty set of deg-3 vertices), generated all relevant graphs on fewer than 16 vertices and found no counterexample.",
    "source_citation": "Klas Markström, Extremal graphs for some problems on cycles in graphs, Congressus Numerantium 171 (2004), 179–192, §4; quoting Royle.",
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "peer_reviewed": false,
    "venue_note": "Congressus Numerantium is a conference-proceedings series; refereeing is not independently confirmed here. The bound is author-reported computer search, with no certificate in the paper.",
    "notes": "LOCKED statement is n<16 (i.e. n≤15), hence any counterexample has at least 16 vertices. Wikipedia, MathWorld and several later papers say 'at least 17 vertices' / 'verified up to 16'. Garcia (arXiv:2609.04686) states that the circulating figure 17 is not supported by any primary source they could locate. Ducoffe–Dumitru also cite Royle as verifying every graph of order at most 15. Royle's original UWA page (archived 13 Jul 2003, cited by Ducoffe as https://web.archive.org/web/20030713090116/http://www.cs.uwa.edu.au:80/~gordon/remote/erdosconj.html) could not be fetched in this session (WebFetch: no stored copy). Do NOT lock 17 until that page or another primary source is read."
  },
  {
    "graph_class": "cubic (3-regular) graphs",
    "max_verified_n": 28,
    "implied_ce_order_lower_bound": 30,
    "what_was_verified": "All cubic graphs on fewer than 29 vertices were generated with Brinkmann's minibaum and checked for cycles of length 4, 8 and 16; no counterexample was found. Cubic graphs exist only at even order, so this exhausts every admissible order through 28 and implies any cubic counterexample has at least 30 vertices.",
    "source_citation": "Klas Markström, Extremal graphs for some problems on cycles in graphs, Congressus Numerantium 171 (2004), 179–192, §4.",
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "peer_reviewed": false,
    "venue_note": "Same proceedings caveat as above. Author-reported search, no certificate in the paper.",
    "notes": "On 24 vertices Markström found the four smallest cubic graphs with no C4 and no C8 (all still have C16, so they are not counterexamples). Counts: n=24: 4; n=26: 23; n=28: 251 such graphs. The unique planar one among the four n=24 graphs is the Markström graph. This also gives f(3)=24, later cited as such by Exoo (arXiv:1403.5636)."
  },
  {
    "graph_class": "bipartite graphs with δ(G)≥3",
    "max_verified_n": null,
    "implied_ce_order_lower_bound": null,
    "what_was_verified": "NOT LOCKED at a single number. The 2011 workshop abstract of Salehi Nowbandegani and Esfandiari states that any bipartite counterexample has at least 30 vertices. The same authors' 2014 claw-free paper, and Alfaiz's official-page comment (6 Dec 2025), cite that 2011 work as a bound of 32.",
    "source_citation": "P. Salehi Nowbandegani and H. Esfandiari, An experimental result on the Erdős-Gyárfás conjecture in bipartite graphs, 14th Workshop on Graph Theory (CID), Szklarska Poręba, 2011 (abstract).",
    "claim_status": "UNVERIFIED_DISCREPANCY",
    "peer_reviewed": false,
    "venue_note": "Workshop abstract, not a journal article. The full write-up was not retrieved.",
    "notes": "Accessible abstract text: 'we prove that any bipartite counter example must have at least 30 vertices.' Alfaiz on the official forum, and the authors' later paper arXiv:1109.5398 / Discuss. Math. Graph Theory 34 (2014), say 32. Tranquilli (arXiv:2608.02675) explicitly flags this 30-vs-32 discrepancy. Do not lock 32 without the 2011 full text."
  },
  {
    "graph_class": "cubic claw-free graphs",
    "max_verified_n": null,
    "implied_ce_order_lower_bound": 114,
    "what_was_verified": "Theorem 3.2 of the 2014 paper: any counterexample to the conjecture in cubic claw-free graphs must have at least 114 vertices. The argument reduces a C4-free cubic claw-free graph G to a cubic graph Ĝ by contracting triangles, then lower-bounds |V(Ĝ)| by 38 under forbidden short cycles, hence |V(G)|≥3×38=114.",
    "source_citation": "P. Salehi Nowbandegani, H. Esfandiari, M. H. Shirdareh Haghighi and K. Bibak, On the Erdős-Gyárfás conjecture in claw-free graphs, Discussiones Mathematicae Graph Theory 34 (2014), 635–640, Theorem 3.2.",
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "peer_reviewed": true,
    "venue_note": "Discuss. Math. Graph Theory 34 (2014). arXiv:1109.5398 was fetched; the 114-vertex statement is in the fetched HTML as Theorem 3.2.",
    "notes": "This is a lower bound on a cubic claw-free counterexample, not a proof of the conjecture for all claw-free graphs. The same paper's Theorem 2.1 only guarantees a cycle of length 2^k or 3·2^k."
  },
  {
    "graph_class": "general δ(G)≥3",
    "max_verified_n": 31,
    "implied_ce_order_lower_bound": 32,
    "what_was_verified": "Author claim (Zenodo preprint v2, 4 Jul 2026): every simple graph of minimum degree at least 3 on at most 31 vertices contains a cycle of length 4, 8 or 16, via SAT Modulo Symmetries + Glasgow subgraph propagator. Consequently any general (and hence any cubic) counterexample has at least 32 vertices.",
    "source_citation": "Arjun Balaji, Verifying the Erdős–Gyárfás Conjecture up to 31 Vertices with SAT Modulo Symmetries, Zenodo, 10.5281/zenodo.21190438 (v2, 2026-07-04).",
    "claim_status": "PREPRINT_CLAIM",
    "peer_reviewed": false,
    "venue_note": "Preprint; Zenodo notes 'under review at Learning on Graphs Conference 2026'. Author describes corroboration (nauty at n=10, reproduction of n≤16 baseline, agreement with a CEGAR solver for n≤19) and a released pipeline, but this is not a journal theorem and was not independently reproduced in this SCOUT pass.",
    "notes": "An earlier public draft (and the arjunbalaji.in PDF snapshot found by search) stated verification only up to n=30 (bound ≥31). Lock nothing between 16 and 31 as a peer-reviewed fact. Ducoffe–Dumitru cite this work as [2] and themselves re-search n=18..30 with an unconstrained encoding E0."
  },
  {
    "graph_class": "general δ(G)≥3; also all bipartite; also all cubic",
    "max_verified_n_by_class": {
      "general δ≥3": 40,
      "bipartite δ≥3": 66,
      "cubic": 48
    },
    "implied_ce_order_lower_bound_by_class": {
      "general δ≥3": 41,
      "bipartite δ≥3": 67,
      "cubic": 50
    },
    "what_was_verified": "Preprint Theorem 5.1: if G has δ(G)≥3 and (i) n≤40, or (ii) G is bipartite and n≤66, or (iii) G is cubic and n≤48, then G has a 2^k-cycle. Method: SAT modulo symmetries (Kirchweger–Szeider) + Glasgow subgraph propagator + CaDiCaL, with structural encodings (E0–E5) derived from their lemmas. For general graphs they use Royle for n≤15 and Balaji for n=16,17, run unconstrained E0 for 18≤n≤30, and structurally constrained E1/E2 for 31≤n≤40. Bipartite search uses E3 for 41≤n≤66 (and they also report zero on bipartite 30–40). Cubic search uses E4 for even n=42..48 (and they also report zero on cubic even orders 26–40).",
    "source_citation": "Guillaume Ducoffe and Bogdan Dumitru, Towards a more structured search for Erdős-Gyárfás counter-examples, arXiv:2609.28594.",
    "claim_status": "PREPRINT_CLAIM",
    "peer_reviewed": false,
    "venue_note": "arXiv preprint, not a published journal article as of 2026-11-28. The fetched HTML includes runtime tables (e.g. general n=40 with E1 took 221415.7 single-core seconds). Implementation checks are described (formula accepts/rejects known small graphs; pipeline recovers known C4-free counts at small n). No DRAT/proof certificates are described in the fetched text: each order is a single exhausting solver run reporting a zero count.",
    "notes": "This is currently the strongest public computational frontier found in this pass, but it must not be treated as a locked peer-reviewed bound. Independent reproduction and/or certificates are a high-value Track A target. Cubic even order implies the next possible cubic counterexample is at least 50 vertices, not 49."
  },
  {
    "graph_class": "cubic bipartite graphs",
    "max_verified_n": 58,
    "implied_ce_order_lower_bound": 60,
    "what_was_verified": "Preprint Theorem 1: every simple cubic bipartite graph on at most 58 vertices contains a C4, C8 or C16. Hence any cubic bipartite counterexample has at least 60 vertices (next even order). The argument uses a Moore-bound reduction (valid below 62 vertices) to Berge triangles in symmetric v3-configurations, plus a restricted-growth search, with a claimed static witness certificate and two independently implemented searches.",
    "source_citation": "Julius Tranquilli, A 60-Vertex Lower Bound for Cubic Bipartite Counterexamples to the Erdős-Gyárfás Conjecture, arXiv:2608.02675 (2 Aug 2026). Also Zenodo 10.5281/zenodo.21695513.",
    "claim_status": "PREPRINT_CLAIM",
    "peer_reviewed": false,
    "venue_note": "arXiv/Zenodo preprint. Author claims source, certificates and reproduction instructions are archived. Not independently replayed in this SCOUT pass.",
    "notes": "Improves the published cubic-bipartite / bipartite-cubic experimental bound of 30 (or 32, see discrepancy above). Does not by itself improve the bound for non-cubic bipartite graphs."
  },
  {
    "graph_class": "cubic bipartite graphs (forum computation)",
    "max_verified_n": 62,
    "implied_ce_order_lower_bound": 64,
    "what_was_verified": "Forum comment only: sallerk (31 Aug 2026) claims an exhaustive BFS-canonical generation of connected cubic bipartite graphs for every even n from 4 to 62, pruning partial graphs that already contain C4, C8 or C16, with no survivor; total 1.85×10^10 search-tree nodes. Code/certificates claimed at https://github.com/sallerk/erdos-notes/tree/main/p64. The author explicitly flags that for n=30..62 exhaustiveness rests on the original generator being correct, with no independent regeneration, and asks that this be treated as the weakest point. Searches/computations disclosed as AI-assisted.",
    "source_citation": "sallerk, comment on Erdős Problems forum thread #64, 31 Aug 2026.",
    "claim_status": "FORUM_CLAIM",
    "peer_reviewed": false,
    "venue_note": "Public forum claim, not a paper. Author states it does not improve the general bipartite bound of Nowbandegani–Esfandiari, and that their own general cubic search reached only n≤34.",
    "notes": "Do not lock ≥64. High-value target: independently certify n=60 and n=62, which sit just outside Tranquilli's Moore-bound range (stated as valid below 62)."
  },
  {
    "graph_class": "general δ(G)≥3, stronger cycle restriction (C4 or C8 only)",
    "max_verified_n": 23,
    "implied_ce_order_lower_bound": 24,
    "what_was_verified": "Preprint: every graph with δ≥3 on at most 23 vertices contains a C4 or a C8 (stronger than merely some 2^k-cycle). Hence any counterexample has at least 24 vertices, and the smallest δ≥3 graph with no C4 and no C8 has exactly 24 vertices (consistent with Markström's four cubic examples). Author claims every level of the SAT search is certified by a DRAT proof checked with drat-trim; data at Zenodo 10.5281/zenodo.22180583.",
    "source_citation": "Daniel Garcia, Small graphs without power-of-two cycles: a lower bound of 24, a correction to a construction of Exoo, and explicit bounds for f(k), arXiv:2609.04686 (Sep 2026).",
    "claim_status": "PREPRINT_CLAIM",
    "peer_reviewed": false,
    "venue_note": "arXiv preprint. Computations disclosed as carried out with AI assistance and independently re-verified as described in the paper's Section 8.",
    "notes": "As a lower bound on a general counterexample this is superseded by Balaji/Ducoffe preprint claims, but the stronger 'C4 or C8' statement through n=23, the DRAT certificates, and the Exoo-correction / f(k) bounds are independently useful. Garcia also argues that the published primary general bound is 16 (Royle through 15 vertices), not 17."
  },
  {
    "graph_class": "triangle-free graphs with δ(G)≥3 (C3-free; includes but is larger than the bipartite class)",
    "max_verified_n": null,
    "implied_ce_order_lower_bound": null,
    "what_was_verified": "NO dedicated exhaustive verification range for the full triangle-free class was located in this pass, beyond what is inherited from (i) the general δ≥3 searches and (ii) the bipartite subclass (every bipartite graph is triangle-free). I did not find a primary paper that states 'all triangle-free δ≥3 graphs on ≤ N vertices have been checked' for some N larger than the general bound.",
    "source_citation": "Negative search result after checking Markström 2004 and his data page, the 2011 bipartite workshop abstract, Tranquilli arXiv:2608.02675, Ducoffe–Dumitru arXiv:2609.28594, Garcia arXiv:2609.04686, and the official forum/Alfaiz list.",
    "claim_status": "NO_DEDICATED_BOUND_FOUND",
    "peer_reviewed": false,
    "notes": "Do not invent a triangle-free max_n. A tonight search restricted to girth ≥4 or ≥5 would be a genuine subclass experiment, not a replay of a published number."
  },
  {
    "graph_class": "3-connected cubic graphs avoiding {C4,C8,C16} (high-girth-related f(4) search)",
    "max_verified_n": 52,
    "implied_ce_order_lower_bound": null,
    "implied_f4_lower_bound": 54,
    "what_was_verified": "Markström's data page states, verbatim: he looked for cubic graphs with no cycles of lengths 4, 8, 16; found none; and searched all N≤52. Exoo later found such a graph on 78 vertices. The same page states that the archived graph6 files are all 3-connected cubic graphs on N vertices avoiding the listed lengths, that the search is complete up to the largest N given for each length combination, and that absence of a file for a given N means there are no 3-connected cubic graphs of that order avoiding those cycles. This is the primary source of the f(4)≥54 bound later cited as 'unpublished Markström' (next even cubic order after 52 is 54). It is a search for graphs avoiding {4,8,16}, not a verification that every cubic graph on ≤52 vertices has some 2^k-cycle (a cubic graph on 52 vertices could still have a C32).",
    "source_citation": "Klas Markström, Cubic graphs without given cycles (data page), http://abel.math.umu.se/~klasm/Data/cubicavoid.html",
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "peer_reviewed": false,
    "venue_note": "Author-maintained data page, not a journal article. No certificates. Box curl to the HTTP URL returned HTTP 500 via a proxy; the page was successfully fetched with WebFetch and quoted above. File-convention wording is '3-connected cubic'; the {4,8,16} paragraph says 'cubic graphs' and 'all N≤52'. Record both wordings; do not silently drop the 3-connected qualifier.",
    "notes": "This improves the high-girth / short-2-power-avoiding cubic picture well beyond the 2004 paper's n<29 verification of the full conjecture for cubic graphs. It does not by itself raise the cubic counterexample lower bound above 30 (or above later preprint cubic bounds), because a counterexample on 32–52 vertices would have to avoid C32 as well once n≥32. Also on the same page: a search for cubic graphs with no cycles of lengths 4,6,8,10,12 up to N≤66 found none."
  },
  {
    "graph_class": "planar graphs with δ(G)≥3",
    "max_verified_n": null,
    "implied_ce_order_lower_bound": null,
    "what_was_verified": "No dedicated exhaustive finite-n verification range for all planar δ≥3 graphs (or all cubic planar graphs of arbitrary connectivity) was located as a published computational census. What is known is mixed theorem / example / unverified 2026 claim, not a max_verified_n: (1) Heckman–Krakovski (E-JC 2013, peer-reviewed) prove every 3-connected cubic planar graph has a 2^m-cycle for some 2≤m≤7; (2) Daniel–Shauger (2001) prove the conjecture for planar claw-free graphs; (3) Markström found that the smallest cubic planar graph with no C4 and no C8 has 24 vertices (the Markström graph) and still has a C16; (4) Exoo (arXiv:1403.5636) gave a 3-connected cubic planar graph on 420 vertices with no C4, C8 or C16, showing that the Heckman–Krakovski exponent range cannot be cut down to 2≤m≤4.",
    "source_citation": "Heckman–Krakovski, Electron. J. Combin. 20(2) (2013), #P7; Markström, Congr. Numer. 171 (2004); Exoo, arXiv:1403.5636.",
    "claim_status": "NO_DEDICATED_COMPUTATIONAL_N_BOUND",
    "peer_reviewed": true,
    "notes": "A 2026 aiXiv posting (aixiv.261126.000002, attributed to 'Astra 6.2, Gemini 4 Neon') claims much stronger planar theorems (every cubic planar graph has a cycle in {C4,C8,C16,C32}, dropping 3-connectivity, with Lean 4 certificates). That claim is NOT verified in this pass and is recorded under ai_and_computational_attempts as UNVERIFIED. Do not lock it."
  }
]
```

Full Markström {C4,C8,C16} / f(4) registry entry:
```json
{
  "graph_class": "3-connected cubic graphs avoiding {C4,C8,C16} (high-girth-related f(4) search)",
  "max_verified_n": 52,
  "implied_ce_order_lower_bound": null,
  "implied_f4_lower_bound": 54,
  "what_was_verified": "Markström's data page states, verbatim: he looked for cubic graphs with no cycles of lengths 4, 8, 16; found none; and searched all N≤52. Exoo later found such a graph on 78 vertices. The same page states that the archived graph6 files are all 3-connected cubic graphs on N vertices avoiding the listed lengths, that the search is complete up to the largest N given for each length combination, and that absence of a file for a given N means there are no 3-connected cubic graphs of that order avoiding those cycles. This is the primary source of the f(4)≥54 bound later cited as 'unpublished Markström' (next even cubic order after 52 is 54). It is a search for graphs avoiding {4,8,16}, not a verification that every cubic graph on ≤52 vertices has some 2^k-cycle (a cubic graph on 52 vertices could still have a C32).",
  "source_citation": "Klas Markström, Cubic graphs without given cycles (data page), http://abel.math.umu.se/~klasm/Data/cubicavoid.html",
  "url": "http://abel.math.umu.se/~klasm/Data/cubicavoid.html",
  "peer_reviewed": false,
  "venue_note": "Author-maintained data page, not a journal article. No certificates. Box curl to the HTTP URL returned HTTP 500 via a proxy; the page was successfully fetched with WebFetch and quoted above. File-convention wording is '3-connected cubic'; the {4,8,16} paragraph says 'cubic graphs' and 'all N≤52'. Record both wordings; do not silently drop the 3-connected qualifier.",
  "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
  "notes": "This improves the high-girth / short-2-power-avoiding cubic picture well beyond the 2004 paper's n<29 verification of the full conjecture for cubic graphs. It does not by itself raise the cubic counterexample lower bound above 30 (or above later preprint cubic bounds), because a counterexample on 32–52 vertices would have to avoid C32 as well once n≥32. Also on the same page: a search for cubic graphs with no cycles of lengths 4,6,8,10,12 up to N≤66 found none."
}
```

Proven special cases (compact):
```json
[
  {
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "citation": "Hong Liu and Richard Montgomery, A solution to Erdős and Hajnal's odd cycle problem, Journal of the American Mathematical Society 36 (2023), 1191–1234. First posted as arXiv:2010.15802 (29 Oct 2020).",
    "theorem_statement": "There exists d0>0 such that every graph of sufficiently large average degree contains a cycle of length 2^k for some k≥2. More strongly, there is d0 such that if G has average degree d≥d0, then for some ℓ≥d/(10 log^12 d) the set of cycle lengths of G contains every even integer in [log^8 ℓ, ℓ]. As a corollary, any increasing even sequence σ with σ_{i+1}≤exp(σ_i^{1/10}) is unavoidable at large enou",
    "exact_conditions": "Average degree at least an (unspecified, very large) absolute constant; this does not cover all graphs of minimum degree 3."
  },
  {
    "claim_status": "LOCKED_FROM_PRIMARY_METADATA",
    "citation": "Christopher Carl Heckman and Roi Krakovski, Erdős-Gyárfás conjecture for cubic planar graphs, Electronic Journal of Combinatorics 20(2) (2013), #P7.",
    "theorem_statement": "Every 3-connected cubic planar graph contains a cycle of length 2^m for some 2≤m≤7 (i.e., length in {4,8,16,32,64,128}).",
    "exact_conditions": "Finite, 3-connected, cubic, and planar. The exponent range cannot be reduced to 2≤m≤4: Exoo constructed a 3-connected cubic planar graph on 420 vertices with no cycle of length 4, 8 or 16 (arXiv:1403.5636; see also Garcia's later correction discussion of a different Exoo construction)."
  },
  {
    "claim_status": "LOCKED_AS_OFFICIAL_PAGE_LISTING",
    "citation": "Stephen E. Shauger, Results on the Erdős–Gyárfás conjecture in K_{1,m}-free graphs, Congressus Numerantium 134 (1998), 61–65.",
    "theorem_statement": "The conjecture holds for K_{1,m}-free graphs with minimum degree at least m+1, or with maximum degree at least 2m-1.",
    "exact_conditions": "K_{1,m}-free, and either δ≥m+1 or Δ≥2m-1. In particular this includes claw-free graphs (m=3) only under the extra degree hypothesis δ≥4 or Δ≥5, not all claw-free graphs of δ≥3."
  },
  {
    "claim_status": "LOCKED_AS_OFFICIAL_PAGE_LISTING",
    "citation": "Dale Daniel and Stephen E. Shauger, A result on the Erdős–Gyárfás conjecture in planar graphs, Congressus Numerantium 153 (2001), 129–139.",
    "theorem_statement": "Every planar claw-free graph with minimum degree at least 3 contains a cycle whose length is a power of two.",
    "exact_conditions": "Planar and claw-free (no induced K_{1,3}), δ≥3."
  },
  {
    "claim_status": "LOCKED_AS_CONSISTENTLY_CITED_JOURNAL_THEOREM",
    "citation": "Y. Gao and S. Shan, Erdős–Gyárfás conjecture for P8-free graphs, Graphs and Combinatorics 38 (2022), Article 168.",
    "theorem_statement": "Every P8-free graph with minimum degree at least 3 has a cycle of length a power of two.",
    "exact_conditions": "No induced path on 8 vertices, δ≥3."
  },
  {
    "claim_status": "LOCKED_AS_CONSISTENTLY_CITED_JOURNAL_THEOREM",
    "citation": "Zhiquan Hu and Changlong Shen, The Erdős–Gyárfás conjecture holds for P10-free graphs, Discrete Mathematics 347 (2024), 114175.",
    "theorem_statement": "Every P10-free graph with minimum degree at least 3 has a cycle of length a power of two. Moreover (as used by later work) they obtain a C4-or-C8 statement in this class.",
    "exact_conditions": "No induced path on 10 vertices, δ≥3."
  },
  {
    "claim_status": "PREPRINT_CLAIM",
    "citation": "Anand Shripad Hegde, R. B. Sandeep and P. Shashank, Erdős-Gyárfás conjecture on graphs without long induced paths, arXiv:2410.22842, v2 11 Feb 2025.",
    "theorem_statement": "Every P13-free graph with minimum degree at least 3 has a cycle of length a power of two. Stronger: every P12-free graph with δ≥3 has a C4 or a C8.",
    "exact_conditions": "Computer-aided case analysis. P13-free (resp. P12-free), δ≥3."
  },
  {
    "claim_status": "PREPRINT_CLAIM_AUTHOR_SAYS_TO_APPEAR",
    "citation": "Avery Carr, Cycles of Length 4 or 8 in Graphs with Diameter 2 and Minimum Degree at Least 3, arXiv:2508.19302 (updated 29/30 Jan 2026).",
    "theorem_statement": "Every graph of diameter 2 and minimum degree at least 3 contains a cycle of length 4 or 8, and hence satisfies the conjecture.",
    "exact_conditions": "diam(G)=2 and δ(G)≥3."
  },
  {
    "claim_status": "PREPRINT_CLAIM",
    "citation": "Michael C. Burkhart, Odd-ordered Cayley graphs satisfy Erdős–Gyárfás, arXiv:2611.05060 (3 Nov 2026).",
    "theorem_statement": "Every Cayley graph of a group of odd order (on a symmetric generating set of size at least 3) contains a 2^k-cycle. As a corollary, every Cayley graph of a finite nilpotent group satisfies the conjecture (via lifting through a normal 2-subgroup).",
    "exact_conditions": "Cay(G,S) undirected simple, S symmetric, |S|≥3; G of odd order for the main theorem; finite nilpotent for the corollary."
  },
  {
    "claim_status": "PREPRINT_CLAIM",
    "citation": "Jean-François Culus, Power-of-two cycles in projective cubic graphs of large edge-width, arXiv:2610.26403 (19 Oct 2026).",
    "theorem_statement": "Every 3-connected cubic graph embedded in the real projective plane with face-width at least 3 and edge-width at least 48 contains a contractible cycle of length 2^m for some 2≤m≤7. (With a path-convention of Heckman–Krakovski, some accounts say edge-width 46 suffices; the fetched arXiv abstract of this paper states ew(G)≥48.)",
    "exact_conditions": "Cubic, 3-connected, embedded in RP^2, fw(G)≥3 and ew(G)≥48."
  },
  {
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "citation": "Salehi Nowbandegani, Esfandiari, Shirdareh Haghighi and Bibak, On the Erdős-Gyárfás conjecture in claw-free graphs, Discuss. Math. Graph Theory 34 (2014), 635–640, Theorems 2.1 and 2.7.",
    "theorem_statement": "Every claw-free graph with δ≥3 has a cycle whose length is 2^k or 3·2^k for some positive integer k. Separately: if G is claw-free, δ≥4, and C4-free, then every non-cut vertex of G lies on a 2-power cycle.",
    "exact_conditions": "Claw-free and δ≥3 for the 2^k-or-3·2^k theorem (Theorem 2.1). The genuine 2-power conclusion in Theorem 2.7 requires δ≥4, no C4, and a non-cut vertex. This is NOT a proof of the conjecture for all claw-free graphs of δ≥3."
  },
  {
    "claim_status": "PREPRINT_EXPOSITION_OF_FOLKLORE_ARGUMENT",
    "citation": "Recorded as a deduction in Ducoffe–Dumitru, arXiv:2609.28594, §1, citing Rose (1970) for chordal graphs, Bandelt–Mulder (1986) for distance-hereditary graphs, and Chalopin–Chepoi–Hirai–Osajda (2020) for weakly modular graphs.",
    "theorem_statement": "The conjecture holds for every graph that admits a distance-preserving elimination ordering. In particular this includes chordal graphs, distance-hereditary graphs, cop-win graphs, and weakly modular graphs: if δ≥3, deleting a vertex whose closed neighbourhood behaves as in the distance-preserving case forces a C4.",
    "exact_conditions": "Existence of a distance-preserving elimination ordering, δ≥3. This is a short structural observation, not a standalone named theorem of the conjecture."
  },
  {
    "claim_status": "LOCKED_FROM_PRIMARY_TEXT",
    "citation": "Chris Dowden, Extremal C4-free/C5-free planar graphs, Journal of Graph Theory 83(3) (2016), 213–230, doi:10.1002/jgt.21991; arXiv:1512.04385.",
    "theorem_statement": "Let ex_P(n, H) denote the maximum number of edges in a planar H-free graph on n vertices, where H-free means that H does not occur as a subgraph (induced or not). Then ex_P(n, C_4) ≤ (15/7)(n − 2) for all n ≥ 4. Equivalently, every planar C_4-free graph on n ≥ 4 vertices has at most 15(n − 2)/7 edges.",
    "exact_conditions": "Finite planar graphs; the proof is written for a connected plane graph on n ≥ 4 vertices (the disconnected case reduces immediately). The forbidden subgraph is C_4 as a (not necessarily induced) subgraph. This is an edge-number bound for C_4-free planar graphs, not a theorem that every planar graph "
  }
]
```

Heckman–Krakovski is recorded as LOCKED_FROM_PRIMARY_METADATA: every 3-connected cubic planar graph contains a cycle of length 2^m for some 2≤m≤7. The 3-connectivity hypothesis is not to be dropped. aixiv.261126.000002 is an UNVERIFIED_AI_CLAIM and is not to be used.

Dowden 2016 Theorem 2 is LOCKED_FROM_PRIMARY_TEXT: ex_P(n, C4) ≤ (15/7)(n−2) for all n≥4. It is a planar C4-free edge bound, not a proof of the planar Erdős–Gyárfás conjecture, and not a team theorem.

### 5. Prior gate artefacts (data under review, not authority to rubber-stamp)

T-033 report header and selected later sections (overall ACCEPT_WITH_CAVEATS, residual CANDIDATELY_CLOSED with conditions, three MAJOR caveats LEFT_STANDING):

```markdown
# T-033 — independent adversarial review of the T-032 residuals write-up

**Reviewer:** REFEREE  
**Task:** T-033 (continues T-032)  
**Timestamp:** 2026-11-29 10:03:30 CST / 2026-11-29T02:03:30.000Z  
**Claim level:** `CANDIDATE_RESULT` (not a locked theorem, not a `VERIFIED_LEMMA`, nothing written into `verified_results`)  
**Overall verdict:** `ACCEPT_WITH_CAVEATS`  
**Part A verdict:** `ACCEPT_WITH_CAVEATS`  
**Residual `THM-2-3-AFTER-Q2-AT-LEAST-TWO`:** `CANDIDATELY_CLOSED` (conditional on Corollary 2.2 / Lemma 2.1 at their present `ACCEPT_WITH_CAVEATS` / contraction-scope status, and on the imported conclusion \(q=2\))  
**Part B verdict:** `ACCEPT_WITH_CAVEATS` (all five claimed MINOR repairs were made; several residual MINOR wording defects remain, none of them reopening a MAJOR caveat)  
**MAJOR caveats `THM25-RECONSTRUCTION`, `THM25-SCOPE`, `NOT-A-LOCKED-THEOREM`:** all three `LEFT_STANDING`, and none is closable by wording polish  

This is an independent review. It is not a rubber stamp of the T-032 self-assessment, of the THEORIST receipt, of the T-032 `gpt-6.2-sol` output, or of the opus audit below.

---

## 1. Mandate and artefacts

Envelope: `inbox/REFEREE_T-033.json` (`msg_id` R06-REF-T-033, 2026-11-29 09:54:33 CST). User authorisation `t41u` covered exactly one `claude-opus-5-5` call, `--reasoning-effort high`, default SSE streaming, no `--no-stream`, no `--emergency`, no model switch. On `EMPTY_CONTENT` or HTTP 524 the call was to be recorded and not retried.


The opus audit returned `ACCEPT_WITH_CAVEATS`, closed the after-\(q=2\) residual only conditionally on Corollary 2.2, recorded the three MAJOR caveats as `LEFT_STANDING`, and listed several MINOR wording defects, two of them literally false sentences. Those findings were re-checked locally against the primary text and the T-032 file. They are adopted only where the local line-check agrees. The brain's remark that it “re-derived Lemma 2.1 and found it correct” is **not** a promotion of Lemma 2.1. That lemma remains `ACCEPT_WITH_CAVEATS`, including the already candidately closed same-side attachment residual from T-014 / T-015.

---

## 3. Part A — the after-\(q=2\) fill-in

Standing hypotheses, as written: \(G\) is a lex-minimal CE in the unrestricted class (or a class stable under the contraction used in Lemma 2.1, and under the vertex-deletion used in A-S3); \(c\) is a cut-vertex; \(G-c\) has exactly two components \(C_1,C_2\) (imported from the T-016 / T-017 candidate fill-in of the \(q=3\) jump, not re-proved here); \(d_j=|N_G(c)\cap C_j|\ge 1\).


The compressed after-\(q=2\) sentence is candidately filled. Under the standing hypotheses, the only surviving attachment pattern is \((2,2)\). The residual `THM-2-3-AFTER-Q2-AT-LEAST-TWO` is **`CANDIDATELY_CLOSED`**. This is not a lemma `PASS`, not a locked theorem, and not an authorisation to write Theorem 2.3 into `verified_results`.

---

## 4. Part B — MINOR wording repairs in the Theorem 2.5 reconstruction

T-018 was left in place. This review checks only the claimed repairs against the T-018 excerpts and the repaired wording in T-032. It does not re-litigate S1–S9 of the T-018 / T-023 audit, except where the wording changed.


- **`THM25-RECONSTRUCTION` — `LEFT_STANDING`.** The authors did not write these steps. Similarity to Theorem 2.3 is a guide to shape, not a licence to treat the reconstruction as a published proof. Keep Theorem 2.5 at `CANDIDATE_RESULT`.
- **`THM25-SCOPE` — `LEFT_STANDING`.** Do not encode Theorem 2.5, Lemma 2.1, Corollary 2.2, Theorem 2.3, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into T-020, the running cubic-bipartite \(n=60\) job, or any currently running search. Do not start a second \(n=60\). In Model C, published conclusion (3) is formal for any cubic graph with a bridge; hard-wiring that clause is pointless. Any later encoding decision is for ORCH and is not opened here.
- **`NOT-A-LOCKED-THEOREM` — `LEFT_STANDING`.** Theorem 2.5 remains a preprint candidate reconstruction at `CANDIDATE_RESULT`. Lemma 2.1, Corollary 2.2, and Theorem 2.3 are not promoted either. This review does not write any of them into `verified_results`.

---

## 6. Residual MINOR issues (not required repairs)

No `FATAL` or `MAJOR` defect was found in the mathematics of either part, beyond the three standing MAJOR caveats already listed. The following are `MINOR`. They do not reopen `THM-2-3-AFTER-Q2-AT-LEAST-TWO`, and they do not reopen the Theorem 2.5 residual. An optional wording pass may correct them; this review does not require a directed THEORIST patch as a gate.

- **A-1.** Location: A-S4, “The four pairs compatible with \(d_j\ge 1\) and \(q=2\).” The enumeration is false as written. Fix: after A-S3, the pairs with \(\deg(c)\ge 3\) are \((1,2)\), \((2,1)\), and \((2,2)\).
- **A-2.** Location: A-S4, the \((2,2)\) sentence “\(G-c'\) stays connected.” Edge/vertex notation error, and connectedness of \(C_j\) is missing. Fix: delete the sentence, or write that \(C_j\) is connected, so the two neighbours of \(c\) in \(C_j\) are joined in \(C_j\) and each edge \(cx_i\) lies on a cycle.
- **A-3.** Location: A.2. The inequality \(d_j\ge 1\) is cited rather than proved, and the class-hypothesis list is overbroad. Fix: add the one-line connectedness argument and restrict the class hypothesis to contraction (via Corollary 2.2) and vertex-deletion (A-S3).
- **B-1.** Location: repaired S4C, “every other vertex already had degree 3 in its side.” This is false: \(u'\) had degree 2 in \(G[A']\). The construction remains correct, because adding \(uu'\) raises both \(u\) and \(u'\) to degree 3. The sentence is inherited from T-018 and survived the wording pass. Fix: “every vertex other than \(u\) and \(u'\).”
- **B-2.** Location: B.1 table, S8F row. “Adding edges cannot create a \(2^k\)-cycle in a subgraph of a \(2^k\)-cycle-free graph” is false for arbitrary added edges. Counterexample: \(P_4\) plus the closing edge is \(C_4\). The true statement is that re-adding edges *of \(G\)*, that is, passing to an induced subgraph of \(G\), creates no \(2^k\)-cycle that was not already in \(G\). The deletion of the unused parenthetical is still correct. Fix: reword the log sentence.
- **B-3.** Location: the standalone Section 2 cross-reference, and the S4C phrase “as in S4F.” In the T-032 excerpt these are dangling, because the rest of T-018 is not copied. Harmless, given that T-018 remains in place. Fix: if the paragraph is reused standalone, state the cross-reference in full.
- **B-4.** Location: repaired S7, after “exchanging the sides if necessary.” The vertex \(u\) must be the endpoint of \(e\) in the side that now contains \(f\). Fix: say so explicitly.
- **B-5.** Location: B.3 / B.5. The S6 vacuity computation and the S7 hand check are new written mathematics, not “wording only.” Both are correct, and both were requested by the T-023 MINOR list. Fix: label them as additions.

## 7. Adversarial tests and self-tests

Self-tests in `proofs/R06_THEO_T-032_selftest.py` were rerun on this machine: `ALL_ASSERTIONS_PASSED` on NetworkX 3.7, exit 0. These are consistency checks on non-CEs (each contains a 4-cycle inside a \(K_4\) block, or is a handshaking identity). They are **not** a lemma `PASS`, and they do not support Corollary 2.2 or Lemma 2.1.

Independent checks, agreeing with the opus audit where noted:

- Pair enumeration without the A-S3 cap: \((3,1)\) and \((5,7)\) satisfy \(d_j\ge 1\) and \(q=2\). This confirms A-1.
- Mixed-pair degree-drop: for \((1,2)\), both one-sided deletions leave \(\deg(c)\le 2\), so A-S3 does not exclude the pair. The unique attachment is a bridge, so A-S1–A-S2 are necessary.

## 8. Approved candidate wording

Not for `verified_results`. Not a locked theorem.

> Candidate result, not a locked theorem. Let \(G\) be a minimal counterexample among all finite simple graphs, under lexicographic order on \((|V|,|E|)\). Let \(c\) be a cut-vertex of \(G\) such that \(G-c\) has exactly two components \(C_1\) and \(C_2\), and let \(d_j=|N(c)\cap C_j|\). Then, by minimality of the induced subgraph \(G[C_j\cup\{c\}]\), one has \(d_j\le 2\) for each \(j\). If Corollary 2.2 holds (no bridges, via Lemma 2.1, in a class stable under the contraction used in that lemma), then \(d_j\ge 2\) for each \(j\). Hence \(d_1=d_2=2\). The pair \((1,1)\) is already excluded by \(\delta\ge 3\). The mixed pairs \((1,2)\) and \((2,1)\) are excluded only by the bridge-plus-Corollary-2.2 half. This fills a compressed sentence in Theorem 2.3 of arXiv:2609.28594v1. It depends on Lemma 2.1 and Corollary 2.2 at their present candidate level, and on the imported conclusion \(q=2\). It does not apply to minimal cubic or bipartite-restricted counterexamples, and it does not by itself close the rest of Theorem 2.3.

---

## 9. Encoding, files, and what this review does not do

- Claim level remains `CANDIDATE_RESULT`. Nothing was written into `verified_results`. Nothing was locked.
- T-016, T-018, T-020, T-011, and T-012 were not modified. No second \(n=60\) was started, and \(n=62\) was not authorised.
- Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into T-020, the running cubic-bipartite \(n=60\) job, or any cubic- or bipartite-restricted search.
- Self-tests were not treated as a lemma `PASS`.
- No further opus call is authorised by this review.

---

## 10. Recommended next action

```

T-028 report header and approved wording (PC1 closed only as CANDIDATE_LEMMA; classical Euler dichotomy; Corollary 2.2 not applied to Model CP):

```markdown
# T-028 local re-check of the T-027 repair of PC1 S2 (and the three wording fixes)

- **Task:** T-028 (local re-check only; retry 1 after T-024)
- **Target:** `proofs/R06_THEO_T-027_planar_minimal_ce_constraints.md`
- **SHA-256 (verified):** `1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec`
- **Prior gate:** T-024, `reports/R06_REF_T-024_planar_pc.md`, verdict `GAP_REPAIRABLE`
- **Original T-021 file:** left in place and unmodified; SHA-256 still `bfccf5a671cdb1ff6b92892a6952733dccb3f6ce6a6eb7d77ed7ec856aee14e6`
- **Claim level:** `CANDIDATE_RESULT` (unchanged; not locked, not written to `verified_results`)
- **Verdict:** `ACCEPT_WITH_CAVEATS`
- **PC1 closed as a candidate lemma:** yes, as a `CANDIDATE_LEMMA` only, after the repaired S2 was checked. Not a self-PASS and not a locked theorem.
- **Brain called:** no (forbidden for this task; not needed)
- **Self-tests:** rerun of `proofs/R06_THEO_T-027_selftest.py`, `ALL_ASSERTIONS_PASSED`, exit 0, NetworkX 3.7. Consistency only; not a lemma `PASS`.
- **Date:** 2026-11-29 06:57:04 CST

## 1. Verdict

The T-024 blocking write-up gap in PC1 S2 is closed. The withdrawn path-and-cycle lower bound at a bridge has been replaced by the required dichotomy: if the image of a facial walk contains a cycle, the length is at least the girth, hence at least 6; if the image is a tree, then \(G\) itself is a tree, contradicting \(\delta\ge 3\). That dichotomy covers the T-024 counterexample to the old step (three copies of \(K_4\) sharing a vertex \(u\), plus a fourth \(K_4\) attached to \(u\) by a bridge). PC1 may now be used as a `CANDIDATE_LEMMA`. It is not a locked theorem, and the package as a whole remains at `CANDIDATE_RESULT`.

The three required wording fixes are in place and correct: PC1 S1 reduces a disconnected graph to a component; the PC2 contraction remark is withdrawn and is not used to transfer Lemma 2.1 or Corollary 2.2 to Model P; the PC4 cubic comparison is stated as holding if and only if \(n\ge 8\) in the cubic universe, and as vacuous for every cubic CE.

PC2.1–PC2.3, PC3.P, the packaging of PC3.CP as a `HYPOTHESIS`, and the application of Dowden’s bound remain at their T-024 candidate strengths. PC3 is byte-identical to the T-021 write-up. This review does not drop 3-connectivity from Heckman–Krakovski, does not use `aixiv.261126.000002`, does not apply Corollary 2.2 to Model CP, does not encode anything into the running \(n=60\) job, and does not authorise \(n=62\) or any change to T-011 or T-012.

No further directed patch is required for the T-024 blocking issues. Two residual MINOR documentation notes are recorded below; they do not reopen the gate.

## 2. Sources consulted

- The T-027 patched draft, hash as above; THEORIST receipt `inbox/ORCH_T-027_receipt.json`. The original T-021 file, hash as above, used only as a baseline for the diff; it was not edited.
- T-024 report `reports/R06_REF_T-024_planar_pc.md` and receipt `inbox/ORCH_T-024_receipt.json`. This review was not a rubber stamp of either T-024 or T-027: the repaired S2 was re-checked against the written argument, and the T-024 counterexample and the corrected contraction example were rebuilt independently.
- `literature_registry.json`. Since T-024, a T-026 post-lock append (2026-11-28T22:44:04Z) has added Dowden 2016 Theorem 2 as `LOCKED_FROM_PRIMARY_TEXT` from `papers/dowden.pdf` (SHA-256 `1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf`, verified on the local file). The original T-001 lock timestamps were left unchanged. T-026 explicitly did not lock T-021/T-027 PC1–PC4, and the journal version-of-record PDF was not obtained. Heckman–Krakovski 2013 remains `LOCKED_FROM_PRIMARY_METADATA`. `aixiv.261126.000002` remains `UNVERIFIED_AI_CLAIM` and was not used.
- PC4 S1–S3 were not re-litigated. The T-024 line-check of arXiv:1512.04385v1 Theorem 2 still stands; the local PDF hash matches the T-026 registry record.

No external-brain call was made.

## 3. Step-by-step audit of the repair

### PC1 S1. Disconnected reduction — SOUND (MINOR closed)

The formal statement is for every finite simple plane graph. The patched S1 now says that a component of a disconnected graph with \(\delta\ge 3\) and girth at least 6 is again such a graph, so it is enough to obtain a contradiction in the connected case, and that a planar CE is already connected in both models, so S4 is unaffected. This is the sentence required by T-024. Euler’s formula is then applied only in the connected form \(n-m+f=2\).

### PC1 S2. Image-contains-a-cycle / image-is-a-tree — SOUND
## 7. Approved candidate wording (not for `verified_results`)

> (PC1, `CANDIDATE_LEMMA`.) There is no finite simple plane graph with minimum degree at least 3 and girth at least 6. Consequently every planar counterexample to the Erdős–Gyárfás conjecture has girth 3 or 5, and in particular is not bipartite.

> (PC2, `CANDIDATE_LEMMA`, contingent on C1/C2 remaining `PASS_WITH_CAVEATS`.) In Model P, the C1 and C2 reductions preserve planarity, so those statements transfer to a lexicographically E-minimal or V-minimal planar CE. They do not transfer to Model CP, because edge deletion and the C2 1-clique-sum leave the cubic class. Lemma 2.1 and Corollary 2.2 are not transferred to Model P by a blanket appeal to simple contraction.

> (PC3.P, `CANDIDATE_LEMMA`, contingent on Heckman–Krakovski as `LOCKED_FROM_PRIMARY_METADATA` and on PC2.2.) A cubic Model P counterexample is 2-connected and not 3-connected, and therefore has a 2-vertex-cut. The 3-connectivity hypothesis of Heckman–Krakovski is not dropped.

> (PC3.CP, `HYPOTHESIS`.) If the Model C half of the T-018 reconstruction of Theorem 2.5 transfers to cubic planar graphs — which it does if that reconstruction is accepted, because stub-joining two copies of a side of a bridge preserves 3-regularity and planarity — then a Model CP counterexample is either 2-edge-connected and not 3-connected, hence has a 2-vertex-cut, or has a unique bridge whose two sides have equal order and equal size and induce 2-degenerate graphs. Corollary 2.2 is not used. The unique-bridge alternative is not applied to Model P.

> (PC4, `CANDIDATE_LEMMA` for the application only.) By Dowden, *J. Graph Theory* 83 (2016), Theorem 2 of arXiv:1512.04385v1, every \(C_4\)-free planar graph on \(n\ge 4\) vertices has at most \(\tfrac{15}{7}(n-2)\) edges. Every planar CE on \(n\ge 4\) vertices therefore satisfies the same bound, or equivalently \(\sum_v(\deg(v)-3)\le(9n-60)/7\). This is a citation, not a new theorem. The published bound is recorded in the registry as a T-026 post-lock append from the arXiv primary text, not as a T-001 lock and not as a lock of this application. The bound is vacuous for cubic graphs on \(n\ge 8\) vertices.
```

T-034 full report (consistency self-test only; not a lemma PASS; sha256 4ba679179b472ebcd0c3b7b7ad333a32fad38f7d93a34e47148cb73a5459970f):

```markdown
# T-034 — T-032 独立哈希核对与自测重跑（一致性与边界抽检，不是引理 PASS）

- 任务：T-034（continues T-032，P1，claim_level_cap = EMPIRICAL_OBSERVATION）
- 角色：VERIFIER
- 报告时间：2026-11-29 09:56:50 CST（Asia/Shanghai）
- 结论：`verdict=PASS`，`lemma_verdict=NONE`，`submitted_bound=False`，`replaces_t033=False`
- 本 PASS 只覆盖独立哈希核对、官方自测重跑、以及五项边界抽检的一致性。不签发定理 2.3 / 定理 2.5 的引理通过，不写入 `verified_results`，不替代 T-033 的审稿。

## 1. 范围与红线

按信封 `inbox/VERIFIER_T-034.json` 执行。未调用外脑，未读取 `.env.secret`，未把任何语句编进 T-020 或 n=60，未修改 T-016 / T-018 原文、T-020 / T-011 / T-012、活授权、黄金验证器或锁定编码器。未启动 n=62、g450 或第二份 n=60。未向 T-020 进程发信号。T-033 是 REFEREE 对写稿的行审，本任务不签发数学 ACCEPT，也不做提升。

## 2. 独立哈希核对

全部在云电脑上对文件内容做 SHA-256，不沿用回执里的现成值作为唯一证据。结果如下（均为 MATCH）：

| 文件 | 期望 sha256 | 实测 | 大小 | mtime（CST） |
| --- | --- | --- | ---: | --- |
| `proofs/R06_THEO_T-032_dd_residuals.md` | `90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e` | MATCH | 22202 | 2026-11-29 09:51:34 |
| `proofs/R06_THEO_T-032_selftest.py` | `fdc1e3dd44a166c976c9547671e8a7d3fcfc4a6a81dfdf655174811b5056eed9` | MATCH | 2960 | 2026-11-29 09:51:34 |
| `brain_io/T032_gpt62sol_high_out.md` | `9556af1461d1c2b0b921a6f278a10d33b410ac1bb8e2b0e19e97b23d102b84dc` | MATCH | 7582 | 2026-11-29 09:48:58 |
| `proofs/R04_THEO_T-016_dd_thm23_q3.md` | `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c` | MATCH | 12945 | 2026-11-29 07:06:42 |
| `proofs/R05_THEO_T-018_dd_thm25.md` | `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd` | MATCH | 19845 | 2026-11-29 07:06:42 |

T-016 与 T-018 原文仍在原路径，内容哈希与信封一致。它们的 mtime 落在 07:06 簇，来自此前云电脑刷新，不是本次被改写。自测重跑前后，T-032 文稿与自测脚本哈希不变。黄金验证器哈希仍为 `3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef`，锁定编码器 `code/cubic_bipartite_cegar.py` 仍为 `bb57032505bc400bc7524fd1f2d84c19c2feaa0f75999498850bba9917687e2c`，均未改动。

## 3. 官方自测独立重跑

精确命令：

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/R06_THEO_T-032_selftest.py
```

- 解释器：venv Python 3.13.5（`/workspace/erdos64_workspace/venv/bin/python`）
- NetworkX：3.7
- 开始 / 结束：2026-11-29 09:55:40 CST
- 退出码：0
- 标准输出：`ALL_ASSERTIONS_PASSED on NetworkX 3.7`
- 日志：`verifiers/t034_repro/selftest_rerun.log`（sha256 `e91c96f71ba057d5c3e28958dc14b5165e9c30effff36d5a756970078f74257b`）

`ALL_ASSERTIONS_PASSED` 只表示脚本内断言成立，不是定理 2.3 或定理 2.5 的引理通过。

## 4. 独立重建的五项边界抽检

独立脚本 `verifiers/t034_repro/independent_t032_audit.py`（sha256 `6958422f0832e065e755f982e5d532faedb15e551a01255c874fd2e3799b7149`）按文稿 A.4 / B.5 的数学描述从零重建，不 import `proofs/` 或 `code/`。运行结果：退出码 0，`ALL_INDEPENDENT_CHECKS_PASSED`，NetworkX 3.7。JSON：`verifiers/t034_repro/independent_t032_audit.json`（sha256 `477cb4174c40075a960ba5ab7b162527d74c5107e2837c20bab981731b5e7687`）。

这些图都含 \(K_4\) 块，因此含 \(C_4\)，只是非 CE 上的一致性抽检，不是反例，也不是证明。

1. **附着 \((1,2)\)。** 两个不相交 \(K_4\) 加apex \(c\)，一侧 1 个邻点、另一侧 2 个邻点：\(n=9\)，\(m=15\)，\(\delta=3\)，\(\deg(c)=3\)，\(G-c\) 恰有两个连通分支，附着数为 \((1,2)\)。\(c\) 到 1-邻点侧的唯一边 \(cx=\{0,8\}\) 是桥，并且是全图唯一的桥。删掉任一侧后 \(\deg(c)\) 分别变为 2 和 1，均 \(\le 2\)。图含 \(C_4\)，不是 CE。
2. **附着 \((2,2)\)。** 同样两份 \(K_4\)，\(c\) 各连两侧两个顶点：\(n=9\)，\(\deg(c)=4\)，\(\delta=3\)。删掉任一侧后 \(\deg(c)=2\)。\(c\) 的四条关联边都不是桥（每条都与同侧另一邻点构成三角形），全图无桥，并且是 2-边连通的。图仍含 \(C_4\)，不是 CE。
3. **附着 \((1,1)\)。** \(\deg(c)=2\)，\(\delta=2\)，已经落在 \(\delta\ge 3\) 之外。
4. **Model C 握手。** 方程 \(2|E(A)|=3|A|-1\) 的右端仅当 \(|A|\) 为奇数时为偶数（抽检奇数 \(|A|=1,3,\dots,19\)）；偶数阶 \(|A|=2,4,\dots,20\) 无法给出整数边数。给定 \(|A|\) 后 \(|E(A)|\) 唯一确定，故等阶蕴涵等边数。
5. **两桥中间块算术。** 方程组 \(|L|=|M|+|R|\) 与 \(|R|=|L|+|M|\) 相加得 \(0=2|M|\)，故 \(|M|=0\)，进而 \(|L|=|R|\)。在 \(1\le |M|\le 29\)、\(0\le |L|,|R|\le 39\) 内未找到正解；\(|M|=0\) 且 \(|L|=|R|\) 成立，\(|M|=0\) 且 \(|L|\ne|R|\) 不成立。

## 5. 明确不是什么

- 不是定理 2.3、定理 2.5 或推论 2.2 的引理 PASS，也不是锁定。
- 不替代 T-033（REFEREE 对写稿的行审）。
- 不是 n=60 提交下界，也不是对 T-020 运行结果的判决。
- T-020 的 PID 11428 / 11450 在本任务结束时仍在，VERIFIER 未向其发任何信号，也未重启 T-011 / T-012。

## 6. 复现命令

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/R06_THEO_T-032_selftest.py
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/verifiers/t034_repro/independent_t032_audit.py
```

回执：`inbox/ORCH_T-034_receipt.json`。

```

T-017 header (q=3 thin residual candidately closed; not a lock):

```markdown
# T-017 REFEREE line-check: candidate fill-in of the thin \(q=3\) degree-count in Ducoffe–Dumitru Theorem 2.3

- **Task:** T-017 (local primary-text audit of T-016; no restart of T-015, T-005/T-005B, T-011, or T-012)
- **Target draft:** `/workspace/erdos64_workspace/proofs/R04_THEO_T-016_dd_thm23_q3.md`
- **SHA-256 of the target:** `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c`
- **Claim level of the target:** `CANDIDATE_RESULT`. THEORIST did not self-PASS. Nothing below is promoted to a verified theorem, and Theorem 2.3 is not locked.
- **Reviewer:** REFEREE
- **Time:** 2026-11-29 00:48:58 CST / 2026-11-28T16:48:58Z
- **Primary texts:** Ducoffe–Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies `papers/dd.pdf` and `papers/dd.html` were re-read for this review (SHA-256 `d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02` and `5fe6d3584c4816992f6a3a5bc42eea69507798f614a68975cc5ae8ffd94767b4`). Length statements follow the HTML.
- **Prior residual:** `THM-2-3-Q3-THIN` in `reports/R03_REF_T-015_lemma21_sameside.md`. T-015 accepted the Lemma 2.1 same-side complement as a candidate, candidately repaired the inherited Lemma 2.1 dependence of the no-bridge step, and left the compressed “if \(q=3\), every edge incident to \(c\) is a bridge” sentence as a write-up GAP.
- **External brain:** not called. ORCH forbade any brain call on T-017, including a retry of `claude-opus-5-5` or a switch to `gpt-6.2-sol`. None was made.

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| T-016 \(q=3\) degree-count fill-in (S1, S3–S4) | **ACCEPT_WITH_CAVEATS** | The written integer count is correct and faithful to the published degree-drop remark; still a candidate, not a locked theorem |
| Residual `THM-2-3-Q3-THIN` | **CANDIDATELY CLOSED** | The missing \(\deg(c)=3\) and one-neighbour-per-component count is now written; no new hole replaces it inside this count |
| S5 appeal to Corollary 2.2 | **SOUND as fidelity to the preprint** | It is exactly the published appeal; Corollary 2.2 itself remains `ACCEPT_WITH_CAVEATS` and is not reopened |
| Ducoffe–Dumitru, Theorem 2.3 (overall) | **ACCEPT_WITH_CAVEATS** as a preprint candidate only | The \(q=3\) write-up residual is candidately closed; the theorem is still not locked and still has the contraction-scope restriction |
| After \(q=2\), “at least two neighbours in each component” | still a slight write-up compression, **not this residual** | It sits after the \(q=3\) jump and does not block S1 or S3–S4; not filled here |
| Theorem 2.5 | still **GAP** | The proof remains omitted on p. 3 of the PDF; this task does not supply it |
| Self-tests on three/four \(K_4\) plus apex, mixed \((2,1,1)\), and the \(q=2\) shape | **not a lemma PASS** | Consistency checks on non-CEs only |

No item is entered into `verified_results`. Track A must **not** encode Lemma 2.1, Corollary 2.2, Theorem 2.3, a strict \(\lvert V_3\rvert>2n/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any cubic- or bipartite-restricted search. T-011 and T-012 are not touched.
```

T-023 header (independent opus review of the Theorem 2.5 reconstruction; ACCEPT_WITH_CAVEATS; not a lock):

```markdown
# T-023 REFEREE independent opus review: candidate reconstruction of Ducoffe–Dumitru Theorem 2.5

**Task.** T-023. Independent adversarial review of `proofs/R05_THEO_T-018_dd_thm25.md` (sha256 `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`) against the primary texts `papers/dd.pdf` p. 2–3 and `papers/dd.html`, arXiv:2609.28594v1 (PDF sha256 `d66263328ea923cc5b012d1f8895a6a0f3b4c6f4783fa62009e936b2cff22b02`, HTML sha256 `5fe6d3584c4816992f6a3a5bc42eea69507798f614a68975cc5ae8ffd94767b4`). Residual id: `DUCOFFE-THM-2-5-OMITTED`. Claim level remains `CANDIDATE_RESULT`.

**Reviewer.** REFEREE. This is the single user-authorised override of the overnight no-opus-retry rule: one `claude-opus-5-5` call, `--reasoning-effort high`, default SSE streaming, no `--no-stream`, no `--emergency`. T-019 is background only and was not treated as authoritative; it was not included in the brain prompt. THEORIST did not self-PASS. Nothing was written into `verified_results`. T-011 and T-012 were not modified. Date of this report: 2026-11-29 06:20 CST (Asia/Shanghai).

**Brain call (recorded).** Tool status `OK`. Model `claude-opus-5-5`, reasoning effort `high`, stream default on. Wall time 121.05 s. Prompt tokens 26288, completion tokens 14238, estimated cost \$0.8324, cumulative after this call \$1.0993. Output: `brain_io/T023_opus_high_out.md`. Call log: `brain_io/T023_opus_high_call.log`. Ledger row timestamp `2026-11-28T22:19:35.490421+00:00` in `api_cost_ledger.jsonl`. No second attempt, no model switch.

The zero-bias prompt is in `brain_io/T023_system.txt` and `brain_io/T023_prompt.md`. It contained the published Lemma 2.1, Corollary 2.2, Theorem 2.3 (for the “very similar” comparison only), the paragraph preceding Theorem 2.5, Theorem 2.5 itself, the omission sentence, and the full T-018 write-up. It did not include T-019’s verdict or any optimistic THEORIST or ORCH assessment.

---

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| T-018 reconstruction, after independent opus line-check | **ACCEPT_WITH_CAVEATS** | S1–S9 are sound in both models as a *candidate* fill-in; no FATAL gap was found; this remains a reconstruction, not a locked theorem |
| Residual `DUCOFFE-THM-2-5-OMITTED` | **CANDIDATELY CLOSED** | The omitted-proof residual is not still open and is not replaced by a new blocking issue |
| Refusal of Corollary 2.2 / Lemma 2.1 | **SOUND** | Those results are not used in S1–S9; contraction is not class-preserving, and a no-bridge argument would forbid the unique-bridge alternative |
| Model C / Model F separation, and S8C vs S8F | **SOUND**, not interchangeable | Different hypotheses at S4, S6, and S8; a 2-core need not be cubic, and Model F has no degree cap 3 |
| Ducoffe–Dumitru, Theorem 2.5 (overall) | **ACCEPT_WITH_CAVEATS** as a preprint *candidate reconstruction* only | Confirmed independently of T-019; still not locked |

This is not `ACCEPT` without caveats, not `REJECT`, not `GAP`, and not `REVIEW_INCOMPLETE`.

---
```

End of materials. Produce the audit now.
