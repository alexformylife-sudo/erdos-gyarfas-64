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

---

## 0. Scope and non-claims

The target is a `CANDIDATE_RESULT`. This review accepts the written degree-count as a candidate completion of a write-up residual; it does not turn the 2026 preprint, or this independent fill-in, into a locked theorem.

The exclusion of \(q=3\), *as written in the preprint and in T-016*, uses Corollary 2.2, hence Lemma 2.1, hence a class stable under the contraction of an edge. The authors already warn, after Corollary 2.4, that the results of Section 2 do not automatically apply to minimal bipartite CEs or minimal cubic CEs. Filling the count does not remove that restriction. The degree-count of S3 itself uses only vertex-deletion minimality, but this review does not promote a deletion-only substitute for Corollary 2.2.

Self-tests in T-016 are on non-CEs (each contains a \(C_4\) inside a \(K_4\) block). Consistency of the count on a non-CE is not a proof of Theorem 2.3, and is not used below to ACCEPT anything.

This review does not reopen C1–C4, T-014/T-015, or Lemma 2.1; does not supply the omitted proof of Theorem 2.5; and does not stop, restart, or modify T-011 or T-012.

---

## 1. The published jump and the residual

The HTML and PDF proofs of Theorem 2.3, immediately after introducing the components \(C_1,\ldots,C_q\) of \(G-c\), say: “By minimality of \(G\), the removal of any component \(C_j\) must result in vertex \(c\) having degree strictly less than 3. Therefore, \(q\le 3\). Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2. As a result, \(q=2\) holds.”

T-015 recorded that the jump to “every incident edge is a bridge” uses \(\deg(c)=3\) and exactly one neighbour in each component, which can be filled from the degree-drop remark, but is not written. T-016 writes only that count. The later sentences “\(c\) has at least two neighbors in each component” and “exactly two” are argued *after* \(q=2\) has been concluded; they are not used in S1 or S3–S4.

---

## 2. Step-by-step audit of T-016, Section 3

Notation as in the draft: \(c\) is a cut-vertex of a minimal CE \(G\); \(C_1,\ldots,C_q\) are the components of \(G-c\), with \(q\ge 2\); \(d_j=|N_G(c)\cap C_j|\) and \(\deg(c)=\sum_j d_j\).

The preliminary that a minimal CE is connected is sound: otherwise a component of minimum degree at least 3 would be a smaller CE (a disconnected CE cannot have a \(2^k\)-cycle in any component). Thus \(d_j\ge 1\) for every \(j\). The same lower bound also follows from \(G\) being connected and \(c\) being a cut-vertex. There are no edges of \(G\) between distinct components of \(G-c\).

### S1. The degree-drop remark, expanded — SOUND

Fix \(j\), and let \(G_j=G-C_j=G\bigl[(V(G)\setminus C_j)\bigr]\). This is an induced subgraph on fewer vertices. Every vertex of \(G_j\) other than \(c\) has the same degree as in \(G\), because there are no edges from \(V(G_j)\setminus\{c\}\) to \(C_j\). The degree of \(c\) in \(G_j\) is \(\deg_G(c)-d_j=\sum_{i\neq j}d_i\). The graph \(G_j\) is \(2^k\)-cycle-free, as a subgraph of the CE \(G\). If \(\deg_{G_j}(c)\ge 3\), then \(\delta(G_j)\ge 3\), so \(G_j\) would be a smaller CE, contradicting minimality in a class closed under this vertex-deletion (the class of all finite simple graphs, or a class \(\mathcal{F}\) stable under the vertex-deletions used in Section 2). Therefore
\[
\sum_{i\neq j}d_i\le 2\qquad\text{for every }j.
\]
This is exactly the authors' degree-drop remark, written with the implicit degree arithmetic. No hidden connectivity or regularity assumption is used.

### S2. The already-written bound \(q\le 3\) — SOUND

If \(q\ge 4\), then for any \(j\) one would have \(\sum_{i\neq j}d_i\ge q-1\ge 3\), since each \(d_i\ge 1\), contradicting S1. Hence \(q\le 3\), as the authors conclude. This step was already written in the preprint; the draft expands it correctly and does not claim it as new.

### S3. If \(q=3\), then each \(d_j=1\) and \(\deg(c)=3\) — SOUND

Assume \(q=3\). For each \(j\), S1 gives \(\sum_{i\neq j}d_i\le 2\). The same sum has two terms, each at least 1, so it is at least 2. Therefore the sum equals 2, and both terms equal 1. Since \(j\) is arbitrary,
\[
d_1=d_2=d_3=1,\qquad\deg(c)=3.
\]
Thus \(c\) has exactly one neighbour in each component of \(G-c\). This is the missing count. There is no other integer solution: a mixed triple such as \((2,1,1)\) already violates S1, because removing a 1-neighbour component leaves degree 3 at \(c\).

### S4. Every edge incident to \(c\) is then a bridge — SOUND

The three edges incident to \(c\) are precisely the three edges \(cw_j\), where \(w_j\) is the unique neighbour of \(c\) in \(C_j\). Every path from a vertex of \(C_j\) to a vertex of \(V(G)\setminus C_j\) must use \(c\), and the unique edge of \(G\) with one end in \(C_j\) and the other end equal to \(c\) is \(cw_j\). Deleting \(cw_j\) therefore separates \(C_j\) from the rest of \(G\). So each of the three incident edges is a bridge. The argument uses only that \(G\) is simple and that there are no edges between distinct components of \(G-c\).

### S5. Contradiction with Corollary 2.2 — SOUND as fidelity; corollary not reopened

Corollary 2.2, at its present candidate level (`ACCEPT_WITH_CAVEATS`, not locked), says that a minimal CE in a class stable under the contraction used in Lemma 2.1 is 2-edge-connected, hence has no bridge. This contradicts S4. Therefore \(q=3\) is impossible, and S2 leaves \(q=2\), which is the published conclusion of the thin sentence.

The appeal is exactly the one in the preprint. The draft does not replace it by a different no-bridge argument, and it does not reopen T-003 C2 (whose no-bridge path does not use Lemma 2.1). The fill-in is only as strong as Corollary 2.2, and therefore inherits that corollary's scope restriction. This review does not reopen T-014/T-015.

### S6. Candidate status — SOUND as a non-claim

S1–S5 are a candidate completion of the compressed \(q=3\) sentence, not a locked theorem.

---

## 3. Completeness of the count

Under the degree-drop remark and \(d_j\ge 1\), the case \(q=3\) is equivalent to \(\deg(c)=3\) with one neighbour in each component, which makes every incident edge a bridge. There is no residual integer alternative inside this dichotomy. The residual `THM-2-3-Q3-THIN` is therefore **candidately closed**. It is not replaced by a new blocking issue inside the count.

---

## 4. Adversarial checks (not a substitute for the line-check)

The following were checked on paper against the HTML/PDF proof and the written S-steps. They support the arithmetic; they do not lock the theorem.

- The two-term sums at \(q=3\): each is at least 2 and at most 2, hence exactly \((1,1)\).
- The mixed triple \((2,1,1)\) violates S1, so it cannot occur under the degree-drop remark.
- At \(q=2\), the same remark is compatible with \((d_1,d_2)=(2,2)\) and does not by itself make the incident edges into bridges. The jump in the thin sentence is special to \(q=3\).
- Scope attack: the exclusion of \(q=3\) still goes through Corollary 2.2 / Lemma 2.1, so it does not automatically apply inside the cubic or bipartite class.
- T-016’s self-tests (three \(K_4\) plus apex; four \(K_4\) plus apex; mixed \((2,1,1)\); two \(K_4\) with two attachments each) were read. They are consistent with S1–S4 on non-CEs. They are **not** used as a lemma PASS.

No mechanical counterexample to S1 or S3–S4 was found in the written count.

---

## 5. Residual issues, even after accepting the count

### Scope — standing restriction, MAJOR for encoding

The exclusion of \(q=3\), as written, uses Corollary 2.2, hence Lemma 2.1. Lemma 2.1, Corollary 2.2, and Theorem 2.3 must not be imposed on a cubic- or bipartite-restricted search, including the running cubic-bipartite \(n=60\) job. Filling the count does not remove the authors' warning after Corollary 2.4.

### After \(q=2\), “at least two neighbours in each component” — slight compression, not this residual

Once \(q=2\) is concluded, the published proof says: “Furthermore, \(c\) has at least two neighbors in each component. If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\). Hence, \(c\) has exactly two neighbors in each component.” The lower bound “at least two” is slightly compressed (a single neighbour in one side would already be a bridge, again by Corollary 2.2). That sentence sits *after* the \(q=3\) jump. It does not block S1 or S3–S4, and this review does not fill it or treat it as a new blocking issue for the present residual.

Equal order, equal size, uniqueness of the cut-vertex, cubic neighbours, and 2-degeneracy of the blocks are already in the preprint and are not re-argued here. Equal order and attachment degree 2 are not new T-003 refinements.

### Theorem 2.5 — still GAP

Confirmed again on p. 3 of `papers/dd.pdf`: “The proof is very similar to that of Theorem 2.3, and therefore it is omitted.” Track A must not hard-wire it. This task does not supply the proof.

### Corollary 2.2 — still `ACCEPT_WITH_CAVEATS`

Not reopened. The present fill-in is only as strong as that corollary.

---

## 6. Encoding guidance (Track A)

Prepare nothing new from T-016 or from this review for the running cubic-bipartite \(n=60\) job, or for any cubic- or bipartite-restricted encoding. Do not hard-wire Lemma 2.1, Corollary 2.2, or Theorem 2.3 into those searches. Do not revive the T-003 C4 equality case, and do not impose the strict bound \(\ell\ge 2n/3+1\) or (C2)/(C3) on a bipartite-restricted job. If, later, a *general-graph* (not class-restricted) minimal-CE search is opened, the \(q=2\) alternative of Theorem 2.3 may be prepared only as a preprint candidate constraint, still not locked, and still not written into `verified_results`. Do not stop, restart, or modify T-011 or T-012, and do not authorise \(n=62\).

---

## 7. Approved candidate wording (not for `verified_results`)

In the proof of Ducoffe–Dumitru Theorem 2.3 (arXiv:2609.28594v1), the published degree-drop remark is that the removal of any component \(C_j\) of \(G-c\) must leave \(c\) of degree at most 2. Writing \(d_j=|N_G(c)\cap C_j|\ge 1\), this is \(\sum_{i\neq j}d_i\le 2\) for every \(j\), which already implies \(q\le 3\). If \(q=3\), each two-term sum equals 2, hence \(d_1=d_2=d_3=1\) and \(\deg(c)=3\). Each of the three edges incident to \(c\) is then the unique edge from \(c\) into that component, hence a bridge, contradicting Corollary 2.2 at its present candidate level. This is a complete candidate fill-in of the compressed \(q=3\) sentence. It is not a locked theorem; it does not by itself lock Theorem 2.3; and the exclusion of \(q=3\), as written, does not apply automatically to minimal counterexamples taken only within the cubic or bipartite classes.

---

## 8. Relation to T-015

This report does not amend the Lemma 2.1 same-side verdict of `reports/R03_REF_T-015_lemma21_sameside.md`, nor the C1–C4 or Theorem 3.7 verdicts of `reports/R02_REF_T-005_review.md`. It changes only the status of the residual `THM-2-3-Q3-THIN` recorded there: that residual is candidately closed by T-016, subject to the caveats above. The historical T-015 report and receipts are left in place as the record of that earlier pass.
