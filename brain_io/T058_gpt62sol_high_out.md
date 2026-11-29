CHOICE_I

## G1. Line-check of R-W and R-D

**S1 (R1 — D0 / T-050 R15 and simplicity).** Let \(e=uv\) be a D0-bridge of a finite simple graph \(G\), connected or not. Deleting \(e\) splits its original component into exactly two components, with vertex sets \(A\) and \(B\); all other components are unchanged. Indeed, \(u\) and \(v\) must be separated, and each vertex in their original component can still reach at least one of them by a path avoiding \(e\). The only edge of \(G\) from either side to its complement is \(e\). For \(H=G[A]\), identifying the roots of two disjoint copies of \(H\) creates no loop: no edge joined the roots before identification. It creates no parallel edge: the two sets of neighbors of the roots are disjoint. Thus \(W\) is simple.

**S2 (R2 — degree check).** If \(\delta(G)\ge 3\), then \(\deg_H(u)=\deg_G(u)-1\), and \(\deg_H(x)=\deg_G(x)\) for every \(x\in A\setminus\{u\}\). In \(W\), each nonroot vertex keeps its degree from its copy of \(H\), while
\[
\deg_W(w)=2\bigl(\deg_G(u)-1\bigr)\ge 4.
\]
Thus \(\delta(W)\ge 3\). The equality of degrees in \(H\) and \(G\) is for nonroot vertices only.

**S3 (R3 — cut vertex, cycles, and CE membership).** The two copies of the connected graph \(H\) meet only at \(w\), so \(W\) is connected. Each copy has a vertex other than \(w\), since \(\deg_H(u)\ge 2\). Deleting \(w\) separates the two nonempty copy remainders, so \(w\) is a cut vertex. A simple cycle avoiding \(w\) lies in one copy. If it contains \(w\), removing \(w\) from the cycle leaves a path in \(W-w\), which also lies in one copy. Thus every simple cycle of \(W\) maps to a simple cycle of the same length in \(H\), hence in \(G\). If \(G\) is a CE, \(W\) is therefore a CE in \(F_0\).

**S4 (R4 — order, without connectedness).** Write \(a=|A|\), \(b=|B|\), and \(n=|V(G)|\). The two copies lose exactly one vertex to identification, so if \(a\le b\),
\[
|V(W)|=2a-1<a+b\le n.
\]
The last inequality follows from the disjointness of \(A,B\), not from connectedness. Candidate (B) / T-050 R1–R5 is sufficient to obtain \(a+b=n\) for a V-minimal CE in the strongly closed class \(F_0\): each component retains its vertex degrees, so has minimum degree at least \(3\), and inherits the cycle restriction. That connectedness result is not essential to the order comparison.

**S5 (R5 — V-minimality in \(F_0\)).** If \(b\le a\), the same construction on \(G[B]\), rooted at \(v\), gives a CE of order \(2b-1<n\). At least one side satisfies the needed inequality. Thus a D0-bridge in a V-minimal CE in \(F_0\) would give a smaller CE in \(F_0\), contradicting V-minimality. This is a candidate conclusion about V-minimal CEs, not about all CEs.

**S6 (R6 — dependencies).** Used: D0 / T-050 R15, simplicity, \(\delta(G)\ge 3\), the CE cycle restriction, membership in \(F_0\), and V-minimality in \(F_0\). Not used: (A); T-055 S7; T-055 S8; T-056 S1; T-056 S2; the 3-core process; contraction of an edge of \(G\); suppression of a degree-2 vertex of \(G\) by adding an edge; Ducoffe–Dumitru Lemma 2.1; or Corollary 2.2. As S4 shows, (B) is not needed either.

**S7 (R7 — operation scope).** R-W is a copy-and-identify construction, not ordinary vertex deletion and not an induced-subgraph construction on \(G\). This describes the operation; it does not assert that its output can never be isomorphic to an induced subgraph of some input graph. Equivalently, the copies can be identified by contracting the new joining edge of R-D. That edge is not an edge of \(G\); this observation does not settle contraction-scope.

**S8 (R8 — R-D and equal sides).** The new edge in \(D\) joins distinct vertices of disjoint simple copies, so \(D\) is simple. Its deletion separates the two connected copies, making it a D0-bridge. No simple cycle uses that edge, and every simple cycle lies in one copy. Each root has degree \((\deg_G(u)-1)+1=\deg_G(u)\), and every nonroot retains its degree in \(G\). Thus, if \(G\) is a CE, \(D\) is a CE in \(F_0\) on \(2a\) vertices. If \(G\) is V-minimal there, \(2a\ge n\ge a+b\), so \(a\ge b\). Applying R-D on \(B\) gives \(b\ge a\). In fact, the inequalities then give \(n=a+b=2a=2b\), even without assuming connectedness at the outset. R-D gives equal sides but, at equal order, does not forbid the bridge.

**S9 (R9 — class scope).** Both constructions stay in \(F_0\). D-H guarantees membership of the induced side, not of either reconstructed graph. R-W leaves \(F_3\) because the identified root has degree at least \(4\). In the cubic case, R-D stays cubic: the roots return from degree \(2\) to degree \(3\), and all other degrees stay \(3\). R-W stays bipartite on bipartite inputs: choose the bipartitions of the two copies so the roots have the same color, then identify them. A hereditary class other than \(F_3\) in which R-W can fail is the class of graphs of maximum degree at most \(4\). Join two disjoint copies of \(K_4\) by one edge. The input has maximum degree \(4\) and is not a CE because it contains a \(4\)-cycle. R-W at either side has root degree \(6\), so it leaves the class.

## G1. Choice

**S10.** R-W holds as a candidate in F0. Withdraw the F0 reading that nothing from the T-056 hypotheses produces a smaller CE. Restrict the remaining ordinary-deletion obstruction to classes in which R-W need not lie in F, and to F3, where R-W leaves the class. Record R-D equal sides in F0.

## G1. Break attempts

**S11 (disconnected input — D0 and order).** Take Boundary 1 disjoint union \(K_4\). The same bridge has sides of order \(5,5\) in a graph of order \(14\). R-W has order \(9\), and R-D has order \(10\); neither comparison needs \(a+b=n\). The input and outputs contain \(4\)-cycles and are not CEs.

**S12 (bridge with unequal sides — D0 and order).** Boundary 5 has side orders \(5,6\). The smaller side gives orders \(9\) for R-W and \(10\) for R-D, both less than \(11\). Since a simple cycle cannot cross the bridge, the input's \(4\)-cycle lies in one side. To check the smaller side specifically: it has five vertices, its root has degree at least \(2\), and the four nonroots have degree at least \(3\). It has at least seven edges. Some pair of vertices has two common neighbors: otherwise \(\sum_x\binom{\deg(x)}2\le\binom52=10\), whereas the degree bounds give at least \(1+4\cdot3=13\). Thus the smaller side also has a \(4\)-cycle, and both outputs are non-CEs.

**S13 (mixed degrees and closure without heredity).** Let \(J\) be a \(K_4\) and a \(K_5\) joined by one edge. Its bridge ends have degrees \(4\) and \(5\). On the smaller side R-W has order \(7\), root degree \(6\), and minimum degree \(3\); R-D has order \(8\), against input order \(9\). All contain a \(4\)-cycle and are not CEs. Now take the class of disjoint unions of components isomorphic to \(K_4\), \(K_5\), or \(J\). It is strongly closed by its component definition. It is weakly closed because the only bridges are the joining edges in \(J\)-components, whose deletion gives the two allowed cliques and leaves other components unchanged. It is not hereditary, since an induced singleton is excluded. Neither connected output of order \(7\) or \(8\) belongs to this class. This breaks class membership, not the \(F_0\) argument.

**S14 (cubic input — degree and cycle checks).** In Boundary 1, R-W has order \(9\) and root degree \(4\), so it is not in \(F_3\); R-D has order \(10\) and is cubic. Each side has a \(4\)-cycle on its four original \(K_4\) vertices avoiding the subdivided edge, so neither output is a CE. Boundary 4 likewise gives an order-\(17\) R-W with root degree \(4\); its recorded \(8\)-cycle makes it a non-CE. The empty 3-cores of the sides do not enter either construction.

**S15 (bipartite hereditary class — membership).** Join two copies of \(K_{3,3}\) by one edge. One copy's colors can be exchanged so that the joining edge goes between color classes. The input has order \(12\); R-W has order \(11\), root degree \(6\), and is bipartite by the root-color check in S9. Both graphs contain a \(4\)-cycle and are not CEs. For a hypothetical V-minimal CE *in the bipartite class*, S1–S5 would apply because the smaller output remains bipartite, not just because the class is hereditary.

**S16 (empty or no-CE case; claim level).** An empty class or a class with no CE provides no V-minimal CE to instantiate. The empty graph itself has no edge to test under D0. None of the local non-CE checks exercises V-minimality. The bridge exclusion and equal-sides implication are **CANDIDATE_RESULT** conclusions. The **HEURISTIC_INSIGHT** is that root identification restores the lost degree without creating a cycle across the copies; it is not a substitute for the checks above. The cited candidate lemmas retain their status. No CE existence, proof of the conjecture, bridge exclusion for every CE, or closure of Corollary 2.2 is claimed.

## G2. Cubic class versus \(F_3\)

**S17 (G2.1 — D-H, T-056 S1 and S2).** Both S1 and S2 apply when \(F=F_3\). The degree upper bound is inherited by induced subgraphs, so \(F_3\) is hereditary. A nonempty proper induced subgraph of a V-minimal CE in \(F_3\) would inherit the cycle restriction and, if its minimum degree were at least \(3\), contradict V-minimality in \(F_3\). This is S1. Each D0-bridge side is nonempty and proper, and every nonempty induced subgraph of either side is also a proper induced subgraph of \(G\). S1 therefore rules out a nonempty 3-core on either side and gives 2-degeneracy, as in S2. The CEs in \(F_3\) are exactly the cubic CEs, so the two minimum-order comparisons range over the same CEs.

**S18 (G2.2 — candidate (A) and weak closure).** Candidate (A) applies for \(F=F_3\): every component induced after deleting a D0-bridge still has maximum degree at most \(3\), which checks weak closure. L42.2 is tautological on a CE in \(F_3\): the minimum and maximum degree bounds already force *every* vertex to have degree \(3\), without V-minimality. For the cubic class itself, (A) does not apply. A cubic graph with a D0-bridge, such as Boundary 1, has a bridge side whose root has degree \(2\), so the cubic class fails weak closure.

**S19 (G2.3 — correction for a new note only).** “Part 1 does not apply when \(F\) is the class of cubic graphs, and Part 1 does apply when \(F=F_3\).” This is a class-scope correction only; it does not transfer Lemma 2.1 or Corollary 2.2 or amend any prior file.

**S20 (G2.4 — Boundary 1 and the antecedent of (A)).** Boundary 1 is not a CE in either reading because it has a \(4\)-cycle. For \(F\) equal to the cubic class, “outside (A)” identifies a class-level failure of weak closure, not a counterexample to (A)'s conclusions. For \(F=F_3\), it does not mean that (A) is unavailable for the class: \(F_3\) satisfies the closure hypothesis, but Boundary 1 fails the graph-level CE hypothesis. V-minimality is not exercised. Call 1 is not adopted as CLOSED.

contraction-scope remains NOT CLOSED; do not lock; do not encode.