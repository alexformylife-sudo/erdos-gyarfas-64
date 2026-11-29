# T-014 — candidate write-up of the omitted same-side-neighbour case in Ducoffe–Dumitru Lemma 2.1

**Claim level:** `CANDIDATE_RESULT` (not a locked theorem, not a `VERIFIED_LEMMA`, no self-PASS).

**Task.** Supply a complete case analysis for the same-side-neighbour lift that REFEREE (T-005B) marked as a write-up GAP in Lemma 2.1 of Ducoffe–Dumitru, arXiv:2609.28594v1. The target is only this omitted case. The note does not regenerate T-003 C1–C4, does not retry T-005/T-005B, and does not prove the omitted Theorem 2.5.

**Sources (primary text, not re-typed from memory).** Guillaume Ducoffe and Bogdan Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies: `papers/dd.pdf`, `papers/dd.html`. Length statements follow the HTML, where Lemma 2.1 is a cycle of length \(2^{k}+1\). Related files consulted for the gap statement only: `reports/R02_REF_T-005_review.md`, `proofs/R02_THEO_T-009_carr_ducoffe_linecheck.md`.

**External brain.** Not used. The omitted case is a short, local dichotomy in the authors' contraction, and it can be written directly from the primary text. Budget reserved; not spent.

**Minimality convention (as in the paper).** A counterexample (CE) is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). A *minimal* CE minimises \((|V|,|E|)\) lexicographically. Cycles of length \(3=2^{1}+1\) are allowed; “cycle” means a simple cycle throughout.

**What this file is not.** It does not upgrade Lemma 2.1, Corollary 2.2, or Theorem 2.3 to locked or refereed theorems. It does not authorise encoding this contraction lemma, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into a bipartite-restricted or cubic-restricted search (including any running cubic-bipartite \(n=60\) job). It does not touch T-011, T-012, or \(n=62\).

---

## 1. The published statement and the omitted case

**Lemma 2.1, quoted from the HTML.** “In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^{k}+1\), for some integer \(k\ge 1\).”

**Published proof, quoted in substance.** If \(e\) belongs to a triangle, take \(k=1\). Otherwise the ends of \(e\) have no common neighbours, so the contracted simple graph \(G'=G/e\) still has minimum degree at least 3. By minimality, \(G'\) contains a cycle of length \(2^{k}\) for some \(k\ge 2\). “As this cycle does not exist in \(G\), it must contain the vertex \(v_{e}\) resulting from the contraction of the edge \(e\). Therefore, there is a cycle of length \(2^{k}+1\) in \(G\) that contains the edge \(e\).”

**The T-005B GAP (write-up incomplete, conclusion likely recoverable).** Let \(x,y\) be the two neighbours of the contracted vertex \(v_{e}\) on a \(2^{k}\)-cycle of \(G/e\). The published text does not treat the case in which \(\{x,y\}\subseteq N_{G}(u)\) or \(\{x,y\}\subseteq N_{G}(v)\), where \(e=uv\). In that case the cycle would lift to a \(2^{k}\)-cycle already in \(G\), which a CE cannot have. The missing text is a case distinction, not a counterexample to the claim. T-009 marked Lemma 2.1 `ACCEPT` without recording this omission; T-005B did not adopt that clean `ACCEPT`. This note writes the missing case as a *candidate* complement only.

---

## 2. Standing hypotheses and notation

Let \(G\) be a minimal CE in the class of all finite simple graphs, or in a class \(\mathcal{F}\) that is stable under the edge contraction used below (the authors' own scope, Section 2, first paragraph). Let \(e=uv\in E(G)\) be arbitrary, and write \(N^{\circ}(u)=N_{G}(u)\setminus\{v\}\) and \(N^{\circ}(v)=N_{G}(v)\setminus\{u\}\). Let \(G'=G/e\) be the simple graph obtained by contracting \(e\) and deleting loops and multiple edges, and let \(v_{e}\) be the contracted vertex.

The argument of Section 3 is claimed only under these hypotheses. It is *not* claimed for a graph that is merely minimal among cubic CEs, or merely minimal among bipartite CEs: those classes are not stable under edge contraction, as the authors state immediately after Corollary 2.4.

---

## 3. Candidate case analysis

### S1. Triangle gate (already written)

If \(e\) lies in a triangle, then \(e\) lies in a cycle of length \(3=2^{1}+1\), and the lemma holds for this edge with \(k=1\). In this case one does not contract \(e\). (If one did, a common neighbour of \(u\) and \(v\) would become a neighbour of \(v_{e}\) of degree one less than in \(G\), and \(\delta(G')\ge 3\) can fail.)

Henceforth assume \(e\) lies in no triangle. Then \(N^{\circ}(u)\cap N^{\circ}(v)=\emptyset\).

### S2. The contracted graph still has minimum degree at least 3 (already written)

No loops appear, because \(G\) is simple. No multiple edges appear, because \(u\) and \(v\) have no common neighbour. For every \(w\notin\{u,v\}\), one has \(\deg_{G'}(w)=\deg_{G}(w)\ge 3\). For the contracted vertex,
\[
\deg_{G'}(v_{e})=\deg_{G}(u)+\deg_{G}(v)-2\ge 3+3-2=4.
\]
Thus \(\delta(G')\ge 3\). Also \(|V(G')|=|V(G)|-1\).

### S3. A \(2^{k}\)-cycle in \(G'\) (already written, minimality)

If \(G'\) had no cycle of length \(2^{k}\) for any \(k\ge 2\), then \(G'\) would be a CE of smaller order, contradicting minimality of \(G\) in a class closed under this contraction. Hence \(G'\) contains a simple cycle \(C'\) of length \(2^{k}\) for some integer \(k\ge 2\). In particular \(|V(C')|\ge 4\).

### S4. \(C'\) must use \(v_{e}\) (already written, here only expanded)

If \(v_{e}\notin V(C')\), then every vertex and every edge of \(C'\) already lies in \(G\), so \(C'\) is a \(2^{k}\)-cycle in \(G\), contradicting that \(G\) is a CE. Therefore \(v_{e}\in V(C')\).

(The published sentence “as this cycle does not exist in \(G\)” is the same dichotomy, compressed. The next step is the one that was not written.)

### S5. The two cycle-neighbours of \(v_{e}\)

Let \(x,y\) be the two neighbours of \(v_{e}\) on \(C'\). These are distinct because \(C'\) is a simple cycle of length at least 4. Write
\[
C'\colon\quad v_{e}-x-P-y-v_{e},
\]
where \(P\) is an \(x\)–\(y\) path in \(G'\) of length \(2^{k}-2\), internally disjoint from \(v_{e}\). All vertices of \(xPy\) lie in \(V(G)\setminus\{u,v\}\), and every edge of \(P\) is already an edge of \(G\). The two edges \(v_{e}x\) and \(v_{e}y\) of \(G'\) each come from exactly one original edge: \(x\in N^{\circ}(u)\cup N^{\circ}(v)\) and \(y\in N^{\circ}(u)\cup N^{\circ}(v)\). By S1 the two sets \(N^{\circ}(u)\) and \(N^{\circ}(v)\) are disjoint, so each of \(x,y\) lies in exactly one of them.

### S6. Same-side-neighbour case (omitted in the preprint; written here as a candidate)

Suppose \(\{x,y\}\subseteq N^{\circ}(u)\). Replacing \(v_{e}\) by \(u\) yields the closed walk
\[
u-x-P-y-u
\]
in \(G\). The vertices of this walk are \(\{u\}\cup V(xPy)\). They are pairwise distinct: the vertices of \(xPy\) are distinct and avoid \(\{u,v\}\), and \(x\neq y\). Each consecutive pair is an edge of \(G\) (the two edges \(ux,uy\) exist by the same-side hypothesis, and the edges of \(P\) exist in \(G\) by S5). Therefore \(u-x-P-y-u\) is a simple cycle in \(G\) of length
\[
(2^{k}-2)+2=2^{k}.
\]
This contradicts that \(G\) is a CE.

The symmetric argument, with \(u\) replaced by \(v\), applies if \(\{x,y\}\subseteq N^{\circ}(v)\).

Hence, in a CE, the same-side-neighbour case cannot occur. It is not a counterexample to Lemma 2.1: it is a configuration already forbidden by the CE hypothesis, once the lift is written down.

### S7. Opposite-side-neighbour case (the lift claimed by the authors)

By S6, it is impossible that both cycle-neighbours lie in \(N^{\circ}(u)\), or both in \(N^{\circ}(v)\). Therefore, up to swapping the labels \(x\) and \(y\), one has \(x\in N^{\circ}(u)\) and \(y\in N^{\circ}(v)\). Replacing \(v_{e}\) by the path \(u-e-v\) yields the closed walk
\[
u-x-P-y-v-u
\]
in \(G\). The vertices are \(\{u,v\}\cup V(xPy)\), which are pairwise distinct. Each consecutive pair is an edge of \(G\), including the edge \(e=uv\). The length is
\[
(2^{k}-2)+3=2^{k}+1.
\]
Thus \(e\) lies in a simple cycle of length \(2^{k}+1\) in \(G\), as claimed.

### S8. Conclusion (candidate)

Every edge of a minimal CE, in a class closed under the contraction of S2, lies in a cycle of length \(2^{k}+1\) for some integer \(k\ge 1\): either a triangle (S1), or the opposite-side lift of S7. The same-side alternative of S6 is impossible in a CE. This is a candidate completion of the published proof of Lemma 2.1, not a locked theorem.

---

## 4. Boundary self-tests

These checks test the lift on small non-CEs (each already has a \(2^{k}\)-cycle). Consistency of a reduction on a non-CE is not a proof of the lemma; it only confirms that the two lifts of S6–S7 do what the case analysis claims, and that the triangle gate of S1 is necessary. Implemented with NetworkX 3.7, 2026-11-29 00:29 CST (UTC+8).

### Self-test A. Same-side lift on \(K_{3,3}\) (cubic, triangle-free)

Label the parts \(\{u,a_{1},a_{2}\}\) and \(\{v,b_{1},b_{2}\}\), and contract \(e=uv\). Then \(e\) lies in no triangle, \(\delta(G/e)=3\), and \(\deg(v_{e})=4\). The \(2^{k}\)-cycles of \(G/e\) (all of length 4) split as follows:

- One cycle misses \(v_{e}\): \(a_{1}b_{1}a_{2}b_{2}\), already a \(C_{4}\) in \(K_{3,3}\) (S4).
- Four cycles use \(v_{e}\) and are same-side. One example: \(C'\colon a_{1}-v_{e}-a_{2}-b_{1}-a_{1}\), with both cycle-neighbours \(a_{1},a_{2}\) in \(N^{\circ}(v)\). The S6 lift is \(a_{1}-v-a_{2}-b_{1}-a_{1}\), a simple \(C_{4}\) in \(K_{3,3}\), verified edge by edge.
- No opposite-side \(2^{k}\)-cycle appears in this example (opposite-side closed walks through \(v_{e}\) have length 3). That is compatible with S6: the graph is already not a CE, by the same-side and \(v_{e}\)-avoiding \(C_{4}\)s.

### Self-test B. Same-side lift on \(K_{3,4}\) (mixed degrees)

Label the parts \(\{u,a_{1},a_{2}\}\) and \(\{v,b_{1},b_{2},b_{3}\}\), and contract \(e=uv\). Degrees in \(G\) are \(4,4,4\) on the first part and \(3,3,3,3\) on the second. Again \(e\) lies in no triangle, \(\delta(G/e)=3\), and \(\deg(v_{e})=5\). A same-side \(C_{4}\) in \(G/e\) is \(a_{1}-v_{e}-a_{2}-b_{1}-a_{1}\), with both cycle-neighbours in \(N^{\circ}(v)\). The S6 lift is \(a_{1}-v-a_{2}-b_{1}-a_{1}\), a simple \(C_{4}\) in \(K_{3,4}\), verified edge by edge. So the same-side lift does not depend on regularity.

### Supplementary check. Opposite-side lift, and the triangle gate, on the triangular prism

The triangular prism is cubic, with triangles \(uxz\) and \(vx'z'\) and pillars \(uv,xx',zz'\). Contracting the pillar \(e=uv\) (which lies in no triangle) yields both an S4 cycle missing \(v_{e}\), namely \(xzx'z'\), and opposite-side \(C_{4}\)s through \(v_{e}\). One of the latter is \(C'\colon x-v_{e}-z'-z-x\), with \(x\in N^{\circ}(u)\) and \(z'\in N^{\circ}(v)\). The S7 lift is \(u-x-z-z'-v-u\), a simple \(C_{5}=2^{2}+1\) through \(e\), verified edge by edge. No same-side \(2^{k}\)-cycle through \(v_{e}\) occurs in this example.

The triangle edge \(ux\) is already in a \(C_{3}\), so S1 applies and one does not contract. If one contracts it anyway, the common neighbour \(z\) loses a unit of degree and \(\delta(G/e)=2\), so the hypothesis of S2–S3 fails. This is why the triangle gate cannot be dropped.

---

## 5. Does this close the T-005B GAP?

**Candidate assessment, not a self-PASS.** On this reading, S4–S7 close the write-up gap that T-005B recorded: the same-side configuration lifts to a \(2^{k}\)-cycle already in \(G\), and is therefore impossible in a CE; the only remaining alternative is the opposite-side lift of length \(2^{k}+1\) through \(e\). There is no residual hole *inside* this dichotomy (miss \(v_{e}\) / same-side / opposite-side), and the case is not a counterexample to the lemma.

Whether the gap is actually closed is for REFEREE to decide. This file remains a `CANDIDATE_RESULT`. It does not write `VERIFIED_LEMMA`, does not self-certify `PASS`, and does not ask Track A to treat Lemma 2.1 as locked.

**Residual issues that this note does *not* claim to close.**

- **Scope.** The contraction step needs a class closed under \(G\mapsto G/e\). The authors already warn, after Corollary 2.4, that bipartite graphs and cubic graphs are not stable under edge contractions, so “our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples.” After contraction, \(\deg(v_{e})\ge 4\), so \(G'\) leaves the cubic class; and \(v_{e}\) has neighbours in both colour classes of a bipartite graph, so \(G'\) need not remain bipartite. Lemma 2.1, even if the present case is accepted, must not be imposed on a cubic- or bipartite-restricted search.
- **Theorem 2.3, a separate thin step.** T-005B recorded that Theorem 2.3 inherits the Lemma 2.1 write-up GAP on the no-bridge step used to rule out \(q=3\). If REFEREE accepts the present complement, that inherited dependence on Lemma 2.1 / Corollary 2.2 would be candidately repaired. A distinct, already noted thinness remains: the compressed sentence “if \(q=3\), every edge incident to \(c\) is a bridge” uses that \(c\) then has degree 3 and exactly one neighbour in each component, which can be filled from the authors' earlier degree-drop remark, but is not written. That sentence is *not* part of the Lemma 2.1 same-side case and is not supplied here.
- **Theorem 2.5.** Still a GAP: the proof is omitted in the preprint. This task does not supply it.

---

## 6. Consequences for Corollary 2.2 and Theorem 2.3

**Corollary 2.2** (“Any minimal counter-example is 2-edge connected”) is argued solely by “every edge is in a cycle, so there can be no bridge.” It is only as strong as Lemma 2.1. If the candidate complement is accepted, the corollary follows at the same candidate level, with the same scope (not automatic for cubic- or bipartite-restricted minimal CEs). Any cycle through the edge would already forbid a bridge; the sharper length \(2^{k}+1\) is not needed for 2-edge-connectivity.

T-003 C2's no-bridge conclusion does **not** depend on Lemma 2.1: T-005B records that it uses the S3–S4 block-sum / order comparison. Nothing in this note reopens C2.

**Theorem 2.3** (unique cut-vertex, two equal-order and equal-size sides, attachment degree 2, cubic neighbours, 2-degenerate blocks) uses Corollary 2.2 only to exclude \(q=3\). The rest of the written proof (copying at equal order, uniqueness of the cut-vertex, and 2-degeneracy of the blocks) does not use the same-side case. Accepting the present complement would candidately clear the *inherited Lemma 2.1 write-up GAP* on that no-bridge step, and would leave the separate thin \(q=3\) sentence noted in Section 5. Theorem 2.3 remains a preprint candidate, not a locked theorem, and remains subject to the authors' scope warning.

---

## 7. Encoding guidance (Track A)

Prepare nothing new from this note for a running cubic or bipartite-restricted encoding. Do not hard-wire Lemma 2.1, Corollary 2.2, or the contraction alternative of Theorem 2.3 into those searches. Do not revive the T-003 C4 equality case, and do not impose the strict \(\ell\ge 2n/3+1\) bound or (C2)/(C3) on a bipartite-restricted job. If, later, a *general-graph* (not class-restricted) minimal-CE search is opened, Lemma 2.1 / Corollary 2.2 may be prepared as preprint candidate constraints, still awaiting a REFEREE decision on this write-up.

---

## 8. Next for ORCH / REFEREE

Please line-check Section 3, especially S6–S7, against the same PDF/HTML. The question is whether the same-side lift is written completely and correctly, not whether the 2026 preprint becomes a locked theorem. No self-PASS.
