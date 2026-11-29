CANDIDATE_RESULT

## Part B

**Formal statement — CANDIDATE_LEMMA.** Let \(\mathcal F\) be a class of finite simple undirected graphs such that, whenever \(H\in\mathcal F\), \(e\) is a bridge of \(H\), and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal F\). Let \(G\) be a V-minimal CE within \(\mathcal F\). If \(G\) has a bridge, then \(G\) is connected, and both endpoints of every bridge of \(G\) have degree exactly \(3\).

**Dependence list.** The CE definition (\(\delta\ge 3\) and no simple cycle of length \(2^k\) for integer \(k\ge 2\)); V-minimality within \(\mathcal F\); inheritance of cycle-freeness for these lengths by subgraphs; the stated bridge-component neighbour property; the explicit closure hypothesis. No edge-minimality is required.

**Proof**

**S1.** Fix a bridge \(e=uv\). Let \(A\) and \(B\) be the vertex sets of the components of \(G-e\) containing \(u\) and \(v\), respectively. Since \(e\) is a bridge, \(A\) and \(B\) are distinct, nonempty proper subsets of \(V(G)\). The closure hypothesis puts \(G[A]\) and \(G[B]\) in \(\mathcal F\).

**S2.** Every vertex in \(A\setminus\{u\}\) retains all its neighbours in \(G[A]\), and \(u\) loses only \(v\). If \(\deg_G(u)\ge 4\), then \(\delta(G[A])\ge 3\). As a subgraph of \(G\), \(G[A]\) has no forbidden cycle, so it would be a smaller CE in \(\mathcal F\). V-minimality rules this out, and \(\delta(G)\ge 3\) gives \(\deg_G(u)=3\).

**S3.** Every vertex in \(B\setminus\{v\}\) retains all its neighbours in \(G[B]\), and \(v\) loses only \(u\). If \(\deg_G(v)\ge 4\), then \(\delta(G[B])\ge 3\). As a subgraph of \(G\), \(G[B]\) has no forbidden cycle, so it would be a smaller CE in \(\mathcal F\). V-minimality rules this out, and \(\delta(G)\ge 3\) gives \(\deg_G(v)=3\).

**S4.** If \(G\) were disconnected, it would have a component with vertex set \(D\) not containing either endpoint of \(e\), since \(u\) and \(v\) lie in the same component of \(G\). Deleting \(e\) leaves that component unchanged, so \(G[D]\in\mathcal F\) by the closure hypothesis. All neighbours of vertices in \(D\) lie in \(D\), so \(\delta(G[D])\ge 3\). Cycle-freeness for the forbidden lengths passes to \(G[D]\), making it a smaller CE in \(\mathcal F\), a contradiction.

**What this does not imply**

**S5.** The lemma does not establish unconditional connectedness, 2-edge-connectivity, the existence of any \(2^k\)-cycle or \(2^k+1\)-cycle, equal-order bridge sides, or the conjecture.

**Boundary self-tests**

**S6.** Join a vertex \(a\) of a \(K_4\) by a single edge to the subdivision vertex \(s\) of a disjoint once-subdivided \(K_4\). The joining edge is a bridge with endpoint degrees \(4\) and \(3\). Cutting it leaves minimum degree \(3\) on the \(a\)-side and \(2\) on the \(s\)-side. This tests the endpoint argument one side at a time: only the high-degree endpoint's side retains minimum degree \(3\). The intact \(K_4\) contains a 4-cycle, so this is not a CE and does not test V-minimality among CEs.

**S7.** Let \(H=K_4\sqcup K_5\) and take the class consisting only of graphs isomorphic to \(H\). In either complete component, deleting an edge leaves its endpoints joined through a third vertex, and all other pairs remain adjacent. Thus \(H\) is disconnected and bridgeless, and the class satisfies the bridge-component closure hypothesis vacuously. This shows that the closure hypothesis alone need not supply a component of a disconnected graph as a competitor. Both components contain 4-cycles, so this is not a CE or a counterexample to unconditional connectedness for V-minimal CEs.

**Remaining caveats**

**S8.** In the bridgeless case the closure hypothesis supplies no component competitor, so the connectedness argument stops there.

**S9.** The cubic class does not satisfy the required closure: joining the subdivision vertices of two disjoint once-subdivided copies of \(K_4\) yields a cubic graph with a bridge, and cutting that bridge leaves a degree-\(2\) vertex on each side. The conclusion that both bridge endpoints have degree \(3\) is vacuous as a restriction on cubic graphs, since every vertex already has degree \(3\).

**Disposition:** Repaired: retained the bridge-endpoint conclusion and made connectedness conditional on the existence of a bridge.