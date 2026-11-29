# Draft: candidate necessary conditions for minimal counterexamples (T-003-RETRY)

**Claim level of this artifact: `CANDIDATE_RESULT` (maximum allowed). Nothing below is a theorem or a VERIFIED_LEMMA.**
**Source:** external-brain draft, `gpt-6.2-sol`, `reasoning_effort=high`, streamed, task `T-003-RETRY`. Raw output: `brain_io/T003_retry_out.md`.
**THEORIST role:** first-pass check, literature filter, and light clarification. External-brain text is not fact. No self-PASS.

**Editorial conventions.** “THEORIST note” marks local checks or provenance flags added after the brain draft. S-steps themselves are the brain’s sketch, lightly clarified where a wording was misleading; mathematical responsibility remains with the sketch and must go to REFEREE.

## 0. Definitions

A **counterexample (CE)** is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^k\) for any integer \(k\ge 2\).

- **V-minimal:** a CE of minimum order \(|V|\).
- **E-minimal:** a V-minimal CE of minimum size \(|E|\) (lexicographic: first minimize order, then size). This is *not* “minimum size among all CEs, regardless of order.”
- \(V_3=\{v:d(v)=3\}\) and \(V_{\ge 4}=\{v:d(v)\ge 4\}\).

**Lossless (Track A), corrected.** A constraint is **lossless** if every CE of the stated minimality model still satisfies it, so encoding it cannot exclude a genuine CE. Whether an encoding can reconstruct graphs up to isomorphism is a separate completeness property of the generator; the raw brain draft used “lossless” for the latter, which is too strong and is not used below.

---

## Candidate C1. High-degree vertices are independent

- **Formal statement.** For every E-minimal CE \(G\), \(V_3\neq\varnothing\) and every edge of \(G\) has at least one end in \(V_3\). Equivalently, \(V_{\ge 4}\) is an independent set and is not the whole vertex set.
- **Models:** E-minimal (uses the size tie-break at fixed order).
- **Claim level:** `CANDIDATE_LEMMA`.
- **Provenance:** POSSIBLY ALREADY KNOWN — LOCKED from primary text: Markström, *Congr. Numer.* 171 (2004), §4. Do not claim originality.

**S-sketch.**

- **S1.** Let \(e=xy\) be an edge with \(d(x),d(y)\ge 4\). The graph \(G-e\) still has minimum degree at least 3. Deleting an edge creates no new cycle, so \(G-e\) has no \(2^k\)-cycle either, and is a CE of the same order and smaller size.
- **S2.** This contradicts E-minimality. Hence no such edge exists: \(V_{\ge 4}\) is independent. A graph with \(\delta\ge 3\) has edges, so some end is in \(V_3\), hence \(V_3\neq\varnothing\). In particular, a *regular* E-minimal CE must be cubic; this does **not** force a non-regular CE to be made cubic.

**Boundary self-tests.**

1. (brain) Add a rim chord to the 5-wheel (hub plus \(C_5\)). Both chord ends have degree 4, so the degree constraint alone permits deleting the chord; deletion restores the wheel. **Limitation:** the wheel already contains 4-cycles, so this tests only the degree side of S1, not the CE property.
2. (THEORIST) \(K_5\) has \(\delta=4\) and adjacent vertices of degree \(\ge 4\), so C1 fails in a non-minimal, mixed/high-degree graph. This is consistent with restricting C1 to E-minimal CEs. \(K_5\) is not a CE (it has 4-cycles).

**Track A encodability.** Lossless as a constraint, on the E-minimal model only. Encoding: \(V_{\ge 4}\) is an independent set (equivalently, every edge meets \(V_3\)). A complete generator may store \(G[V_3]\) together with the \(V_3\)-neighbourhood of each high-degree vertex. Caveat: do not impose 3-regularity.

**Trap.** Independence plus E-minimality rules out regular degree \(\ge 4\), not the existence of vertices of degree \(\ge 4\).

---

## Candidate C2. Biconnected, or exactly two equal-order blocks with attachment degree 2

- **Formal statement.** Every V-minimal CE is 2-connected, or else has exactly two blocks \(B_1,B_2\), both 2-connected, with \(V(B_1)\cap V(B_2)=\{x\}\), \(|V(B_1)|=|V(B_2)|\), and \(d_{B_i}(x)=2\) for \(i=1,2\). In particular, it has no bridge.
- **Models:** both, but the argument uses only V-minimality (and therefore also applies to E-minimal CEs as defined above).
- **Claim level:** `CANDIDATE_LEMMA` for the dichotomy “2-connected or a 1-clique-sum of two 2-connected graphs”; the equal-order and \(d_{B_i}(x)=2\) refinements are `HYPOTHESIS` until line-checked against the preprint and by REFEREE.
- **Provenance:** POSSIBLY ALREADY KNOWN — Ducoffe–Dumitru, arXiv:2609.28594 (**PREPRINT**), for the 1-clique-sum / two-block alternative. The order and attachment-degree refinements are in the brain sketch; they may also already be in that preprint. Do not claim originality. This is not a locked lemma.

**S-sketch.**

- **S1.** If a CE is disconnected, every component has \(\delta\ge 3\). Since the graph has no \(2^k\)-cycle, neither does any component, so a component is a strictly smaller CE, contradicting V-minimality. Thus a V-minimal CE is connected.
- **S2.** Consider a connected graph that is not 2-connected. A *leaf* block cannot be a bridge: the unique non-cut end would have degree 1, contradicting \(\delta\ge 3\). (THEORIST note: this does *not* by itself forbid a non-leaf / internal bridge in a \(\delta\ge 3\) graph, e.g. two copies of \(K_4\) joined by an edge. The “no bridge” conclusion is postponed to S4.) Each leaf block \(B\) has a unique attachment vertex \(x\), and every \(v\in V(B)\setminus\{x\}\) satisfies \(d_B(v)=d_G(v)\ge 3\). The block \(B\) (if it has at least three vertices) is 2-connected, so \(d_B(x)\ge 2\). If \(d_B(x)\ge 3\), then \(B\) itself has \(\delta\ge 3\) and, being a subgraph, has no \(2^k\)-cycle, so \(B\) is a smaller CE, contradiction. Hence \(d_B(x)=2\).
- **S3.** Let \(B\) be a smallest leaf block. Form a new graph from two copies of \(B\) by identifying the two attachment vertices. The identified vertex has degree \(2+2=4\), every other vertex keeps degree at least 3, and every simple cycle lies entirely in one copy (the copies meet at a single vertex). The result is a CE on \(2|V(B)|-1\) vertices.
- **S4.** The block-sum identity is \(n=1+\sum_D(|V(D)|-1)\). At least two leaf blocks exist, each of order at least \(|V(B)|\), so \(n\ge 2|V(B)|-1\). V-minimality plus S3 forces equality. Equality holds only for exactly two blocks, of equal order. An internal bridge would be an extra block and would make the inequality strict, so there is no bridge.

**Boundary self-tests.**

1. (brain) Subdivide one edge in each of two copies of \(K_4\), then join the two subdivision vertices by a bridge (\(n=10\)). S3 predicts a reduction to \(n=9\) by identifying those vertices instead; \(\delta\) stays at least 3 and simple-cycle lengths are unchanged. **Limitation:** each block contains 3-cycles and 4-cycles, so this tests the reduction, not a CE.
2. (THEORIST) Two copies of \(K_4\) sharing a single vertex: two blocks, \(d_B(x)=3\), \(n=7\). S2 predicts each block would itself be a smaller \(\delta\ge 3\) graph. Consistent with forbidding \(d_B(x)\ge 3\). Again the blocks are not CEs (they contain 4-cycles).

**Track A encodability.** The 2-connected-or-two-blocks constraint is lossless on the V-minimal model *if* the statement holds. Encoding: either a 2-connected graph, or an unordered pair of 2-connected rooted blocks of equal order with root degree 2, identifying the roots. Forbidden \(2^k\)-cycle checks may be run blockwise (simple cycles cannot use both blocks). Caveat: identification of roots is not vertex-splitting; do not invent a 3-regular reduction here.

**Trap.** Do not assume 2-connectivity a priori. Do not rule out bridges by claiming that deletion of a bridge preserves \(\delta\ge 3\) (it need not fail, and it is not the argument used in S4).

---

## Candidate C3. Triangle-corrected radius-2 count, and a degree-3 Moore budget

- **Formal statement.** For every CE \(G\) (no minimality required) and every \(v\in V(G)\), writing \(t(v)\) for the number of triangles through \(v\),
  \[
  n\ge 1+d(v)+\sum_{u\in N(v)}(d(u)-1)-2t(v).
  \]
  Moreover, for every integer \(r\ge 1\) with \(2r<g(G)\), one has \(n\ge 1+d(v)(2^r-1)\).
- **Models:** both; the statements are for every CE.
- **Claim level:** `CANDIDATE_LEMMA`.
- **Provenance:** POSSIBLY ALREADY KNOWN — standard Moore / neighbourhood counting. The brain cites Alon–Hoory–Linial, *Graphs Combin.* 18 (2002), 53–57. Not an original structural lemma of this project.

**S-sketch.**

- **S1.** Two distinct length-2 paths from \(v\) to the same vertex would form a 4-cycle, which a CE cannot have.
- **S2.** The edges of \(G[N(v)]\) form a matching: two edges of \(N(v)\) that share a vertex would, with \(v\), form a 4-cycle. Thus exactly \(2t(v)\) of the stubs \(\sum_{u\in N(v)}(d(u)-1)\) land back inside \(N(v)\). The remaining stubs go to pairwise distinct vertices outside \(\{v\}\cup N(v)\) (a repeated target would again be a 4-cycle). This gives the first inequality.
- **S3.** If \(2r<g(G)\), non-backtracking walks from \(v\) of length at most \(r\) are simple and have distinct endpoints. Because \(\delta\ge 3\), after the first step there are at least two forward choices, which yields the factor-\(2\) Moore bound.

**Boundary self-tests.**

1. (brain) Petersen graph: \(g=5\), \(d(v)=3\), \(t(v)=0\). Both bounds give \(n\ge 10\), and equality holds. Petersen is *not* a CE (it has an 8-cycle); the test only checks the counting at girth 5. The bound does not detect 8-cycles.
2. (THEORIST) \(C_5\) is \(C_4\)-free with \(g=5\) and \(n=5\). The first inequality holds with equality (\(d=2\), \(t=0\): \(n\ge 1+2+1+1=5\)). The factor-\(2\) Moore bound for \(r=2\) would claim \(n\ge 7\), but \(C_5\) has \(\delta=2\), so S3’s “at least two forward choices” does not apply. Consistent with needing \(\delta\ge 3\) for the second inequality.

**Track A encodability.** Not a lossless structural constraint by itself; use as a pruning inequality on degrees, triangles, and girth. It does not encode absence of \(C_8\) or \(C_{16}\).

**Trap.** Do not assume triangle-freeness or cubicity. Do not treat a tight Moore bound as a proof that a \(2^k\)-cycle exists.

---

## Candidate C4. Cubic fraction at least \(2/3\), with an equality case

- **Formal statement.** Every E-minimal CE has \(|V_3|\ge 2n/3\). If equality holds, then \(G[V_3]\) is a perfect matching, every vertex of \(V_{\ge 4}\) has degree exactly 4, and the two ends of each matching edge have exactly one common neighbour in \(V_{\ge 4}\).
- **Models:** E-minimal (S1 uses V-minimality; S2 uses C1, hence the size tie-break).
- **Claim level:** `CANDIDATE_LEMMA` for the weak bound \(|V_3|\ge 2n/3\) *contingent on S1*; the equality-case list is `HYPOTHESIS`.
- **Provenance:** related to, but not identical with, the preprints. Carr, arXiv:2605.22844 (**PREPRINT**), gives domination of \(V_3\) and the weaker counting bound \(|V_3|\ge 4n/7\). Ducoffe–Dumitru, arXiv:2609.28594 (**PREPRINT**), claims the *strict* inequality \(|V_3|/n>2/3\); this draft does **not** adopt the strict form. THEORIST note: the \(2/3\) weak bound in this sketch uses a stronger “every vertex, including those in \(V_3\), has a neighbour in \(V_3\)” (total domination by \(V_3\)), which is more than Carr’s “\(V_3\) is a dominating set.” Do not claim originality, and do not promote the preprint’s strict inequality.

**S-sketch.**

- **S1.** Every vertex has a neighbour in \(V_3\). Otherwise, deleting that vertex leaves all remaining degrees at least 3 (its neighbours had degree at least 4) and creates no cycle, yielding a smaller-order CE, contrary to V-minimality. In particular \(V_3\) is a total dominating set, so every vertex of \(V_3\) has a neighbour in \(V_3\).
- **S2.** By C1, all edges incident to \(V_{\ge 4}\) go to \(V_3\), hence the cut size is at least \(4|V_{\ge 4}|\). By S1 each vertex of \(V_3\) sends at most two edges to \(V_{\ge 4}\), so the cut is at most \(2|V_3|\). Therefore \(4|V_{\ge 4}|\le 2|V_3|\), i.e. \(|V_3|\ge 2n/3\). Equality saturates both estimates: every high-degree vertex has degree 4, and \(G[V_3]\) is 1-regular, hence a perfect matching on \(V_3\).
- **S3.** Deleting the two ends of a matching edge of \(G[V_3]\) preserves minimum degree at least 3 unless some degree-4 vertex is adjacent to both ends. V-minimality therefore forces at least one common high-degree neighbour. Two common high-degree neighbours would form a 4-cycle. Hence there is exactly one.

**Boundary self-tests.**

1. (brain) Add a perfect matching on the 4-side of \(K_{2,4}\). Then \(n=6\), \(|V_3|=4=2n/3\), but each matched pair has two common high-degree neighbours. The equality filter correctly rejects the graph, which also contains 4-cycles.
2. (THEORIST) Petersen is cubic, so \(|V_3|=n>2n/3\), and the equality case is vacuous. Consistent. Separately, if one used only Carr domination and not S1’s total domination, the same double counting would give only \(|V_3|\ge 4n/7\); REFEREE should check that S1 really applies to vertices already in \(V_3\).

**Track A encodability.** The inequality is a lossless pruning bound *if* the claim holds, but it is not by itself a complete encoding. C1’s incidence encoding can express the equality-case matching and “exactly one common neighbour” tests. Do not encode Ducoffe’s strict \(>2/3\) as a hard constraint until that preprint is independently passed.

**Trap.** Do not upgrade \(\ge 2n/3\) to a strict inequality by citing a preprint. Do not assume the graph is cubic in order to “simplify” the count.

---

## Summary table

| id | one-line statement | model | claim level | provenance | Track A lossless? | main caveat |
|---|---|---|---|---|---|---|
| C1 | Every edge meets \(V_3\); \(V_{\ge 4}\) is independent | E-minimal | CANDIDATE_LEMMA | Markström 2004, LOCKED | Yes, as a constraint | Needs the size tie-break; not a 3-regularity theorem |
| C2 | 2-connected, or two equal-order blocks with \(d_B(x)=2\) | V-minimal (hence both) | CANDIDATE_LEMMA / refinements HYPOTHESIS | Ducoffe–Dumitru, PREPRINT overlap | Yes, *if* the statement holds | Equal-order and attachment degree need audit; no illicit splitting |
| C3 | Triangle-corrected radius-2 count; factor-2 Moore bound | every CE | CANDIDATE_LEMMA | Standard Moore counting | No (pruning only) | Does not detect 8-cycles; Moore factor 2 needs \(\delta\ge 3\) |
| C4 | \(\lvert V_3\rvert\ge 2n/3\), with an equality case | E-minimal | CANDIDATE_LEMMA (bound) / HYPOTHESIS (equality) | Related to Carr and Ducoffe–Dumitru, PREPRINT; not Carr’s \(4/7\) | Bound yes, if S1 holds | Uses total domination of \(V_3\); do not encode the strict preprint bound |

## Literature filter (THEORIST)

- **C1** should be treated as a recap of a locked classical lemma, pending a clean REFEREE line-check, not as a new result.
- **C2** overlaps a 2026 preprint; only the refinements might be additive, and even those may already be in the paper. Not locked.
- **C3** is standard counting. Useful for Track A pruning; not a research contribution.
- **C4** must not be listed as “Carr’s theorem” or as “Ducoffe’s \(>2/3\).” It is a weak \(2/3\) bound from a stronger domination claim in the sketch. 2026 computational order bounds (general \(n\le 40\), etc.) were not used and remain PREPRINT_CLAIM.
- Withdrawn 2026 full-proof claims were not used.

## First-pass issues for REFEREE / VERIFIER

1. C2: confirm that internal bridges are excluded only by the S3–S4 order comparison, and that identifying attachments does not create a new simple \(2^k\)-cycle (this is standard for a 1-clique-sum, but should be written as a quantified statement).
2. C4 S1: confirm total domination of \(V_3\) (every cubic vertex has a cubic neighbour) from V-minimality; this is the step that upgrades \(4/7\) to \(2/3\).
3. C4 S3: confirm that \(G\) minus a matched cubic pair cannot fail to be a CE for any reason other than a degree drop (the sketch uses that no new cycle appears, which is correct for a subgraph).
4. Self-tests above are mostly *non-CE* graphs; they check local consistency of reductions. VERIFIER should try small mixed-degree and bridged graphs with \(\delta\ge 3\), and must not treat Petersen / \(K_4\) / wheels as CEs (Petersen has an 8-cycle; \(K_4\) and wheels have 4-cycles).
5. No finite-n computational bound in this draft is to be read as a general proof.

## Next for ORCH / REFEREE / VERIFIER

Submit C1–C4 for independent REFEREE line-check and for VERIFIER small-graph spot checks. Track A may *prepare* encodings for C1 and the C3 inequalities, but should not hard-wire C2 refinements, C4 equality, or Ducoffe’s strict \(>2/3\), until a PASS. **No self-PASS.**
