Question (new; do not restate the wording of (A) and (B) as the answer).

Let F be a class of finite simple undirected graphs with BOTH weak closure and strong closure. In particular F may be F0. Let G be a V-minimal CE within F. Candidate (B) gives that G is connected. Candidate (A) gives that every D0-bridge of G has both ends of degree exactly 3.

Can you prove, without Lemma 2.1, without Corollary 2.2, and without any edge contraction (including suppression of a degree-2 vertex), that G has no D0-bridge?

If that proof is complete as a candidate, write every numbered step, and name the hypothesis used at each step. Then stress-test it on the cases listed in the system file.

If it is not complete, do not invent a proof. Write the precise obstruction: why (A) + (B) + δ(G) ≥ 3 + V-minimality do not rule out a D0-bridge. Cover at least:
1. The two sides A, B of a D0-bridge e=uv. After (A), what is δ(G[A]), and why G[A] is or is not a CE in F.
2. G−e, G−u, G−v, G−{u,v}, and the graphs G[A \ {u}] and G[B \ {v}]. For each, which of {δ ≥ 3, no 2^k-cycle, membership in F, strictly smaller order} fails, and whether that failure is forced by the listed hypotheses or only possible.
3. Whether any further degree constraint on the neighbours of u in A is forced by (A)+(B)+V-minimality without contraction. If you think one is forced, prove it or retract it.
4. Why the usual next reductions (suppress u in G[A]; contract e; invoke Lemma 2.1 / Corollary 2.2 that every edge lies in a cycle of length 2^k+1) are exactly the forbidden tools, and why their being forbidden is the obstruction rather than a proof of the other side.

You may use this schematic, and you must label it as not a CE. It is T-050 B4. Take two disjoint copies of K4. Subdivide one edge in each copy. Join the two subdivision vertices by an edge e. The result K is cubic, connected, and e is a D0-bridge with both ends of degree 3. Each side of e has a degree-2 vertex. K contains a C4 in each K4, so K is not a CE. Do not run or cite any computational 7-check. Do not claim K, or any modification of K, is a CE. Use K only as a graph that realises the degree and connectivity conclusions of (A) and (B) together with a D0-bridge. Realising those conclusions on a non-CE is not a model of a V-minimal CE, and is not a proof that a CE with a bridge exists.

Also check, as a boundary, a mixed-degree schematic: the same construction but with one K4 replaced by K5, so the bridge ends need not both have degree 3 in the unmodified join of K4 to K5. State clearly whether that unmodified join (an edge between a vertex of K4 and a vertex of K5) satisfies L42.2 or not, and why. Do not call either graph a CE; both contain C4.

Output format:
- First line: either CANDIDATE_PROOF_NO_D0_BRIDGE or OBSTRUCTION_NO_PROOF.
- Then numbered steps S1, S2, ...
- Then a short list of what is not claimed.
- Then boundary checks, at least two, each labeled not a CE unless you have a reason that is not a 7-check (and you will not have one).
- Last line: contraction-scope remains NOT CLOSED; do not lock; do not encode.
