# T-035 Phase 4 final academic-integrity audit of FINAL_REPORT.md

The draft has no line numbers, so anchors below are section plus quoted text. I did not recompute the draft's sha256 or its 172-line count.

## 1. Overall verdict

**OVERCLAIM_ONLY.**

None of the four FATAL triggers occurs. The draft claims no proof ("没有得到完整证明"), no certified counterexample, no lock ("theorems_and_lemmas ... 仍为空"), and no TIMEOUT-as-UNSAT. Every occurrence of "UNSAT", "已排除" and "下界" in the draft is negated.

There is one inverted literature sentence (Section 2, Markström), one overstated literature status (Section 2, "已核实"), and one recommendation that contradicts the draft's own hard rule (Section 10, item 2). Two headings (Sections 3 and 7) say more than their bodies. Several caveats from the state file are dropped from the Section 3 table.

The draft may serve as a Phase 4 working draft at claim_level CANDIDATE_RESULT, with no promotions, once the three MAJOR items (B-01 to B-03) are corrected. The MINOR items should be corrected before finalization. These are report edits only.

## 2. Checklist answers

| | Status | Critique |
|---|---|---|
| A | SOUND | state shows `theorems_and_lemmas: []`, `counterexamples: []`, `computational_bounds: []`. Every listed candidate has `promoted:false, locked:false`. All ACCEPT_WITH_CAVEATS items must stay unpromoted. The `lemmas_not_locked` excerpt omits C1–C4, Lemma 2.1, Cor 2.2 and the q=3 residual. For those I rely only on pending_gates prose ("do_not_promote_to_verified_results=true", "not locked"). The `algorithms_and_tools` and `empirical_observations` contents were given only as a summary. |
| B | SOUND (core), MINOR omissions | The draft records candidate closure, dependence on Cor 2.2 / Lemma 2.1 contraction scope, the imported q=2, and no transfer to cubic or bipartite-restricted minimal CEs. It drops three things. The residual does not close the rest of Theorem 2.3. The hypotheses are lex-minimal CE among all finite simple graphs with exactly two components. T-033 §6 lists MINOR defects (A-1, B-1, B-2) that are literally false sentences and remain in the artifact. |
| C | SOUND (core), MINOR wording | The draft says "三项 MAJOR 保留意见仍 LEFT_STANDING". The three caveats concern provenance (reconstruction of an omitted proof), encoding scope, and non-locked status, so no sentence-level repair can close them. The draft never names the IDs THM25-RECONSTRUCTION, THM25-SCOPE, NOT-A-LOCKED-THEOREM. It also does not say that T-033 Part B added new mathematics (B-5: S6 vacuity computation, S7 hand check). T-023 reviewed the earlier T-018 text (sha 046dd…), not the repaired T-032 text (sha 90f5…). |
| D | SOUND (core), GAP on sourcing | The draft says "这是经典 Euler 事实，不是本团队新定理". PC2/PC3.P/PC3.CP/PC4 are unpromoted. It says "不得把 Corollary 2.2 用到 Model CP". "Classical" has no citation and no registry entry. T-021's first S2 was wrong (T-024), and the repair was checked only by a local no-brain re-check (T-028). Dropped contingencies: PC2 on C1/C2; PC3.P on Heckman–Krakovski (metadata lock only) and PC2.2; PC3.CP on the Model C half of the Theorem 2.5 reconstruction. |
| E | GAP | The asked items are honest: no proof, no CE, TIMEOUT never UNSAT, T-012 INCONCLUSIVE, T-020 still running with INCONCLUSIVE as the no-result ending. Defects elsewhere are listed in Section 6. |
| F | GAP | Section 10 item 2 recommends PC1/PC2/PC4 "候选剪枝" in a planar restricted search. That contradicts the header rule "未锁定引理不得编进求解器". See B-03. |

## 3. Step-by-step audit of FINAL_REPORT.md

**1. 研究摘要 — GAP.** The core statements are sound: "没有得到完整证明，也没有得到经黄金验证器认证的反例", T-011 "绝不是 UNSAT", T-020 INCONCLUSIVE if no result, T-012 INCONCLUSIVE. Defects:
- "黄金验证器已独立复现" has no EMPIRICAL_OBSERVATION qualifier, and "独立" means another internal task.
- T-012 "被中断" and Section 5 "进程被杀" assert a cause. The evidence is a dead pid and no result file (B-10).
- The 10:26:19 and 10:20 time labels are inconsistent (B-15).
- It states T-020 is "10:00 硬截止后仍在运行" without the ps/etime inconsistency (B-09).

**2. 已核实的最新文献 — FALSE.** One inverted literature sentence (B-01). The heading and bullets say "已核实" for author-reported, uncertified computations (B-02). Carr's arXiv ID differs from the registry extract (B-11). Dowden is cited as journal Theorem 2 though only arXiv v1 was read (B-12). Heckman–Krakovski, Dowden's statement, the 17-not-locked note, the forum-claim status, the revision history, and the withdrawals match the registry.

**3. 已取得的已验证数学结论 — GAP.** The heading is FALSE against the body. The body correctly says the list is empty, and the table says "禁止写入“已验证数学结论”" for its own contents, which contradicts the heading (B-04). The table drops caveats (B-06, B-07, B-08).

**4. 完整证明或候选反例 — SOUND.** "未获得完整证明，也未获得认证反例" matches `p0_candidate_counterexample=false`. One loose phrase: "只说明搜索仍在枚举并排除带 2^k-圈的立方二分图". It assumes each ~4000 file was gold-rejected, which I did not check (B-13).

**5. 实验代码清单 — GAP.** The four tool hashes match my measurements. The T-020 runner and child scripts and `run_gold_one.py` are not hashed (B-14). The T-025 guard PASS predates the 07:06 refresh and venv rebuild, and it is not reconciled with the process surviving past 09:44:09 (B-09). The T-012 control-graph results ("Markström n=24 含 C16；Exoo g78_correct 含 C32 与 C64") were not re-checked. Only the control files' presence was seen.

**6. 独立验证报告 — SOUND.** The disclaimers are explicit ("自检通过不是引理 PASS", "仅经验观察"). Two MINOR points (B-14): "独立" means another internal agent, and "drat-trim VERIFIED" does not certify that the encoding is faithful.

**7. 原创性评估 — GAP.** The heading says "(SCOUT 终审)", and the body says SCOUT T-036 has not reported. The body also asserts non-novelty before T-036: "均为对已有文献的候选补全或迁移". "PC1 是经典 Euler 事实" is unsourced (B-05).

**8. 失败路径 — SOUND.** `dead_ends.json` is `[]` (measured). The opus billing and 524 history match the ledger rows. Every "TIMEOUT" mention is non-UNSAT. PC1 S2 is correctly not a dead end.

**9. 尚未解决的核心问题 — SOUND.** Sections 9 and 4 are the cleanest. T-020 at "收口时仍在跑", the g420 INCONCLUSIVE, and the Cor 2.2 prohibition are all consistent with the state.

**10. 后续建议 — GAP.** Item 2 is MAJOR (B-03). The cost arithmetic checks: 0.24367 + 0.8324 + 0.19389 + 1.13194 = 2.4019, and the probes bring the total to 2.4252. The $92.57 soft remainder is relative to a $95 cap, which the line does not state. The "$85 触发线" source was not provided and was not re-checked.

## 4. Portfolio status table

`may_promote?` is "no" and `locked?` is "no" for every row.

| Item | Described in draft | Dropped or needed caveat |
|---|---|---|
| C1–C4 | Only "C1–C3 与弱 C4 … PASS_WITH_CAVEATS". Credentials "T-003-RETRY / T-005 / T-005B" | T-005's two calls failed (Section 8), so T-005 is not a credential. No ledger row for T-005B, so its review mode is undocumented. The status of full C4 (equality, strict >2/3) is never stated, only "do not encode". The statements of C1–C4 are not in the materials and were not re-checked. |
| Lemma 2.1 | Preprint ACCEPT_WITH_CAVEATS, "收缩论证…不必可迁移" | The same-side complement was filled by a team candidate (T-015). The T-009 ACCEPT was not adopted as a lock. The brain's "re-derived and correct" remark (T-033) is not a promotion. |
| Corollary 2.2 | Same row | Contraction scope. It does not hold for cubic or bipartite-restricted classes and must not go into Model CP or any restricted search. |
| Theorem 2.3, q=3 thin | Folded into "定理 2.3 核心 … T-014–T-017" | No separate row. It was candidately closed by T-017, a local no-brain check covering S1 and S3–S4 (S5 only for fidelity). The provided excerpt does not account for S2. |
| Theorem 2.3, after-q=2 | CANDIDATE_LEMMA, 候选关闭 | Hypotheses (lex-minimal CE among all graphs, exactly two components) are missing. "Does not close the rest of Thm 2.3" is missing. False sentences A-1, B-1, B-2 remain in the artifact. |
| Theorem 2.5 reconstruction | CANDIDATE_RESULT_RECONSTRUCTION, three MAJOR LEFT_STANDING | IDs unnamed. B-5 additions were not disclosed. T-023 reviewed pre-repair text. |
| PC1 | CANDIDATE_LEMMA, "经典 Euler" | No citation. Repair checked locally only. |
| PC2 | Lumped with PC3.P and PC4 | Contingent on C1/C2 staying PASS_WITH_CAVEATS. No contraction transfer of Lemma 2.1 / Cor 2.2. No transfer to Model CP. |
| PC3.P | Lumped | Contingent on Heckman–Krakovski (METADATA lock only, discharging not re-read) and on PC2.2. 3-connectivity not dropped. |
| PC3.CP | HYPOTHESIS_PACKAGING_ACCEPTED, no Cor 2.2 | Hypothesis rests on the Model C half of the Theorem 2.5 reconstruction. The unique-bridge alternative is not applied to Model P. |
| PC4 | Not a new theorem | Candidate for the application only. Bound holds vacuously for cubic CEs (n≥8), so it gives no pruning for cubic planar CEs. |

## 5. Adversarial tests performed

- **Empty verified_results.** The state excerpt shows empty lists. Every lemma entry has `promoted:false, locked:false, encoded_into_n60:false`. No draft sentence claims a lock.
- **TIMEOUT/UNSAT language.** I scanned every UNSAT, 已排除, 下界, TIMEOUT and INCONCLUSIVE mention. All are negated, with no positive use. T-011 is labelled "TIMEOUT/INCONCLUSIVE" though it was killed (acceptable under the definitions, imprecise as to cause).
- **Literature versus registry.**
  - The Markström bullet is the exact inverse of the registry ("found none").
  - "已核实" is stronger than `peer_reviewed:false`, "no certificate".
  - The Carr ID differs.
  - HK, Dowden, the withdrawals, the forum claim and the registry timestamps match.
  - The Ballester withdrawal rests on a secondary wiki record, which the draft does not say.
  - arXiv:2611.30718 is not in the materials and was not re-checked.
- **T-020.**
  - At 10:28:55 the PIDs 11428, 11450 and 94717 were alive and the result file was absent.
  - 4074 gold-like files is consistent with 3996 earlier, but "gold-like JSON" and `tmp_gold_graphs` may not be the same counting rule. Neither number is a bound.
  - The state's ps row shows lstart 07:59:40 and etime 01:57:59 (about 7079 s), against the official start 07:12:09 and the child's 9000 s budget. That does not match "past expiry" on the process's own clock. The state note attributes it to a box-clock/pause discrepancy, which is unverified.
  - The 09:44:09 wrapper-kill time passed with the process alive.
- **T-012.** The pidfile 769199 is dead, stderr is empty, there is no g420 result, and stdout stops at START with `sat_time_limit=None`. The cause (box refresh) is inferred. Separately, g420 is 3-connected cubic planar, so under the locked Heckman–Krakovski metadata it cannot be a CE. No T-012 outcome bears on the conjecture. This is a reading of the registry, not a re-check.
- **Section 3 heading versus body.** The heading is contradicted by the body. Section 7 has the same pattern.
- **Hashes and cost.** T-032, T-033, T-027, T-034 and the four tool hashes match the draft. The ledger sum and $92.5748 match. The T-005B provenance does not appear in the ledger.
- **Stale state notes.**
  - `pending_gates` T-024 still says GAP_REPAIRABLE, against PC1 ACCEPT_WITH_CAVEATS at T-028.
  - The T-009 and T-016 notes still say after-q=2 is "slightly compressed". They predate T-033.
  - The draft correctly does not copy these.
- **Self-certification.**
  - T-034 and the T-027/T-032 self-tests use graphs containing K₄ blocks (hence C₄), so they cannot falsify any lemma.
  - T-017, T-019 and T-028 were local line-checks with no external brain.
  - "Not encoded into n=60" rests on state flags and a hash match. I did not read the encoder source. The hash shows only that the file is unchanged since ORCH hashed it.

## 6. Blocking issues

No FATAL issues.

- **B-01 · MAJOR · Section 2, Markström bullet**
  - Gap: Draft says "Markström：存在 3-连通立方图在 N≤52 上避开 {C4, C8, C16}，因而在该 3-连通限定下 f(4)≥54。" The registry says he "looked for cubic graphs with no cycles of lengths 4, 8, 16; found none; and searched all N≤52", and that absence of a file means "there are no 3-connected cubic graphs of that order avoiding those cycles". The draft asserts existence where the source asserts non-existence, and the stated f(4)≥54 would not follow. f(4) is also undefined in the draft.
  - Fix: R1.
- **B-02 · MAJOR · Section 2 heading and the n≤15 and n≤28 bullets**
  - Gap: Draft says "已核实到 n≤15 必有 2^k-圈" and "已核实到 n≤28" under "已核实的最新文献". The registry records author-reported searches (Markström quoting Royle), `peer_reviewed:false`, no certificate, refereeing unconfirmed. LOCKED_FROM_PRIMARY_TEXT locks what the source says, not a team-verified fact.
  - Fix: R2.
- **B-03 · MAJOR · Section 10, item 2**
  - Gap: Draft says "仅在独立的平面限制搜索中考虑已修补的 PC1 及 PC2 / PC4 候选剪枝". The header says "未锁定引理不得编进求解器". PC1–PC4 are all unlocked. "已修补" also reads as promotion.
  - Fix: R3.
- **B-04 · MINOR · Section 3 heading (and H1)**
  - Gap: "已取得的已验证数学结论" contradicts the empty verified_results and the table below it. The H1 says "最终报告" while the status line says working draft.
  - Fix: R4, R13.
- **B-05 · MINOR · Section 7 heading and body, plus PC1 rows in Sections 3 and 8**
  - Gap: "SCOUT 终审" is in the heading, but T-036 has not reported. The non-novelty assertions are made before T-036. "经典 Euler" has no source or registry entry.
  - Fix: R5.
- **B-06 · MINOR · Section 3 table rows for PC2, PC3.P, PC3.CP, after-q=2, Thm 2.5**
  - Gap: Dropped contingencies and hypotheses, as listed in Section 4 above. Thm 2.5 IDs are unnamed.
  - Fix: R6.
- **B-07 · MINOR · Section 3, after-q=2 and Thm 2.5 rows**
  - Gap: "候选关闭" and "接受 MINOR 修补" do not disclose that the artifact (sha 90f5…) still contains literally false sentences (T-033 A-1, B-1, B-2) and new mathematics (B-5) added after T-023's independent review.
  - Fix: R6.
- **B-08 · MINOR · Section 3, credentials column**
  - Gap: T-005 is cited as a credential though its calls failed. T-017, T-019 and T-028 are local no-brain checks. T-005B has no ledger row. Full C4 has no stated status.
  - Fix: R7.
- **B-09 · MINOR · Sections 1, 5, 9 (T-020 timing and guards)**
  - Gap: The ps/etime inconsistency (about 7079 s of etime against a 9000 s budget; lstart 07:59:40 against the official 07:12:09 start) is omitted. "护栏通过" (T-025, 06:45) predates the 07:06 refresh and venv rebuild and does not explain survival past 09:44:09. The draft calls 10:00 a "硬截止" while deliberately not enforcing it.
  - Fix: R8.
- **B-10 · MINOR · Sections 1, 5, 8 (T-012, T-011 cause)**
  - Gap: "进程被杀" and "被中途杀死" assert a cause that was not independently established. Observed: dead pid, no result, empty stderr.
  - Fix: R9.
- **B-11 · MINOR · Section 2, preprint list**
  - Gap: Draft cites "Carr arXiv:2605.22844v1". The registry extract lists Carr only as arXiv:2508.19302. The materials do not reconcile this. Either the registry extract is incomplete or the ID is wrong.
  - Fix: R11.
- **B-12 · MINOR · Section 2, Dowden and withdrawn claims**
  - Gap: "Theorem 2" is attributed to J. Graph Theory 83(3), but only arXiv v1 was read and the journal PDF was not obtained. The Ballester withdrawal rests on a secondary wiki record. The draft says neither.
  - Fix: R12.
- **B-13 · MINOR · Section 4**
  - Gap: "排除带 2^k-圈的立方二分图" overstates what a file count shows. Per-file gold rejection is not checked (T-037 pending).
  - Fix: R10.
- **B-14 · MINOR · Sections 1, 5, 6**
  - Gap: "黄金验证器已独立复现" has no EMPIRICAL qualifier. The runner and child script hashes are missing from the code inventory. "VERIFIED" is not scoped to the CNF. "Not encoded" is a state-flag attestation.
  - Fix: R14, R15.
- **B-15 · MINOR · Header, footer, state file**
  - Gap: The footer limits re-check to Sections 2, 3, 5, 6, 7, 10, but time-stamped T-020/T-012 status also sits in Sections 1, 4, 8, 9. The draft says 10:20 and 10:26:19 for the same rewrite. The state's pending_gates notes are stale (T-024, T-009, T-016).
  - Fix: R13. ORCH should annotate the stale notes before regenerating from them.

## 7. Required wording fixes

These are report edits and add no mathematics.

- **R1 (Section 2, Markström):** "Markström 的数据页（作者维护，无证书）称，他搜索了 N≤52 的立方图（文件约定为 3-连通立方图），未发现任何避开 {C4, C8, C16} 的图，登记表据此记 implied_f4_lower_bound=54（f(4) 须按登记表原文定义，否则删去该记号）。Exoo 后来给出 78 阶这样的图。这不是“≤52 阶立方图都含 2^k-圈”的验证（C32 仍可能存在），也不抬高立方反例阶 30 的下界。LOCKED_FROM_PRIMARY_TEXT 只表示该页面的陈述已登记，不是本团队核验的结论。"
- **R2 (Section 2):** Rename the heading to "2. 文献登记状态（登记表记录，非本团队核验）". Replace "已核实到 n≤15" with "Markström（Congr. Numer. 171, 2004）引用 Royle 的计算搜索，报告 n≤15 无反例，故反例阶至少 16。这是作者自报结果，无证书，审稿情况未确认，本团队未复核。不要锁定 17。" Use the same pattern for n≤28 and the 30 bound.
- **R3 (Section 10, item 2):** "2. PC1–PC4 均为未锁定候选，本报告不建议把它们编进任何求解器，包括平面限制搜索。是否使用须待将来的锁定审查另行决定。"
- **R4 (Section 3 heading):** "3. 候选结果与审稿状态（verified_results 为空，本团队无已验证数学结论）". Make the H1 consistent with the status line ("工作草稿").
- **R5 (Section 7):** Heading "7. 原创性评估（ORCH 暂定，SCOUT T-036 终审待并入）". Replace "均为对已有文献的候选补全或迁移" with "在 T-036 回执前，本报告不对这些项的新颖性下结论，它们仍为 CANDIDATE_RESULT。PC1 的陈述是 Euler 公式的标准推论，本报告未给出文献出处，登记表中无对应条目，仍为 CANDIDATE_LEMMA。"
- **R6 (Section 3 table cells):**
  - after-q=2: "假设：全体有限简单图中的字典序极小 CE，G−c 恰有两个分支。仅在 Cor 2.2 / Lemma 2.1 以当前候选级别成立时才成立，且不单独闭合定理 2.3 其余部分。T-033 §6 的 MINOR 措辞缺陷（含 A-1、B-1、B-2 三处字面错误）仍留在稿件 proofs/R06_THEO_T-032_dd_residuals.md 中，尚未修订。"
  - Thm 2.5: "三项 MAJOR 保留意见（THM25-RECONSTRUCTION、THM25-SCOPE、NOT-A-LOCKED-THEOREM）均 LEFT_STANDING，T-033 接受的 MINOR 修补不关闭其中任何一项。修补含新写出的数学内容（S6 空性计算、S7 手工核对，T-033 B-5）。T-023 独立审阅的是修补前的 T-018 文本。"
  - PC2: "以 C1/C2 保持 PASS_WITH_CAVEATS 为条件。不迁移 Lemma 2.1 / Cor 2.2，不迁移到 Model CP。"
  - PC3.P: "以 Heckman–Krakovski（仅 METADATA 级锁定）与 PC2.2 为条件，不去掉 3-连通。"
  - PC3.CP: "以“定理 2.5 重构的 Model C 部分可迁移”为假设，该重构本身带三项 MAJOR 保留意见。"
  - Theorem 2.3 q=3: add a row "定理 2.3 的 q=3 残项：T-017 本地行审（S1、S3–S4）候选关闭，未锁定"。
- **R7 (credentials):** "C1–C4：T-003-RETRY 提出，T-005B 审阅（T-005 两次调用失败，不计入凭证；T-005B 的审阅方式在账本中无记录）。" Also: "T-017、T-019、T-028 为本地行审，未调用外脑。" State the status of full C4, or say its status is not recorded.
- **R8 (Section 5, T-020):** "注：ps 显示进程 lstart 为 07:59:40，etime 约 01:57:59（约 7079 秒），与官方启动时刻 07:12:09 及 ORCH 时钟不一致，原因（箱体时钟或暂停）未核实。“已过官方到期时刻”以 ORCH 时钟为准，不是进程自身时钟的测量。T-025 的护栏 PASS（06:45）早于 07:06 箱体刷新与 venv 重建，只覆盖当时的脚手架。本草稿不解释 09:44:09 包装器时刻后进程仍存活的原因。"
- **R9 (T-012, T-011):** "进程已不存在（历史 pid 769199），无结果文件；ORCH 认为系 07:06 箱体刷新所致，该因果未经独立核实。分类 INCONCLUSIVE，不是已排除，也不是反例。"
- **R10 (Section 4):** Replace "这只说明搜索仍在枚举并排除带 2^k-圈的立方二分图" with "这只说明求解器仍在产生被黄金验证器拒绝的 SAT 模型，并据此添加阻断子句（逐个文件的拒绝结论待 T-037 复核）。这不构成 n=60 无反例的证明，也不是下界。"
- **R11 (Carr):** "Carr 条目须与登记表一致（登记表摘录为 arXiv:2508.19302）。若另有 arXiv:2605.22844v1，须在登记表补条目并注明内容。"
- **R12 (Dowden, withdrawals):** "Dowden 定理 2 的编号与陈述取自 arXiv:1512.04385v1，期刊版未取得、未核对。" And: "Duran Ballester 一项的撤回依据为次级 wiki 记录，未重读稿件。"
- **R13 (footer and header):** "T-035/T-036/T-037 回执并入后须再核全部各节，尤其第 1、4、5、8、9 节中带时间戳的 T-020/T-012 状态。" Use one timestamp for the Phase 4 rewrite (10:20 trigger, 10:26:19 snapshot).
- **R14 (Section 1):** "黄金验证器的自检与超时补丁已由团队内另一任务重跑复现（EMPIRICAL_OBSERVATION，非外部独立验证，非引理 PASS）。"
- **R15 (Sections 5 and 6, optional):** "drat-trim VERIFIED 只表示该 CNF 的不可满足性证明通过检查，不证明编码忠实于原问题。" In the code inventory, add hashes for the T-020 runner and child scripts and for `run_gold_one.py`, or state that they were not hashed.

## 8. Explicit non-actions

- Nothing was promoted and nothing was locked. Every ACCEPT_WITH_CAVEATS, CANDIDATE_RESULT, CANDIDATE_LEMMA, HYPOTHESIS_PACKAGING_ACCEPTED and CANDIDATELY_CLOSED item stays at candidate strength.
- Nothing was encoded into T-020, n=60 or any solver. B-03 requires removal of the draft's own encoding recommendation.
- T-020, T-011 and T-012 were not touched, signalled, retuned or restarted. No n=62, g450 or second n=60 is requested.
- No new hypothesis or theory patch is requested. T-033's optional MINOR wording items are not gating.
- The counts 3996 and 4074, the dead T-012 pid and the missing result files are not treated as a bound, as UNSAT, or as "excluded".