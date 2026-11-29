# T-032 brief (THEORIST → gpt-6.2-sol, reasoning high)

Write line-checkable candidate text for two directed residuals in Ducoffe–Dumitru, arXiv:2609.28594v1 (23 Sep 2026). Primary text is the published HTML/PDF. Do not invent a new theorem. Do not upgrade claim level.

Minimality: a CE is a finite simple undirected graph with δ≥3 and no simple 2^k-cycle, k≥2. A minimal CE minimises (|V|,|E|) lexicographically, or, when a class is named, inside that class.

========================
PART A. Residual THM-2-3-AFTER-Q2-AT-LEAST-TWO
========================

Source: T-017 accepted the T-016 q=3 degree-count as ACCEPT_WITH_CAVEATS and candidately closed THM-2-3-Q3-THIN. It left this later sentence as a slight write-up compression, "not this residual". T-032 now asks you to fill that later sentence only. Do not redo the q=3 count. Do not reopen Lemma 2.1 / Corollary 2.2 except to use them at their present candidate level. Do not transfer the result to cubic or bipartite-restricted minimal CEs.

Published proof of Theorem 2.3, after introducing components C_1,...,C_q of G-c:

"By minimality of G, the removal of any component C_j must result in vertex c having degree strictly less than 3. Therefore, q≤3. Furthermore, if q=3, then every edge incident to c is a bridge, thus contradicting Corollary 2.2. As a result, q=2 holds. Furthermore, c has at least two neighbors in each component. If c has at least three neighbors in say C_1, then the counter-example G[C_1∪{c}] would contradict the minimality of G. Hence, c has exactly two neighbors in each component."

T-017 diagnosis to expand, not to rubber-stamp blindly: once q=2 is concluded, the lower bound "at least two" is slightly compressed (a single neighbour in one side would already be a bridge, again by Corollary 2.2). The "at least three / G[C_1∪{c}]" upper bound is a separate sentence.

Already written (T-016, accepted as candidate, do not repeat as a new result): writing d_j = |N_G(c) ∩ C_j| ≥ 1, the degree-drop is Σ_{i≠j} d_i ≤ 2 for every j, hence q≤3; if q=3 then d_1=d_2=d_3=1 and deg(c)=3, so every incident edge is a bridge, contradicting Corollary 2.2 (candidate). Thus q=2.

Your job: starting from q=2 as already concluded, write a complete S-step fill-in that justifies "at least two neighbors in each component" and then "exactly two", line-checkable against the published text. Be honest about:
- which half is the degree-drop / G[C_1∪{c}] minimality, and which half is the bridge + Corollary 2.2 path;
- whether (d_1,d_2) ∈ {(1,1),(1,2),(2,1)} are each excluded, and by which step;
- that Corollary 2.2 remains ACCEPT_WITH_CAVEATS with contraction-scope, so the fill-in is only as strong as that corollary and does not apply automatically to cubic- or bipartite-restricted minimal CEs;
- if you find that the residual cannot be honestly closed, say GAP and do not paper over it.

Give: precise formal statement (this is a fill-in inside Theorem 2.3, not a new theorem); dependence list; S-steps; ≥2 boundary self-tests on non-CEs; remaining caveats; claim_level CANDIDATE_RESULT.

========================
PART B. Residual THM25-T023-MINOR-WRITEUP
========================

T-018 reconstructed the omitted proof of Theorem 2.5 as CANDIDATE_RESULT. T-019 and independent T-023 (opus high) both said ACCEPT_WITH_CAVEATS; residual DUCOFFE-THM-2-5-OMITTED is candidately closed. T-023 listed MINOR write-up defects that do NOT reopen the residual and do NOT raise claim level.

Correct ONLY these MINOR defects, by writing the repaired wording of the affected steps (do not silently turn this into a locked theorem):

1) S7 definition order. The T-018 text defines C as "the component of G\setminus f that is contained in A" and only afterwards argues that one component is contained in A. Required order (T-023): G\setminus f has two components; one contains u and, via e and the connected graph G[B], all of B; let C be the other component; then C ⊆ A\setminus{u}, so |C|<|A|; S5 applied to f then gives |C|=|A|, a contradiction. A two-bridge hand check: if G\setminus{e,f} has nonempty middle block M, equal sides at both bridges would require |A|=|M|+|B| and |B|=|A|+|M|, hence M=∅.

Current T-018 S7 (defective order, for you to rewrite):
"Suppose f≠e is a second bridge of G. The edge f cannot meet both A and B, because the only such edge is e. Say f lies in G[A]. Let C be the component of G\setminus f that is contained in A. Then C is a proper subset of A: the endpoint u of e still has a path, in G\setminus f, into B, so u∉C and B ⊂ V(G)\setminus C. In particular |C|<|A|. The two sides of the bridge f are C and V(G)\setminus C, and by S5 they have equal order, so |C|=|V(G)|-|C|, hence |C|=|A| because |V(G)|=2|A| by S5 applied to e. This contradicts |C|<|A|. Therefore e is the unique bridge of G."

2) S4C parenthetical — DELETE the unused, poorly phrased parenthetical. Current sentence to clean:
"Thus G* is a cubic CE of order 2|A| and size 2|E(A)|+1. (This construction does not require F-axioms, and it does not stay inside a merely bridge-addable class that is not cubic: the input sides are not 3-regular, but the output is.)"
Keep the stub-joining construction itself. Do not reopen S4C's logic.

3) S8F parenthetical — DELETE or correct the unused misleading "pitfall" remark. T-023: adding edges cannot create a 2^k-cycle in a subgraph of a 2^k-cycle-free graph. The main line (2-core is an induced subgraph in F with δ≥3 and smaller order) is SOUND and must be kept. Current unused parenthetical:
"(The same conclusion holds if one starts from an arbitrary, not necessarily induced, subgraph of G[A] with minimum degree at least 3, and then passes to the induced subgraph on the same vertex set only after noting that one should not add edges: the 2-core route avoids that pitfall and stays inside F under the induced reading of hereditary.)"

4) Section 2 typo: "S10C" must become "S8C". The degree-cap argument is S8C. Current sentence:
"The 2-degeneracy of a cubic side is not argued by producing a smaller cubic CE; it uses the degree cap 3 together with connectedness of the side (S10C below)."

5) Unstated conventions, and S6 in Model C. State explicitly:
- F is closed under isomorphism (so a disjoint copy of G[A] still lies in F);
- "hereditary" is used as closure under induced subgraphs (which also covers the stronger "all subgraphs" reading);
- G\setminus e is edge deletion (vertices kept);
- S6 is vacuous in Model C: the handshaking lemma already forces |E(A)|=(3|A|-1)/2, so equal order implies equal size and the comparison is empty; the written comparison remains valid but should be so noted. Current S6 applies the size comparison to "both models" without that note.

Write the repaired S4C (without the bad parenthetical), repaired S6 (with the Model C vacuity note), repaired S7 (correct definition order), repaired S8F (without the misleading pitfall), and the corrected Section 2 cross-reference, plus a short conventions paragraph. Then, in a dedicated "MAJOR caveats, unchanged" subsection, restate THM25-RECONSTRUCTION, THM25-SCOPE, and NOT-A-LOCKED-THEOREM, and say clearly that cleaning these MINOR defects does not convert the reconstruction into a VERIFIED_LEMMA or a locked theorem.

Do not modify the substance of S1–S9 except as required above. Do not apply Corollary 2.2 to Theorem 2.5. Do not swap S8C with S8F.

========================
OUTPUT FORMAT
========================

Return a markdown document with:

# T-032 candidate residuals (CANDIDATE_RESULT)

## Part A. After q=2, at least two neighbours
(formal statement, dependences, S-steps, self-tests, caveats)

## Part B. Theorem 2.5 MINOR write-up cleanup
(repaired wording + MAJOR caveats left standing)

End with a short "What this file does not do" list: no self-PASS, no lock, no encoding into T-020 / n=60 / T-011 / T-012, no transfer of Theorem 2.3 to cubic/bipartite-restricted minimal CEs, originals T-016 and T-018 left in place.
