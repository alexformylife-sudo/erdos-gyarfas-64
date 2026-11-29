# Adversarial line-check: candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5

## Official problem and definitions

The Erdős–Gyárfás conjecture asks: does every finite graph with minimum degree at least 3 contain a cycle of length \(2^k\) for some integer \(k\ge 2\)?

A counterexample (CE) is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^k\) for any integer \(k\ge 2\). A *minimal* CE, or a minimal CE *within a class*, minimises \((|V|,|E|)\) lexicographically inside the relevant class. “Cycle” means a simple cycle.

The object of this review is a *candidate reconstruction* of a proof that the authors of a 2026 preprint omitted. It is not a published argument and not a locked theorem. Audit only the written S-steps and their stated replacement hypotheses against the primary text below. Return a verdict ACCEPT, ACCEPT_WITH_CAVEATS, REJECT, or GAP. Keep the claim at the level of a candidate result: do not recommend locking the statement as a theorem, and do not recommend encoding it into a running computational search.

A prior local review of the same candidate, if any, is *not* included here and is not authoritative. Do not assume the reconstruction has already been accepted. Ignore the candidate file's own self-assessment, residual-closure claims, and policy language as evidence of mathematical correctness.

## Primary text, transcribed from arXiv:2609.28594v1

Source: Guillaume Ducoffe and Bogdan Dumitru, "Towards a more structured search for Erdős-Gyárfás counter-examples", arXiv:2609.28594v1, 23 Sep 2026. Local copies used for this transcription: papers/dd.pdf (p. 2–3) and papers/dd.html. In the PDF, \(2^k\) is sometimes rendered as 2k by text extraction; the HTML exponents are authoritative for cycle lengths. The HTML dump sometimes repeats each math token; those duplicates are not part of the paper.

Minimality in the paper is lexicographic in \((|V|,|E|)\) inside the relevant class.

**Lemma 2.1.** In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^k+1\), for some integer \(k\ge 1\).

Proof. Let \(e\in E\) be arbitrary. If \(e\) belongs to some triangle, then the result follows for \(k=1\). Otherwise, let \(G'=G/e\) be the graph that results from the contraction of the edge \(e\) (removing loops and multiple edges). Since \(e\) does not belong to a triangle, its two end-vertices do not have common neighbors in \(G\). Therefore, the minimum degree of \(G'\) is at least three. By minimality of \(G\), \(G'\) contains a cycle of length \(2^k\), for some integer \(k\ge 2\). As this cycle does not exist in \(G\), it must contain the vertex \(v_e\) resulting from the contraction of the edge \(e\). Therefore, there is a cycle of length \(2^k+1\) in \(G\) that contains the edge \(e\). □

**Corollary 2.2.** Any minimal counter-example is 2-edge connected.

Proof. Since by Lemma 2.1 every edge is in a cycle, there can be no bridge. □

**Theorem 2.3.** If \(G\) is a minimal counter-example, and it is not biconnected, then the following must hold: (1) There is a unique cut-vertex \(c\); (2) There are exactly two connected components \(A,B\) of \(G-c\); (3) Vertex \(c\) has exactly two neighbors \(a_1,a_2\) in \(A\), each of degree three; (4) Vertex \(c\) has exactly two neighbours \(b_1,b_2\) in \(B\), each of degree three; (5) \(|A|=|B|\); (6) \(|E(A)|=|E(B)|\); (7) Both the blocks \(G[A\cup\{c\}]\), \(G[B\cup\{c\}]\) are 2-degenerate.

Proof (published, included so you can judge "very similar", not so that you may copy its appeal to Corollary 2.2 into Theorem 2.5 without checking class-preservation). Assume the existence of a cut-vertex \(c\) (if none exists, then \(G\) is biconnected, and so we are done). Consider the connected components \(C_1,C_2,\ldots,C_q\) of \(G-c\). By minimality of \(G\), the removal of any component \(C_j\) must result in vertex \(c\) having degree strictly less than 3. Therefore, \(q\le 3\). Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2. As a result, \(q=2\) holds. Furthermore, \(c\) has at least two neighbors in each component. If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\). Hence, \(c\) has exactly two neighbors in each component. In what follows, let \(A=C_1\), \(B=C_2\). Then \(N(c)=\{a_1,a_2,b_1,b_2\}\) for some \(a_1,a_2\in A\) and \(b_1,b_2\in B\). Since \(c\) has degree four, the minimality of \(G\) also implies that all its neighbors have degree three (otherwise, we could have removed any edge between \(c\) and one of its neighbors of degree at least four). Suppose now by contradiction \(|A|<|B|\). By replacing \(B\) with a disjoint copy \(A'\) of \(A\), connecting \(c\) to \(a'_1,a'_2\), we would get a smaller counter-example than \(G\). As a result, we obtain \(|A|=|B|\). By a similar reasoning, we also obtain \(|E(A)|=|E(B)|\). Note that \(G[A\cup\{c\}]\) does not contain any cycle whose length equals a power of two. Therefore, if \(G[A\cup\{c\}]\) would contain a subgraph \(H_A\) of minimum degree at least three, then the latter would contradict the minimality of \(G\). It implies that \(G[A\cup\{c\}]\) and, by similar reasoning, \(G[B\cup\{c\}]\), are 2-degenerate. Finally, we argue that there is no other cut-vertex \(c'\neq c\). Indeed, if such a \(c'\) would exist, then, say it is in \(A\). By the same reasoning as above, there are two equal-size connected components \(A',B'\) in \(G-c'\). However, say that \(c\in B'\). Then \(B\subseteq B'\). It implies that \(|A'|\le |A\setminus\{c'\}|=|A|-1<|B|<|B'|\). A contradiction. □

**Corollary 2.4.** If a minimal counter-example has an even number of vertices, then it is biconnected.

Proof. If \(G\) is a minimal counter-example and it is not biconnected, then, by Theorem 2.3, it has a unique cut-vertex \(c\) such that \(G-c\) is made of two equal-size connected components \(A\) and \(B\). In particular, the order of \(G\) is \(n=|A|+|B|+1=2|A|+1\), which is odd. □

**Preceding paragraph of Theorem 2.5, quoted.** Note that bipartite graphs and cubic graphs are not stable under edge contractions. Therefore, our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples. However, a slightly weaker result can be derived for cubic graphs, and also for bridge-addable classes of graphs that are both hereditary and closed under disjoint unions. Recall that a class of graphs is called bridge-addable if it is stable under adding an edge between two distinct connected components. In particular, bipartite graphs are hereditary, bridge-addable, and closed under disjoint unions.

**Theorem 2.5.** Let \(G\) be any minimal cubic counter-example, or any minimal counter-example within a class of graphs \(\mathcal{F}\) that is hereditary, bridge-addable, and closed under disjoint unions. Either \(G\) is 2-edge connected, or the following must hold: (1) There is a unique bridge \(e\); (2) The two connected components \(A,B\) of \(G\setminus e\) satisfy \(|A|=|B|\), and \(|E(A)|=|E(B)|\); (3) Both subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate.

**Omission, quoted.** The proof is very similar to that of Theorem 2.3, and therefore it is omitted.


## Candidate to audit

The following write-up (T-018, file `proofs/R05_THEO_T-018_dd_thm25.md`) is the candidate reconstruction. Treat every S-step as unproven until you have checked it. Self-tests in Section 5 are on non-CEs (each contains a 4-cycle) and cannot be used to ACCEPT the reconstruction.

----- BEGIN CANDIDATE FILE -----

# T-018 — candidate reconstruction of the omitted proof of Ducoffe–Dumitru Theorem 2.5

**Claim level:** `CANDIDATE_RESULT` (not a locked theorem, not a `VERIFIED_LEMMA`, no self-PASS, nothing written into `verified_results`).

**Task.** Reconstruct the omitted proof of Theorem 2.5 of Ducoffe–Dumitru, arXiv:2609.28594v1, as an independent candidate write-up. The published text says only that the proof is very similar to that of Theorem 2.3, and therefore it is omitted. This note supplies a complete case analysis for the published conclusions, and no others.

**Sources (primary text, not re-typed from memory).** Guillaume Ducoffe and Bogdan Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies: `papers/dd.pdf`, `papers/dd.html`. The statement and the omission are on p. 3 of the PDF, immediately after Corollary 2.4 and the paragraph on cubic and bridge-addable classes. Status of earlier residuals, consulted only for scope: `reports/R04_REF_T-017_thm23_q3.md`, `proofs/R04_THEO_T-016_dd_thm23_q3.md`, `reports/R03_REF_T-015_lemma21_sameside.md`. Theorem 2.3 is cited only as a preprint candidate (`ACCEPT_WITH_CAVEATS`, not locked); this reconstruction does not treat T-016/T-017 as a locked proof of Theorem 2.3, and it does not use the \(q=3\) degree-count.

**External brain.** Not used. The argument is a reconstruction from the published statement, the authors' definitions in the preceding paragraph, and the *shape* of the Theorem 2.3 copying and degeneracy steps, with the replacements required by the new hypotheses. Budget reserved; not spent.

**Minimality convention (as in the paper).** A counterexample (CE) is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). A *minimal* CE, or a minimal CE *within a class*, minimises \((|V|,|E|)\) lexicographically inside the relevant class. “Cycle” means a simple cycle.

**What this file is not.** It does not lock Theorem 2.5, Theorem 2.3, Lemma 2.1, or Corollary 2.2. It does not authorise encoding any of those statements, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into the running cubic-bipartite \(n=60\) job or any currently running search, even though the published statement covers cubic graphs and classes that include bipartite graphs. It does not touch T-011 or T-012, and it does not authorise \(n=62\).

---

## 1. The published statement and the omission

**Preceding paragraph, quoted in substance from the HTML.** Bipartite graphs and cubic graphs are not stable under edge contractions, so the results above (Lemma 2.1, Corollary 2.2, Theorem 2.3, Corollary 2.4) cannot be applied to minimal bipartite CEs or to minimal cubic CEs. “However, a slightly weaker result can be derived for cubic graphs, and also for bridge-addable classes of graphs that are both hereditary and closed under disjoint unions.” A class is bridge-addable if it is stable under adding an edge between two distinct connected components. In particular, bipartite graphs are hereditary, bridge-addable, and closed under disjoint unions.

**Theorem 2.5, quoted from the HTML.** “Let \(G\) be any minimal cubic counter-example, or any minimal counter-example within a class of graphs \(\mathcal{F}\) that is hereditary, bridge-addable, and closed under disjoint unions. Either \(G\) is 2-edge connected, or the following must hold: (1) There is a unique bridge \(e\); (2) The two connected components \(A,B\) of \(G\setminus e\) satisfy \(|A|=|B|\), and \(|E(A)|=|E(B)|\); (3) Both subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate.”

**Omission, quoted.** “The proof is very similar to that of Theorem 2.3, and therefore it is omitted.”

Throughout, \(G\setminus e\) means the graph obtained by deleting the edge \(e\) and keeping all vertices. If \(e\) is a bridge of a connected graph, \(G\setminus e\) has exactly two components; \(E(A)\) means the edge-set of the induced subgraph \(G[A]\).

---

## 2. Why the Theorem 2.3 no-bridge path cannot be copied

Theorem 2.3 rules out a three-block cut-vertex, and ultimately forbids bridges in that setting, by appealing to Corollary 2.2, which itself rests on the contraction argument of Lemma 2.1. That path is unavailable here, for two independent reasons, both already flagged by the authors.

- Lemma 2.1 contracts an edge. The authors have just stated that cubic graphs and bipartite graphs are not stable under edge contraction, so Lemma 2.1 and Corollary 2.2 do not automatically apply to a CE that is merely minimal *within* the cubic class, or merely minimal within a class such as the bipartite graphs.
- The conclusion of Theorem 2.5 *allows* a unique bridge. An argument whose end-point is “there is no bridge” cannot be copied as a whole.

The replacements are as follows. **In the class \(\mathcal{F}\):** hereditariness supplies induced subgraphs (used for the 2-core and for the two sides of a bridge); closure under disjoint unions, together with bridge-addability, supplies the copying graph obtained by placing two copies of the smaller side side-by-side and adding a new bridge. **In the cubic class:** the class is not hereditary and not bridge-addable (adding a bridge would raise two degrees to 4). The replacement is a stub-joining copy: each side of a bridge in a cubic graph is 3-regular except for one vertex of degree 2, and joining two copies of that side at the degree-2 vertices is again cubic. The 2-degeneracy of a cubic side is not argued by producing a smaller cubic CE; it uses the degree cap 3 together with connectedness of the side (S10C below). Those two 2-degeneracy arguments must not be swapped.

“Minimal cubic counter-example” is read, in parallel with “minimal counter-example within a class \(\mathcal{F}\)”, as a CE that is lex-minimal among *cubic* CEs, not as a general-graph minimal CE that happens to be cubic. (A general-graph minimal CE, if Lemma 2.1 / Corollary 2.2 applied to it, would have no bridge at all, and the alternative in Theorem 2.5 would be vacuous.)

---

## 3. Standing notation

There are two models, treated in parallel.

- **Model C.** \(G\) is a minimal cubic CE: 3-regular, no \(2^{k}\)-cycle, and no cubic CE of smaller order, or of the same order and smaller size.
- **Model F.** \(G\) is a minimal CE in a class \(\mathcal{F}\) that is hereditary (closed under induced subgraphs), bridge-addable, and closed under disjoint unions. Bipartite graphs are an instance, as the authors note.

The word “hereditary” is not further expanded in the paper. The arguments below use only closure under induced subgraphs. The 2-core of a graph, obtained by iteratively deleting vertices of degree at most 2, is an induced subgraph, so the same steps apply if the authors meant the stronger convention “closed under all subgraphs.”

---

## 4. Candidate proof

### S1. Connectedness (reconstruction; both models)

In Model C, if \(G\) is disconnected, then some component is 3-regular, \(2^{k}\)-cycle-free, and of smaller order, contradicting minimality among cubic CEs. In Model F, every component is an induced subgraph, hence lies in \(\mathcal{F}\), and has minimum degree at least 3, so it would be a smaller CE in \(\mathcal{F}\). Thus \(G\) is connected in both models.

### S2. The 2-edge-connected alternative (published dichotomy)

If \(G\) has no bridge, then, being connected, it is 2-edge-connected, and the first alternative of Theorem 2.5 holds. Henceforth assume \(G\) has at least one bridge.

### S3. Notation for an arbitrary bridge (published)

Let \(e=uv\) be an arbitrary bridge of \(G\). Let \(A\) be the component of \(G\setminus e\) containing \(u\), and let \(B\) be the component containing \(v\). Thus \(V(G)=A\cup B\), the only edge of \(G\) with one end in \(A\) and one end in \(B\) is \(e\), both \(G[A]\) and \(G[B]\) are connected, and
\[
|E(G)|=|E(A)|+|E(B)|+1.
\]
In Model C, \(\deg_{G[A]}(u)=2\) and \(\deg_{G[A]}(w)=3\) for every \(w\in A\setminus\{u\}\), and symmetrically in \(G[B]\). In Model F, \(\deg_{G[A]}(u)=\deg_{G}(u)-1\ge 2\), and every other vertex of \(A\) has the same degree as in \(G\), which is at least 3.

No cycle of \(G\) uses the bridge \(e\): a cycle would need a second \(A\)–\(B\) edge in order to return. Consequently every cycle of \(G\) lies entirely in \(G[A]\) or entirely in \(G[B]\). In particular, both \(G[A]\) and \(G[B]\) are \(2^{k}\)-cycle-free.

### S4F. Copying construction in Model F (reconstruction; replaces contraction)

Let \(A'\) be a disjoint copy of \(G[A]\), with \(u'\) the copy of \(u\), and let \(G^{\star}\) be the graph obtained from the disjoint union of \(G[A]\) and \(G[A']\) by adding the single edge \(uu'\).

- \(G[A]\) is an induced subgraph of \(G\): the only \(G\)-neighbour of a vertex of \(A\) outside \(A\) is \(v\), and only \(u\) is adjacent to \(v\). By hereditariness, \(G[A]\in\mathcal{F}\), and likewise \(G[A']\in\mathcal{F}\). Closure under disjoint unions puts the disjoint union in \(\mathcal{F}\); bridge-addability then puts \(G^{\star}\) in \(\mathcal{F}\).
- \(\delta(G^{\star})\ge 3\): vertices other than \(u,u'\) keep their degrees from \(G[A]\), which are at least 3, and \(\deg_{G^{\star}}(u)=\deg_{G[A]}(u)+1=\deg_{G}(u)\ge 3\).
- \(G^{\star}\) has no \(2^{k}\)-cycle: the unique edge between the two copies is \(uu'\), so as in S3 no cycle uses that edge, and every cycle of \(G^{\star}\) is a cycle of \(G[A]\) or of \(G[A']\), hence of \(G\).

Thus \(G^{\star}\) is a CE in \(\mathcal{F}\), of order \(2|A|\) and size \(2|E(A)|+1\).

### S4C. Copying construction in Model C (reconstruction; replaces contraction and bridge-addability)

Let \(A'\) and \(u'\) be as above, and let \(G^{\star}\) again be obtained by adding the edge \(uu'\) to the disjoint union of \(G[A]\) and \(G[A']\). This graph is 3-regular: \(\deg_{G^{\star}}(u)=3\), and every other vertex already had degree 3 in its side. It is \(2^{k}\)-cycle-free by the same unique-bridge reason as in S4F. Thus \(G^{\star}\) is a cubic CE of order \(2|A|\) and size \(2|E(A)|+1\). (This construction does not require \(\mathcal{F}\)-axioms, and it does not stay inside a merely bridge-addable class that is not cubic: the input sides are not 3-regular, but the output is.)

### S5. Equal order (reconstruction, both models; analogue of the copying step in Theorem 2.3)

The construction of S4F or S4C, according to the model, applies to the bridge \(e\) and also, with the roles of \(A\) and \(B\) exchanged, to the other side. If \(|A|<|B|\), then \(G^{\star}\) is a CE in the same model of order \(2|A|<|A|+|B|=|V(G)|\), contradicting minimality. Likewise \(|B|\) cannot be strictly smaller than \(|A|\). Therefore \(|A|=|B|\). This holds for *every* bridge of \(G\), because \(e\) was arbitrary.

### S6. Equal size (reconstruction, both models; analogue of the equal-size sentence in Theorem 2.3)

Now \(|A|=|B|\), so \(G^{\star}\) has the same order as \(G\). If \(|E(A)|<|E(B)|\), then \(G^{\star}\) has size \(2|E(A)|+1<|E(A)|+|E(B)|+1=|E(G)|\), contradicting minimality of size at this order. Likewise \(|E(B)|\) cannot be strictly smaller than \(|E(A)|\). Therefore \(|E(A)|=|E(B)|\), again for every bridge.

### S7. Uniqueness of the bridge (reconstruction, both models; analogue of uniqueness of the cut-vertex in Theorem 2.3)

Suppose \(f\neq e\) is a second bridge of \(G\). The edge \(f\) cannot meet both \(A\) and \(B\), because the only such edge is \(e\). Say \(f\) lies in \(G[A]\). Let \(C\) be the component of \(G\setminus f\) that is contained in \(A\). Then \(C\) is a proper subset of \(A\): the endpoint \(u\) of \(e\) still has a path, in \(G\setminus f\), into \(B\), so \(u\notin C\) and \(B\subset V(G)\setminus C\). In particular \(|C|<|A|\). The two sides of the bridge \(f\) are \(C\) and \(V(G)\setminus C\), and by S5 they have equal order, so \(|C|=|V(G)|-|C|\), hence \(|C|=|A|\) because \(|V(G)|=2|A|\) by S5 applied to \(e\). This contradicts \(|C|<|A|\). Therefore \(e\) is the unique bridge of \(G\).

(This is the analogue of the cut-vertex uniqueness argument in Theorem 2.3, which likewise compares a second cut to the already-established equal order. It does not use Corollary 2.2, and it does not forbid the existence of this one bridge.)

### S8F. 2-degeneracy of both sides, Model F (reconstruction; analogue of the 2-degeneracy step in Theorem 2.3)

It is enough to treat \(G[A]\). If \(G[A]\) is not 2-degenerate, then iteratively deleting vertices of degree at most 2 leaves a nonempty 2-core \(H\), which is an induced subgraph of \(G[A]\) (hence of \(G\)) with \(\delta(H)\ge 3\). The graph \(H\) is \(2^{k}\)-cycle-free, and \(|V(H)|\le |A|<|V(G)|\) because \(B\) is nonempty. By hereditariness, \(H\in\mathcal{F}\). Thus \(H\) is a smaller CE in \(\mathcal{F}\), a contradiction. Therefore \(G[A]\), and likewise \(G[B]\), is 2-degenerate.

(The same conclusion holds if one starts from an arbitrary, not necessarily induced, subgraph of \(G[A]\) with minimum degree at least 3, and then passes to the induced subgraph on the same vertex set only after noting that one should not add edges: the 2-core route avoids that pitfall and stays inside \(\mathcal{F}\) under the induced reading of “hereditary.”)

### S8C. 2-degeneracy of both sides, Model C (reconstruction; *not* the Theorem 2.3 / Model F argument)

The Model F argument is not available: a 2-core of \(G[A]\) with minimum degree at least 3 need not be cubic, so it is not a smaller *cubic* CE. The replacement uses 3-regularity.

The graph \(G[A]\) is connected, \(\deg_{G[A]}(u)=2\), and \(\deg_{G[A]}(w)=3\) for all \(w\in A\setminus\{u\}\). Suppose \(H\) is a nonempty subgraph of \(G[A]\) with \(\delta(H)\ge 3\). No vertex of \(H\) can be \(u\), because \(\deg_{G[A]}(u)=2\). Every vertex \(w\) of \(H\) therefore has \(\deg_{G[A]}(w)=3\le\deg_{H}(w)\le\deg_{G[A]}(w)\), so \(\deg_{H}(w)=3\), and every edge of \(G[A]\) incident to \(w\) is an edge of \(H\). Consequently \(G[A]\) has no edge from \(V(H)\) to \(A\setminus V(H)\). But \(A\setminus V(H)\) is nonempty (it contains \(u\)) and \(G[A]\) is connected, a contradiction. Therefore no such subgraph \(H\) exists, and \(G[A]\) is 2-degenerate. The same holds for \(G[B]\).

### S9. Conclusion (candidate)

In both models: either \(G\) has no bridge and is 2-edge-connected, or, for the (now unique) bridge \(e\), the two components \(A,B\) of \(G\setminus e\) have equal order and equal size and both induced subgraphs \(G[A],G[B]\) are 2-degenerate. This is precisely the published statement of Theorem 2.5. The write-up is a candidate reconstruction, not a locked theorem, and not a self-PASS.

---

## 5. Boundary self-tests

These checks test the copying, the uniqueness arithmetic, and the two 2-degeneracy mechanisms on small non-CEs (each contains a \(C_{4}\)). Consistency on a non-CE is not a proof of Theorem 2.5. Implemented with NetworkX 3.7, 2026-11-29 00:58 CST (UTC+8).

### Self-test A. Two subdivided \(K_{4}\) blocks joined by a bridge (Model C shape)

Subdivide one edge in each of two copies of \(K_{4}\), and join the two degree-2 vertices by an edge. The result is 3-regular, of order 10, with a unique bridge. The two sides have order 5 and size 7, and both induced sides are 2-degenerate, with degrees \((2,3,3,3,3)\). This matches S5–S7 and S8C on a non-CE. The graph has 4-cycles, so it is not a CE.

### Self-test B. Unequal cubic sides, and two bridges

Joining a subdivided \(K_{4}\) (order 5) to a subdivided triangular prism (order 7) by a bridge yields a 3-regular graph of order 12, with unique bridge and side-orders \(5,7\). The stub-joining copy of the smaller side would have order \(10<12\), which is the comparison used in S5 (here it does not yield a contradiction, because the graph is not a CE). Separately, a 3-regular graph of order 16 made from a twice-subdivided \(K_{4}\) in the middle and a subdivided \(K_{4}\) on each end has *two* bridges, each with side-orders \(5,11\), which are unequal. This matches the uniqueness arithmetic of S7: two bridges cannot both have equal-order sides.

### Self-test C. Two copies of \(K_{3,3}\) joined by a bridge (Model F shape, without minimality)

The graph is bipartite, has minimum degree 3, a unique bridge, and equal sides of order 6 and size 9. Each side is a copy of \(K_{3,3}\) and is *not* 2-degenerate (the 2-core has all 6 vertices). This does not contradict S8F: the 2-core would be a smaller \(\delta\ge 3\) graph in the class, but it contains 4-cycles, so it is not a CE, and the parent graph is not a CE either. The test only shows that 2-degeneracy in Model F is a minimality statement, not a formal consequence of “two equal sides and a bridge” in a bipartite graph of minimum degree 3. By contrast, the same configuration is impossible in Model C, because the two endpoints of the added bridge would have degree 4.

---

## 6. Does this close `DUCOFFE-THM-2-5-OMITTED`?

**Candidate assessment, not a self-PASS.** On this reading, S1–S9 account for every published conclusion, in both models, without appealing to Lemma 2.1 or Corollary 2.2, and without forbidding the unique bridge that the theorem allows. The two models use different replacements for the contraction / no-bridge path of Theorem 2.3, as listed in Section 2, and they use different 2-degeneracy arguments (S8F versus S8C). Whether the omitted-proof residual is actually closed is for REFEREE to decide. This file remains a `CANDIDATE_RESULT`. It does not write `VERIFIED_LEMMA`, does not self-certify `PASS`, and does not ask that Theorem 2.5 be locked or entered into `verified_results`.

**Residual issues that this note does *not* claim to close, or flags for the referee.**

- **This is a reconstruction.** The authors did not write these steps. A similarity to Theorem 2.3 was used as a guide to the copying, equal-order, equal-size, uniqueness, and degeneracy *shape*, not as a licence to copy the appeal to Corollary 2.2.
- **Scope and encoding.** Even though the published statement covers cubic graphs and classes that include bipartite graphs, this candidate must not be encoded into the running cubic-bipartite \(n=60\) job, or into any currently running search, until REFEREE has reviewed it and ORCH has opened an encoding decision. T-011 and T-012 are not touched; \(n=62\) remains unauthorised.
- **No extra conclusions.** The note does not claim a unique cut-vertex, attachment-degree constraints, or 2-degeneracy of the blocks \(G[A\cup\{v\}]\) rather than of \(G[A]\). Those appear in Theorem 2.3 and are not in the statement of Theorem 2.5.
- **Theorem 2.3, Lemma 2.1, and Corollary 2.2** remain preprint candidates with their existing caveats, and are not reopened. The slight write-up compression in Theorem 2.3 after \(q=2\) (“at least two neighbours in each component”) is not used here.

---

## 7. Encoding guidance (Track A)

Prepare nothing from this note for the running cubic-bipartite \(n=60\) job, or for any currently running cubic- or bipartite-restricted encoding. A later encoding decision, if any, waits on REFEREE. Do not hard-wire Theorem 2.5, and do not revive the T-003 C4 equality case or impose the strict bound \(\ell\ge 2n/3+1\) or (C2)/(C3) on a bipartite-restricted job.

---

## 8. Next for ORCH / REFEREE

Please line-check Section 4 against the same PDF/HTML, with particular attention to the separation of Models C and F, to the refusal to use Corollary 2.2, and to S8C (cubic 2-degeneracy by the degree cap, not by producing a smaller cubic CE). The question is whether the reconstruction is complete and sound as a *candidate*, not whether the 2026 preprint becomes a locked theorem. No self-PASS.


----- END CANDIDATE FILE -----

## Required attack points

1. Faithfulness to the published statement of Theorem 2.5: the unique-bridge alternative is allowed; the two models are (C) a lex-minimal cubic CE, and (F) a lex-minimal CE in a class that is hereditary, bridge-addable, and closed under disjoint unions (including bipartite graphs). Does the write-up prove exactly the published conclusions, and no illicit extras from Theorem 2.3 (unique cut-vertex, attachment degrees, 2-degeneracy of \(G[A\cup\{v\}]\) rather than of \(G[A]\))?

2. Soundness of S1–S9 in *both* Model C and Model F. Give a status SOUND, GAP, or FALSE for each step, with a precise critique. If a step splits into S4F/S4C or S8F/S8C, audit each branch separately.

3. The refusal to copy Theorem 2.3's appeal to Corollary 2.2 / Lemma 2.1. Is that refusal sound? Those results use edge contraction, which the authors have just said is not class-preserving for cubic or bipartite graphs, and a no-bridge argument would also forbid the unique-bridge alternative that Theorem 2.5 itself allows. If any step nevertheless smuggles in Corollary 2.2 or Lemma 2.1, say so.

4. S8C: cubic 2-degeneracy is claimed via the degree cap 3 plus connectedness of the side, *not* via a smaller cubic CE. Can this be swapped with S8F? Is the degree-cap argument complete (subgraph vs induced subgraph; the unique degree-2 vertex; no leftover 3-core)?

5. Identify any unsound step, missing case, hidden hypothesis, or overclaim. In particular, say whether the omitted-proof residual is candidately closed, still open, or replaced by a new blocking issue.

6. Treat "this is a reconstruction, not a published proof" and "do not automatically apply the statement inside a cubic- or bipartite-restricted computational search without a separate encoding decision" as at least MAJOR caveats, unless you find a reason in the *primary text* to strengthen or weaken them. The candidate's Section 2 typo citing "S10C" (the degree-cap argument is labelled S8C) and the paper's unexpanded use of "hereditary" may be confirmed or corrected; they are not the main target.

## Required output format

Write a structured audit with these sections:

- verdict: ACCEPT | ACCEPT_WITH_CAVEATS | REJECT | GAP
- residual_status for the omitted proof of Theorem 2.5: CANDIDATELY_CLOSED | STILL_OPEN | REPLACED_BY_NEW_BLOCKING_ISSUE
- step_by_step_audit: a list of {step_id, status: SOUND | GAP | FALSE, critique}
- model_separation: whether Models C and F are correctly separated, and whether S8C is interchangeable with S8F
- corollary_2_2_used: yes or no, with location if yes
- blocking_issues: each with severity FATAL | MAJOR | MINOR, exact location, counterexample_or_gap, required_fix
- adversarial_tests: constructions or boundary cases you actually used, including any that fail or only give consistency on non-CEs
- approved_statement_wording: only if the verdict is ACCEPT or ACCEPT_WITH_CAVEATS; a precise non-overclaiming wording, explicitly labelled as a candidate reconstruction and not a locked theorem

Do not write a supportive summary in place of the audit.
