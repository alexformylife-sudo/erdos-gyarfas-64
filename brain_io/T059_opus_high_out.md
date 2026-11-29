# Verdict: GAP_REPAIRABLE

I line-checked S1 through S5 and found no mathematical error. The blocking issues are in the scope statements, not in the F0 argument. Nothing here is locked or recommended for encoding.

## Blocking issues

**1. Section 0, last paragraph (also the preface, S7 and S10): the forbidden-tool list is silently narrowed.**
- Document D (T-056 section 0) forbids "any edge contraction, including suppressing a degree-2 vertex by adding an edge."
- Document A writes "contraction of any edge of \(G\), and suppressing a degree-2 vertex of \(G\)" and says this is "as in T-054 and T-056."
- Under the T-056 wording, Document A's own S7 remark that W is R-D with an edge contracted puts R-W in dispute. The narrowing settles that dispute in favour of R-W while S7, S10 and the preface say contraction-scope is NOT CLOSED.
- Fix: quote the T-056 clause verbatim. State that Choice (i) reads it as limited to edges of the graph being reduced, and that if this reading is rejected, R-W is outside the permitted tools. S5 is a valid statement either way.

**2. Preface and G2.3: "Part 1 does not apply when \(\mathcal{F}\) is the class of cubic graphs."**
- This is true only at the level of the hypothesis (D-H fails for the cubic class).
- CEs in \(\mathcal{F}_3\) are exactly the cubic CEs, and V-minimality compares only CEs by order. So the V-minimal CEs of the cubic class are the same graphs as the V-minimal CEs of \(\mathcal{F}_3\).
- The conclusions of T-056 S1 and S2 therefore hold for every V-minimal cubic CE, through \(\mathcal{F}_3\). The degree conclusion of (A) holds there trivially.
- G2.1 records the coincidence, but G2.3 and the preface state non-applicability without it. Add that qualifier. This is a quantifier gap, not a transfer of Lemma 2.1 or Corollary 2.2.

**3. Preface and S7: "R-W … is not an induced subgraph of \(G\)" is false as a general statement.**
- Counterexample: let \(H\) have a root \(u\) with \(\deg_H(u)\ge 2\) and all other degrees at least 3. Let \(W\) be two copies of \(H\) glued at \(u\). Let \(G\) be a copy of \(H\) joined by one edge from its root to the root \(w\) of \(W\).
- Then \(\delta(G)\ge 3\), the joining edge is a D0-bridge, and R-W of the \(H\)-side is isomorphic to the induced subgraph \(G[V(W)]\).
- The S7 hedge covers only "some other graph." For a V-minimal CE in a D-H class the claim does hold, but only because it would contradict T-056 S1.
- Fix: write "is not in general an induced subgraph."

## Non-blocking gaps

- The "scope sentence already in T-052," T-042 S6 non-contradiction, and the L42.1 redundancy cannot be checked. T-052, T-042 S6, T-054 and T-056 S3 through S9 are not in the materials.
- "Choice (iii)" in S10 is undefined here. Document B offers only (i) and (ii).
- Boundary 4 is used in B4 but not defined in the materials, so its non-CE status (a cycle of length 8) cannot be checked from them.
- Section 2, last paragraph: "No break attempt succeeded against the F0 mathematical claim." No input is a CE, so none could have tested that claim. Replace it with "none tested it."
- The step names S1 and S2 collide with T-056 S1 and S2 in the preface list and in section 3 ("and S1").
- S9 and the preface say "R-W leaves \(\mathcal{F}_3\)" without the hypothesis \(\delta(G)\ge 3\). If \(\deg_G(u)=2\), then \(\deg_W(w)=2\).
- The text has `&lt;` entities in S4, S5, B1 and G2.1. Read them as "<".

## Answers

**Q1: SOUND.**
- **S1.** W is simple: the two roots are not adjacent, and the neighbour sets are disjoint across copies.
- **S2.** \(\delta(W)\ge 3\) without (A), because \(\deg_W(w)=2(\deg_G(u)-1)\ge 4\).
- **S3.** \(a\ge 3\) follows from \(\deg_H(u)\ge 2\). In fact \(a\ge 4\), since any other vertex of \(A\) needs three neighbours in \(A\). Every cycle of W lies in one copy: \(W-w\) has two components, and a cycle through \(w\) minus \(w\) is a connected path.
- **S4.** \(|V(W)|=2a-1\). If \(a\le b\), then \(2a-1\le a+b-1<a+b\le n\), with no connectedness needed.
- **S5.** The symmetric case on \(B\) gives the same bound, and one of \(a\le b\) or \(b\le a\) always holds. The quantifier is correct: V-minimal CEs in \(\mathcal{F}_0\) only.

**Q2: SOUND for S1 through S5.**
- None of the listed tools is used. The S7 remark about contracting the joining edge is not a step.
- Issue 1 still applies.

**Q3: GAP.**
- S7's description is accurate except for the "induced subgraph" clause (issue 3). The joining edge of R-D is not an edge of \(G\), and S7 does not settle contraction-scope.
- Admitting R-W does not prove that every CE is 2-edge-connected. That claim is false: if any CE exists, two disjoint copies joined by an edge give a CE with a D0-bridge.
- S5 together with R1 through R5 gives 2-edge-connectivity of V-minimal CEs in \(\mathcal{F}_0\) only.
- "R-W is not Corollary 2.2" cannot be checked, because Corollary 2.2 is not quoted. Keep that residual NOT CLOSED.

**Q4: SOUND.**
- D is simple, and the new edge is a D0-bridge.
- Every cycle of D lies in one copy, and the degrees are as stated.
- From \(2a\ge n\ge a+b\) and \(2b\ge n\ge a+b\), one gets \(a=b\) and \(n=a+b=2a\).
- When \(a=b\), D has order \(n\), so V-minimality does not fire, and R-D alone does not forbid the bridge.
- The derived \(n=a+b\) assumes the bridge, so it does not replace (B), T-042 S12 or Corollary 2.2 on bridgeless graphs.

**Q5: SOUND, with the quantifier slip noted above.**
- R-D of a cubic side is cubic.
- R-D of a \(K_{3,3}\) side has the ends at degree 4, so it leaves \(\mathcal{F}_3\) and stays bipartite. It is isomorphic to the input graph, so B5 adds nothing new there.
- The colouring argument for bipartite R-W is correct. The bipartite extension of S1 through S5 is valid as a candidate.
- The class of maximum degree at most 4 is a class where R-W need not stay: degree-4 ends give \(\deg(w)=6\), and degree-3 ends give \(\deg(w)=4\).
- Document A does not claim that R-W forbids a bridge in every D-H class.

**Q6: GAP, minor.**
- The T-056 status paragraph actually says "by the reductions written here." The "reading" Document A withdraws drops that hedge, so little real text is withdrawn.
- The note-only restriction is adequate if issue 1 is fixed.
- T-056 S1 and S2 do not forbid a bridge in \(\mathcal{F}_3\). The list of constructions is honestly not claimed exhaustive.

**Q7:**
- GAP: (A) for \(\mathcal{F}_3\). I cannot check its hypothesis or conclusion, because T-052 is absent.
- GAP: "already in T-052." Unverifiable.
- GAP: the cubic-class sentence (issue 2).
- SOUND: \(\mathcal{F}_3\) is hereditary and weakly closed, and its CEs are exactly the cubic CEs.
- SOUND: S1 and S2 apply to \(\mathcal{F}_3\).
- SOUND: no transfer of Lemma 2.1 or Corollary 2.2.
- SOUND: Boundary 1 is not a CE, since it has a cycle of length 4.

**Q8: SOUND except the closing sentence.**
- B1 through B6 are not treated as CEs, and V-minimality is not claimed to be exercised.
- The counts I checked are correct: 9, 10 and 14 in B1, 13 > 10 in B2, and the B3 class claims.
- Vacuity is not treated as a proof.

**Q9: SOUND.**
- H is connected.
- Deleting e splits exactly one component into two.
- No edge leaves A except e.
- The degree formulas are correct.

**Q10: GAP for "T-056 is not rewritten."** That cannot be checked here. W3 is SOUND: a component has \(\delta\ge 3\), so T-056 S1 gives the contradiction, and unrepaired T-042 S10 is not cited. W2 through W5 concern T-056 text not provided.

**Q11: SOUND, with the T-042 S6 gap above.** Document A claims no CE and no non-existence, does not claim Corollary 2.2 or Call 1 closed, and does not claim exhaustiveness. It cites R1 through R5 and does not cite S12.

**Q12: SOUND.** Nothing is locked or encoded. The name collision above is the only ambiguity.

**Q13: sentences I would pass word for word, as candidates only.**
- "Therefore every simple cycle of \(W\) is a simple cycle of the same length in \(H\), hence in \(G\)."
- "Therefore, as a candidate, no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge." (This passes only with issue 1 repaired in the surrounding text.)
- "A CE in \(\mathcal{F}_3\) has \(\delta\ge 3\) and maximum degree at most 3, so it is 3-regular."