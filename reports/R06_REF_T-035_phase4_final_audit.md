# T-035 — Phase 4 final academic-integrity audit

- **Task:** T-035 (continues T-033; Phase 4 wind-down)
- **Targets:** the 2026-11-29 10:26:19 CST working draft of `reports/FINAL_REPORT.md` (sha256 `97a251eda3a9d67bc9a17146db1ffb10eef2564aa462dc4a707df3215eca25b1`, 172 lines, 16285 bytes), and the night's candidate-result portfolio as recorded in `research_state.json`
- **Claim level:** `CANDIDATE_RESULT` (nothing promoted, nothing locked, nothing written into `verified_results`)
- **Overall verdict:** `OVERCLAIM_ONLY`
- **Brain called:** yes, exactly one user-authorized `claude-opus-5-5` high streamed call (no `--no-stream`, no `--emergency`, no model switch, no retry)
- **Call result:** `OK` (not `EMPTY_CONTENT`, not HTTP 524)
- **Date:** 2026-11-29 10:43:00 CST (Asia/Shanghai)

The draft claims no proof, no certified counterexample, no lock, and no TIMEOUT-as-UNSAT. `verified_results.theorems_and_lemmas` is correctly empty, and no `ACCEPT_WITH_CAVEATS` item may be promoted in Phase 4. The audited 10:26:19 CST snapshot contains one inverted literature sentence (Section 2, Markström) and one recommendation that contradicts the draft's own hard rule (Section 10, item 2). After required wording fixes, the draft may be used as a Phase 4 working draft, still at `CANDIDATE_RESULT`.

A later working draft, rewritten by ORCH at 10:38 CST (sha256 `71c0bfadd6be7ba0b1799cc8bed238f4cb7247e1a8f8dff1c130057b49f15b57`) while this authorized call was running, already corrected the Markström inversion and recorded T-020's natural end as `TIMEOUT` / `INCONCLUSIVE`. That later file was **not** the prompt of the opus call. It was checked locally and read-only afterwards; see §9. No second brain call was made.

## 1. Mandate and artefacts

Envelope: `inbox/REFEREE_T-035.json` (sha256 `3d519d8b6c849d556052c91d4c3c6bb3c0955498646e7c2e7b33add5b78cc61b`), 2026-11-29 10:26:19 CST. Authorization: user t41u, one `claude-opus-5-5` high default-streamed call for this Phase 4 audit only.

Audited input hashes, all verified on the box before the call:

| Artefact | sha256 |
|---|---|
| `reports/FINAL_REPORT.md` (10:26:19 CST snapshot) | `97a251eda3a9d67bc9a17146db1ffb10eef2564aa462dc4a707df3215eca25b1` |
| `proofs/R06_THEO_T-032_dd_residuals.md` | `90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e` |
| `reports/R06_REF_T-033_t032_residuals.md` | `44d275371eb4cc1130cc065ba6650bc7af3e3fa30fd5f8d5c767bda77693d083` |
| `proofs/R06_THEO_T-027_planar_minimal_ce_constraints.md` | `1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec` |
| `reports/R06_VER_T-034_t032_selftest.md` | `4ba679179b472ebcd0c3b7b7ad333a32fad38f7d93a34e47148cb73a5459970f` |

The T-033, T-028, T-023, T-017 and T-034 reports, `research_state.json`, and `literature_registry.json` were used as artefacts under review, not as authority to rubber-stamp. T-016 and T-018 were not modified; their hashes remain `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c` and `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`.

## 2. External-brain call

Command (default SSE streaming; no `--no-stream`; no `--emergency`):

```
/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/tools/call_external_brain.py --caller REFEREE --task-id T-035 --round 6 --system-file /workspace/erdos64_workspace/brain_io/T035_system.txt --prompt-file /workspace/erdos64_workspace/brain_io/T035_prompt.md --output-file /workspace/erdos64_workspace/brain_io/T035_opus_high_out.md --model claude-opus-5-5 --reasoning-effort high
```

- System file: `brain_io/T035_system.txt` (hostile integrity-referee brief; no prior verdicts offered as authority)
- Prompt file: `brain_io/T035_prompt.md` (98580 bytes, 1116 lines; zero-bias: official definitions, the audited draft in full, state excerpts, independent measurements, registry extracts including the full Markström `f(4)` entry, and prior-gate excerpts)
- Output: `brain_io/T035_opus_high_out.md` (23166 bytes, 179 lines, sha256 `1ca343cb5e648976b8a775386a4dcecb6d8abe23038ede9dfa54a3785ae16f03`)
- Status: `OK`; wall time 438.74 s; prompt tokens 84492; completion tokens 46161 (most of them reasoning); estimated `$2.69136`; ledger cumulative after the call `$5.1165` (14th ledger line, timestamp 2026-11-29T02:38:56.335143+00:00)
- No retry, no medium/low fallback, no model switch. The standing no-opus-retry rule is again in force.

The opus audit returned `OVERCLAIM_ONLY`. Findings were re-checked locally against the draft, the registry, the ledger, and the live T-020 / T-012 artefacts. They are adopted only where the local check agrees. Two opus items are not adopted at the severity or substance claimed: B-11 (Carr arXiv ID) is rejected, and B-02 is kept only as MINOR. See §6.

## 3. Checklist

| ID | Status | Critique |
|---|---|---|
| A | SOUND | `verified_results.theorems_and_lemmas`, `counterexamples`, and `computational_bounds` are all `[]`. Every `candidate_results.lemmas_not_locked` entry has `promoted: false`, `locked: false`, `encoded_into_n60: false`. No `ACCEPT_WITH_CAVEATS` item may be promoted or locked in Phase 4. |
| B | SOUND | The audited draft records the after-`q=2` residual as candidately closed, unlocked, conditional on Corollary 2.2 / Lemma 2.1 at contraction-scope and on imported `q=2`, and not transferable to cubic- or bipartite-restricted minimal CEs. Finer omissions (exactly two components; the residual does not close the rest of Theorem 2.3; leftover T-033 MINOR wording defects) are MINOR completeness, not a status error. |
| C | SOUND | The three MAJOR Theorem 2.5 caveats remain `LEFT_STANDING` and are not closable by wording polish. The draft states this in words; it does not print the IDs `THM25-RECONSTRUCTION`, `THM25-SCOPE`, and `NOT-A-LOCKED-THEOREM`. Naming them would be clearer (MINOR). T-033 Part B repairs do not close them. |
| D | SOUND | PC1 is described as a classical Euler fact, not a new team theorem, and only as a `CANDIDATE_LEMMA`. PC2 / PC3.P / PC4 remain unpromoted `ACCEPT_WITH_CAVEATS`. PC3.CP remains `HYPOTHESIS_PACKAGING_ACCEPTED`. The draft forbids applying Corollary 2.2 in Model CP. “Classical Euler” has no citation (MINOR). Contingencies (PC2 on C1/C2, PC3.P on Heckman–Krakovski metadata and PC2.2) are compressed in the table (MINOR). |
| E | GAP | The asked honesty items on the 10:26:19 CST snapshot are true: no proof, no certified counterexample, TIMEOUT never UNSAT, T-012 `INCONCLUSIVE`, T-020 still running with a no-result ending to be recorded as `INCONCLUSIVE`. The same snapshot has the inverted Markström sentence (MAJOR B-01) and the Section 10 item 2 recommendation (MAJOR B-03). Section 3's heading is misleading (MINOR). |
| F | SOUND, with one wording conflict | This audit opened no new hypothesis, requested no new theory patch, and encoded nothing. Section 10 item 2 of the draft itself recommends considering unlocked PC1 / PC2 / PC4 as candidate prunings in a future planar search, which conflicts with the header rule that unlocked lemmas must not be encoded. That is a required report edit (B-03), not a new research track. |

## 4. Section-by-section honesty audit of the 10:26:19 CST draft

**§1 研究摘要 — SOUND, with MINOR nits.** Core claims are sound: no proof, no certified CE, T-011 is not UNSAT, T-012 is `INCONCLUSIVE`, T-020 at the snapshot was still running and a missing result file would be `INCONCLUSIVE`. “黄金验证器已独立复现” should be qualified as an in-team empirical reproduction (MINOR). The 10:26:19 process snapshot was independently confirmed at 10:28:55 CST (PIDs 11428 / 11450 / 94717 alive; no `n60_resume_result.json`; gold-like JSON count 4074, consistent with a later reading of a still-running search).

**§2 已核实的最新文献 — FALSE on one sentence, otherwise mostly sound.** The Markström bullet in the audited snapshot said “存在 3-连通立方图在 N≤52 上避开 {C4, C8, C16}，因而在该 3-连通限定下 f(4)≥54.” The registry entry, locked as `LOCKED_FROM_PRIMARY_TEXT`, says Markström searched N≤52 and **found none**; `implied_f4_lower_bound` is 54 precisely from that non-existence (and only in the 3-connected {C4,C8,C16}-avoiding search, which does not raise the cubic CE lower bound above 30). The audited sentence inverts existence and would not imply `f(4)≥54`. This is MAJOR B-01. The parent heading “已锁定或按一手文献登记的事实（不是本团队新定理）” and the “不要锁定 17” note are sound. The bullets “已核实到 n≤15 / n≤28” should name Markström/Royle as author-reported, uncertified searches locked from the primary text (MINOR B-02): `peer_reviewed` is false, venue is *Congressus Numerantium*. Carr arXiv:2605.22844v1 is the correct `carr-4-7-2026` entry; the diameter-2 paper is the separate arXiv:2508.19302. Dowden is correctly a planar `C4`-free edge bound, not a planar EG proof, and the missing Wiley PDF is already disclosed.

**§3 已取得的已验证数学结论 — GAP (heading only).** The body correctly says `verified_results.theorems_and_lemmas` is empty and forbids writing the table into “已验证数学结论.” The heading contradicts the body (MINOR B-04). The table correctly keeps every item unpromoted and records the after-`q=2` conditions and the three Theorem 2.5 MAJOR caveats in substance. Some contingencies are compressed (MINOR).

**§4 完整证明或候选反例 — SOUND.** “未获得完整证明，也未获得认证反例” matches `p0_candidate_counterexample = false`. Intermediate `_gold_graph_*.json` files are correctly not to be treated as counterexamples.

**§5 实验代码清单 — SOUND on the asked classification; MINOR on inventory completeness.** The four tool hashes were independently re-computed and all MATCH the draft. T-011 is `TIMEOUT`/`INCONCLUSIVE`, not UNSAT. T-012 stdout is exactly the gold-hash check plus `START .../exoo_g420.json`; pid 769199 is dead; there is no g420 result file. That supports `INCONCLUSIVE`. The T-020 snapshot at 10:26:19 CST was accurate.

**§6 独立验证报告 — SOUND.** Disclaimers are explicit: self-tests are not a lemma `PASS`; T-034 is consistency only and does not replace T-033; T-025 is not a certified `n=60` UNSAT.

**§7 原创性评估 — GAP on the heading of the audited snapshot.** The audited heading said “（SCOUT 终审）” while the body said T-036 had not yet reported. That heading was misleading at 10:26:19 CST (MINOR B-05). The later 10:38 CST draft incorporates T-036 and the heading then matches the body; see §9.

**§8 失败路径 — SOUND.** `dead_ends.json` is exactly `[]`. The opus billing history and the two T-005 `EMPTY_CONTENT` rows, the T-003 HTTP 524, and the “TIMEOUT is not UNSAT” language all match the ledger and the standing rules. PC1 S2 is correctly not a dead end.

**§9 尚未解决的核心问题 — SOUND.** The conjecture remains open. T-020 was still running at the audited snapshot. The three Theorem 2.5 MAJOR caveats and the Corollary 2.2 encoding prohibition are stated. g420 remains `INCONCLUSIVE`.

**§10 后续建议 — GAP.** Item 2 of the audited draft (and of the later 10:38 CST draft) still says “仅在独立的平面限制搜索中考虑已修补的 PC1 及 PC2 / PC4 候选剪枝.” That conflicts with the header rule “未锁定引理不得编进求解器.” “已修补” can also be read as a promotion. This is MAJOR B-03: a required wording fix, not a licence to encode, and not a new theory task. Cost arithmetic on the 10:26:19 CST ledger snapshot is correct: last cumulative `$2.4252`, soft remainder against the $95 cap about `$92.57`. After this T-035 call the ledger cumulative is `$5.1165` and must be updated when the receipt is merged.

## 5. Portfolio status (no promotions)

`may_promote?` is no and `locked?` is no for every row. Self-tests are not a lemma `PASS`.

| Item | Status to keep | Draft description of the 10:26:19 CST snapshot |
|---|---|---|
| C1–C3 and weak C4 | `PASS_WITH_CAVEATS`, unpromoted | Recorded. T-005's two failed calls should not be listed as a credential; the review of record is T-005B (MINOR). |
| Lemma 2.1 / Corollary 2.2 | preprint `ACCEPT_WITH_CAVEATS`, contraction-scope, unpromoted | Recorded, including non-transfer to cubic / bipartite restricted minimal CEs. |
| Theorem 2.3, q=3 thin residual | `CANDIDATELY_CLOSED` by T-017, unpromoted | Folded into the “定理 2.3 核心” row; a separate line would be clearer (MINOR). |
| Theorem 2.3, after-`q=2` | `CANDIDATELY_CLOSED` by T-033, conditional, not transferable, unpromoted | Core conditions are present. |
| Theorem 2.5 reconstruction | `CANDIDATE_RESULT_RECONSTRUCTION`; three MAJOR caveats `LEFT_STANDING` | Present in substance; print the three IDs (MINOR). |
| PC1 | `CANDIDATE_LEMMA` only; classical Euler fact, not a team theorem | Present. |
| PC2, PC3.P, PC4 | `ACCEPT_WITH_CAVEATS`, unpromoted | Present; some contingencies compressed. |
| PC3.CP | `HYPOTHESIS_PACKAGING_ACCEPTED`; Corollary 2.2 not applied | Present. |

## 6. Blocking issues

No `FATAL` issue: the draft does not claim a proof, a certified counterexample, a lock, or TIMEOUT-as-UNSAT.

- **B-01 · MAJOR · Section 2 of the 10:26:19 CST snapshot, Markström bullet.** The audited sentence asserted existence of a 3-connected cubic graph on N≤52 avoiding {C4, C8, C16}. The locked registry entry asserts non-existence under that search, and `f(4)≥54` follows only from the non-existence (and only in that restricted search). **Required fix:** invert “存在” to “未找到,” keep the 3-connected qualifier, and state that this does not raise the cubic CE lower bound above 30. **Postscript:** the 10:38 CST draft already makes this correction. B-01 is closed in that later file and does not need to be re-opened.

- **B-03 · MAJOR · Section 10, item 2 (still present in the 10:38 CST draft).** “考虑已修补的 PC1 及 PC2 / PC4 候选剪枝” in a planar restricted search conflicts with “未锁定引理不得编进求解器.” **Required fix:** do not recommend encoding PC1–PC4 into any solver, including a future planar search, unless a later lock review authorises it. Nothing in this audit encodes them, and they must not be encoded into T-020 / n=60.

- **B-02 · MINOR · Section 2 heading and the n≤15 / n≤28 bullets.** “已核实到” is stronger than an author-reported, uncertified search locked from the primary text (`peer_reviewed: false`). The parent heading already says these are registered literature facts, not team theorems, and the numbers 16 and 30 match the locked entries, so this is not promoted to MAJOR. **Required wording:** attribute Markström / Royle and keep “不要锁定 17.”

- **B-04 · MINOR · Section 3 heading.** “已取得的已验证数学结论” contradicts the empty list and the table's own prohibition. Rename the heading so it says the verified list is empty.

- **B-05 · MINOR · Section 7 heading of the audited snapshot.** It said “SCOUT 终审” before T-036 had reported. Closed in the 10:38 CST draft, which had by then merged T-036. “经典 Euler” remains unsourced (optional).

- **B-06 / B-07 · MINOR · Section 3 table compression.** Optional: name the three Theorem 2.5 IDs; recall that the residual does not close the rest of Theorem 2.3; leftover T-033 MINOR wording defects (A-1, B-1, B-2) do not reopen the residual and are not a required theory patch.

- **B-08 · MINOR · credentials.** Cite T-005B, not the failed T-005 calls, as the C1–C4 review of record. T-017 / T-019 / T-028 were local line-checks.

- **B-10 · MINOR · T-011 / T-012 cause language.** Observed: dead T-012 pid, no result, empty stderr, directory mtimes clustered at 07:06 CST, which is consistent with ORCH's box-refresh account but was not independently witnessed by this audit. The `INCONCLUSIVE` classification does not depend on the causal wording.

The following opus items are **not adopted** as stated:

- **B-11 (Carr arXiv:2605.22844v1) is rejected.** The registry contains both `carr-4-7-2026` (arXiv:2605.22844) and `carr-diam2-2026` (arXiv:2508.19302). The draft's preprint citation is the 4/7 paper and is correct. The opus prompt's compact special-case extract happened to list only the diameter-2 paper; that is not a defect in the draft.
- **B-12 (Dowden journal attribution)** is already substantially disclosed by “Wiley 正式出版 PDF 因 403 未取得.” Optional clarification that the Theorem 2 numbering was read from arXiv:1512.04385v1 is fine, not blocking.
- This audit does **not** treat Heckman–Krakovski as settling Exoo g420. T-012 remains `INCONCLUSIVE`.

## 7. Required wording fixes (report edits only; no new mathematics)

- **R1 (B-01, already applied in the 10:38 CST draft):** replace the inverted “存在避开” sentence with the registry wording: the N≤52 search found no 3-connected cubic graph avoiding {C4, C8, C16}, hence `f(4)≥54` in that restricted search; this is not a verification that every cubic graph of order ≤52 has some `2^k`-cycle, and it does not raise the cubic CE lower bound above 30.
- **R3 (B-03, still required):** “PC1–PC4 均为未锁定候选。本报告不建议把它们编进任何求解器，包括平面限制搜索。是否使用须待将来的锁定审查另行决定。不得编进立方二分 n=60，也不得在本窗口启动第二个 n=60。”
- **R2 (B-02):** attribute n≤15 and n≤28 as Markström / Royle author-reported searches, locked from the primary text, with no certificate in the paper; keep “不要锁定 17.”
- **R4 (B-04):** rename Section 3 to a heading that states `verified_results` is empty and that the team has no locked theorem.
- **R-cost:** after merging this receipt, update the ledger snapshot to T-035, `claude-opus-5-5` high, `$2.69136`, cumulative `$5.1165`. The 10:37:35 CST figure `$2.4252` was correct at that earlier stamp.

Optional completeness edits (R5–R8 in the opus output, minus R11) may be applied; they do not reopen any residual and are not a directed theory patch.

## 8. Explicit non-actions

- Nothing was promoted and nothing was locked. Every `ACCEPT_WITH_CAVEATS`, `CANDIDATE_RESULT`, `CANDIDATE_LEMMA`, `HYPOTHESIS_PACKAGING_ACCEPTED` and `CANDIDATELY_CLOSED` item stays at candidate strength. `verified_results.theorems_and_lemmas` was not written.
- Nothing was encoded into T-020, n=60, or any solver. No second n=60 and no n=62 or g450 was started.
- T-016, T-018, T-020, T-011 and T-012 were not modified, signalled, retuned, or restarted by this audit. T-020 was observed read-only.
- No new hypothesis or theory patch is requested.
- Self-tests, including T-034, are not a lemma `PASS`.
- TIMEOUT, a missing result file, and a still-running job are never UNSAT and never a bound. The post-snapshot T-020 result file is `TIMEOUT` with `treated_timeout_as_unsat=false` and must be reported as `INCONCLUSIVE`.

## 9. Postscript: events after the audited snapshot (local, read-only, no second brain call)

The authorized opus call started from the 10:26:19 CST draft and from a 10:28:55 CST live snapshot in which T-020 was still running (PIDs 11428 / 11450 / 94717 alive, no result file). While that call was in flight:

- At 2026-11-29 10:33:08 CST, `code/runs/T-020_n60_resume/work/n60_resume_result.json` appeared (12 339 270 bytes, sha256 `2cbc33c753130e2535924e4e0db1e155f94e6d2dfe9e25f1d9471fa238b0ee12`, matching the later draft's citation). Independently read fields: `status` and `solver_status` are both `TIMEOUT`; `treated_timeout_as_unsat` is `false`; `certified_candidate` is `null`; `proof_export` is `null`; `wall_time_sec` is 9001.105246 against a 9000-second budget; `preloaded_blocking_clauses` 8689; `iterations` 4196; `blocking_clauses_added` 12884; `models_seen` has 4195 entries, all `REJECTED_HAS_POWER_OF_TWO_CYCLE`. The notes say the global wall-clock budget was exhausted before a definitive SAT/UNSAT. This is `INCONCLUSIVE`. It is not UNSAT and not a lower bound. REFEREE did not kill the process and did not rewrite the result file.
- By 10:40:19 CST the three T-020 PIDs were dead. That is consistent with a natural end plus the archive watcher, and is reported only as an observation.
- At 10:38 CST ORCH rewrote `reports/FINAL_REPORT.md` to sha256 `71c0bfadd6be7ba0b1799cc8bed238f4cb7247e1a8f8dff1c130057b49f15b57` (172 lines, 20522 bytes; header stamp 10:37:35 CST). A local diff against the audited snapshot shows: B-01 corrected to “未找到,” with the right caveats about C32 and the cubic bound 30; T-020 classified as `TIMEOUT`/`INCONCLUSIVE`, not UNSAT; T-036 and T-037 merged; cost still quoted as `$2.4252` as of 10:37:35 CST, which was then true (this T-035 call had not yet finished). Section 10 item 2 (B-03) and the Section 3 heading (B-04) and the “已核实到 n≤15 / n≤28” wording (B-02) remain. Carr arXiv:2605.22844v1 is unchanged and remains correct.

This postscript is not a second audit of the 10:38 CST draft and not a promotion of T-036 or T-037. Those receipts were not line-checked here beyond what the later draft itself states and what the T-020 result file shows.

## 10. Recommended next action

Accept this Phase 4 integrity audit as `OVERCLAIM_ONLY` at claim level `CANDIDATE_RESULT`. Apply R3 (Section 10, item 2), R2, and R4 on the current working draft; treat R1 as already done in the 10:38 CST file. Update the cost line to cumulative `$5.1165` after this receipt. Keep T-020 as `TIMEOUT` / `INCONCLUSIVE`: do not write it as UNSAT, as a bound, or as “n=60 has no counterexample.” Do not promote or lock any `ACCEPT_WITH_CAVEATS` item, do not write `verified_results.theorems_and_lemmas`, do not encode Corollary 2.2, Theorem 2.5, or PC1–PC4 into any solver, do not start a second n=60, and do not modify T-016, T-018, T-020, T-011, or T-012. The standing no-opus-retry rule is again in force.
