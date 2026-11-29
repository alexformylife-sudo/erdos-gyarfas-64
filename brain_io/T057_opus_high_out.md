I checked everything by hand and did not run NetworkX. The "local check" sentences are unverified except where I recomputed them below. Nothing here is promoted, and none of it is for encoding.

## Findings that change the verdict

**F1. Missed reduction (Part 2 S9, S10, status paragraph).** Take F = F0 and let G be a V-minimal CE with D0-bridge e = uv and sides A ∋ u, B ∋ v. G is connected by (B), so |V(G)| = |A| + |B|. Only e leaves A, so deg_{G[A]}(u) = deg_G(u) − 1 ≥ 2 and deg_{G[A]}(z) = deg_G(z) ≥ 3 for z ∈ A∖{u}.

- **R-D (doubling).** Take two disjoint copies of G[A] and join the two copies of u by a new edge.
  - The minimum degree is at least 3.
  - The new edge is a bridge, so every cycle lies in one copy and is a cycle of G.
  - The result is a CE on 2|A| vertices, so V-minimality gives 2|A| ≥ |A| + |B|.
  - The same argument for B gives |B| ≥ |A|, hence |A| = |B|.
- **R-W (wedge).** Take the same two copies and identify the two copies of u into one vertex w.
  - deg(w) = 2(deg_G(u) − 1) ≥ 4, all other degrees are at least 3, and w is a cut vertex, so every cycle lies in one copy.
  - The result is a CE on 2|A| − 1 vertices.
  - If |A| ≤ |B|, then 2|A| − 1 < |A| + |B|, contradicting V-minimality.
  - So no V-minimal CE in F0 has a D0-bridge.
- R-D and R-W use V-minimality, R15 and connectedness. They do not use (A), S1, S2, S7 or S8.
- Neither contracts an edge of G, adds an edge to G, suppresses a vertex, or invokes Lemma 2.1 or Corollary 2.2. They make no claim about lex- or E-minimal CEs or about cubic- or bipartite-restricted minimality.
- Caveat: W(A) is D(A) with the joining edge contracted. If the project counts vertex identification as contraction, R-W is out of scope. R-D is still outside the forbidden list, and it gives |A| = |B|, which Document C says is unproved.
- Class condition: the constructed graph must lie in F.
  - F0: both constructions work.
  - Graphs of maximum degree ≤ 3: only R-D works, because deg(w) = 4 puts W outside the class.
  - A general hereditary class: neither is guaranteed.

**F2. S1 is the whole content of V-minimality for vertex deletion.** Under D-H, every induced-subgraph reduction (blocks, components of G−u, G[A], X with its neighbours, any S) yields only "δ < 3". Edge deletion keeps the order, so it gives nothing under V-minimality. The T055-W3 hedge is therefore open only for constructions that are not induced subgraphs, and R-D and R-W are such constructions. Under D-H, (A), T-055-S8 and T-055-S7 also follow from S1 in a few lines:

- Applying S1 to S = A gives δ(G[A]) < 3, and only u can have degree < 3 there, so deg_G(u) = 3.
- Applying S1 to X gives S8.
- Applying S1 to each component C_x of X gives deg_G(x) = 3.

Their "candidate" labels in Part 2 are therefore moot.

**F3. Cubic-restricted minimality (section 3, last bullet; Boundary 1).** Let F3 be the class of graphs with maximum degree ≤ 3. F3 is hereditary, and its CEs are exactly the cubic CEs. So V-minimal CE in F3 is cubic-restricted V-minimal CE, and Part 1 and Part 2 apply to it. This is not a transfer of Lemma 2.1 or Corollary 2.2.

## Question by question

**Q1. SOUND.**
- D-H adds no edge, and F0 is hereditary.
- Hereditary implies both closures. For a D0-bridge, H[A] is the component itself, since the ends lie in different components.
- Boundary 2 denies the converse. I checked it: H is bridgeless, J's only bridge is the joining edge with sides ≅ H, the 3-core of H is K4, and K4 ∉ F.
- The 3-core definition, its uniqueness (a union of vertex sets of minimum-degree-≥3 induced subgraphs again has minimum degree ≥ 3), and the equivalence with 2-degeneracy are correct.

**Q2. SOUND.** S1 uses only D-H, V-minimality and the inheritance of cycle-freeness. It does not use (A), (B), T-055-S7/S8, a bridge, or either closure as a separate axiom. G[S] need not be connected. There is no hidden hypothesis. The final sentence "no proper induced subgraph" needs "nonempty", which the quantifier sentence supplies.

**Q3. SOUND.**
- A is nonempty and proper by R15, even if G were disconnected.
- C = G[V(C)] is induced in G, so S1 applies.
- S2 uses only iterated deletion and D-H, not (A), and does not forbid the bridge.
- Without (A), the first deleted vertex must be u, because every z ∈ A∖{u} has all its G-neighbours in A. S1 applied to S = A then gives deg_G(u) = 3. S2 never says this, but nothing in it is wrong.
- Boundary 1 supports "S2 does not forbid the bridge" only for the conclusion of S2 taken alone, on a non-CE. It does not show that S1 plus cycle-freeness of G cannot forbid the bridge, and in F0 R-W does.

**Q4. First two bullets of S3 SOUND. Last sentence and status paragraph GAP.**
- Weak closure gives only G[A] and G[B], not arbitrary induced subgraphs of them.
- Strong closure on the connected graph G[A] gives nothing new.
- Boundary 2 is a valid witness that weak plus strong closure does not imply D-H. Every member contains K4, hence a C4, so the class has no CE.
- It cannot witness "V-minimality need not fire" (S3, last sentence) or "weak plus strong closure still does not give it" (status paragraph). Those are non-implications about CEs, and no class with a V-minimal CE is exhibited. The argument is unavailable, but nothing is shown about the conclusion. Rewrite both as "the argument does not give it".
- T-042 S6 is not contradicted, because S1 and S2 assume D-H, which is stronger than weak closure.

**Q5. SOUND.** I found no silent contraction, suppression that adds an edge, Lemma 2.1 or Corollary 2.2 in S1, S2, S4–S6, SG, T-056-S8, S9, S10. The Boundary 3 "plus one" sentence is cycle-length bookkeeping for one explicit subdivision. Cycles of H_i through s_i correspond to cycles of K_i through ab, one edge longer. It is not a reduction applied to a CE.

**Q6. SOUND except one GAP.**
- (B) gives connectedness through R1–R5.
- "Or by L42.1" is a valid alternative (R8–R14), not an appeal to T-042 S10. It is redundant here.
- The T055-W1 reason is correct. A component of G−e containing neither u nor v is closed under G-adjacency, so it is a component of G, contradicting connectedness.
- (A) gives degree 3. Then u is the unique vertex of degree < 3 in G[A], and the first deletion leaves X.
- GAP: x and y are never defined in Part 2 S4, nor in section 0, where X, x and y appear in the lead sentences. S5 then uses them. Add "N_G(u) = {v, x, y}, x ≠ y, both in A".

**Q7. SOUND, subject to the x, y GAP.**
- X ∈ F by D-H.
- Only x and y lose a neighbour, each exactly one. This needs x ≠ y and v ∉ A, both true.
- So δ(X) ≥ 2, with equality unless both degrees are ≥ 4. T-055-S8 gives δ(X) = 2.
- S7 is not needed for this. Nothing here forbids e, and neither lead is treated as Corollary 2.2 or as 2-edge-connectivity. Same for Y with p, q.

**Q8. SOUND.** Each later remainder is a proper induced subgraph, since it lies in A and v ∉ A. It is in F by D-H and has δ < 3 by S1. The process ends at the empty graph, V-minimality never fires, and the same holds for G[B]. This neither forbids the bridge nor forces a cycle. S6 restates S2.

**Q9. SOUND.** The 3-core of G is G, so the process cannot start at u. By (A), deg_{G−u}(v) = 2. G−u = G[B] ⊔ X, because the only A–B edge is e, which is incident to u. The 3-core of X is an induced subgraph of G[A] with δ ≥ 3, so it lies in the empty 3-core of G[A]. Hence there is no gap if X is disconnected or a component of X had a nonempty core. G−u is not a smaller CE.

**Q10. SOUND.**
- A cycle through e would give a u–v path in G−e. This is not an appeal to Lemma 2.1 or Corollary 2.2.
- Paths, trees and C3, C5, C6, C7 are 2-degenerate with no 2^k-cycle, and the note does not claim they satisfy the side constraints.
- I checked Boundary 4's 9-vertex side by hand. Its degrees are as stated, only s has degree 2, and its 3-core is empty. Its cycle lengths are 3, 5, 6, 7, 8, 9, and it has no C4. So C4 is not forced by the shape. "Boundary 1 has one" is no evidence for "not forced" but is harmless.
- C8 "not proved forced, not proved avoidable among CEs" is correct.
- No step in S1, S2, S4–S6 or SG forces a 2^k-cycle.

**Q11. SOUND content, GAP heading.** Replacing a−w−b by ab when ab is absent is suppression, which is contraction. If ab is present, the operation is the ordinary deletion covered by S1 and S6. The added-edge remark is right, but "walk" should read "cycle": a G′-cycle of length ℓ through ab corresponds to a G-cycle of length ℓ + 1 through w. The paragraph correctly refuses exhaustiveness. The heading "What would continue the argument" and its list omit R-D and R-W.

**Q12. GAP, because a missed reduction exists.** R-D and R-W are the reductions (see F1). They are outside the induced-subgraph and forbidden-operation lists, and R-W forbids the bridge in F0.
- Every induced-subgraph candidate (block, component of G−u, G[A], G[B], X with u's neighbours, any other S) is covered by S1.
- G−e has the same order, so it gives nothing under V-minimality.
- S10 and the status paragraph do not claim exhaustiveness, existence or non-existence. They hedge correctly "by the reductions written here".
- The title and status framing "remaining obstruction" over-reads for F0.

**Q13. SOUND.**
- Each s_i v_i is a D0-bridge, since H_i is attached only through that edge. G is connected and cubic.
- The 3-core of H_i is empty: s_i has degree 2, a and b then drop below 3, and a nonempty proper induced subgraph of the connected cubic K_i has a vertex of degree ≤ 2.
- The deletion around the 16-cycle empties G[B_i]. Two small slips: "when v_j is deleted, s_j drops to degree 2" should say j ≠ i, and "a ∉ V(C)" is implicit rather than stated.
- The cycle list is complete. No cycle uses a bridge. Cycles in H_i have length ≥ 9, or ≥ 10 through s_i. The only other cycle is C16.
- So there is no C4, no C8, and a C16. G is not treated as a CE, and no existence or "every graph of this shape" claim is made. Erdős–Sachs is used only for K.
- I did not construct it.

**Q14. SOUND except the Boundary 1 sentence.**
- None of Boundaries 1, 4, 5 is treated as a CE.
- Boundary 1 (10 vertices, cubic, C4, empty cores) is correct.
- Boundary 5 is correct: 11 vertices, the K5 side has 3-core K5 minus an edge (order 5), and the graph has a C4. It does not contradict S1 or S2.
- "Under D-H a V-minimal CE cannot have a side of this second shape" is correct, by S2.
- GAP: "Under cubic-restricted minimality this graph is outside (A), because the cubic class fails weak closure" is misleading, because of F3. There (A) holds and is vacuous.

**Q15. SOUND.** Vacuity is not treated as a proof of anything.

**Q16. GAP, partly FALSE.** "The cubic class is not hereditary" is true. "(B) covers it by R1–R5, not Part 1" is true. "Part 1 does not apply to cubic-restricted minimality" is false as stated, by F3. The correct statement is that Part 1 does not apply to the class of cubic graphs as F, but it applies via F3, trivially. The note does not misapply S1 or S2.

**Q17. SOUND with one addition.**
- It does not cite T-042 S10 as repaired, does not cite S12 as closing 2-edge-connectivity, does not adopt Call 1 CLOSED, keeps NOT CLOSED, and does not lock PART1_OK.
- The non-claims should add that constructions outside induced subgraphs (R-D, R-W) were not analysed.

**Q18.**
- (a) Accept, with "nonempty" inserted.
- (b) Accept for D-H classes.
- (c) Accept as scoped to S2's conclusion, with the Q3 caveat.
- (d) Accept both sentences as claims about that step.
- (e) Accept all four sentences as true. The preceding "obstruction to a non-contraction proof … by those reductions" is true only with that qualifier.

## Verdict

**GAP_REPAIRABLE.** S1, S2, S4–S6, SG, T-056-S8 and Boundary 3 hold up. Blocking issues:
1. R-D and R-W are missed. For F0 they make the stated "remaining obstruction" false unless vertex identification is declared contraction. Restrict the obstruction to induced-subgraph reductions, which S1 exhausts, or withdraw it for F0, and fix the S9 heading.
2. x and y are undefined in Part 2 S4 and section 0.
3. The cubic sentences in section 3 and Boundary 1 conflict with F3.
4. "Weak plus strong closure still does not give it" and "V-minimality need not fire" are unsupported by Boundary 2.

Non-blocking: (A), S7 and S8 are redundant given S1, and the minor slips are "nonempty" in the S1 conclusion, "walk" for "cycle", and j ≠ i.