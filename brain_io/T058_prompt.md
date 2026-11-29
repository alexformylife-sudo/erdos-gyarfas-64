Task T-058. Line-check T057-G1 and settle T057-G2. Do not rubber-stamp REFEREE. Write numbered steps. If a step fails, say so and do not paper over it.

## T057-G1. R-W and R-D

Let G be a V-minimal CE in F0, and let e=uv be a D0-bridge. Let A, B be the sides as in D0 / T-050 R15. Let H = G[A]. Let W be R-W of H at u. Let D be R-D of H at u.

REFEREE claims, still as candidate:
(R1) W is simple.
(R2) deg_W(w) = 2(deg_G(u)-1) >= 4, and every other degree in W equals the degree in H, which equals the degree in G, hence is at least 3. So delta(W) >= 3.
(R3) w is a cut vertex. A simple cycle uses w at most once, so it cannot meet both copies. Every simple cycle of W is a simple cycle of H, hence of G. So W has no simple 2^k-cycle. W is a CE in F0.
(R4) |V(W)| = 2|A|-1. If |A| <= |B|, then 2|A|-1 < |A|+|B|. REFEREE used connectedness to write |V(G)| = |A|+|B|. Check whether the order comparison still holds if G is disconnected, via |A|+|B| <= |V(G)|. State whether (B) / T-050 R1-R5 is essential or only sufficient.
(R5) The same construction on G[B] if |B| <= |A|. Always one of the two inequalities holds. Therefore, as a candidate, no V-minimal CE in F0 has a D0-bridge.
(R6) This uses V-minimality, D0 / T-050 R15, and delta(G) >= 3. Check explicitly whether it uses (A), T-055 S7, T-055 S8, T-056 S1, T-056 S2, the 3-core process, contraction of an edge of G, suppression of a degree-2 vertex of G that adds an edge, Lemma 2.1, or Corollary 2.2. Record each as used or not used.
(R7) R-W is not ordinary vertex deletion and is not an induced subgraph of G.
(R8) R-D: the new edge is a D0-bridge of D; every simple cycle of D lies in one copy; D is a CE in F0 on 2|A| vertices; V-minimality gives |A| >= |B|; the same on B gives |A| = |B|; when the sides are equal, |V(D)| = |V(G)| if G is connected, so V-minimality does not fire. R-D does not forbid the bridge.
(R9) Class scope. R-W and R-D stay in F0. In a general D-H class, neither is guaranteed to stay in F, because D-H is closure under induced subgraphs, not under copy-and-glue. R-W leaves F3, because deg(w) >= 4. R-D of a side of a cubic graph stays in F3 when deg_H(u) = 2. Check also whether R-W stays in the class of bipartite graphs, and give one hereditary class, other than F3, in which R-W need not stay. Do not claim R-W forbids a bridge in every D-H class.

Then write exactly one of:
(i) R-W holds as a candidate in F0. Withdraw the F0 reading that nothing from the T-056 hypotheses produces a smaller CE. Restrict the remaining ordinary-deletion obstruction to classes in which R-W need not lie in F, and to F3, where R-W leaves the class. Record R-D equal sides in F0. Or
(ii) Explicitly declare copy-identification, equivalently contraction of the new edge of R-D, to be forbidden contraction. Keep the written-reductions obstruction. Still record R-D equal sides in F0 if R-D is admitted. Or
(iii) A precise hole in R-W or R-D, with the step that fails, the quantifier range, and a counter-check (a graph or a class, labeled as a CE or not a CE).

Record the choice in one sentence at the start of that section. If you choose (i) or (ii), still try to break the chosen reading on: a disconnected graph, a graph with a bridge, a mixed-degree graph (an end of degree at least 4), a cubic graph, a bipartite hereditary class, a class that is weakly and strongly closed but not hereditary, and the empty / no-CE case. If a break succeeds against the mathematical claim (not merely against class membership), switch to (iii).

Do not lock R-W. Do not encode it. Do not treat R-W as closing Corollary 2.2 or contraction-scope. Do not claim a CE exists. Do not claim the conjecture. Local non-CE checks do not exercise V-minimality of a CE.

Known local non-CE checks, already run, not to be treated as CEs:
- Boundary 1. Two once-subdivided K4s joined at the subdivision vertices. Order 10, cubic, connected, D0-bridge, ends degree 3, both sides empty 3-core, contains a cycle of length 4. Not a CE. R-W of a side: order 9, simple, delta >= 3, deg(w)=4, no simple cycle meets both copies, still has a cycle of length 4, not a CE, not in F3. R-D of a side: order 10, cubic, the new edge is a D0-bridge, no cycle meets both copies, not a CE.
- Boundary 4. Order 18, cubic, D0-bridge, both sides empty 3-core, no cycle of length 4, has a cycle of length 8. Not a CE. R-W of a side: order 17, delta >= 3, deg(w)=4, no cycle meets both copies, has a cycle of length 8, not a CE.
- Boundary 5. Order 11, delta=3, D0-bridge, ends degree 3, sides of orders 5 and 6, contains a cycle of length 4. Not a CE. R-W on the smaller side has order 9, strictly less than 11, and delta >= 3. R-D on the smaller side has order 10.

## T057-G2. Cubic class versus F3

T-056 wrote: "The cubic class is not hereditary. Part 1 does not apply to cubic-restricted minimality." REFEREE says the first sentence is true of the class of 3-regular graphs, and the second is false as stated, because cubic-restricted V-minimality (minimum order among cubic CEs) is exactly V-minimality in the hereditary class F3.

Answer, with numbered steps:
(G2.1) Does T-056 Part 1 S1 apply when F = F3? Does S2 apply when F = F3?
(G2.2) Does candidate (A) apply when F = F3? Check weak closure of F3, and whether L42.2 is tautological on a CE in F3. Distinguish this from (A) applied to the cubic class itself, which fails weak closure.
(G2.3) Write the correction sentence that belongs only in a new note, not in the T-056 file: Part 1 does not apply when F is the class of cubic graphs, and Part 1 does apply when F = F3. Do not transfer Lemma 2.1 or Corollary 2.2.
(G2.4) Boundary 1 is not a CE in either reading. Say what "outside (A)" means for F equal to the cubic class, and what it does not mean for F = F3. V-minimality is not exercised on Boundary 1.

Do not rewrite T-042, T-050, T-052, T-054, T-056, the T-055 report, the T-057 report, or W1 FINAL. Do not reopen L42 wording. Keep contraction-scope NOT CLOSED. Do not adopt Call 1 CLOSED. Do not lock. Do not encode.

Output format:
Line 1: exactly one of CHOICE_I, CHOICE_II, CHOICE_III, or EMPTY_IF_UNSURE.
Then G1 steps, the choice paragraph, the break attempts, G2 steps, and the two required last-line phrases.
