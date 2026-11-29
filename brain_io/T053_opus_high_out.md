**Bottom line.** I would accept the hypothesis and conclusions of (A) and of (B) as candidate statements, and I find no gap in the cited steps. I would not accept the note as written. One prohibition in it (Q8) is mathematically false, and several sentences overclaim or are unsupported by the supplied materials. Nothing here is locked or verified, no encoding is recommended, and contraction-scope stays NOT CLOSED.

**Q1. SOUND.** (A) names only weak closure and (B) only strong closure.
- The cited steps respect this. R5 uses strong closure. R11 and S1 use weak closure.
- Two sentences leak: "(B) needs strong closure" in the (A) scope, and "(A) uses … for L42.1, the existence of a D0-bridge" in the relation list.
- "Needs" claims necessity, which is not shown. Only the cited proof uses strong closure, and B3 contains no CE, so it cannot show necessity.
- L42.2 is also conditional on a bridge, so the second sentence is incomplete.

**Q2. SOUND (rechecked by me, as a candidate).**
- R11 applies weak closure to a component D of G−e that is not adjacent to e. This is legitimate only because D3 says "any component". A reader who takes weak closure to mean sides-only closure would reject R11, so (A)'s dependence paragraph should say so.
- Document C S1 has no definition of bridge. It gets disjointness of A and B only through R15.
- The clause in S1, "A∪B is a proper subset … iff …", is unproved and unused. Drop it from the citation.
- R15 says S2–S3 are "not reopened" and rests on a prior status. I rechecked them. For w∈A∖{u}, the only deleted edge is incident to u and v, and v∉A, so N_G(w)⊆A. Also deg_{G[A]}(u)=deg_G(u)−1. If deg_G(u)≥4, G[A] is a smaller CE in F, which contradicts D2. I found no gap.

**Q3. SOUND.**
- R2 gives deg_H(x)=deg_G(x)≥3, so δ(H)≥3. R4 gives that H is a CE. R5 uses strong closure and |V(H)|<|V(G)|.
- D3 uses H for a class member, while R2 uses H for a component. This is harmless but should be renamed.
- D1 never says V(G)≠∅. If the null graph counted as a CE (δ as a minimum over the empty set), "G is connected" would depend on convention. Add the convention to section 0.

**Q4. SOUND.**
- Components of any graph are in F0. Components of a bipartite graph are bipartite. Components of a cubic graph are cubic because degrees are preserved. So (B) applies to V-minimal CEs in each class, if any exist.
- (B) does not forbid a bridge.
- "T-042 S11 pointed at these three classes" cannot be checked, because S11 is not in the materials. Only Document B R6 repeats it.

**Q5. SOUND.**
- Document A does not present Document B §7 as R1. Under the L42 hypothesis, the "in addition" sentence needs weak closure and strong closure together, so it is silent on cubic classes.
- "The combined sentence is true" claims truth at a level the note disclaims everywhere else. Write "follows from (B) when both closures hold."
- "T051-W1 defect" is a narrowing of scope, not an error, and the T-051 finding is not in the materials.

**Q6. GAP, then SOUND.**
- The cubic bullet in (A) is only conditional: "if e is a D0-bridge of a cubic graph … deg=2". It never exhibits a cubic graph with a D0-bridge, so Document A alone does not show that the cubic class fails weak closure. B4 supplies it: two once-subdivided K4's joined at the subdivision vertices. I checked that this is cubic and that e is a D0-bridge. Cite it.
- "Outside the hypothesis of (A)" is true for the pair (F = cubic, G). It does not exclude a cubic graph that is V-minimal within some other weakly closed F.
- The cubic L42.2 tautology remark is SOUND, and it is explicitly kept off (B) and R1.

**Q7. GAP.**
- The non-claim paragraphs are explicitly not a proved independence, and that reasoning is correct: a model of (A) needs a CE, and none is known. Add the same remark for (B).
- "Equal order" and "equal size" are defined in section 0, for the sides of a D0-bridge. This is SOUND.
- The bullet "that any simple cycle of length 2^k exists" is wrong. D1 says G has no 2^k-cycle for k≥2, so this is refuted for G, not open, and k is unquantified. Keep only the 2^k+1 bullet.

**Q8. Mostly SOUND, one FALSE.**
- The empty case is vacuously true. In the nonempty case, bipartite means even cycles and k≥1 gives odd lengths 3, 5, 9, …, and δ≥3 gives edges, so the conclusion fails for every edge. Neither bullet proves that no bipartite CE exists. The K_{3,3}, K_{3,4}, K_{4,5} illustrations are SOUND.
- **FALSE:** "P is not to be written as equivalent to 'no bipartite CE exists'". By R20, P is equivalent to "no V-minimal bipartite CE exists". If any bipartite CE exists, one of least order is V-minimal. For a lex-minimal reading, the same holds if finitely many graphs of each order exist, which is true for finite graphs. So P is equivalent to the bipartite form of the conjecture, and any proof of P would prove that form. The rule that survives is: do not present the equivalence as a proof of either side.
- "The published proof does not transfer to bipartite-restricted minimality" is GAP. Lemma 2.1 and its proof are not in the materials, and R21 asserts non-transfer without argument.
- "Lex-minimal" is undefined.
- Contraction-scope stays NOT CLOSED, and Call 1 CLOSED is not adopted.

**Q9. SOUND.**
- "Cannot be closed" is not a refutation of the cubic conclusion, and it says nothing about (B) on the cubic class.
- R23 only treats non-triangle edges. Contracting a triangle edge gives a degree-2 vertex. In either case the contracted graph has odd order n−1, so it cannot be cubic.
- Keep NOT CLOSED. Do not transfer Lemma 2.1 or Corollary 2.2 to cubic-restricted or bipartite-restricted minimality.

**Q10. GAP (labelling), not an overclaim of lock or verification.**
- The claim-level paragraph says CANDIDATE_RESULT and denies lock, verification, and originality. The (A) heading says CANDIDATE_LEMMA, and the (B) heading says CANDIDATE. Two tokens for one level is inconsistent.
- Document D uses CANDIDATE_LEMMA for a statement marked "POSSIBLY ALREADY KNOWN".
- "L42" now names a statement without the §7 "in addition" sentence, so it no longer means the on-file L42.
- Rename the heading.

**Q11. SOUND as non-identity.**
- C1 is about E-minimal CEs and independence of V_{≥4}. (A) is about V-minimality within a weakly closed class, with connectedness and degree 3 at bridge ends.
- If E-minimal means lexicographic (order, then size) in F0, an E-minimal CE is V-minimal in F0. Then L42.2 puts both ends of any bridge in V_3, which is stronger than C1 on bridge edges and silent elsewhere. This depends on my reading, since D gives only "size tie-break at fixed order".

**Q12.**
- **(A) hypothesis and conclusions: accept, as a candidate.** No words in them block acceptance.
- **(B) hypothesis and conclusion: accept, as a candidate.** No words in them block acceptance.
- **The note as a whole is not accepted.** These quoted words block it:
  - "P is not to be written as equivalent to 'no bipartite CE exists'"
  - "Connectedness without a bridge is (B), and (B) needs strong closure."
  - "that any simple cycle of length 2^k exists"
  - "The combined sentence is true"
  - "Witness that the equality is false: K4⊔K5" (K4⊔K5 shows that the inference from "all neighbours lie in H" to δ(H)=δ(G) is invalid. It does not refute the equality for CEs.)
  - "labelled-up-to-isomorphism class" (incoherent; the intended phrase is a class closed under isomorphism)
  - "the published proof does not transfer to bipartite-restricted minimality" (unsupported in the materials)

**Q13. Other gaps.**
- Document A leans on status phrases: "REFEREE T-051 recorded both as SOUND", "no mathematical hole in R1 versus L42 was found", "T051-W1 defect", and "T-042 S11 pointed at". None is checkable from the supplied materials, and none counts as proof.
- Document A never says that (A) and (B) are vacuous if the conjecture is true. The (B) section needs the same disclaimer as (A).
- Document A never states Lemma 2.1, so whether P is a faithful transfer cannot be checked.