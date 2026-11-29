# Audit of T-032

## verdict
ACCEPT_WITH_CAVEATS. I found no FATAL or MAJOR defect in the mathematics of either part. I found several MINOR textual defects, two of them literally false sentences. Nothing here supports locking any statement.

## part_A_verdict
ACCEPT_WITH_CAVEATS.
residual_status: CANDIDATELY_CLOSED. The closure holds only conditionally on Corollary 2.2 (hence Lemma 2.1) and on the imported hypotheses q=2 and d_j ≥ 1.

## part_B_verdict
ACCEPT_WITH_CAVEATS. Answers on the claimed MINOR repairs:

| Repair | Made? | Notes |
|---|---|---|
| S7 definition order | yes | C is now "the other component", and C ⊆ A∖{u} is deduced afterwards. Main line preserved. |
| S4C parenthetical deleted, construction unchanged | yes | The construction is unchanged, but a false sentence survives (see B-1). |
| S8F parenthetical deleted, 2-core line kept | yes | The deletion is correct. The stated reason in B.1 is false as worded (see B-2). |
| "S10C" → "S8C" | yes, in the supplied excerpt | I cannot check other occurrences in T-018. |
| Conventions (iso-closure, hereditary, G∖e, S6 vacuous in Model C) | yes | The S6 vacuity is correct (below). The claims that T-018 §1 and §3 already stated two of the conventions are unverifiable here. |

## major_caveats
- THM25-RECONSTRUCTION: LEFT_STANDING. Not closable by wording polish.
- THM25-SCOPE: LEFT_STANDING. Not closable by wording polish.
- NOT-A-LOCKED-THEOREM: LEFT_STANDING. Not closable by wording polish.

The steps I could check (S4C–S8C) are mathematically correct. S1–S4F and S9 were not supplied, so the reconstruction is not audited end to end.

## step_by_step_audit

| step_id | status | critique |
|---|---|---|
| A.2, d_j ≥ 1 | GAP (minor) | Imported from T-016 and not written here. One line closes it: a disconnected CE has a component that is a smaller CE, so G is connected, so every component of G−c contains a neighbour of c. |
| A-S1 | SOUND | The only G-edge between C_j and the rest is cx, and C_j and V∖C_j are both nonempty. |
| A-S2 | SOUND | Given d_j ≥ 1, A-S1 and Corollary 2.2 force d_j ≥ 2. The gloss "Corollary 2.2 says a minimal CE in a class stable under contraction is 2-edge-connected" is the candidate's extension, not the published statement. |
| A-S3 | SOUND | Vertices of C_j keep their degree in H_j, d_j ≥ 3 gives δ(H_j) ≥ 3, H_j is 2^k-free, and |V(H_j)| < |V(G)|. It uses only minimality under this vertex-deletion. |
| A-S4a, d_1 = d_2 = 2 | SOUND | It follows directly from A-S2 and A-S3. |
| A-S4b, "four pairs compatible with d_j ≥ 1 and q=2" | FALSE as written | Infinitely many pairs satisfy d_j ≥ 1, for example (3,1) and (5,7). The four pairs arise only after A-S3 gives d_j ≤ 2. The (1,1) claim is correct: deg(c) = 2 < 3 without Corollary 2.2. |
| A-S4c, "(2,2): G−c′ stays connected" | GAP | c′ is an edge, not a vertex, and it clashes with the c′ used later in Theorem 2.3. The justification omits the key fact, which is that C_j is connected and so x_1 reaches x_2 inside C_j. The sentence is not needed for the proof. Self-test B's "triangle" justification holds only because the test uses K_4 blocks. |
| A.2 class list | GAP (minor) | "Edge-deletions … 1-clique-sums" are used by no step. |
| Repaired S4C | construction SOUND, one sentence FALSE | See B-1. |
| Repaired S6 | SOUND | The comparison is correct in both models. Vacuity in Model C is correct: 2|E(A)| = 2 + 3(|A|−1) = 3|A|−1. Sanity check: |A| = 5 gives 7 edges, matching the smallest bridged cubic graph (10 vertices). |
| Repaired S7 | SOUND | The component of u contains B because e survives and G[B] is connected, so C ⊆ A∖{u}. S5 applied to f and to e gives |C| = |V|/2 = |A|, contradicting |C| < |A|. The two-bridge hand check is also correct. |
| Repaired S8F | SOUND | The 2-core is an induced subgraph with δ ≥ 3, it is 2^k-free, and |H| < |V(G)|. Hereditariness gives H ∈ 𝓕. |
| Section 2 "S10C" → "S8C" | SOUND for the excerpt | See B-3 for the dangling references. |
| S8C (unchanged, checked) | SOUND | u ∉ H, so every vertex of H keeps all its G[A]-edges, and G[A] is connected with u outside H. |

## corollary_2_2_used
- Corollary 2.2 is used once, in A-S2, only for the mixed pairs (1,2) and (2,1).
- The upper bound (A-S3) and the exclusion of (1,1) do not use it.
- Part B (S7, S8C, S8F) does not use Corollary 2.2, as claimed. S1–S4F were not supplied, so that claim is unchecked for them.
- Scope is the unrestricted class, which is Theorem 2.3's own setting. I re-derived Lemma 2.1 there. The published proof omits a case. If both cycle-neighbours of v_e attach to the same endpoint of e, replacing v_e by that endpoint gives a 2^k-cycle in G, a contradiction. Only the mixed attachment yields the (2^k+1)-cycle through e. The omission is closed in one line, so Lemma 2.1 is correct in the unrestricted class. The candidate should have named this dependence.
- No transfer to cubic or bipartite classes is made. A transfer would be false. In a cubic class, a cut-vertex has degree 3, so the pattern is (1,2). A-S2 would then "prove" there is no bridge, which contradicts Theorem 2.5, since the pattern (2,2) is impossible there and Theorem 2.5 allows a bridge.

## blocking_issues
No FATAL or MAJOR issues. All items below are MINOR.

- **A-1.** Location: A-S4, "four pairs". Gap: the enumeration is false as written. Fix: say "after A-S3 gives d_j ≤ 2, the pairs with deg(c) ≥ 3 are (1,2), (2,1), (2,2)".
- **A-2.** Location: A-S4, (2,2) bridge sentence. Gap: edge/vertex notation error, and C_j's connectedness is missing. Fix: delete the sentence, or write "C_j is connected, so x_1 reaches x_2 in C_j and cx_1 lies on a cycle".
- **A-3.** Location: A.2. Gap: d_j ≥ 1 is cited rather than proved, and the class hypothesis list is overbroad. Fix: add the one-line proof from the audit table and restrict the class hypothesis to what the steps use.
- **B-1.** Location: repaired S4C, "every other vertex already had degree 3 in its side". Gap: u′ had degree 2 in its side. Fix: "every vertex other than u and u′".
- **B-2.** Location: B.1 table, S8F row. Gap: "Adding edges cannot create a 2^k-cycle in a subgraph of a 2^k-cycle-free graph" is false for arbitrary added edges. Counterexample: P_4 plus the closing edge is C_4. The true statement is that re-adding edges of G, that is, passing to an induced subgraph of G, creates no new cycle. Fix: reword accordingly.
- **B-3.** Location: Section 2 cross-reference and S4C ("as in S4F"). Gap: "below" and "those two arguments" are dangling in the standalone paragraph, and S4F was not supplied. Fix: state the full sentence in place.
- **B-4.** Location: repaired S7. Gap: after "exchanging the sides", u must be the endpoint of e in the side containing f. Fix: say so explicitly.
- **B-5.** Location: B.3 and B.5. Gap: the S6 vacuity computation and the S7 hand check are new mathematics, beyond "wording only". Both are correct. Fix: label them as additions.

## adversarial_tests
- A-S3 and A-S4 pair enumeration with unbounded d_j. It exposed A-1.
- Re-derivation of Lemma 2.1 in the unrestricted class. It found the omitted same-endpoint case and showed it is harmless.
- Rederivation of q ≤ 3. Removing C_j gives deg(c) − d_j ≤ 2 for each j. Summing over j gives (q−1)deg(c) ≤ 2q with deg(c) ≥ q. For q=3 this forces deg(c)=3 and all d_j=1, so all three edges at c are bridges.
- Cubic transfer test. It shows Part A cannot be moved to cubic classes.
- P_4 plus an edge against the B.1 justification. It exposed B-2.
- Degree count at u′ in G*. It exposed B-1.
- Two-bridge path system for S7. It forces |M| = 0, which is consistent.
- Handshake check on the cubic bridge side with |A| = 5.
- The candidate's own K_4 self-tests A, B and C. They are non-CEs, so they give consistency of arithmetic only. They do not support Corollary 2.2 or Lemma 2.1. I did not see the self-test script, so its output is unchecked.
- I audited against the transcription as supplied, not the arXiv source.

## approved_statement_wording
Candidate result, not a locked theorem. Let G be a minimal counterexample among all finite simple graphs, minimal under lexicographic order on (|V|,|E|). Let c be a cut-vertex of G such that G−c has exactly two components C_1 and C_2, and let d_j = |N(c) ∩ C_j|. Then d_j ≤ 2 for each j, using only minimality of G[C_{3−j} ∪ {c}] removal, that is, minimality of G[C_j ∪ {c}]. If Corollary 2.2 (the absence of bridges, via Lemma 2.1) holds, then d_j ≥ 2 for each j. Hence d_1 = d_2 = 2. This fills a compressed sentence in Theorem 2.3 of arXiv:2609.28594v1. It depends on the candidate-level Lemma 2.1 and Corollary 2.2 and on the imported conclusion q=2, and it does not apply to minimal cubic or bipartite-restricted counterexamples.