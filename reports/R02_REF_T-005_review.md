# T-005 REFEREE line-check: C1–C4 candidates, plus Carr and Ducoffe–Dumitru primary texts

- **Task:** T-005 (continuation; earlier brain calls failed, this completion is a primary-text and written-S-step audit)
- **Target draft:** `/workspace/erdos64_workspace/proofs/R01_THEO_T-003_minimal_ce_conditions_draft.md`
- **Claim level of the target:** `CANDIDATE_RESULT`. Nothing below is promoted to a verified theorem.
- **Reviewer:** REFEREE
- **Time (original completion):** 2026-11-28 23:57:53 CST / 2026-11-28T15:57:53.286Z
- **Time (T-005B addendum):** 2026-11-29 00:02:50 CST / 2026-11-28T16:02:50Z
- **Primary texts:** Carr arXiv:2605.22844v1, local `papers/carr.pdf` (re-extracted 2026-11-29); Ducoffe–Dumitru arXiv:2609.28594v1, local `papers/dd.pdf` and `papers/dd.html`. Earlier HTML fetches from 2026-11-28 were also used. In the PDF, `pdftotext` often renders \(2^k\) as `2k`; length statements follow the HTML, where Lemma 2.1 is a cycle of length \(2^k+1\). Markström 2004 PDF: refetch failed (HTTP 500 / TLS EOF).
- **External brain:** not called on this addendum. ORCH forbade any further brain call for T-005/T-005B, including a retry of `claude-opus-5-5` or a switch to `gpt-6.2-sol`. Two earlier streamed `claude-opus-5-5` attempts (high ~43.5s, medium ~42.12s) returned `EMPTY_CONTENT` and are already in the ledger at \(\$0\), origin billing unknown.
- **T-006:** read as `EMPIRICAL_OBSERVATION` only. It is **not** used to PASS or REJECT any of C1–C4.
- **T-009:** `proofs/R02_THEO_T-009_carr_ducoffe_linecheck.md` was compared against the same PDFs. It remains `CANDIDATE_RESULT`. Its ACCEPT is **not** a locked theorem and is **not** a self-PASS for this review.

## Verdict summary

| item | verdict | one-line reason |
|---|---|---|
| C1 | **PASS_WITH_CAVEATS** | S1–S2 edge-deletion argument is sound for E-minimal CEs; originality not awarded; 2004 PDF not re-quoted tonight |
| C2 | **PASS_WITH_CAVEATS** | S1–S4 close the stated dichotomy, including equal order, \(d_B(x)=2\), and no bridge via the block-sum count; remains a candidate; overlaps a preprint |
| C3 | **PASS_WITH_CAVEATS** | S1–S3 are sound pruning inequalities; they do not detect \(C_8\); the Alon–Hoory–Linial citation is not a necessary ingredient |
| C4 | **PASS_WITH_CAVEATS** | S-steps reach only \(\lvert V_3\rvert\ge 2n/3\); S1 is not a general \(\delta\ge 3\) fact; if Thm 3.7 is accepted for general minimal CEs, the C4 equality case is vacuous and must leave general-graph encodings |
| Carr, Cor. 0.1(1) (every vertex adjacent to a degree-3 vertex) | **ACCEPT** (preprint, not locked) | Written deletion argument is the same as C4 S1 |
| Carr, Thm. 0.1 (\(\lvert V_3\rvert\ge (4/7)n\)) | **GAP** (inequality itself is valid; tightness gap) | The count uses \(e\le 3\lvert V_3\rvert\) despite Cor. 0.1(1) already giving \(e\le 2\lvert V_3\rvert\) |
| Ducoffe–Dumitru, Prop. 3.4 (\(\ell\ge 2n/3\)) | **ACCEPT** (preprint, not locked) | Same double count as C4 S2, after Lemma 3.2(2); monotone-class valid, including bipartite |
| Ducoffe–Dumitru, Thm. 3.7 (\(\ell\ge 2n/3+1\), hence \(>2/3\)) | **ACCEPT** (preprint, not locked; **not a C4 S-step**) | Written Lemma 3.5 / Thm 3.7 arithmetic closes on this reading, for *general* minimal CEs only; do **not** impose it on a bipartite-restricted search |
| Ducoffe–Dumitru, Thm. 2.3 (biconnected or 1-clique-sum) | **ACCEPT** (preprint, not locked), inheriting a write-up **GAP** in Lemma 2.1 | Equal order and attachment degree 2 are already in this preprint, not new T-003 refinements; unique cut-vertex, equal size, cubic neighbours, and 2-degenerate blocks are also written there |
| Ducoffe–Dumitru, Thm. 2.5 (unique-bridge alternative in cubic / bridge-addable classes) | **GAP** | The proof is omitted (“very similar to that of Theorem 2.3, and therefore it is omitted”) |
| Ducoffe–Dumitru, Thm. 5.1 (\(n\le 40/66/48\)) | not judged as theorems | **PREPRINT_CLAIM**; SAT/SMS searches were not reproduced |

No item is entered into `verified_results`. Track A may *prepare*, still as preprint candidates, encodings for C1 / (R1), for C3 as pruning, and for the weak bound \(\lvert V_3\rvert\ge 2n/3\) (Proposition 3.4 / (C1)) on any monotone class, including bipartite graphs. For a *general-graph* (not bipartite-restricted) minimal-CE search, Track A may also *prepare* (C2) and (C3) from Theorem 3.7 and Lemma 3.5, still not locked. It must **retire** the T-003 C4 equality case from general-graph encodings, must **not** impose the strict bound or (C3) on a bipartite-restricted search, and must **not** hard-wire Theorem 2.5 or the \(n\le 40/66/48\) computational claims.

---

## 0. Scope and non-claims

The draft is a `CANDIDATE_RESULT`. Self-tests in the draft, and all T-006 graphs, are almost entirely non-CEs (they have a \(2^k\)-cycle, or have \(\delta<3\)). Consistency of a reduction on a non-CE does not prove the lemma.

Definitions used below are those of the draft: a CE is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^k\) for any integer \(k\ge 2\); V-minimal means minimum order; E-minimal means V-minimal of minimum size.

---

## 1. Candidate C1 — PASS_WITH_CAVEATS

**Statement.** For every E-minimal CE \(G\), \(V_3\neq\varnothing\) and every edge meets \(V_3\); equivalently \(V_{\ge 4}\) is an independent set and is not the whole vertex set.

### Step-by-step

- **S1 — SOUND.** If \(e=xy\) has \(d(x),d(y)\ge 4\), then \(\delta(G-e)\ge 3\). Deleting an edge creates no cycle, so every simple cycle of \(G-e\) is a simple cycle of \(G\). Thus \(G-e\) is a CE of the same order and smaller size.
- **S2 — SOUND.** This contradicts E-minimality, so no such edge exists. A graph with \(\delta\ge 3\) has edges; with \(V_{\ge 4}\) independent, some end lies in \(V_3\), hence \(V_3\neq\varnothing\). A regular E-minimal CE is therefore cubic. The step correctly does **not** force a non-regular CE to be made cubic.

Hidden hypothesis: the size tie-break at fixed order (E-minimality). The argument does not need 2-connectivity, cubicity, or large order.

### Attribution

The draft presents C1 as already in Markström, *Congr. Numer.* 171 (2004), §4. The literature registry records this as `LOCKED_FROM_PRIMARY_TEXT` from an earlier SCOUT fetch of the posted PDF. Carr’s note also attributes the independence of \(V_{\ge 4}\) to Markström. **This review did not re-quote the 2004 PDF:** two fetch attempts tonight against `http://abel.math.umu.se/~klasm/Uppsatser/cycex.pdf` and nearby mirrors failed (HTTP 500 / TLS unexpected EOF). Originality is not awarded. The S-steps do not depend on that citation.

### Blocking issues

- **C1-ATTR — MINOR.** Primary 2004 text not re-quoted in this session. Required fix: if a page-level quote is needed for the lock log, refetch the PDF later. Not a mathematical gap.

**Approved candidate wording (not a theorem).** In every E-minimal counterexample, \(V_{\ge 4}\) is an independent set, \(V_3\neq\varnothing\), and every edge meets \(V_3\). A regular E-minimal counterexample is cubic. This does not force a non-regular counterexample to be cubic.

---

## 2. Candidate C2 — PASS_WITH_CAVEATS

**Statement.** Every V-minimal CE is 2-connected, or else has exactly two blocks \(B_1,B_2\), both 2-connected, with \(V(B_1)\cap V(B_2)=\{x\}\), \(|V(B_1)|=|V(B_2)|\), and \(d_{B_i}(x)=2\) for \(i=1,2\). In particular, it has no bridge.

The draft labelled the equal-order and attachment-degree refinements as `HYPOTHESIS` pending this audit. The written S-steps do prove those refinements; they remain candidates, not theorems.

### Step-by-step

- **S1 — SOUND.** A disconnected CE has every component of minimum degree at least 3 and with no \(2^k\)-cycle, hence a strictly smaller CE, contradicting V-minimality. So a V-minimal CE is connected.
- **S2 — SOUND.** A leaf block cannot be a bridge: the unique non-cut end would have degree 1. This remark does **not** by itself forbid an internal bridge. For a leaf block \(B\) with at least three vertices (hence 2-connected) and unique attachment \(x\), every \(v\in V(B)\setminus\{x\}\) has \(d_B(v)=d_G(v)\ge 3\), and \(d_B(x)\ge 2\). If \(d_B(x)\ge 3\), then \(B\) itself is a smaller CE. Hence \(d_B(x)=2\).
- **S3 — SOUND.** Let \(B\) be a smallest leaf block. Form \(H\) from two copies of \(B\) by identifying the attachment vertices. The identified vertex has degree \(2+2=4\); every other vertex keeps degree at least 3. **Quantified reason that no new simple cycle appears:** the two copies meet at a single vertex \(x\). A simple cycle visits any given vertex at most once (apart from closing). Once a walk leaves \(x\) into one copy, it can return to \(x\) only through that same copy. Therefore every simple cycle of \(H\) lies entirely in one copy, and is a simple cycle of \(B\), hence of the original CE, and is not of length \(2^k\). So \(H\) is a CE on \(2|V(B)|-1\) vertices. Identification is a 1-clique-sum, not a vertex-splitting, and does not invent a 3-regular reduction.
- **S4 — SOUND.** For a connected graph, \(n=1+\sum_D(|V(D)|-1)\). There are at least two leaf blocks, each of order at least \(|V(B)|\), so \(n\ge 2|V(B)|-1\). V-minimality plus S3 forces equality. Equality holds only for exactly two blocks of equal order (any further block, including an internal bridge, which is a block of order 2, adds at least 1 to the sum and makes the inequality strict). Thus there is no bridge. The no-bridge conclusion comes from this order comparison together with S2 ruling out a leaf-bridge, not from the leaf-block remark alone.

Hidden hypotheses: V-minimality; “cycle” means a simple cycle. The argument does not assume 2-connectivity a priori, and does not rule out bridges by claiming that deletion of a bridge preserves \(\delta\ge 3\).

### Relation to Ducoffe–Dumitru, Theorem 2.3

See §6. The draft’s dichotomy is the same 1-clique-sum alternative. Equal order and \(d_B(x)=2\) also appear there (as \(|A|=|B|\) and exactly two neighbours of the cut-vertex in each side). Ducoffe adds further refinements (\(|E(A)|=|E(B)|\), neighbours of the cut-vertex have degree 3, blocks 2-degenerate) that are **not** part of C2 and are **not** approved here. Ducoffe’s no-bridge path goes through a contraction lemma (Lemma 2.1); C2 does not use that path. The preprint is not locked, and originality is not awarded.

### Blocking issues

- **C2-PREPRINT — MINOR.** Overlap with a 2026 preprint. Required fix: keep the claim at candidate level; do not cite C2 as a new theorem or as a locked lemma.

**Approved candidate wording (not a theorem).** Every V-minimal counterexample is connected and either 2-connected, or the 1-clique-sum of two 2-connected blocks of equal order whose unique shared vertex has degree 2 in each block. In particular it has no bridge.

---

## 3. Candidate C3 — PASS_WITH_CAVEATS

**Statement.** For every CE \(G\) (no minimality) and every vertex \(v\),
\[
n\ge 1+d(v)+\sum_{u\in N(v)}(d(u)-1)-2t(v),
\]
and if \(2r<g(G)\) then \(n\ge 1+d(v)(2^r-1)\).

### Step-by-step

- **S1 — SOUND.** Two distinct length-2 paths from \(v\) to the same vertex would form a 4-cycle, which a CE does not have.
- **S2 — SOUND.** Two edges of \(G[N(v)]\) that share a vertex yield a 4-cycle through \(v\), so \(G[N(v)]\) is a matching and exactly \(2t(v)\) stubs among \(\sum (d(u)-1)\) stay inside \(N(v)\). The remaining stubs go to pairwise distinct vertices outside \(\{v\}\cup N(v)\), or else a 4-cycle appears. This gives the first inequality.
- **S3 — SOUND**, under the written hypotheses. If \(2r<g(G)\), non-backtracking walks of length at most \(r\) from \(v\) are simple and have distinct endpoints. Because \(\delta\ge 3\), after the first step there are at least two forward choices, which yields \(n\ge 1+d(v)(2^r-1)\). If \(\delta=2\), the “two forward choices” step fails (as the draft already notes on \(C_5\)).

These inequalities are pruning only. A tight Moore bound does not prove that a \(2^k\)-cycle exists, and does not detect \(C_8\) or \(C_{16}\). Petersen attains both bounds at \(n=10\) and still has 8-cycles.

### Alon–Hoory–Linial citation

The draft cites Alon–Hoory–Linial, *Graphs Combin.* 18 (2002), 53–57. That paper is a general Moore bound for irregular graphs. The written S3 is the standard minimum-degree-3 tree count (branching factor 2), which is self-contained and older folklore. Treating AHL 2002 as a necessary ingredient, or as a theorem that a \(2^k\)-cycle exists, would be an over-claim. Provenance should be “standard Moore / neighbourhood counting.”

### Blocking issues

- **C3-CITE — MINOR.** Downgrade the AHL citation to an optional pointer, not a dependency. Not a gap in S1–S3.

**Approved candidate wording (not a theorem).** In every counterexample, the triangle-corrected radius-2 inequality and the factor-2 Moore bound for \(2r<g(G)\) both hold. They may be used as pruning constraints. They do not encode the absence of \(C_8\) or \(C_{16}\).

---

## 4. Candidate C4 — PASS_WITH_CAVEATS  (primary audit)

**Statement.** Every E-minimal CE has \(|V_3|\ge 2n/3\). If equality holds, then \(G[V_3]\) is a perfect matching, every vertex of \(V_{\ge 4}\) has degree exactly 4, and the two ends of each matching edge have exactly one common neighbour in \(V_{\ge 4}\).

The weak bound is contingent on S1 (and, in S2, on C1). The equality-case list is a further claim. This is **not** Carr’s \(4/7\) and is **not** Ducoffe’s strict \(>2/3\).

### 4.1 S1 — SOUND for V-minimal CEs, and only for those

**Written step.** If some vertex \(v\) has no neighbour in \(V_3\), then every neighbour of \(v\) has degree at least 4. Deleting \(v\) leaves all remaining degrees at least 3 and creates no cycle, so \(G-v\) is a smaller-order CE, contradicting V-minimality. In particular \(V_3\) is a total dominating set: every vertex of \(V_3\) has a neighbour in \(V_3\).

This deletion argument applies to a vertex already in \(V_3\), not only to a vertex in \(V_{\ge 4}\). If \(v\in V_3\) has no \(V_3\)-neighbour, its three neighbours all have degree at least 4, so they remain of degree at least 3 in \(G-v\). The graph \(G-v\) is a subgraph, so it cannot gain a \(2^k\)-cycle. Disconnectedness of \(G-v\) is not a loophole: a disconnected graph with \(\delta\ge 3\) and no \(2^k\)-cycle is still a CE under the stated definition, and has smaller order.

**What S1 is not.** S1 is not a statement about all graphs of minimum degree at least 3. T-006 exhibits non-CE S1-pattern graphs, including \(K_{3,4}\):

- \(K_{3,4}\) has \(n=7\), \(V_3\) equal to the 4-side, and none of those four cubic vertices has a cubic neighbour, so S1 fails.
- The cut has size \(12=4|V_{\ge 4}|\), but each cubic vertex sends three edges to the high-degree side, so the \(2|V_3|\) upper bound fails and \(|V_3|=4<2n/3\).
- Deleting such a cubic vertex yields \(K_{3,3}\) with \(\delta=3\), exactly as the reduction predicts on the degree side.

Because \(K_{3,4}\) has 4-cycles, it is not a CE, and the example **cannot** be used to refute “every V-minimal CE satisfies S1.” It does show why S1 is the step that upgrades a \(4/7\)-type count (\(e\le 3|V_3|\)) to \(2/3\) (\(e\le 2|V_3|\)): when the total-domination hypothesis fails, the \(2/3\) bound can fail.

T-006’s short search on \(n\le 12\) found no CE-type S1 countermodel. That search is **not** a proof of nonexistence, and is not used here as a reason to PASS S1. The reason S1 is accepted for V-minimal CEs is the deletion-and-minimality argument above.

### 4.2 S2 — SOUND, contingent on C1 and S1

By C1, every edge incident to \(V_{\ge 4}\) goes to \(V_3\), so the cut has size at least \(4|V_{\ge 4}|\). By S1, each vertex of \(V_3\) has at least one neighbour in \(V_3\), hence sends at most two edges to \(V_{\ge 4}\), so the cut has size at most \(2|V_3|\). Therefore \(4|V_{\ge 4}|\le 2|V_3|\), i.e. \(|V_3|\ge 2n/3\). Equality saturates both estimates: every high-degree vertex has degree 4, and \(G[V_3]\) is 1-regular, hence a perfect matching on \(V_3\).

### 4.3 S3 — SOUND for the stated equality-case list

Let \(xy\) be a matching edge of \(G[V_3]\). In the equality case, no other \(V_3\) vertex is adjacent to \(x\) or \(y\). Deleting \(\{x,y\}\) drops the degree of a degree-4 vertex below 3 if and only if that vertex is adjacent to both ends. A subgraph cannot acquire a new cycle, so \(G-\{x,y\}\) fails to be a CE only by a degree drop (or by no longer having \(\delta\ge 3\) for that reason). V-minimality therefore forces at least one common high-degree neighbour. Two common high-degree neighbours would form a 4-cycle. Hence there is exactly one.

### 4.4 What is not approved

- Do **not** upgrade \(|V_3|\ge 2n/3\) to a strict inequality by citing Ducoffe–Dumitru, Theorem 3.7. That theorem, if accepted at all, is a separate preprint argument (auxiliary graph on \(V_{\ge 4}\), 2-degeneracy) and is not among the draft’s S-steps.
- Do not call C4 “Carr’s theorem” or “Ducoffe’s \(>2/3\).”
- Do not treat T-006 as a lemma acceptance.

### Blocking issues

- **C4-SCOPE — MINOR.** Any later write-up must state explicitly that S1 (and therefore the \(2/3\) bound) is for V-minimal / E-minimal counterexamples, not for arbitrary \(\delta\ge 3\) graphs. The \(K_{3,4}\) example is the witness for that scope restriction.
- **C4-NO-STRICT — MINOR.** Forbidden to encode or announce a strict \(>2/3\) bound from this draft.

**Approved candidate wording (not a theorem).** In every E-minimal counterexample, \(|V_3|\ge 2n/3\). The bound uses V-minimality to obtain that \(V_3\) is a total dominating set, together with C1. It is not asserted for arbitrary graphs of minimum degree at least 3, and it is not a strict inequality. If equality holds, then \(G[V_3]\) is a perfect matching, every vertex of \(V_{\ge 4}\) has degree 4, and each matching edge has exactly one common neighbour in \(V_{\ge 4}\).

---

## 5. Carr, arXiv:2605.22844 — primary-text line-check

Fetched from the arXiv HTML, v1, 13 May 2026. Status: **PREPRINT, not a locked theorem.**

Minimal counterexample in the note means minimum order, then minimum size, \(\delta\ge 3\), and no cycle of length a power of 2. That matches the draft’s E-minimal model.

### Lemma 0.1

**Quote (paraphrased from the fetched text, preserving the claim):** every proper subgraph \(H\subsetneq G\) of a minimal counterexample satisfies \(\delta(H)\le 2\).

**Verdict: ACCEPT** (preprint). The argument is: a proper subgraph with \(\delta\ge 3\) cannot contain a \(2^k\)-cycle (else so would \(G\)) and would contradict minimality. Sound.

### Corollary 0.1(1)

**Quote:** “Every vertex of \(G\) is adjacent to a vertex of degree exactly 3.”

**Verdict: ACCEPT** (preprint). Proof: \(G-v\) is a proper subgraph, so \(\delta(G-v)\le 2\); the only way a degree can drop to at most 2 is that a neighbour of \(v\) had degree exactly 3 in \(G\). This is the same deletion argument as C4 S1, and it is written for every vertex, including vertices of degree 3. The surrounding prose calls this “a dominating set”; the formal statement is the stronger total-domination claim.

### Corollary 0.1(2)

**Quote:** “The set of vertices of degree at least 4 forms an independent set.”

**Verdict: ACCEPT** (preprint) as a written argument; attributed by Carr to Markström. Same edge-deletion as C1.

### Theorem 0.1

**Quote:** “Let \(G\) be a minimal counterexample to the Erdős–Gyárfás conjecture. Then at least \(4/7\) of the vertices of \(G\) have degree exactly 3.”

**Verdict: GAP** (the inequality is valid, but the count is slack). The proof uses \(e(V_3,V_{\ge 4})\ge 4|V_{\ge 4}|\) from independence and minimum degree 4, and \(e(V_3,V_{\ge 4})\le 3|V_3|\) merely from \(d=3\). Those two estimates do imply \(|V_3|\ge 4n/7\), so the stated inequality is not false. But Corollary 0.1(1) already implies that every vertex of \(V_3\) has a neighbour in \(V_3\), hence sends at most two edges to \(V_{\ge 4}\), so \(e\le 2|V_3|\) and \(|V_3|\ge 2n/3\). The tightness gap is internal to the same note. This is why C4 must not be listed as “Carr’s \(4/7\).”

---

## 6. Ducoffe–Dumitru, arXiv:2609.28594 — primary-text line-check

Fetched from the arXiv HTML. Status: **PREPRINT, not a locked theorem.** Computational order bounds in that paper were not used and are not reviewed here.

### Lemma 2.1 and Corollary 2.2 (used for “no bridge” in their connectivity section)

**Lemma 2.1, quote:** in a minimal counterexample, every edge is contained in a cycle of length \(2^k+1\) for some integer \(k\ge 1\).

Proof idea: if the edge is not in a triangle, contract it; the contracted graph has minimum degree at least 3 and so contains a \(2^k\)-cycle, which must use the contracted vertex and lift to a cycle of length \(2^k+1\).

**Verdict: GAP** (write-up incomplete, conclusion likely recoverable). The proof does not spell out the case in which both cycle-neighbours of the contracted vertex, in the \(2^k\)-cycle of \(G/e\), lie in \(N(u)\) (or both in \(N(v)\)). In that case the cycle would lift to a \(2^k\)-cycle already in \(G\), which a CE cannot have. So the missing case is not a counterexample to the claim; it is an omitted case distinction. Until it is written, the contraction lemma is not a clean locked step. Corollary 2.2 (2-edge-connected) is only as strong as Lemma 2.1.

C2 does **not** rely on this lemma: its no-bridge conclusion is the S3–S4 order comparison.

### Theorem 2.3 (biconnected or 1-clique-sum)

**Quote (content of the seven listed conclusions):** if a minimal counterexample is not biconnected, then it has a unique cut-vertex \(c\); \(G-c\) has exactly two components \(A,B\); \(c\) has exactly two neighbours in \(A\) and exactly two in \(B\), each of degree 3; \(|A|=|B|\) and \(|E(A)|=|E(B)|\); and both blocks \(G[A\cup\{c\}]\), \(G[B\cup\{c\}]\) are 2-degenerate.

**Verdict: ACCEPT** of the full written list (unique cut-vertex; exactly two sides; attachment degree 2; four cubic neighbours; equal order; equal internal size; 2-degenerate blocks), as a preprint argument, **with** the Lemma 2.1 write-up gap inherited by the “no three sides / no bridge” step, and **not locked**. These refinements are already in the preprint; equal order and \(d_B(c)=2\) are **not** new to the T-003 draft.

The uniqueness argument is written (pp. 2–3 of the PDF): if another cut-vertex \(c'\) lies in \(A\), the same analysis gives two equal-order components \(A',B'\) of \(G-c'\); the side containing \(c\) contains all of \(B\cup\{c\}\), so \(\lvert A'\rvert\le\lvert A\rvert-1=\lvert B\rvert-1<\lvert B'\rvert\), a contradiction. The equal-size step is the same copying construction at equal order. The compressed sentence “if \(q=3\), every edge incident to \(c\) is a bridge” needs the degree count \(d(c)=3\) and one neighbour per side; that count can be filled in, but it is not written. The “at least two neighbours on each side” step uses Corollary 2.2 and is slightly implicit.

**Scope.** The authors state immediately after Corollary 2.4 that bipartite graphs and cubic graphs are not stable under edge contractions, so the results of this section do **not** automatically apply to minimal CEs *within* those classes. C2’s own no-bridge path (the S3–S4 block-sum count) does not use Lemma 2.1. The 1-clique-sum construction stays bipartite when the blocks are bipartite, but leaves the cubic class (the identified vertex has degree 4).

### Proposition 3.4

**Quote:** “For any minimal counter-example \(G=(V,E)\), \(\ell\ge 2n/3\) holds.”

**Verdict: ACCEPT** (preprint, not locked). After Lemma 3.2(2) (every degree-3 vertex has a degree-3 neighbour — the same total-domination claim as C4 S1), the cut satisfies \(4h\le e(L,H)=|L_1|+2|L_2|\le 2\ell\), hence \(\ell\ge 2h\) and \(\ell\ge 2n/3\). This is C4 S2.

### Theorem 3.7 (the strict improvement)

**Quote:** “For any minimal counter-example \(G=(V,E)\), \(\ell\ge 2n/3+1\) holds.”

The abstract’s “greater than \(2/3\)” is this numbered theorem (in fact a slightly stronger integer form). Proof, in outline: the auxiliary simple graph \(M\) on vertex set \(H=V_{\ge 4}\), with an edge for each \(L_2\) vertex, is shown in Lemma 3.5 to have no \(2^k\)-cycle and to be 2-degenerate (a \(\delta\ge 3\) subgraph of \(M\) would be a smaller CE), whence \(|L_2|\le 2h-3\) for \(h\ge 2\); combined with the cut lower bound this gives \(\ell\ge 2h+3\), i.e. \(h\le n/3-1\). The cases \(h=0\) and \(h=1\) are handled separately (the \(h=1,n=5\) case forces a \(C_4\) on the four cubic vertices).

**Verdict: ACCEPT** of the written argument as a preprint candidate for *general* minimal CEs, **not locked**. I did not find a broken step in Lemma 3.1, Lemma 3.5, or Theorem 3.7 on this reading (the \(h\ge 2\) arithmetic is \(\ell\ge\lvert L_1\rvert+\lvert L_2\rvert=(\lvert L_1\rvert+2\lvert L_2\rvert)-\lvert L_2\rvert\ge 4h-(2h-3)=2h+3\)). This is **not** a C4 S-step: the T-003 draft only reaches \(\lvert V_3\rvert\ge 2n/3\).

**Encoding consequence.** If Theorem 3.7 is accepted for general minimal CEs, then \(\ell\ge 2n/3+1\), so the T-003 C4 equality case \(\lvert V_3\rvert=2n/3\) **never occurs**. That equality analysis is vacuous for a general-graph search and must be **retired** from general-graph encodings, not hard-wired. It could at most remain relevant in a class where Theorem 3.7 is not available.

**Bipartite / cubic scope.** The authors place Lemma 3.5 and Theorem 3.7 under a doubling / contraction heading, and in §5.2 they refuse to use (C2) or (C3) in the bipartite encoding E3, keeping only the weak (C1). Independently of that label, a \(\delta\ge 3\) subgraph \(M'\) of the auxiliary graph \(M\) lives on \(H\) and need not be bipartite even if \(G\) is, so it does not contradict minimality *inside* the bipartite class. Do **not** impose the strict bound, or (C3), on a bipartite-restricted search without a proof that does not rely on a smaller CE leaving the class. This is not a promotion to `verified_results`.

---

## 7. Adversarial tests considered

All of the following, except the abstract V-minimal CE in the S-step arguments, are **not** counterexamples. They test mechanics or scope, not the existence of a CE.

| test | CE? | what it tests |
|---|---|---|
| \(K_4\) | no (has \(C_4\)) | C2 leaf-block with \(d_B(x)\ge 3\) would itself be a smaller \(\delta\ge 3\) graph; not a CE |
| Two \(K_4\)s sharing a vertex | no (has \(C_4\)) | S2: \(d_B(x)=3\) is correctly forbidden for a V-minimal CE; the blocks are not CEs |
| Two \(K_4\)s joined by a bridge | no (has \(C_4\) and, after subdivision of the attachments, \(n=10>9\)) | Internal bridge is not ruled out by S2 alone; S4’s strict order gap appears |
| 1-clique-sum of two subdivided \(K_4\)s | no (has \(C_3,C_4\); local check: 0 simple cycles use both copies; identified vertex degree 4, \(\delta=3\), order 9) | S3: identification creates no new simple cycle |
| Three leaf blocks around one cut-vertex | — | S4: \(n\ge 1+3(|V(B)|-1)>2|V(B)|-1\) for \(|V(B)|\ge 2\) |
| Petersen | no (has \(C_8\)) | C3 bounds are tight at \(n=10\) and still miss \(C_8\) |
| \(C_5\) | no (\(\delta=2\)) | Moore factor 2 needs \(\delta\ge 3\) |
| \(K_5\) / wheel plus a chord | no (has \(C_4\)) | C1 degree side of edge deletion; not a CE test |
| \(K_{3,4}\) (T-006) | no (has \(C_4\)) | S1 can fail, and then \(2/3\) can fail, outside the V-minimal CE class; \(G-v\cong K_{3,3}\) keeps \(\delta=3\) |
| \(K_5-e\) (T-006) | no | C1 and S1 both fail; not a CE |
| \(K_{2,4}\) plus a matching on the 4-side | no (has \(C_4\)) | Equality-case filter: two common high-degree neighbours |
| T-006 random search \(n\le 12\) | no CE found | Not a nonexistence proof; not used as evidence for a PASS |
| Disconnected union of two \(\delta\ge 3\) graphs | would be a non-V-minimal CE if each side were a CE | S1 of C2 |

---

## 8. Process note

The earlier file `reports/R01_REFEREE_T-005_C1C4_review.md` recorded only that the mandated `claude-opus-5-5` calls returned empty content, and issued no mathematical verdicts. This report supersedes it for the C1–C4 and primary-text line-check. Ledger cumulative spend remains \(\$0.2536\) after those failed calls (booked at \(\$0\); origin-side billing unknown). No further external-brain spend was made on this continuation.


---

## 9. T-005B addendum: local PDF re-check, T-009 comparison, Theorem 2.5, and encoding consequences

This section folds T-009 and the T-005B brief into the same report. It does not restart the C1–C4 line-check. Sources for this addendum are the local PDFs `papers/carr.pdf` (4 pages) and `papers/dd.pdf` (13 pages), with `papers/dd.html` used wherever `pdftotext` collapses \(2^k\). T-009 was treated as an independent `CANDIDATE_RESULT` note, not as a self-PASS. No external-brain call was made.

### 9.1 C1–C4, unchanged in grade, tightened in encoding

C1, C2, C3, and C4 remain **PASS_WITH_CAVEATS**. None is promoted to `verified_results`. T-006 remains `EMPIRICAL_OBSERVATION` only; \(K_{3,4}\) still shows that C4 S1 is not a claim about all \(\delta\ge 3\) graphs and still does not refute S1 for V-minimal CEs.

The new encoding point is only on C4. The written S-steps of T-003 still stop at \(\lvert V_3\rvert\ge 2n/3\). If Ducoffe–Dumitru Theorem 3.7 is accepted for general minimal CEs (as a preprint candidate, not a locked theorem), then \(\ell\ge 2n/3+1\), the equality case \(\lvert V_3\rvert=2n/3\) is empty, and that case must be **removed** from general-graph encodings. The same strict bound must **not** be added to a bipartite-restricted search.

Equal order and attachment degree \(d_B(x)=2\) in C2 are already Theorem 2.3(2),(3)–(5). They are not new T-003 refinements.

### 9.2 Carr, re-read from `papers/carr.pdf`

- **Lemma 0.1.** **ACCEPT** (preprint, not locked). A proper subgraph with \(\delta\ge 3\) would be a smaller lex-order CE or would place a \(2^k\)-cycle already in \(G\).
- **Corollary 0.1(1).** **ACCEPT** (preprint, not locked). Confirmed on the PDF: \(G-v\) is a proper subgraph, so some neighbour of \(v\) had degree 3. The formal statement is total domination; the surrounding sentence “the cubic vertices form a dominating set” is weaker than the proof, as T-009 notes, and is not later used as a hypothesis except insofar as Theorem 0.1 then fails to use the stronger cut.
- **Corollary 0.1(2).** **ACCEPT** (preprint, not locked); Carr attributes it to Markström.
- **Theorem 0.1 (\(4/7\)).** **GAP** (tightness, not a false bound). The PDF proof really does use \(e(V_3,V_{\ge 4})\le 3\lvert V_3\rvert\). Combined with the lower cut this yields \(\lvert V_3\rvert\ge 4n/7\), which is valid. Corollary 0.1(1) already upgrades the same cut to \(e\le 2\lvert V_3\rvert\) and \(\lvert V_3\rvert\ge 2n/3\). T-009 labelled the same mathematics ACCEPT with a sharpness note; the stricter referee label here remains GAP in tightness. Do not list C4 as “Carr’s \(4/7\).”
- Carr’s introduction says the conjecture has been verified for “planar graphs” among other classes. Ordinary planar graphs of minimum degree 3 are not a settled case in the usual literature; this is a background inaccuracy and does not affect Lemma 0.1–Theorem 0.1.

### 9.3 Ducoffe–Dumitru, re-read from `papers/dd.pdf`

- **Lemma 2.1.** **GAP** (write-up incomplete; the claim is likely recoverable). The PDF, like the HTML, lifts a \(2^k\)-cycle of \(G/e\) through the contracted vertex to a cycle of length \(2^k+1\) through \(e\), without writing the case in which both cycle-neighbours of the contracted vertex lie in \(N(u)\) or both in \(N(v)\). That case would already be a \(2^k\)-cycle in \(G\), so it is not a counterexample to the lemma. T-009 ACCEPTed Lemma 2.1 without recording this omission; that clean ACCEPT is **not** adopted here. Corollary 2.2 is only as strong as Lemma 2.1.
- **Theorem 2.3.** **ACCEPT** (preprint, not locked), inheriting the Lemma 2.1 write-up gap on the no-bridge step used to rule out \(q=3\). After reading the PDF proof, the uniqueness, equal-size, cubic-neighbour, and 2-degeneracy clauses are accepted as written preprint arguments, not only the dichotomy and \(d_B(c)=2\). They are already in the preprint. Scope: not automatic for cubic- or bipartite-restricted minimal CEs (authors, p. 3).
- **Theorem 2.5.** **GAP.** Confirmed on p. 3 of the PDF: “The proof is very similar to that of Theorem 2.3, and therefore it is omitted.” The statement (unique bridge, equal-order and equal-size sides, 2-degenerate sides, for a minimal cubic CE or a minimal CE in a hereditary, bridge-addable class closed under disjoint unions) is **not** accepted on this pass. Track A must not hard-wire it.
- **Proposition 3.4.** **ACCEPT** (preprint, not locked). Deletion-only; valid for minimal CEs in a monotone class, including bipartite graphs.
- **Lemma 3.5 and Theorem 3.7.** **ACCEPT** (preprint, not locked) for *general* minimal CEs. Lemma 3.1 is a short folklore bound for 2-degenerate graphs, and the \(h\ge 2\) arithmetic of Theorem 3.7 checks. The authors themselves exclude (C2) and (C3) from the bipartite encoding E3; independently, \(M'\) need not remain bipartite. Do not impose the strict bound on a bipartite-restricted search.
- **Theorem 5.1, \(n\le 40/66/48\).** **PREPRINT_CLAIM.** Not reproduced, not accepted as theorems.

### 9.4 Disagreements with T-009

T-009 is a careful reading of the same PDFs and is mostly aligned with this review. Two labels are not adopted unchanged:

1. Carr Theorem 0.1: T-009 says ACCEPT (valid but not sharp). This review keeps **GAP** in tightness, with the same mathematics.
2. Lemma 2.1: T-009 says ACCEPT. This review keeps a write-up **GAP** for the omitted same-side-neighbour case.

On the points ORCH asked to judge, this review agrees with T-009’s substance: Theorem 2.3 already contains the equal-order and attachment-degree data; Theorem 2.5 is GAP because the proof is omitted; if Theorem 3.7 is accepted for general minimal CEs then the T-003 C4 equality case is vacuous for general-graph encodings; the strict bound has a bipartite-scope restriction; and \(n\le 40/66/48\) stay PREPRINT_CLAIM. Agreement on substance is not a self-PASS of T-009, and none of these 2026 preprint claims is locked.

### 9.5 Approved candidate wording, revised only for C4

C1–C3 wording is unchanged from §1–§3 of this report. The C4 candidate wording is tightened as follows.

In every E-minimal counterexample, \(\lvert V_3\rvert\ge 2n/3\). The bound uses V-minimality to obtain that \(V_3\) is a total dominating set, together with C1. It is not asserted for arbitrary graphs of minimum degree at least 3. The T-003 S-steps do not prove a strict inequality. If Ducoffe–Dumitru Theorem 3.7 is used as a preprint candidate for *general* minimal counterexamples, then \(\lvert V_3\rvert\ge 2n/3+1\), the equality case \(\lvert V_3\rvert=2n/3\) does not occur, and that case must not be encoded in a general-graph search. Neither Theorem 3.7 nor the equality analysis may be imposed on a bipartite-restricted search without a class-preserving proof. This remains a candidate, not a theorem.
