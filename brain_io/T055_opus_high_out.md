# Line-check of Document A (T-054)

Nothing below is promoted to a locked or verified status. I checked every graph claim by hand from the definitions in B, C and D. The process claims in Document A (the external model call, the NetworkX runs) cannot be checked from the materials, so I gave them no weight.

**Q1. SOUND.** No step uses contraction, suppression that adds an edge, Lemma 2.1 or Corollary 2.2. S9 names these tools only to exclude them. S7 and S8 are not covert versions of Corollary 2.2. S7 produces more D0-bridges (ux, uy), and S8 only gives degree facts. Neither says an edge lies on a cycle or that G is 2-edge-connected.

**Q2. GAP (minor).** The conclusions of S1 are true and the citations are correct. The reason Document A gives for V(G)=A∪B is insufficient: "e is the only edge between A and B" does not exclude a third component.
- Correct reason: a third component of G−e would contain neither u nor v, so it would be a component of G, contradicting connectedness. Equivalently, deleting one edge from a connected graph leaves at most two components, and D0 requires more than one.
- Document A cites repaired connectedness as (B), L42.1 and T-050 R1–R5 (δ(H)≥3). It does not use the T-042 S10 equality or S12.

**Q3. SOUND.** For w∈A∖{u}, all neighbours lie in A, so deg_{G[A]}(w)=deg_G(w)≥3. Also deg_{G[A]}(u)=2, so δ(G[A])=2 and u is the only vertex below 3. The same holds for G[B] and v.

**Q4. SOUND.**
- G[A]∈F by weak closure, |A|<|V(G)|, and the cycle condition is inherited as a subgraph.
- G[A] has δ=2, so it is not a CE and D2 gives no contradiction.
- The quantifier (every D0-bridge, both sides) is correct.
- The gloss "exactly why L42.2 stops at degree 3" is loose but harmless.

**Q5. SOUND.** x,y are distinct and in A by simplicity and deg(u)=3. deg_X(x)=deg_G(x)−1, and all other vertices keep their degree. So δ(X)≥2, and δ(X)≥3 iff deg_G(x)≥4 and deg_G(y)≥4. Y with p,q is the same.

**Q6. SOUND.** A component C of X with neither x nor y is closed in G[A] and omits u. It would therefore be a proper component of G[A], contradicting connectedness. The argument needs only that G[A] is a component of G−e. Since each component holds x or y, X has at most two components, and if two, one holds x and the other y.

**Q7. SOUND for the cells, GAP in one sentence.**
- Every cell is correct. Neither closure puts G−u, G−v, G−{u,v}, X or Y into F in general.
- The F0 exception is correct and conservative. It also holds for any hereditary class, which Document A does not say.
- S8 does imply that the G−{u,v} degree condition fails in F0.
- The sentence "Strong closure would put a component into F only if that parent graph is already in F" is ambiguous. It should read: closure yields membership of a component only from membership of its parent.

**Q8. SOUND.**
- C_x is closed except for the edge ux, and V(G)∖C_x is connected through u–y, u–v, C_y and G[B]. So G−ux has two components while G has one, and ux is a D0-bridge. The same holds for uy.
- (A) gives deg x = deg y = 3.
- This does not forbid e, and nothing forbidden is used.
- "Even less of a CE" is empty wording.

**Q9. SOUND.**
- The contradiction needs only δ(X)≥3, no 2^k-cycle, X∈F and smaller order. D1 does not require connectedness, so it works for disconnected X.
- S8 does not force both neighbours to degree 3 when X is connected.
- With S4, S8 gives δ(X)=2 exactly whenever X∈F, in particular in F0. This does not forbid e.

**Q10. GAP (completeness). I found no missed non-contraction reduction that forbids a D0-bridge. Document A audited only part of this list.**
- **(a) Iterated deletion.**
  - In F0, or any class containing the 3-core, the 3-core of G[A] is an induced subgraph with no 2^k-cycle and smaller order. If it were nonempty it would be a smaller CE. So G[A] and G[B] are 2-degenerate. S8 is only the first step of this.
  - It adds a constraint and no contradiction is derived. Degree counting is consistent: one vertex of degree 2 and the rest ≥3 under 2-degeneracy needs |A|≥5. For example, K5 minus {ab, ac, de} fits that degree pattern, but it contains a C4 and is not evidence about CEs.
  - Document A neither states nor audits it. S10 mentions only "a degree-2 vertex in X".
  - Document D S6 ("L42 alone does not imply 2-degenerate") is not contradicted. It concerns weak closure alone, where the 3-core need not lie in F. With (A)+(B)+F0 or a hereditary class, the sides are 2-degenerate. Document A should say which setting it means.
- **(b) Other induced subgraphs.** In F0, no proper induced subgraph of G has δ≥3. For example, every vertex has a neighbour of degree 3. This is a constraint only and is not audited.
- **(c) Edge deletion f≠e.** The order is unchanged, so D2 gives nothing. If f is a D0-bridge, weak closure plus S2–S3 apply, and S7 does this for ux and uy. The general case is not stated.
- **(d) Blocks and components.**
  - There is no block closure. In F0 a block with δ≥3 lies in the 3-core, so it is subsumed by (a).
  - The components of G−u are G[B] (δ=2) and the components of X, which S5–S8 cover.
- **(e) G[C_x].** G[C_x]∈F by weak closure at the bridge ux. By S7, x has degree 2 in G[C_x], so it is not a CE. Document A does not say this explicitly.
- **Remark.** Choosing a bridge-and-side pair with |A| minimal makes X connected and S7 vacuous. This changes nothing.

**Q11. GAP (minor).**
- Replacing x−u−y by xy is correctly classed as contraction or suppression. If xy is already present, the result is X, which S6–S8 audit.
- The remark that a cycle through e gives a u–v path in G−e, contradicting S1, is correct.
- The materials (Document D S10, S12) say only that Lemma 2.1 puts every edge of a lex-minimal CE on a cycle. The "cycle of length 2^k+1" is not in the materials. Document D also speaks of lex-minimal CEs, so whether these statements apply to a V-minimal G is exactly the open residual. "If they applied" is the right hedge.
- When xy is absent, the suppressed graph also fails to inherit the cycle condition, since xy is not an edge of G. Document A does not say this.

**Q12. GAP (overclaim).**
- "Every ordinary deletion either fails δ≥3, or fails smaller order, or is not guaranteed in F" is unhedged and unaudited beyond six graphs. The trichotomy mixes "fails" with "not guaranteed".
- The status paragraph says the continuing reductions "are" contraction and Lemma 2.1/Cor. 2.2. "Obstruction to a non-contraction proof" reads as exhaustive. Neither is supported. Only "by the reductions on file" is hedged.
- S10 does not claim existence or nonexistence of a bridged CE, and it does not claim 2-edge-connectivity.

**Q13. SOUND, with one omission.**
- The B-T054-5 vacuity statement is correct: if F has no CE, the audit has no instance, and that is not a proof.
- No schematic is called a CE, and the gold 7-check is not claimed.
- Missing non-claim: that the six-row table or the list of reductions is exhaustive.

**Q14. SOUND.**
- All four schematics check by hand: B-T054-1 is cubic on 10 vertices, B-T054-2 has 9 vertices, B-T054-3 has 11, and each contains a C4 or is K4⊔K4.
- Degree, bridge, connectedness and C4 facts hold on non-CEs without exercising V-minimality.
- The K5-side-minus-end with δ=3 in B-T054-3 does not contradict S8, since S8 is conditional on a V-minimal CE.
- B-T054-1 places the cubic graph outside the hypothesis of (A) under cubic-restricted minimality. It does not misuse it.
- Minor: the header says "two local NetworkX graphs" and Section 3 lists three. B-T054-3 was run after the brain call, which reconciles this only implicitly.

**Q15. SOUND.** Contraction-scope stays NOT CLOSED, Call 1 CLOSED is not adopted, and S12 is not cited as closing 2-edge-connectivity. Nothing is transferred to cubic or bipartite minimality.

**Q16. Sentences I would accept word for word (all candidate only):**
- **(i) S1–S6.**
  - S1 except the sentence beginning "Because G is connected and e is the only edge".
  - S2 and S4 whole.
  - S3 except the "exactly why L42.2 stops" gloss.
  - S5 whole.
  - The S6 table, the component sentences and the F0 exception, but not the "only if" sentence.
- **(ii) S7.** Accept the statement and its four bullets. Reject "even less of a CE".
- **(iii) S8.** Accept all four bullets.
- **(iv) S10.** Accept "No step above uses contraction, Lemma 2.1, or Corollary 2.2." and the closing disclaimer that existence and nonexistence of a bridged CE are both unproved. Reject the first sentence ("every ordinary deletion") and the phrase "an obstruction to that proof".

**Bottom line.** Not fatal. The obstruction is accurate as a candidate: I found no missed non-contraction reduction that forbids a D0-bridge, and no forbidden tool is used. The note still needs fixes before it can be called complete.
1. Replace "every ordinary deletion" with the six audited graphs.
2. Drop the exhaustiveness implied by "the reductions that would continue the argument are…" and "obstruction to a non-contraction proof".
3. Add the F0 and hereditary 3-core reduction (2-degenerate sides) and the arbitrary-induced-subgraph constraint as audited constraints that do not forbid the bridge.
4. Repair the V(G)=A∪B reason in S1.
5. Remove the unsupported "2^k+1" description of Lemma 2.1.
6. Reword the closure sentence in S6.

These findings do not rule out a bridge, and they do not show that no non-contraction argument exists.