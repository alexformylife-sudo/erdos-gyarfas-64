Question (new; do not restate T-054 or T-055 as the answer; do not reopen the wording of (A) or (B)).

Part 1. Let F be a class of finite simple undirected graphs that is closed under taking induced subgraphs obtained by ordinary vertex deletion (no edge added). In particular F may be F0. F may be any hereditary class. Let G be a V-minimal CE in F. Let e=uv be a D0-bridge, with sides A, B as in T-054 S1.

Prove, or give a precise gap, that G[A] and G[B] are 2-degenerate, equivalently that their 3-cores are empty. The only reduction allowed for this is iterated deletion of vertices of current degree less than 3, with no edge added. State the closure actually used. If the statement is immediate from V-minimality plus the hereditary hypothesis, say in at most a few numbered lines that no proper induced subgraph of a V-minimal CE in such an F has δ≥3, and then apply that to G[A] and G[B]; do not pad it.

Then contrast T-042 S6, which says that L42 / weak closure alone does not imply that either side is 2-degenerate. Say exactly why the 3-core of G[A] need not lie in F under weak closure alone, and why weak plus strong closure still does not by itself put that 3-core in F.

Do not claim that Part 1 forbids a D0-bridge. REFEREE already recorded that it does not. Boundary, not a CE: take two disjoint copies of K4, subdivide one edge in each copy, and join the two subdivision vertices by an edge e (T-050 B4 / T-054 B-T054-1). The result is cubic, connected, e is a D0-bridge, both ends have degree 3, both sides have empty 3-core, and the graph contains a cycle of length 4, so it is not a CE. Do not run or cite any computational 7-check.

Part 2. Using Part 1 as a candidate, together with candidate (A), candidate (B), candidate S7, and candidate S8, under a class F that satisfies the hereditary hypothesis of Part 1 (so also both closures; in particular F0): can you prove, without edge contraction, without suppression of a degree-2 vertex that adds an edge, without Lemma 2.1, and without Corollary 2.2, that G has no D0-bridge, or that G must contain a simple cycle of length 2^k for some integer k≥2?

If that proof is complete as a candidate, write every numbered step and name the hypothesis used at each step. Then stress-test it as the system file requires.

If it is not complete, do not invent a proof. Write the precise obstruction. Cover at least:
1. Why emptiness of the 3-core of G[A] and of G[B] does not produce a smaller CE, and does not by itself produce a 2^k-cycle in G.
2. How S7 and S8 interact with the first step of the 3-core deletion (deleting u from G[A], leaving X). Does hereditary membership of X plus S8 already say δ(X)=2, and does the rest of the 3-core process ever meet a nonempty induced subgraph of minimum degree at least 3?
3. What happens to the 3-core of G itself, given δ(G)≥3, and why deleting u still leaves the other end v at degree 2, so the process on G−u is not a smaller CE.
4. Whether 2-degeneracy of both sides forces a cycle of length 4, or of length 8, or of any length 2^k. If you cannot prove that it does, say so. Do not treat a schematic that contains such a cycle as a proof that every graph of this shape contains one.
5. Why suppressing the degree-2 vertices in the elimination order (adding edges) would be the forbidden tool, and why that is an obstruction rather than a proof of either side.
6. Keep the hedge: this is not a proof that a V-minimal CE with a D0-bridge exists, and not a proof that none exists. Do not claim the six-row deletion list of T-054, or any list you write, is exhaustive unless you prove it.

Do not claim a CE exists. Do not claim the conjecture. Do not claim Corollary 2.2 is closed. Do not claim 2-edge-connectivity.

Output format:
- First line: either CANDIDATE_PROOF_NO_D0_BRIDGE, or CANDIDATE_PROOF_FORCES_2K_CYCLE, or PART1_OK_PART2_OBSTRUCTION, or PART1_GAP_PART2_OBSTRUCTION, or another equally precise one-line status.
- Then Part 1 numbered steps, including the closure used and the weak-closure contrast.
- Then Part 2 numbered steps or the precise obstruction.
- Then a short list of what is not claimed.
- Then boundary checks, each labeled not a CE.
- Last line: contraction-scope remains NOT CLOSED; do not lock; do not encode.
