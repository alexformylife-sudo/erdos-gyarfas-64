# T-042 brief (THEORIST → gpt-6.2-sol, reasoning high)

Primary target: the still-open **contraction-scope caveat** of Ducoffe–Dumitru Lemma 2.1 / Corollary 2.2, arXiv:2609.28594v1 (23 Sep 2026). Local primary text: HTML (length statements follow the HTML; Lemma 2.1 is a cycle of length \(2^k+1\)). Do not spend effort on Theorem 2.5 or on the Theorem 2.3 after-\(q=2\) sentence.

## Definitions, quoted in substance from the paper

"Hereafter, for any class of graphs \(\mathcal{F}\), a counter-example within \(\mathcal{F}\) refers to any graph \(G\in\mathcal{F}\) such that \(G\) has minimum degree at least three but no cycle of length some power of two. It is called a minimal counter-example within \(\mathcal{F}\) if it minimizes \((|V(G)|,|E(G)|)\) with respect to the lexicographic order. When \(\mathcal{F}\) is the class of all graphs, then, we simply refer to a minimal counter-example."

Graphs are finite, undirected, simple. "Cycle of length some power of two" means a simple cycle of length \(2^k\) for some integer \(k\ge 2\) (a \(C_3\) is allowed).

## Section 2, first paragraph, quoted in substance

"We present new results on the connectivity of any minimal counter-example. Our proofs in what follows rely on edge- and vertex-deletions, edge contractions, and 1-clique-sum. Therefore, our results in this section can be also applied to any minimal counter-example within a class of graphs \(\mathcal{F}\) that is stable under these operations (e.g., planar graphs)."

## Lemma 2.1, quoted from the HTML

"In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^{k}+1\), for some integer \(k\ge 1\).

Proof. Let \(e\in E\) be arbitrary. If \(e\) belongs to some triangle, then the result follows for \(k=1\). Otherwise, let \(G'=G/e\) be the graph that results from the contraction of the edge \(e\) (removing loops and multiple edges). Since \(e\) does not belong to a triangle, its two end-vertices do not have common neighbors in \(G\). Therefore, the minimum degree of \(G'\) is at least three. By minimality of \(G\), \(G'\) contains a cycle of length \(2^{k}\), for some integer \(k\ge 2\). As this cycle does not exist in \(G\), it must contain the vertex \(v_e\) resulting from the contraction of the edge \(e\). Therefore, there is a cycle of length \(2^{k}+1\) in \(G\) that contains the edge \(e\)."

## Corollary 2.2, quoted

"Any minimal counter-example is 2-edge connected. Proof. Since by Lemma 2.1 every edge is in a cycle, there can be no bridge."

## Authors' scope warning, immediately after Corollary 2.4, quoted

"Note that bipartite graphs and cubic graphs are not stable under edge contractions. Therefore, our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples."

(They then point to a slightly weaker Theorem 2.5 for cubic graphs and for hereditary, bridge-addable, disjoint-union-closed classes. Do **not** reconstruct Theorem 2.5.)

## Team status already on file (do not reopen, do not upgrade)

- The omitted same-side-neighbour lift in the contraction of Lemma 2.1 was written as a candidate in T-014 and accepted by REFEREE T-015 as ACCEPT_WITH_CAVEATS. Dichotomy, for a class stable under the contraction of \(e=uv\): if a \(2^k\)-cycle \(C'\) of \(G/e\) misses \(v_e\), it is already a \(2^k\)-cycle of \(G\); if both cycle-neighbours of \(v_e\) lie in \(N^\circ(u)\) or both in \(N^\circ(v)\), replacing \(v_e\) by that endpoint yields a simple \(2^k\)-cycle of \(G\), impossible in a CE; the remaining opposite-side case lifts to a simple cycle of length \(2^k+1\) through \(e\). Triangle gate: do not contract a triangular edge, because a common neighbour can drop to degree 2 after suppressing the multiple edge. Degree of \(v_e\): \(\deg(u)+\deg(v)-2\ge 4\) when \(e\) is in no triangle. This write-up is **not** locked and is **not** a VERIFIED_LEMMA.
- Standing residual, still open: **contraction-scope**. Lemma 2.1 / Corollary 2.2 remain ACCEPT_WITH_CAVEATS, not locked, and are not to be applied to minimal CEs taken only within the cubic class or only within the bipartite class.
- T-003 C1 (Markström: in an E-minimal CE, \(V_{\ge 4}\) is independent, via edge deletion) is already on file. Do not present it, or C2–C4, as a new lemma.
- Do not transfer Lemma 2.1 / Corollary 2.2 to cubic-restricted or bipartite-restricted minimality on the strength of any sentence you write.

## What you must decide and write

**Part A. Can the contraction-scope caveat be closed against this primary text without changing the published statement?**

Write a numbered argument. Address at least:
A1. What class the published words "a minimal counter-example" quantify over, using the paper's own definition, and whether that class is stable under the contraction used in the proof.
A2. Whether the published proof plus the already-written same-side dichotomy is a complete case analysis *inside that class*, or whether a further hole remains. If a further hole remains, name it precisely and do not paper over it.
A3. Whether the same published conclusion ("every edge lies in a cycle of length \(2^k+1\)") can be asserted of a graph that is merely a minimal CE within the cubic class, or merely a minimal CE within the bipartite class, without changing the statement or the proof. In particular, treat bipartite graphs and odd cycles explicitly. Treat the degree of the contracted vertex in a cubic graph explicitly. Treat what "by minimality of \(G\)" is allowed to appeal to when competitors must themselves lie in the restricted class.
A4. A one-paragraph verdict: CLOSED or NOT CLOSED, and whether closing it would require changing the published statement. Do not relabel Lemma 2.1 or Corollary 2.2 as locked or VERIFIED_LEMMA in either case.

**Part B. Only if Part A is NOT CLOSED, write ONE new original CANDIDATE_LEMMA from first principles.**

Constraints on Part B:
- Independent of Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and the after-\(q=2\) fill-in. Do not cite those as lemmas you are using.
- Hypotheses must name the minimality model and the class \(\mathcal{F}\) exactly, including whether \(\mathcal{F}\) must be closed under a specified operation.
- Prefer a statement that is non-vacuous for at least one of: general simple \(\delta\ge 3\); or bipartite \(\delta\ge 3\); and that is honest about cubic graphs (a cubic graph already has degree 3, so a "bridge endpoints have degree 3" claim is vacuous there).
- The proof may use only: the definition of CE and of lex / V-minimality within \(\mathcal{F}\); that a subgraph of a \(2^k\)-cycle-free graph is \(2^k\)-cycle-free; handshaking; the fact that a forest on at least one vertex has a vertex of degree at most 1. If you need any other ingredient, say so and mark it.
- Do not claim the lemma implies 2-edge-connectivity, a \(2^k\)-cycle, a \(2^k+1\)-cycle, or that the conjecture holds. Write a subsection "What this does not imply".
- Do not claim originality against Markström 2004 independence of \(V_{\ge 4}\) in an E-minimal CE (edge deletion). If your lemma is a consequence of that for E-minimal graphs, say so and restrict the additive content to V-minimal or to class-restricted models where edge deletion of a non-bridge is a different operation from taking a component of \(G-e\).
- Include at least two boundary self-tests on concrete small graphs that are **not** claimed to be CEs. One must have a bridge. One must be either mixed-degree or bipartite. State what each test does and does not show.
- If you cannot honestly write such a lemma without a gap, say so and stop. Do not invent a false lemma to fill the page.

Output format:
## Part A
(statement of the question, A1–A4 numbered, verdict paragraph)
## Part B
(only if required: formal statement, dependence list, S1..Sn, what it does not imply, boundary self-tests, remaining caveats)
Claim level line at the top: CANDIDATE_RESULT. No self-PASS.
