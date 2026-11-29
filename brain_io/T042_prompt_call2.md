# T-042 call 2 of at most 2 (THEORIST → gpt-6.2-sol, reasoning high)

Call 1 already analysed Ducoffe–Dumitru Lemma 2.1 / Corollary 2.2, arXiv:2609.28594v1. Do not redo Part A, Theorem 2.5, Theorem 2.3, or the after-q=2 sentence. Do not upgrade Lemma 2.1.

THEORIST's working verdict, which you must not reopen: the team residual called "contraction-scope" is NOT CLOSED. The published statement quantifies over a minimal CE in the class of all finite simple graphs (or a class stable under the contraction used). That does not let one assert the same conclusion for a graph that is merely a minimal CE within the cubic class or within the bipartite class. Bipartite graphs have no odd cycle, so no edge of a bipartite graph lies in a cycle of length \(2^k+1\). Contracting a non-triangular edge of a cubic graph produces a vertex of degree 4, so the contracted graph is not a cubic competitor. Closing the residual in the sense the team uses would change the published statement. Do not label Lemma 2.1 or Corollary 2.2 CLOSED, locked, or VERIFIED_LEMMA.

## Task: write ONE new original CANDIDATE_LEMMA from first principles, then stop.

Hard constraints:
- Independent of Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5. Do not cite them as ingredients.
- Allowed ingredients only: definition of a CE (finite simple undirected graph, \(\delta\ge 3\), no simple cycle of length \(2^k\) for any integer \(k\ge 2\)); V-minimal / lex-minimal within a named class \(\mathcal F\); a subgraph of a \(2^k\)-cycle-free graph is \(2^k\)-cycle-free; every neighbour of a vertex in a component of \(G-e\) ( \(e\) a bridge) lies in that component, except the other endpoint of \(e\); handshaking; a forest has a vertex of degree at most 1. If you need anything else, mark that step GAP.
- Do not regenerate T-003 C1. C1, already on file and attributed to Markström 2004, says: in an E-minimal CE, \(V_{\ge 4}\) is independent, because deleting an edge with both ends of degree at least 4 keeps \(\delta\ge 3\) and the same order. Your lemma must not be a restatement of C1. If it coincides with C1 on E-minimal graphs in a class closed under edge deletion, restrict the claimed additive content to (i) V-minimal CEs that need not be E-minimal, and/or (ii) the stronger bridge-endpoint statement that BOTH ends have degree exactly 3, and/or (iii) the explicit class-closure hypothesis.
- Never assume a CE is cubic. Never assume 2- or 3-connectivity. The class of cubic graphs is not closed under taking \(G[A]\) for a component \(A\) of \(G-e\) when \(e\) is a bridge, because the bridge endpoint then has degree 2 in \(G[A]\). A "both ends have degree 3" statement is vacuous for every cubic graph; say so.
- Do not claim the lemma implies 2-edge-connectivity, any \(2^k\)-cycle, any \(2^k+1\)-cycle, equal-order sides, or the conjecture. Write "What this does not imply".
- Number every step S1, S2, ... . No "obviously/clearly/easy".
- At least two boundary self-tests on concrete small graphs that are NOT claimed to be CEs. One must have a bridge. One must be mixed-degree or bipartite. State what each test shows and does not show.
- Claim level: CANDIDATE_LEMMA, to be filed as CANDIDATE_RESULT. No VERIFIED_LEMMA, no self-PASS.
- If you cannot write a correct lemma under these constraints, say so in one paragraph and stop. Do not invent a false lemma.

A direction you may prove or reject (you may also write a different lemma that meets the constraints):

Proposed statement. Let \(\mathcal F\) be a class of finite simple graphs that is closed under taking the induced subgraph \(G[A]\), whenever \(G\in\mathcal F\), \(e\) is a bridge of \(G\), and \(A\) is a component of \(G-e\). Let \(G\) be a V-minimal CE within \(\mathcal F\). Then \(G\) is connected. If \(e=uv\) is a bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\).

Check this. If a step fails, repair it or reject the statement. Do not paper over a hole.

Output only:
CANDIDATE_RESULT
## Part B
Formal statement. Dependence list. S1..Sn. What this does not imply. Boundary self-tests. Remaining caveats. One line on whether the proposed statement was accepted, repaired, or rejected.
