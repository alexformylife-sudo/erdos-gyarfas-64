# T-016 — candidate fill-in of the thin \(q=3\) degree-count in Ducoffe–Dumitru Theorem 2.3

**Claim level:** `CANDIDATE_RESULT` (not a locked theorem, not a `VERIFIED_LEMMA`, no self-PASS).

**Task.** Write the missing degree-count that justifies one compressed sentence in the published proof of Theorem 2.3 of Ducoffe–Dumitru, arXiv:2609.28594v1: if \(q=3\), then \(\deg(c)=3\) and \(c\) has exactly one neighbour in each component of \(G-c\), hence every edge incident to \(c\) is a bridge, contradicting Corollary 2.2. This note supplies only that sentence. It does not prove the omitted Theorem 2.5, does not regenerate C1–C4, and does not reopen the already-reviewed Lemma 2.1 same-side case.

**Sources (primary text, not re-typed from memory).** Guillaume Ducoffe and Bogdan Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies: `papers/dd.pdf`, `papers/dd.html`. The residual was recorded as `THM-2-3-Q3-THIN` in `reports/R03_REF_T-015_lemma21_sameside.md`. Related earlier notes consulted only for status: `proofs/R03_THEO_T-014_dd_lemma21_sameside.md`, `reports/R02_REF_T-005_review.md`.

**External brain.** Not used. The missing step is a short integer count from the authors' own degree-drop remark. Budget reserved; not spent.

**Minimality convention (as in the paper).** A counterexample (CE) is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). A *minimal* CE minimises \((|V|,|E|)\) lexicographically.

**What this file is not.** It does not upgrade Lemma 2.1, Corollary 2.2, or Theorem 2.3 to locked or refereed theorems, and it writes nothing into `verified_results`. It does not authorise encoding those statements, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any cubic- or bipartite-restricted search. It does not touch T-011, T-012, or \(n=62\).

---

## 1. The published jump and the residual

**Theorem 2.3, quoted in substance from the HTML.** If \(G\) is a minimal CE and is not biconnected, then it has a unique cut-vertex \(c\); \(G-c\) has exactly two components \(A,B\); \(c\) has exactly two neighbours in each component, each of degree three; \(|A|=|B|\) and \(|E(A)|=|E(B)|\); and both blocks are 2-degenerate.

**The degree-drop remark (pinpoint).** Immediately after introducing the components \(C_{1},\ldots,C_{q}\) of \(G-c\), the proof says: “By minimality of \(G\), the removal of any component \(C_{j}\) must result in vertex \(c\) having degree strictly less than 3. Therefore, \(q\le 3\).”

**The thin sentence (T-015 residual `THM-2-3-Q3-THIN`).** “Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2. As a result, \(q=2\) holds.” T-015 recorded that the jump to “every incident edge is a bridge” uses \(\deg(c)=3\) and exactly one neighbour in each component, which can be filled from the degree-drop remark, but is not written. The inherited dependence of this step on the Lemma 2.1 write-up (via Corollary 2.2) was candidately repaired by T-014/T-015; Corollary 2.2 remains `ACCEPT_WITH_CAVEATS`, not locked. The present note fills only the missing count.

The later sentences “\(c\) has at least two neighbours in each component” and “exactly two” are argued *after* \(q=2\) has been concluded. They are not used below, and they are not supplied as a new argument here.

---

## 2. Standing hypotheses

Let \(G\) be a minimal CE in the class of all finite simple graphs, or in a class \(\mathcal{F}\) that is stable under the operations used in Section 2 of the paper (edge- and vertex-deletions, edge contractions, and 1-clique-sums). Assume \(c\) is a cut-vertex of \(G\), and let \(C_{1},\ldots,C_{q}\) be the connected components of \(G-c\), with \(q\ge 2\). Write \(d_{j}=|N_{G}(c)\cap C_{j}|\) and \(\deg(c)=\sum_{j=1}^{q}d_{j}\).

A preliminary used implicitly by the authors, recorded here only for the count: a minimal CE is connected, for otherwise a component with minimum degree at least 3 would be a smaller CE. Thus every component \(C_{j}\) has at least one neighbour of \(c\), i.e. \(d_{j}\ge 1\) for every \(j\). (There are no edges of \(G\) between distinct components of \(G-c\).)

The contradiction at the end of Section 3 invokes Corollary 2.2, which in the paper depends on Lemma 2.1 and therefore inherits the authors' contraction-scope warning (stated after Corollary 2.4): the results of this section do not automatically apply to minimal CEs taken only within the cubic class or only within the bipartite class. That scope is not removed by filling the count.

---

## 3. Candidate degree-count

### S1. The degree-drop remark, expanded

Fix any index \(j\in\{1,\ldots,q\}\), and let \(G_{j}=G-C_{j}=G\bigl[(V(G)\setminus C_{j})\bigr]\). This is an induced subgraph on fewer vertices. Every vertex of \(G_{j}\) other than \(c\) has the same degree as in \(G\), because there are no edges from \(V(G_{j})\setminus\{c\}\) to \(C_{j}\). The degree of \(c\) in \(G_{j}\) is
\[
\deg_{G_{j}}(c)=\deg_{G}(c)-d_{j}=\sum_{i\neq j}d_{i}.
\]
The graph \(G_{j}\) is \(2^{k}\)-cycle-free, as a subgraph of the CE \(G\). If \(\deg_{G_{j}}(c)\ge 3\), then \(\delta(G_{j})\ge 3\), so \(G_{j}\) would be a smaller CE, contradicting minimality in a class closed under this vertex-deletion. Therefore
\[
\sum_{i\neq j}d_{i}\le 2\qquad\text{for every }j.
\]
This is the authors' degree-drop remark (“the removal of any component \(C_{j}\) must result in vertex \(c\) having degree strictly less than 3”).

### S2. The already-written bound \(q\le 3\)

If \(q\ge 4\), then for any \(j\) one would have \(\sum_{i\neq j}d_{i}\ge q-1\ge 3\), since each \(d_{i}\ge 1\), contradicting S1. Hence \(q\le 3\), as the authors conclude.

### S3. If \(q=3\), then each \(d_{j}=1\) and \(\deg(c)=3\) (the missing count)

Now assume \(q=3\). For each \(j\), S1 gives \(\sum_{i\neq j}d_{i}\le 2\). The same sum is at least 2, because it has two terms and each term is at least 1. Therefore \(\sum_{i\neq j}d_{i}=2\), and both terms equal 1. Since \(j\) was arbitrary,
\[
d_{1}=d_{2}=d_{3}=1,\qquad \deg(c)=d_{1}+d_{2}+d_{3}=3.
\]
Thus \(c\) has exactly one neighbour in each component of \(G-c\).

### S4. Every edge incident to \(c\) is then a bridge

The three edges incident to \(c\) are precisely the three edges \(cw_{j}\), where \(w_{j}\) is the unique neighbour of \(c\) in \(C_{j}\). Fix any \(j\). Every path in \(G\) from a vertex of \(C_{j}\) to a vertex of \(V(G)\setminus C_{j}\) must use \(c\), and the unique edge of \(G\) with one end in \(C_{j}\) and the other end equal to \(c\) is \(cw_{j}\). Deleting \(cw_{j}\) therefore separates \(C_{j}\) from the rest of \(G\). So each of the three edges incident to \(c\) is a bridge.

### S5. Contradiction with Corollary 2.2, and the conclusion \(q=2\)

Corollary 2.2, at its present candidate level (`ACCEPT_WITH_CAVEATS`, not locked), says that a minimal CE in a class stable under the contraction used in Lemma 2.1 is 2-edge-connected, hence has no bridge. This contradicts S4. Therefore \(q=3\) is impossible, and S2 leaves \(q=2\), which is the published conclusion of the thin sentence.

The appeal to Corollary 2.2 is exactly the one in the preprint. This note does not replace it by a different no-bridge argument, and it does not reopen T-003 C2 (whose no-bridge path does not use Lemma 2.1).

### S6. Candidate status of the fill-in

S1–S5 are a candidate completion of the compressed \(q=3\) sentence, not a locked theorem. They use only: the published degree-drop remark, connectedness of a minimal CE, integer counting, the definition of a bridge, and Corollary 2.2 at the candidate level already recorded by T-015.

---

## 4. Boundary self-tests

These checks test the arithmetic of S1–S4 on small non-CEs (each contains a \(C_{4}\) inside a \(K_{4}\) block). Consistency of the count on a non-CE is not a proof of Theorem 2.3. Implemented with NetworkX 3.7, 2026-11-29 00:44 CST (UTC+8). In each example a new apex \(c\) is joined to one or two vertices of otherwise disjoint copies of \(K_{4}\); every graph has \(\delta=3\).

### Self-test A. Three \(K_{4}\) blocks, one attachment each (\(q=3\), the thin configuration)

The graph has 13 vertices, \(\deg(c)=3\), and \(q=3\) with \((d_{1},d_{2},d_{3})=(1,1,1)\). Removing any one block leaves \(\deg(c)=2<3\), so the degree-drop of S1 holds. The three edges incident to \(c\) are exactly the three bridges, and the graph is not 2-edge-connected. This is the configuration S3–S4 describe.

### Self-test B. Four \(K_{4}\) blocks, one attachment each (\(q=4\), why \(q\le 3\))

The graph has \(\deg(c)=4\) and \(q=4\) with each \(d_{j}=1\). Removing any one block leaves \(\deg(c)=3\) and \(\delta=3\), so the degree-drop of S1 *fails*. This matches S2: a graph satisfying the degree-drop remark cannot have \(q\ge 4\).

### Supplementary check. Mixed \(d_{j}\) at \(q=3\), and the \(q=2\) shape

If \(q=3\) but \((d_{1},d_{2},d_{3})=(2,1,1)\), then removing a 1-neighbour block leaves \(\deg(c)=3\), so S1 fails. Thus the degree-drop at \(q=3\) already forces all \(d_{j}=1\); a mixed count cannot occur. By contrast, two \(K_{4}\) blocks with two attachments each (the shape Theorem 2.3 claims after \(q=2\)) has \(\deg(c)=4\), satisfies S1 (removing one block leaves \(\deg(c)=2\)), and has *no* bridge incident to \(c\): the graph is 2-edge-connected. So the same degree-drop does not by itself make the incident edges into bridges when \(q=2\); the jump in the thin sentence is special to \(q=3\).

---

## 5. Does this close `THM-2-3-Q3-THIN`?

**Candidate assessment, not a self-PASS.** On this reading, S3–S4 fill the missing count, and S5 is precisely the published appeal to Corollary 2.2. There is no residual hole *inside* this integer dichotomy: under the degree-drop remark, \(q=3\) is equivalent to \(\deg(c)=3\) with one neighbour in each component, which makes every incident edge a bridge. Whether the residual is actually closed is for REFEREE to decide. This file remains a `CANDIDATE_RESULT`. It does not write `VERIFIED_LEMMA`, does not self-certify `PASS`, and does not ask that Theorem 2.3 be locked or entered into `verified_results`.

**Residual issues that this note does *not* claim to close.**

- **Scope.** The exclusion of \(q=3\), *as written*, uses Corollary 2.2, hence Lemma 2.1, hence a class stable under the contraction of an edge. The authors already warn that bipartite graphs and cubic graphs are not stable under edge contractions, so the results of Section 2 do not automatically apply to minimal bipartite CEs or minimal cubic CEs. The degree-count of S3 itself uses only vertex-deletion minimality, but this task does not promote a deletion-only substitute for Corollary 2.2, and it does not authorise encoding Theorem 2.3 into the running cubic-bipartite \(n=60\) job or any other class-restricted search.
- **The rest of Theorem 2.3.** Equal order, equal size, uniqueness of the cut-vertex, cubic neighbours, and 2-degeneracy of the blocks are already in the preprint and are not re-argued here. T-015 recorded that equal order and attachment degree 2 are not new T-003 refinements. After \(q=2\), the published proof still has a slightly compressed “at least two neighbours in each component” step (naturally also from Corollary 2.2: a single neighbour would already be a bridge). That sentence sits *after* the \(q=3\) jump and is not the residual this task was asked to fill.
- **Theorem 2.5.** Still a GAP: the proof is omitted (“very similar to that of Theorem 2.3, and therefore it is omitted”). This task does not supply it. Track A must not hard-wire it.
- **Corollary 2.2.** Remains `ACCEPT_WITH_CAVEATS`, not locked. The present fill-in is only as strong as that corollary.

---

## 6. Encoding guidance (Track A)

Prepare nothing new from this note for the running cubic-bipartite \(n=60\) job, or for any cubic- or bipartite-restricted encoding. Do not hard-wire Lemma 2.1, Corollary 2.2, or Theorem 2.3 into those searches. Do not revive the T-003 C4 equality case, and do not impose the strict bound \(\ell\ge 2n/3+1\) or (C2)/(C3) on a bipartite-restricted job. If, later, a *general-graph* (not class-restricted) minimal-CE search is opened, the \(q=2\) alternative of Theorem 2.3 may be prepared only as a preprint candidate constraint, still awaiting a REFEREE decision on this write-up, and still not written into `verified_results`.

---

## 7. Next for ORCH / REFEREE

Please line-check Section 3, especially S1 and S3–S4, against the same PDF/HTML, as a fill-in of `THM-2-3-Q3-THIN`. The question is whether the degree-count is written completely and correctly, not whether the 2026 preprint becomes a locked theorem. No self-PASS.
