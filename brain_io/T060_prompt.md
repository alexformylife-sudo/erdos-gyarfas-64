Task T-060. Remaining F3 D0-bridge question, still CANDIDATE. Do not rubber-stamp REFEREE or T-058. Write numbered steps. If a step fails, say so and do not paper over it.

## Already on file (do not reopen the F0 claim)

T-058 Choice (i), still candidate, ingested by REFEREE T-059 as OVERCLAIM_ONLY / CANDIDATE_RESULT: as a candidate, no V-minimal CE in F0 has a D0-bridge, via R-W of the smaller-or-equal side. That is not a statement about every CE, not existence, not the conjecture, not Corollary 2.2, and not 2-edge-connectivity of every CE. Do not rewrite T-058. Do not re-prove the F0 claim except as needed to quote a step.

Relevant T-058 steps, still candidate, quoted for scope only:

S2. If delta(G)>=3 then deg_H(u)=deg_G(u)-1>=2, other degrees in H equal those in G and are at least 3, and deg_W(w)=2(deg_G(u)-1)>=4, so delta(W)>=3. Does not use (A).

S7. R-W is a copy-and-identify construction. It is not ordinary vertex deletion of G. Equivalently, W is R-D with the new joining edge contracted. That edge is not an edge of G. T-058 does not declare that auxiliary contraction to be the forbidden contraction. Contraction-scope remains NOT CLOSED. Wording qualifier T059-W2: the sentence "It is not an induced subgraph of G" is false in general. Local non-CE of order 11: R-W of the K4 side is isomorphic to an induced subgraph of G. Prefer: not in general an induced subgraph of G, or the construction is not the operation of taking an induced subgraph of G.

S8. R-D of H at u is a CE in F0 on 2a vertices if G is a CE. V-minimality in F0 gives a=b and n=a+b=2a for a hypothetical bridged V-minimal CE. When a=b, |V(D)|=n, so V-minimality does not fire. R-D does not forbid the bridge. The connectedness conclusion n=a+b here is for the hypothetical bridged V-minimal CE, and it is not a substitute for (B) on bridgeless graphs. It is not T-042 S12. It is not Corollary 2.2.

S9. R-W leaves F3, because deg_W(w)>=4 under delta(G)>=3. If G is cubic and e is a D0-bridge, then deg_H(u)=2, and R-D stays cubic and stays in F3. D-H guarantees membership of the induced side H, not of either reconstructed graph. Do not claim R-W forbids a D0-bridge in every D-H class.

S10. Choice (i) in F0. The remaining ordinary-deletion obstruction is restricted to classes in which R-W need not lie in F, and to F3, where R-W leaves the class. Copy-identification is not declared to be the forbidden contraction of an edge of G.

G2.1. F3 is hereditary, so T-056 Part 1 S1 and S2 apply when F=F3. The CEs in F3 are exactly the cubic CEs, so V-minimality in F3 is the same order comparison as minimum order among cubic CEs. S1 and S2 still do not themselves forbid a D0-bridge, including in F3. R-W does not supply that prohibition in F3, because R-W leaves F3. Part 1 does not apply when F is the class of cubic graphs. Part 1 does apply when F=F3. Do not transfer Lemma 2.1 or Corollary 2.2.

T-050 R1-R5, still candidate: if F is strongly closed and G is a V-minimal CE in F, then G is connected. The degree step is delta(H)>=3 on a component, never delta(H)=delta(G). F3 is strongly closed, because it is hereditary. T-056 S1, still candidate, also yields connectedness of a V-minimal CE in a D-H class, by applying S1 to a component.

## The remaining question

R-W leaves F3 under delta>=3, so it is not an F3 reduction. R-D of a cubic side stays cubic/F3 and does not forbid the bridge; for a hypothetical bridged V-minimal CE it only forces a=b and n=a+b=2a. T-056 S1 and S2 apply when F=F3 and still do not themselves forbid. Both sides are 2-degenerate / have empty 3-core as T-056 S2, still candidate. A CE in F3 with delta>=3 is cubic.

Write exactly one of:

(a) an F3-staying construction using only permitted steps that yields a strictly smaller CE in F3 if a V-minimal CE in F3 has a D0-bridge, with a complete written argument and an explicit statement of what it does not prove; or

(b) further necessary structure of a hypothetical bridged V-minimal CE in F3 that the written hypotheses actually force, without claiming it forbids the bridge unless the written steps do; or

(c) a precise obstruction: why every attempted F3-staying reduction you checked fails, and why the F3 D0-bridge question remains open.

Do not use R-W as an F3 reduction. Do not treat R-D as forbidding the bridge. If you admit R-D as staying in F3 (T-058 S9 says it does for a cubic side), you may use it for equal sides, still without claiming it forbids the bridge.

Line-check, do not assume: if G is a CE in F3 then G is cubic, so for a D0-bridge e=uv, H=G[A] has deg_H(u)=2 and deg_H(x)=3 for every other x in A. Handshaking gives 2e(H)=2+3(a-1)=3a-1, so a is odd, and similarly b is odd. Combined with the R-D equal-sides argument, this would give a=b odd and n=2a congruent to 2 mod 4. If that chain is SOUND as a candidate and does not forbid the bridge, it is (b), not (a). Verify carefully, including:

- whether connectedness of G is used, and if so whether it comes from T-050 R1-R5, from T-056 S1 on a component, and/or from the R-D equal-sides argument itself;
- whether other components of a disconnected G affect the degree sum in H;
- whether the handshaking identity uses simplicity, connectedness of H, or anything else that can fail;
- whether R-D of a cubic side really stays in F3, and whether V-minimality in F3 fires or fails to fire on D;
- whether any permitted F3-staying shrinking construction actually works. If you find one, that is (a) and it overrides the parity recording.
- If the parity step or the R-D-in-F3 step has a hole, say so and consider (c).

Do not claim (b) forbids the bridge. Do not treat it as Corollary 2.2 or as 2-edge-connectivity of every CE. Keep NOT CLOSED. Do not adopt Call 1 CLOSED.

Also try, and record the outcome of, these F3-staying attempts, whether or not you choose (a): ordinary vertex deletion of G; the 3-core process on a side; suppression of the degree-2 vertex u in H by adding an edge between its two neighbours; R-W; R-D; any other permitted copy-and-glue you can write that stays in F3 and has order strictly less than n. For each, say whether it is permitted, whether the output stays in F3, whether it is a CE if G is, and whether V-minimality fires.

## Wording qualifiers, not a new proof

Record that T059-W1, T059-W2, and T059-W3 are wording qualifiers on T-058, to be written in a new note only, not by rewriting T-058.

W1: quote the T-054 / T-056 clause "any edge contraction, including suppressing a degree-2 vertex ...". T-058 line 35 writes "contraction of any edge of G" and says this is "as in T-054 and T-056". State that Choice (i) reads that ban as not covering copy-identification, equivalently contraction of the new edge of R-D, which is not an edge of G. Keep NOT CLOSED. Do not treat the narrowing as closing contraction-scope.

W2: as above under S7.

W3: T-058 line 87 "No break attempt succeeded against the F0 mathematical claim" overstates. No tested graph is a CE, so none tested V-minimality of a CE. Prefer: none of these non-CE inputs tested the F0 claim.

Optional W4-W8 may be noted briefly. Do not reopen L42. Do not rewrite T-052.

## Boundary checks, none a CE

At least two boundary self-checks. Prefer "cycle of length 4" over C_4. No tested graph is a CE. Local non-CE checks do not exercise V-minimality of a CE.

- Boundary 1. Two once-subdivided K4s joined at the subdivision vertices. Order 10, cubic, connected, D0-bridge, ends degree 3, both sides order 5, both sides empty 3-core, contains a cycle of length 4. Not a CE. R-W of a side: order 9, deg(w)=4, leaves F3, not a CE. R-D of a side: order 10, cubic, stays in F3, not a CE.
- Boundary 4. Order 18, cubic, D0-bridge, both sides order 9, both sides empty 3-core, no cycle of length 4, has a cycle of length 8. Not a CE. R-W of a side: order 17, deg(w)=4, not a CE. R-D of a side: order 18, cubic, not a CE.
- Also check a disconnected cubic input (Boundary 1 disjoint union K4, order 14, sides 5 and 5, contains a cycle of length 4, not a CE) for whether side-parity uses connectedness of G, and a mixed-degree graph not in F3 if useful as a contrast. If you record the odd-side / n congruent to 2 mod 4 claim, check it on Boundary 1 and Boundary 4, and record that those graphs are not CEs.

## Output format

Line 1: exactly one of CHOICE_A, CHOICE_B, CHOICE_C, or EMPTY_IF_UNSURE.
Then the numbered G1 steps, the choice paragraph, what the argument does not prove, the attempted F3-staying reductions, the boundary checks, brief W1-W3, and the two required last-line phrases.

Do not lock. Do not encode. Keep contraction-scope NOT CLOSED. Do not adopt Call 1 CLOSED. Do not claim a CE exists. Do not claim the conjecture.
