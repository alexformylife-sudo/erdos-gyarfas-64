# T-036 SCOUT: Phase 4 literature refresh and originality close-out

- Task: T-036 / R06-SCOUT-T-036 (continues T-022)
- Agent: SCOUT
- Checked: 2026-11-29 10:31:08 CST (Asia/Shanghai)
- Official-page / literature result: **NO_MATERIAL_CHANGE** since T-022 (2026-11-29 06:19:26 CST)
- Originality result: tonight’s candidate write-ups are **not** new locked team theorems; the FINAL_REPORT draft mostly respects this, with **one required wording fix** in §2
- External brain: not called
- T-011 / T-012 / T-020: not touched
- `literature_registry.json`: not rewritten (no material new fact)

## 1. Official page, history, forum (re-fetched)

All three official URLs returned HTTP 200 (`cache-control: no-store`).

| Check | Result at this pass | vs T-022 |
|---|---|---|
| https://www.erdosproblems.com/64 | Still not marked Solved. Displayed prize **$1000**. Last edited **10 April 2026**. Proof expositions **(0)**. Comments **(3)**. Proof claims **(3)**. Liu–Montgomery still credited only for the large-degree / large-average-degree case; the original δ≥3 question is not announced solved. Recommended citation on the page: accessed **2026-11-29**. | No material change. The “accessed” date is the fetch day. |
| https://www.erdosproblems.com/history/64 | Exactly two dated snapshots: **2025-10-20 00:00:00** and **2026-04-10 07:13:03**. HTML size 28804 bytes, same as T-022. No 2026-11 snapshot. | No new official revision. |
| https://www.erdosproblems.com/forum/thread/64 | Latest visible comment still **sallerk — 06:10 on 31 Aug 2026** (cubic bipartite n≤62 / CE≥64, with generator caveat and AI disclosure). Earlier: jul059 26 Jul 2026; Alfaiz 06 Dec 2025. HTML size 48601 bytes, same as T-022. Page still says comments are not verified for correctness, and “The ability to post new comments has been suspended.” | No new comment. |

**Problem status:** still open.

sallerk’s n≤62 / ≥64 claim remains a **FORUM_CLAIM** and must not be locked. The three “Proof claims” are the same three forum comments, not refereed proofs.

## 2. arXiv / GitHub / aixiv since T-022 (2026-11-28T22:19:26Z)

Registered arXiv IDs were re-queried via `https://export.arxiv.org/api/query?id_list=...`. **No new versions:**

2010.15802v2 (2022-09-19), 2410.22842v2 (2025-02-11), 2508.19302v4 (2026-01-30), 2605.22844v1, 2608.02675v1, 2609.04686v1, 2609.28594v1, 2610.26403v1, 2611.05060v1, 1403.5636v1, 1512.04385v1, and the already-noted non-#64 paper 2611.30718v1 (2026-11-23).

Keyword searches (`Gyárfás` / `Gyarfas` / “power of two” / Erdős–Gyárfás, sorted by lastUpdatedDate) found **no Problem #64 paper submitted or updated in the window after T-022**. The newest title hit remains arXiv:2611.30718 (Li–Yan–Ye, 2026-11-23), a different Erdős–Gyárfás problem about odd-color appearance in copies of K9/K12; it was already logged in T-022 and is not a #64 paper.

GitHub `commits?since=2026-11-28T22:19:26Z` returned empty lists for `sallerk/erdos-notes`, `lollipoll/erdos-gyarfas`, and `doublegate/Erdos_64`.

aixiv.261126.000002 was **not** re-fetched in this pass (TLS unexpected EOF to aixiv.org). It stays `UNVERIFIED_AI_CLAIM` from the T-001/T-022 record. This is not a new scientific fact and is not a reason to change any lock.

## 3. Originality wording audit

Audited: `reports/FINAL_REPORT.md` (Phase 4 working draft, 2026-11-29 10:26:19 CST), plus the four candidate artifacts named in the envelope.

### 3.1 What must not be called a new locked team theorem — draft status

The draft **does not** promote the night’s candidates to locked team theorems.

- Header and §3 state that `verified_results.theorems_and_lemmas` is still empty, and that ACCEPT_WITH_CAVEATS / CANDIDATE_RESULT must not be written as verified theorems or encoded into the cubic-bipartite n=60 search.
- **C1–C4:** tabled as `PASS_WITH_CAVEATS`, not promoted. Fine-grained C2, the C4 equality, and a strict >2/3 bound are correctly barred from the bipartite search.
- **Theorem 2.3 after-q=2 residual:** tabled as `CANDIDATE_LEMMA`, candidately closed by T-032/T-033 at `ACCEPT_WITH_CAVEATS`, **not locked**; conditional on Cor. 2.2 / Lemma 2.1 and the imported q=2; not transferred to cubic or bipartite restricted minimal counterexamples. Matches T-032 (`CANDIDATE_RESULT`, “not a new theorem”) and T-033 (`CANDIDATELY_CLOSED`, claim level unchanged).
- **Theorem 2.5 reconstruction:** tabled as `CANDIDATE_RESULT_RECONSTRUCTION`. T-033 Part B accepts MINOR repairs; the three MAJOR caveats `THM25-RECONSTRUCTION`, `THM25-SCOPE`, and `NOT-A-LOCKED-THEOREM` are correctly recorded as `LEFT_STANDING`. S8C is not to be swapped with S8F.
- **PC1:** described as a repaired `CANDIDATE_LEMMA` and as a **classical Euler fact**, not a new team theorem. Matches T-027/T-028 approved wording.
- **PC2, PC3.P, PC4:** `ACCEPT_WITH_CAVEATS` / candidate, not locked. PC4 is correctly a **citation of Dowden Theorem 2** (published 2016; T-026 primary text `papers/dowden.pdf`), not a team theorem; vacuous on cubic instances. PC2 transfers C1/C2 only to Model P. PC3.CP stays a hypothesis pack; Corollary 2.2 is not applied to Model CP.
- **Heckman–Krakovski:** still 3-connected cubic planar; the draft forbids dropping 3-connectivity and forbids using aixiv.261126.000002.
- **Preprint / forum bounds** (Carr, Ducoffe–Dumitru computational frontiers, sallerk n≤62, Balaji / Tranquilli / Garcia / Culus, aixiv.261126.000002) are labelled preprint or forum claims and are **not locked**.

Source artifacts T-032, T-033, T-027, and T-028 themselves use `CANDIDATE_RESULT` / `CANDIDATE_LEMMA` / `ACCEPT_WITH_CAVEATS` and say “do not lock / not a new theorem.” No overclaim was found in those files that the final report then upgraded.

### 3.2 Required wording fix in FINAL_REPORT §2 (not an originality overclaim, but a reversed locked fact)

§2 currently says:

> Markström：存在 3-连通立方图在 N≤52 上避开 {C4, C8, C16}，因而在该 3-连通限定下 f(4)≥54。

This is the **opposite** of the T-001 lock (`LOCKED_FROM_PRIMARY_TEXT`, Markström data page http://abel.math.umu.se/~klasm/Data/cubicavoid.html). The locked fact is that the search of all N≤52 found **no** 3-connected cubic graph avoiding {C4, C8, C16}, hence f(4)≥54 under that 3-connected qualifier. “存在 … 避开” would mean such graphs exist on N≤52, which would not yield f(4)≥54.

This looks like a missing 不 before 存在. Suggested replacement, keeping the 3-connected qualifier and the “does not raise the cubic CE bound” caveat:

> Markström 数据页：在 N≤52 上**未找到**避开 {C4, C8, C16} 的 3-连通立方图，因而在该 3-连通限定下 f(4)≥54。这并不把立方反例下界从 30 提高，因为 n≥32 的图仍可能有 C32。

No other inverted or invented citation was found in §§2, 3, or 7. Do not lock 17; do not treat Dowden as a planar proof of the conjecture; those cautions in §2 are correct.

### 3.3 Novelty verdicts (for the night’s candidates, not for Dowden or Heckman–Krakovski)

| Object | Verdict | Notes |
|---|---|---|
| C1–C4 | `PARTIALLY_KNOWN` | Structural conditions in the same neighbourhood as Carr / Ducoffe–Dumitru; held at `PASS_WITH_CAVEATS`, not locked. |
| Theorem 2.3 after-q=2 fill-in | `PARTIALLY_KNOWN` | Line-checkable completion of a sentence in the 2026 preprint, not a new theorem. `CANDIDATE_RESULT` only. |
| Theorem 2.5 omitted-proof reconstruction | `PARTIALLY_KNOWN` | Reconstruction of an unpublished omitted argument; MAJOR caveats remain. Not a locked theorem. |
| PC1 | `ALREADY_KNOWN` (classical Euler) as a fact; application to planar CEs is packaging only | Not a team theorem. |
| PC2 / PC3.P / PC3.CP | `PARTIALLY_KNOWN` | Transfers / hypothesis packaging; not locked. |
| PC4 / Dowden Theorem 2 | `ALREADY_KNOWN` (published 2016) | Citation only. T-026 already appended the registry from the arXiv primary text. |
| Heckman–Krakovski | `ALREADY_KNOWN` | Keep 3-connected cubic planar. |

Nothing in this pass is certified `PROVISIONAL_NOVEL` as a locked team theorem. If any residual fill-in is later judged to have a new organisational value, it must still remain a candidate until a later, independent promotion — which this close-out does **not** grant.

## 4. Recommended splice for FINAL_REPORT (for ORCH; this task did not edit the draft)

**§2 lead-in and official-status block:** after the T-022 sentence, record that T-036 (this timestamp) re-checked the official page, history, forum, and registered arXiv IDs, with result **NO_MATERIAL_CHANGE**; the problem is still open, prize $1000, proof expositions 0, last official edit 2026-04-10. Then apply the Markström sentence correction in §3.2.

**§7 (replace the placeholder that says T-036 has not yet reported):**

- 官方页与论坛、已登记预印本在 T-022 之后至 2026-11-29 10:31:08 CST (Asia/Shanghai) 无实质新事实；猜想仍开放。
- 今晚的 C1–C4、定理 2.3 残项补全、定理 2.5 重构、PC1–PC4 都不是新的锁定团队定理；须保持候选 / ACCEPT_WITH_CAVEATS。
- PC1 是经典 Euler 事实；Dowden Theorem 2 是 2016 已发表文献（T-026 追加），不是本团队定理；Heckman–Krakovski 不得去掉 3-连通假设。
- 预印本与论坛计算边界（含 sallerk n≤62 与 aixiv.261126.000002）不得锁定。
- §2 中 Markström N≤52 一句须改为“未找到”，见本报告 §3.2。

## 5. What was not done

- No external-brain call; `.env.secret` was not read.
- T-011, T-012, and T-020 were not modified, killed, or restarted.
- Preprint bounds were not locked. No citation was invented.
- `literature_registry.json` was left unchanged (content stamp `updated_utc` remains 2026-11-28T15:26:46Z; last_refresh remains T-022; Dowden remains the only post-lock append, from T-026).
- `FINAL_REPORT.md` was not edited in this task; the required Markström correction is reported for ORCH to apply.
