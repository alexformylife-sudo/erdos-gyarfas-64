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

Target: `proofs/R06_THEO_T-032_dd_residuals.md`, SHA-256 `90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e` (verified). Self-test SHA-256 `fdc1e3dd44a166c976c9547671e8a7d3fcfc4a6a81dfdf655174811b5056eed9` (verified). T-016 and T-018 were left in place; their hashes still match the envelope:

- `proofs/R04_THEO_T-016_dd_thm23_q3.md`: `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c`
- `proofs/R05_THEO_T-018_dd_thm25.md`: `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`

Primary text: `papers/dd.pdf` and `papers/dd.html`, arXiv:2609.28594v1. Length statements follow the HTML. The brain prompt used a cleaned transcription of Lemma 2.1, Corollary 2.2, Theorem 2.3 (full published proof), Corollary 2.4, the paragraph preceding Theorem 2.5, Theorem 2.5, and the omission sentence. That transcription was checked against the local HTML extract before the call; no material discrepancy was found.

Context only, not authoritative: T-017, T-023, the T-032 receipt, and `brain_io/T032_gpt62sol_high_out.md`.

---

## 2. External-brain call

One call, as authorised. Default streaming. Flags were exactly those in the envelope `reproducibility_cmd`. No `--no-stream`, no `--emergency`, no second attempt, no model switch.

| Field | Value |
|---|---|
| Model | `claude-opus-5-5` |
| Reasoning effort | high |
| Status | `OK` |
| Wall time | 183.12 s |
| Prompt tokens | 36482 |
| Completion tokens | 19178 |
| Estimated cost | \$1.13194 |
| Cumulative after this call | \$2.4252 |
| Ledger timestamp (UTC) | 2026-11-29T02:00:19.698202+00:00 |
| Output | `brain_io/T033_opus_high_out.md` (SHA-256 `bda07e355519dce91023970859884b30e6c1638a9b8885dc05316e0fd18c3947`) |
| Prompt / system / log | `brain_io/T033_prompt.md`, `brain_io/T033_system.txt`, `brain_io/T033_opus_high_call.log` |

The standing no-opus-retry rule is again in force after this single authorised override, except for the already-authorised Phase 4 final audit at 10:20, which is not opened by this review.

The opus audit returned `ACCEPT_WITH_CAVEATS`, closed the after-\(q=2\) residual only conditionally on Corollary 2.2, recorded the three MAJOR caveats as `LEFT_STANDING`, and listed several MINOR wording defects, two of them literally false sentences. Those findings were re-checked locally against the primary text and the T-032 file. They are adopted only where the local line-check agrees. The brain's remark that it “re-derived Lemma 2.1 and found it correct” is **not** a promotion of Lemma 2.1. That lemma remains `ACCEPT_WITH_CAVEATS`, including the already candidately closed same-side attachment residual from T-014 / T-015.

---

## 3. Part A — the after-\(q=2\) fill-in

Standing hypotheses, as written: \(G\) is a lex-minimal CE in the unrestricted class (or a class stable under the contraction used in Lemma 2.1, and under the vertex-deletion used in A-S3); \(c\) is a cut-vertex; \(G-c\) has exactly two components \(C_1,C_2\) (imported from the T-016 / T-017 candidate fill-in of the \(q=3\) jump, not re-proved here); \(d_j=|N_G(c)\cap C_j|\ge 1\).

### 3.1. Step audit

| step_id | status | critique |
|---|---|---|
| A-S1 | SOUND | If \(d_j=1\) and \(x\) is the unique neighbour of \(c\) in \(C_j\), the only edge of \(G\) with one end in \(C_j\) and the other end outside \(C_j\) is \(cx\). Both sides are nonempty, so \(cx\) is a bridge. |
| A-S2 | SOUND as a candidate | Corollary 2.2, at its present candidate level, forbids a bridge in a class stable under the contraction of Lemma 2.1. Together with A-S1 this forces \(d_j\ge 2\). The published corollary is stated for an unrestricted minimal CE; the candidate's gloss that the class must be contraction-stable is the correct scope, not an overclaim. |
| A-S3 | SOUND | In \(H_j=G[C_j\cup\{c\}]\) every vertex of \(C_j\) keeps its degree, \(\deg_{H_j}(c)=d_j\), and \(H_j\) is \(2^k\)-cycle-free. If \(d_j\ge 3\) then \(\delta(H_j)\ge 3\) and \(|V(H_j)|<|V(G)|\), contradicting minimality under this vertex-deletion. This is exactly the published sentence about \(G[C_1\cup\{c\}]\). It does not use Corollary 2.2. |
| A-S4 conclusion | SOUND | A-S2 and A-S3 give \(d_1=d_2=2\). |
| A-S4, “four pairs compatible with \(d_j\ge 1\) and \(q=2\)” | FALSE as written (MINOR) | Infinitely many pairs satisfy \(d_j\ge 1\), for example \((3,1)\) and \((5,7)\). The four pairs appear only after A-S3 has given \(d_j\le 2\). The subsequent case analysis is the intended one, and the conclusion \(d_1=d_2=2\) does not depend on this sentence. |
| A-S4, pair \((1,1)\) | SOUND | \(\deg(c)=2<3\), excluded by \(\delta\ge 3\) before any appeal to Corollary 2.2. It is also a double instance of A-S1, but that is redundant. |
| A-S4, mixed pairs \((1,2)\) and \((2,1)\) | SOUND | These satisfy \(\deg(c)=3\) and both degree-drop inequalities of A-S3 (removing the 2-neighbour side leaves \(\deg(c)=1\); removing the 1-neighbour side leaves \(\deg(c)=2\)). They are excluded only by A-S1–A-S2, on the singleton side. This is precisely where Corollary 2.2 is needed, and where the published “at least two” sentence was compressed. |
| A-S4, “in \((2,2)\), \(G-c'\) stays connected” | GAP (MINOR) | The letter \(c'\) is used for an edge, clashing with the cut-vertex \(c'\) later in Theorem 2.3. The justification omits the fact that \(C_j\) is connected, so the two neighbours of \(c\) in \(C_j\) are joined by a path in \(C_j\), and each edge \(cx_i\) lies on a cycle. The sentence is not used in the proof of “exactly two neighbours.” Self-test B's “triangle” reason holds only for the \(K_4\) blocks of that test. |
| A.2, \(d_j\ge 1\) | GAP (MINOR, imported) | The inequality is cited from T-016 rather than written. One line closes it: a disconnected CE has a component that is a smaller CE, so \(G\) is connected, so every component of \(G-c\) meets \(N(c)\). Not a hole in the residual once the standing hypothesis is granted. |
| A.2 class list | GAP (MINOR) | “Edge-deletions … and 1-clique-sums” are not used by A-S1–A-S4. The steps use contraction (through Corollary 2.2) and vertex-deletion (A-S3). |

### 3.2. Scope, and the cubic non-transfer

The lower bound, as written, uses Corollary 2.2 and therefore Lemma 2.1, and applies only in a class stable under that contraction. The primary text already warns that cubic graphs and bipartite graphs are not stable under edge contractions. The candidate correctly refuses to transfer the fill-in to cubic- or bipartite-restricted minimal CEs. That refusal is necessary: in the cubic class a cut-vertex has degree 3, so the only \(q=2\) pattern compatible with \(\delta=3\) is a mixed pair \((1,2)\) or \((2,1)\), which involves a bridge, and Theorem 2.5 *allows* a unique bridge in that class. Applying A-S2 there would be a false transfer.

The upper bound of A-S3 uses only vertex-deletion minimality, but the conclusion “exactly two” needs both halves. If Corollary 2.2 were later rejected, A-S2 would fail for the mixed pairs and this residual would reopen.

The rest of Theorem 2.3 (equal order, equal size, uniqueness of the cut-vertex, cubic neighbours, 2-degeneracy of the blocks) is not re-argued and is not closed by this review. The \(q=3\) degree-count is not reopened.

### 3.3. Residual status

The compressed after-\(q=2\) sentence is candidately filled. Under the standing hypotheses, the only surviving attachment pattern is \((2,2)\). The residual `THM-2-3-AFTER-Q2-AT-LEAST-TWO` is **`CANDIDATELY_CLOSED`**. This is not a lemma `PASS`, not a locked theorem, and not an authorisation to write Theorem 2.3 into `verified_results`.

---

## 4. Part B — MINOR wording repairs in the Theorem 2.5 reconstruction

T-018 was left in place. This review checks only the claimed repairs against the T-018 excerpts and the repaired wording in T-032. It does not re-litigate S1–S9 of the T-018 / T-023 audit, except where the wording changed.

| Claimed repair | Made? | Local judgement |
|---|---|---|
| S7 definition order | yes | \(C\) is now “the other component” of \(G\setminus f\), and \(C\subseteq A\setminus\{u\}\) is deduced afterwards. Main line SOUND. |
| S4C unused parenthetical deleted; construction unchanged | yes | The parenthetical is gone. The stub-joining construction is unchanged and SOUND, but a false degree sentence survives (B-1 below). |
| S8F unused “pitfall” parenthetical deleted; 2-core line kept | yes | The deletion is correct. The main 2-core line is SOUND. The *reason* given in the B.1 table is false as worded (B-2 below). |
| Section 2 typo “S10C” → “S8C” | yes, in the supplied repaired excerpt | The typo is corrected in the T-032 replacement paragraph. T-018 itself is untouched, as required, so the typo remains in the original file. |
| Conventions: isomorphism-closure of \(\mathcal{F}\); hereditary as induced-subgraph closure; \(G\setminus e\) as edge deletion; S6 vacuous in Model C | yes | All four are stated. The S6 vacuity computation is correct: \(2|E(A)|=2+3(|A|-1)=3|A|-1\), so equal order already implies equal size in Model C. The S6 comparison remains valid in both models and is empty in Model C. |

The repaired S7 is SOUND: after exchanging sides if necessary, \(f\) lies in \(G[A]\); one component of \(G\setminus f\) contains \(u\) and, via \(e\) and the connected graph \(G[B]\), all of \(B\); the other component \(C\) satisfies \(C\subseteq A\setminus\{u\}\), so \(|C|<|A|\); S5 at \(f\) and at \(e\) then gives \(|C|=|V(G)|/2=|A|\), a contradiction. The two-bridge hand check is consistent and does not replace S7. A residual MINOR request is that, after the side exchange, \(u\) should be named explicitly as the endpoint of \(e\) in the side that now contains \(f\).

Part B does not use Corollary 2.2, as claimed, in the repaired passages S4C, S6, S7, and S8F. This review did not re-audit S1–S4F or S9.

Cleaning these MINOR defects does not convert the reconstruction into a locked theorem or a `VERIFIED_LEMMA`.

---

## 5. The three MAJOR caveats

All three were left standing in T-032 §B.4, and all three remain `MAJOR`. None is closable by wording polish, and none is closed by a clean MINOR write-up.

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

---

## 7. Adversarial tests and self-tests

Self-tests in `proofs/R06_THEO_T-032_selftest.py` were rerun on this machine: `ALL_ASSERTIONS_PASSED` on NetworkX 3.7, exit 0. These are consistency checks on non-CEs (each contains a 4-cycle inside a \(K_4\) block, or is a handshaking identity). They are **not** a lemma `PASS`, and they do not support Corollary 2.2 or Lemma 2.1.

Independent checks, agreeing with the opus audit where noted:

- Pair enumeration without the A-S3 cap: \((3,1)\) and \((5,7)\) satisfy \(d_j\ge 1\) and \(q=2\). This confirms A-1.
- Mixed-pair degree-drop: for \((1,2)\), both one-sided deletions leave \(\deg(c)\le 2\), so A-S3 does not exclude the pair. The unique attachment is a bridge, so A-S1–A-S2 are necessary.
- The pair \((1,1)\) gives \(\deg(c)=2\), excluded by \(\delta\ge 3\).
- Cubic non-transfer: a cubic cut-vertex has degree 3, so the only \(q=2\) pattern is mixed and involves a bridge; Theorem 2.5 allows a unique bridge in the cubic class. Part A must not be moved there.
- S4C degree count: in \(G[A']\), \(\deg(u')=2\), so “every other vertex already had degree 3 in its side” is false. After adding \(uu'\), both ends have degree 3 and the output is cubic.
- \(P_4\) plus a closing edge is \(C_4\), confirming B-2.
- Handshake in Model C: \(2|E(A)|=3|A|-1\) is even only for odd \(|A|\), consistent with even order of a cubic graph; \(|A|=5\) gives 7 edges, matching two subdivided \(K_4\) blocks joined by a bridge.
- Two-bridge side-order system \(|L|=|M|+|R|\), \(|R|=|L|+|M|\) forces \(M=\emptyset\), consistent with S7.
- The same-endpoint case in the published proof of Lemma 2.1 (both cycle-neighbours of the contracted vertex attaching to the same end of \(e\)) is already the T-014 / T-015 residual, candidately closed. This review does not reopen it and does not promote Lemma 2.1.

---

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

Accept the Part A fill-in as candidately closing `THM-2-3-AFTER-Q2-AT-LEAST-TWO`, at claim level `CANDIDATE_RESULT`, conditional on Corollary 2.2 / Lemma 2.1 and on the imported \(q=2\). Accept the Part B MINOR repairs as made. Keep `THM25-RECONSTRUCTION`, `THM25-SCOPE`, and `NOT-A-LOCKED-THEOREM` as standing MAJOR caveats. Do not lock any of Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5, and do not write them into `verified_results`. Do not encode them into T-020 or the running \(n=60\) job, do not start a second \(n=60\), do not authorise \(n=62\), and do not modify T-016, T-018, T-020, T-011, or T-012. The residual MINOR wording defects A-1, A-2, A-3, B-1, B-2, B-3, B-4, and B-5 may be cleaned in an optional later pass; they are not a required directed patch and they do not reopen either residual. The standing no-opus-retry rule is again in force.
