<think>**Assessing class distinction**

**Verifying S4 needs no repair**

</think>

### G1 — Repaired S10 (CANDIDATE, not locked)

**R1.** For every class \(F\) satisfying strong closure and every V-minimal CE \(G\) within \(F\), \(G\) is connected.

**R2.** Suppose \(G\) is disconnected, and let \(H\) be any connected component of \(G\), taken as a graph. For every \(x\in V(H)\), all neighbours of \(x\) in \(G\) lie in \(H\), so \(\deg_H(x)=\deg_G(x)\ge 3\). Thus \(\delta(H)\ge 3\).

**R3.** Every simple cycle of \(H\) is a simple cycle of \(G\), so \(H\) has no cycle of length \(2^k\) for \(k\ge 2\). Hence \(H\) is a CE. Strong closure gives \(H\in F\), and another component of \(G\) contains a vertex outside \(H\), so \(|V(H)|<|V(G)|\). This contradicts V-minimality and proves R1.

**R4.** This is S10, not L42.2: it proves connectedness under strong closure, gives no bridge-endpoint degree conclusion, and does not forbid a bridge. It does not close Corollary 2.2 on restricted classes.

### G2 — S4 verdict: SOUND as candidate; no further repair needed

**R5.** An edge \(e\) of a graph \(G\) is a bridge of \(G\) if and only if the number of connected components of \(G-e\) is strictly greater than the number of connected components of \(G\). This definition applies whether or not \(G\) is connected.

**R6.** For S4, suppose \(G\) has a bridge \(e=uv\) and is disconnected. The edge \(uv\) puts \(u\) and \(v\) in the same component of \(G\). Since \(G\) is disconnected, there is a different component with vertex set \(D\).

**R7.** Neither endpoint of \(e\) lies in \(D\). Deleting \(e\) preserves all edges within \(D\) and cannot create an edge from \(D\) to its complement. Thus \(D\) is the vertex set of a component of \(G-e\). Because \(G\in F\) and \(e\) is a bridge, weak closure gives \(G[D]\in F\).

**R8.** Every neighbour in \(G\) of a vertex in \(D\) lies in \(D\), so every vertex of \(G[D]\) has degree at least \(3\). Every simple cycle of \(G[D]\) is a simple cycle of \(G\), so \(G[D]\) has no cycle of length \(2^k\) for \(k\ge 2\). Thus \(G[D]\) is a CE.

**R9.** Since \(u\notin D\), \(|D|<|V(G)|\). The smaller CE \(G[D]\in F\) contradicts V-minimality. Hence \(G\) is connected if it has a bridge.

**R10.** For S1, adding \(e=uv\) back to \(G-e\) decreases the component count only if \(u\) and \(v\) lie in distinct components, in which case it merges exactly those two. By R5 the count does decrease, so the components with vertex sets \(A\) and \(B\) are well-defined and distinct. Since \(v\notin A\) and \(u\notin B\), both \(|A|<|V(G)|\) and \(|B|<|V(G)|\). Weak closure applies to both.

**R11.** L42.1 is not S10: weak closure yields this connectedness conclusion when a bridge exists. Weak closure does not imply strong closure: in the class \(\{K_4,K_5,K_5\sqcup(K_4\text{—bridge—}K_4)\}\), the only bridge deletion gives components in the class, but the joined pair of \(K_4\)s is a connected component not in the class.

### G3, G4, G5 — Replacement wording

**R12. G3.** On a cubic graph, the degree conclusion of L42.2 is tautological, not vacuous: every vertex already has degree \(3\), and the bridge hypothesis can hold. For example, subdivide one edge in each of two disjoint copies of \(K_4\) and join the two subdivision vertices by an edge. This gives a cubic graph with a bridge, whose deletion leaves a degree-\(2\) vertex in each component. Thus the cubic class fails weak closure, and L42 does not apply to cubic-restricted minimality.

**R13. G4.** Every cycle in a bipartite graph is even, whereas the lengths \(2^k+1\) at issue are odd. The transferred statement “every V-minimal (or lex-minimal) bipartite CE has every edge in a \(2^k+1\)-cycle” is vacuous if no bipartite CE exists; if one exists, the edge conclusion is false of every bipartite CE, regardless of minimality. Either way the published proof does not transfer. This does not establish nonexistence, and the scope remains NOT CLOSED.

**R14. G5.** The published contraction method does not transfer to cubic-restricted minimality. No other argument for the Lemma 2.1 conclusion under cubic-restricted minimality is on file in this repair note. This is not a refutation of that conclusion; the scope remains NOT CLOSED.

Contraction-scope remains NOT CLOSED; L42 remains CANDIDATE_RESULT; do not encode; do not lock.