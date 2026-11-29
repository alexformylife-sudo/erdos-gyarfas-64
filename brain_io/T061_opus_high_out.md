# Referee line-check of Document A (T-060, Choice (b))

Findings are labelled F1 to F12 and cited from the table and the Q answers.

## 1. Line-check

| Item | Status | Critique |
|---|---|---|
| §0 | GAP | The forbidden-step paragraph says it quotes T-054 line 22 and T-056 line 26. Its contraction clause matches T-056 only. T-054 reads "replacing that path with the edge xy, and including contracting the bridge itself". "With no edge added" comes from T-058 line 35. The next sentence says S7 "proves, as a candidate, only" uniqueness of the bridge. That contradicts S7's own conclusions (H bridgeless, H−u connected) and hides that each side is 2-connected (F5). Definitions, R-W, R-D and the class paragraph are otherwise correct. "Part 1" is never defined in A (F9). |
| S1 | SOUND | δ≥3 and Δ≤3 give 3-regular. It uses no V-minimality. It implicitly needs the empty graph to be excluded as a CE. |
| S2 | SOUND | The component C has δ(C)≥3 (R2), its cycles are cycles of G, F3 is hereditary and so strongly closed under D3, and |C|<n. The Doc E S1 route also works for S=component. The quantifier (every V-minimal CE in F3) is correct. "Proves" is stronger than the candidate label. |
| S3 | SOUND | The only edge leaving A is e, so deg_H(u)=2 and the other degrees in H are 3. Neither connectedness of G nor V-minimality is used. |
| S4 | SOUND | 2|E(H)|=3a−1 is even, so a is odd. A vertex of degree 3 needs 4 vertices, so a≥4. Oddness then gives a≥5, and a=3 is impossible. The chain is complete. |
| S5 | SOUND | D is simple, cubic and in F3. The new edge is a D0-bridge. Cycles lie in one copy. D has order 2a. No contraction is used. |
| S6 | SOUND | n ≤ 2min(a,b) ≤ a+b ≤ n forces a=b and n=2a. Oddness of a gives n≡2 (mod 4). The disclaimers (not (B), not T-042 S12, not Cor 2.2) are accurate. The connectedness it yields duplicates S2. |
| S7 | SOUND | Apply S6 to a second bridge f. The side of f not containing u lies in A∖{u}, so it has order <a=n/2. That contradicts equal sides. "H bridgeless" follows because a bridge of H is a D0-bridge of G. "H−u connected" follows because otherwise ux or uy is a bridge of H. These steps are complete, but A does not state what follows (F5). |
| S8 | SOUND math, GAP wording | Direct check: a nonempty S⊆A∖{u} with δ(H[S])≥3 would be closed under H-adjacency, contradicting connectedness of H. u has degree 2, so it cannot lie in a 3-core. This needs no V-minimality, and it makes Doc E S2 true for every cubic bridged graph. The final sentence is ambiguous (F8, §3). |
| S9 | SOUND for same-side R. GAP for the variant and the framing | See F2 and F3. Simple, cubic, F3 and order n−2 are correct. A cycle using one fresh edge must use both, because the cut has two edges and a cycle crosses a cut an even number of times. Length is r+s+2. Both pairings give the same cycle-length set, since r and s are both x–y path lengths in H−u. If xy∈E(H), R has the 4-cycle x1y1y2x2 for either pairing, so S9 is vacuous when u lies in a triangle. A does not say so. |
| S10 | GAP / overclaim | "They do not forbid the bridge" is stated as a fact (F4). Choices (a), (b), (c) are undefined in A (F9). The refusal of (a) and (c) leans on S9, which is circular (F3). The "quantifier range" should read "that has a D0-bridge", since S6 to S9 are conditional. |
| S11 | GAP (wording) | "It does not reopen the F0 claim. Therefore … no V-minimal CE in F0 has a D0-bridge" is a non sequitur. The F0 claim rests on R-W, the identification contraction of a new edge, so it inherits the contraction-scope reading, which is NOT CLOSED. The non-transfer to F3 is correct. |
| S12 | GAP | The V-minimality list omits S2, S13 (which uses S2), S16 (n−1) and S17. It lists T-056 S1 both as "used" and as "not used". The qualifier "as a bridge-forbidding step" saves it. No forbidden step is actually used in S1 to S9. |
| S13 | SOUND | In a connected cubic graph, every proper induced subgraph has a vertex of degree ≤2. V-minimality enters only through S2. |
| S14 | SOUND | It follows from S8 and carries no content. |
| S15 | FALSE | See F1. |
| S16 | GAP | See F6. The degree claim deg_W(w)=4 is correct. |
| S17 | SOUND, wording flaw | "Fresh edges between disjoint copies" is vacuous for a single copy. The true reason is that a single copy has exactly one deficient vertex and an edge needs two. The "≥2a=n vertices" claim is correct. No exhaustiveness is claimed, but no non-exhaustiveness disclaimer is given either. |
| S18 | SOUND, circular framing | R fails to be a CE only because G is assumed V-minimal (F3). |
| B1 | SOUND | I checked the arithmetic: order 10, sides 5, 14=3·5−1, 4-cycle. No CE is claimed. |
| B2 | GAP | The on-file order-18 graph is not in the packet, so its cycle claims are unverifiable here. For the brain's alternative graph I checked by hand: degrees are right and 2|E(H)|=26. The outer 8-cycle avoids u. No pair of vertices has two common neighbours, so there is no 4-cycle. That graph's claims hold. |
| B3 | GAP | The example has n=14≡2 (mod 4), so it cannot show that n≡2 is not forced. Adding a K4 does not change n mod 4. A witness is Boundary 1 ∪ K_{3,3} (order 16, still not a CE). The part showing side parity does not need connectedness of G is correct. |
| B4 | SOUND | K4 side: a=4, deg_H(u)=3, so the S4 formula does not apply. Oddness needs the degree list of S3. |
| B5 | SOUND | It is trivial. |
| W1 | GAP | It truncates the clause with "…", though Doc B asks for a verbatim quote. A keeps the narrow reading for R-D and S9 and uses the broad reading in S15, with no stated criterion (F1). |
| W2 | SOUND | Consistent with Doc B. The K4 side (a=4) plus two K4s sharing a vertex (b=7) gives order 11. The witness script is not in the packet. |
| W3 | SOUND | Matches Doc B. |
| W4 | SOUND | Matches Doc B and Doc C G2.2. |
| W5 | SOUND | CEs in F3 are exactly the cubic CEs, so the V-minimal ones coincide. No Lemma 2.1 or Cor 2.2 is transferred. |
| W6 | SOUND | deg_W(w)=2(deg_G(u)−1). |
| W7 | SOUND | Matches Doc B. A itself uses undefined "Choice (a)/(c)" (F9). |
| W8 | SOUND | Matches S5, S6 and S10. |

## 2. Defects

- **F1 (FALSE, S15).** "Equivalently contraction of the edge xu of G" is wrong. deg_G(u)=3, and contracting xu in G leaves a vertex adjacent to v. The operation is contraction in the induced subgraph H.
  - Under T-058 line 35 ("edge of G", "degree-2 vertex of G") it is not covered. Only the broad T-054/T-056 clause might cover it.
  - A applies the broad reading to exclude S15 and the narrow reading to admit S5, S9 and S16, without a criterion.
  - S15 also omits a usable consequence. If xy∉E(H), then H−u+xy is a simple cubic graph in F3 of order a−1<n. V-minimality then forces an x–y path of length 2^k−1 in H−u.
- **F2 (GAP, S9 variant).** "One copy from each side" is not copy-and-glue. It is G−{u,v}+xx'+yy' on V(G)∖{u,v}, an edge-adding change to G itself.
  - "Fresh edges are not edges of G" and "same reading as R-D" do not cover it.
  - It equals W with w deleted and its four edges re-paired, so it is closer to the banned family than R-D is.
  - As mathematics the graph is verified directly (simple, cubic, order n−2, cycles classified correctly), so the derived condition holds. The stated permission does not.
- **F3 (circular framing, S9, S18).** R is "not a CE" only by the hypothesis that G is V-minimal. S9 is therefore a necessary condition, not an "identified reason" for refusing (a) or (c).
- **F4 (overclaim).** "Do not forbid the bridge" cannot be established. If no bridged V-minimal CE in F3 exists, the hypotheses forbid it vacuously. B1 satisfies all the conclusions of S1 to S9, but it is not a CE, so it cannot witness compatibility. The defensible claim is that no derivation here forbids the bridge.
- **F5 (understatement).** S7 plus S3 make each side H 2-connected. A cut vertex w≠u has degree 3 in H. H−w then has a component receiving exactly one edge from w, and that edge is a bridge of H. u is not a cut vertex of H by S7. So H has no cut vertex. Only G fails 2-connectedness, since u and v are cut vertices of G.
- **F6 (GAP, S16).** "Every simple cycle of W is a simple cycle of the same length in H" is asserted without proof. It is true because w is a cut vertex of W, so a cycle through w stays in one copy. "Order 2a−1=n−1" needs S6, but the text says only "if G is a CE", and section 2 does not restate the standing hypothesis.
- **F8 (S8 sentence).**
  - **Which steps it means.** It does not unambiguously mean T-056 S1 and S2. A's own S1 (cubicity) and S2 (connectedness) share those labels, and A's naming paragraph says its numbers are its own. The preceding sentence names T-056 S2, which makes the T-056 reading likely but not certain.
  - **Whether it is true.** Under either reading it is true only at the level of conclusions. Cubic and connected, or no proper induced subgraph with δ≥3 and 2-degenerate sides, all hold for Boundary 1, which has a bridge. So these conclusions cannot imply bridgelessness. It is not shown as compatibility with a CE (F4). Doc E's own qualifier "by the reductions written here" is dropped.
- **F9.** Choices (a), (b), (c) and "Part 1" are undefined in A.
- **F10.** The §0 quote is a mixture of T-056 and T-058 wording (see the §0 row above).
- **F11.** The S12 V-minimality list is incomplete, and the S10 quantifier range is wrong.
- **F12.** The S11 "Therefore" is a non sequitur, and the F0 claim depends on the unclosed contraction-scope reading.

## 3. Verdict: GAP_REPAIRABLE

S1 to S9 are mathematically sound as candidates. The defects are one false equivalence (S15), the unjustified permission of the S9 variant, overclaims in S10 and §0, an unproven cycle claim in S16, a B3 example that does not show what it is cited for, and ambiguous wording in S8.

Blocking issues, all repairable without changing S1 to S9:
1. F1: correct S15 and state one criterion for the broad and narrow readings.
2. F2 and F3: reclassify the S9 variant and the S9 non-shrinking claim.
3. F4: replace "do not forbid" with "no derivation here forbids".
4. F5: fix the §0 "only" sentence and record that each side is 2-connected.
5. F6: justify the cycle claim in S16 and restate the standing hypothesis.
6. F7: B3 needs a witness with n≡0 (mod 4).
7. F8: fix the S8 sentence.
8. F9: define the choices.

## 4. Answers to Q1 to Q15

1. **Q1.** Yes. S1 uses only the definitions of CE and F3.
2. **Q2.** Yes to all four parts.
   - R1 to R5 give connectedness through δ(C)≥3, never δ(C)=δ(G).
   - The Doc E S1 route is also valid as a candidate.
   - The quantifier covers every V-minimal CE in F3, bridged or not.
   - F3 is hereditary, hence strongly closed under D3.
3. **Q3.** Yes. deg_H(u)=2 and 2|E(H)|=3a−1, so a and b are odd. a=3 is impossible and a≥5. None of this uses V-minimality or connectedness of G.
4. **Q4.** Yes. D is cubic, in F3 and of order 2a. V-minimality forces a=b odd and n=2a≡2 (mod 4). The derived connectedness duplicates S2. It is not (B), T-042 S12 or Cor 2.2, and A's disclaimers are accurate.
5. **Q5.**
   - Uniqueness of the bridge is sound.
   - "H has no bridge" is sound.
   - "H−u connected" is sound.
   - None of this proves 2-edge-connectivity of every CE.
   - H has no cut vertex other than u. Indeed H has no cut vertex at all (F5).
6. **Q6.** Yes. S8 is a direct check. It agrees with Doc E S2 without using it as a bridge-forbidding step. On the "S1 and S2" sentence, see F8.
7. **Q7.** R is simple, cubic and in F3, of order n−2, and connected given S7. A cycle using one fresh edge must use both, with length r+s+2. If G is V-minimal, R is not a CE, so some r+s+2=2^k. That is further necessary structure, not a shrinking CE, and it is vacuous when u lies in a triangle (F3). The same-side variant is not a silent suppression. The one-copy-per-side variant works mathematically but is an edge-adding modification of G (F2).
8. **Q8.**
   - Refusing (a) and (c) is a process choice on undefined options, and the S9 support for it is circular (F3).
   - S12 is accurate on non-uses, except for the incomplete V-minimality list (F11).
   - No forbidden step is used in S1 to S9.
   - S15 relies on the broad clause and misdescribes it (F1).
9. **Q9.**
   - S13 and S14 are sound.
   - S15 holds as banned under the broad clause but contains the false equivalence (F1).
   - S16 is correct on F3 exit, with the F6 gap.
   - S17 is sound.
   - S18 is sound but circular (F3).
   - No exhaustiveness is claimed, but there is no explicit non-exhaustiveness disclaimer.
10. **Q10.** The §0 sentence "not assumed 2-connected" does not claim 2-connectedness. The quote is not verbatim for either file (F10). S15 cites the T-054/T-056 clause but describes it as contraction of an edge of G (F1).
11. **Q11.** W1 to W3 are recorded as wording only, and T-058 is not rewritten. W4 to W8 are accurate against Doc C. W1 is truncated (see its row).
12. **Q12.**
    - No boundary graph is treated as a CE, and none is said to exercise V-minimality.
    - Vacuity is not treated as proof.
    - B3 does not show that n≡2 is unforced (F7).
    - B4 correctly shows that oddness needs cubicity.
13. **Q13.**
    - A claims no CE, no conjecture, no Cor 2.2 closure, no Call 1 CLOSED and no contraction-scope closure.
    - It cites R1 to R5, not T-042 S10, and does not cite T-042 S12 as closing 2-edge-connectivity.
    - It does not transfer the F0 sentence to F3.
    - See F4 for the "do not forbid" overclaim and F12 for S11.
14. **Q14.** No locking or encoding is invited. "Proves" in the §0 status wording exceeds the candidate label.
15. **Q15.** Candidate only: "Let G be any CE in F3. Then δ(G)≥3 and the maximum degree is at most 3, so every degree equals 3." Also: "2|E(H)|=2+3(a−1)=3a−1. The left side is even, so a is odd."