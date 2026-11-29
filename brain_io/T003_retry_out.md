# Draft: candidate necessary conditions for minimal CEs (T-003-RETRY)

## 0. Definitions

A **CE** is a finite simple undirected graph with minimum degree at least \(3\) and no simple cycle of length \(2^k\) for any integer \(k\ge2\). **V-minimal** means minimum order among all CEs. **E-minimal** means minimum size *among the V-minimal CEs* (lexicographic order, then size), not minimum size over all CEs. Write \(V_3=\{v:d(v)=3\}\) and \(V_{\ge4}=\{v:d(v)\ge4\}\). For Track A, “lossless” means reconstructing the graph up to isomorphism, not merely preserving a pruning statistic.

## Candidates

### C1. High-degree vertices are independent

- **Formal statement:** For every E-minimal CE \(G\), \(V_3\ne\varnothing\) and \(\forall xy\in E(G)\), \(\{x,y\}\cap V_3\ne\varnothing\).
- **Models:** E-minimal.
- **Claim level:** CANDIDATE_LEMMA.
- **Provenance:** POSSIBLY ALREADY KNOWN — LOCKED, Markström, *Congr. Numer.* 171 (2004), §4.
- **S1.** Deleting an edge with two endpoints of degree at least \(4\) preserves minimum degree at least \(3\) and creates no cycles. **S2.** This contradicts same-order size minimality. Since \(G\) has an edge, at least one endpoint is cubic.
- **Boundary self-test:** Add a chord to the rim of a wheel with a five-vertex rim. Both chord endpoints have degree \(4\); the candidate predicts deletion is admissible for the degree constraint. **Consistent:** deleting it restores the wheel.
- **Track A encoding:** Lossless: store \(G[V_3]\) and one neighbor set in \(V_3\) per high-degree vertex, retaining multiplicities.
- **Trap:** Independence excludes regular degrees above \(3\) in this model, not irregular CEs.

### C2. The only cutvertex case has two equal-order blocks

- **Formal statement:** Every V-minimal CE is biconnected or has exactly two blocks \(B_1,B_2\), both biconnected, with \(V(B_1)\cap V(B_2)=\{x\}\), \(|V(B_1)|=|V(B_2)|\), and \(d_{B_1}(x)=d_{B_2}(x)=2\). In particular, it has no bridge.
- **Models:** Both; uses only V-minimality.
- **Claim level:** CANDIDATE_LEMMA.
- **Provenance:** POSSIBLY ALREADY KNOWN — Ducoffe–Dumitru, arXiv:2609.28594 (**PREPRINT**), for the two-block alternative; the order and degree refinements are sketched below.
- **S1.** A disconnected CE has a smaller CE component. **S2.** In the connected multi-block case, a leaf block cannot be a bridge: its non-cut endpoint would have degree \(1\). Each leaf block has just one attachment vertex, and all its other vertices retain their full degrees there. The attachment has block degree \(2\): biconnectivity gives at least \(2\), and degree at least \(3\) would make the leaf block a smaller CE. **S3.** Take two copies of a smallest leaf block \(B\) and identify their attachments. The identified vertex has degree \(4\), and every simple cycle stays within one copy. This gives a CE on \(2|V(B)|-1\) vertices. **S4.** The block-tree identity \(n=1+\sum_D(|V(D)|-1)\) and the existence of two leaf blocks give \(n\ge 2|V(B)|-1\). Equality is forced by S3 and V-minimality; it requires exactly two blocks of equal order.
- **Boundary self-test:** Subdivide one edge in each of two copies of \(K_4\), then join the subdivision vertices by a bridge. The pruning predicts a reduction from \(10\) to \(9\) vertices by identifying the subdivision vertices instead. **Consistent:** minimum degree stays at least \(3\), and the simple-cycle lengths are unchanged.
- **Track A encoding:** Lossless: one unrooted block or an unordered pair of rooted blocks, identifying the roots. Test forbidden lengths blockwise.
- **Trap:** Rule out bridges via the block-tree count, not by assuming that deleting a bridge preserves minimum degree. No vertex-splitting.

### C3. Local Moore budget with a triangle correction

- **Formal statement:** For every CE \(G\) and \(v\in V(G)\), with \(t(v)\) the number of triangles through \(v\),
  \[
  n\ge 1+d(v)+\sum_{u\in N(v)}(d(u)-1)-2t(v).
  \]
  Also, for every integer \(r\ge1\) with \(2r<g(G)\), \(n\ge1+d(v)(2^r-1)\).
- **Models:** Both; no minimality needed.
- **Claim level:** CANDIDATE_LEMMA.
- **Provenance:** POSSIBLY ALREADY KNOWN — standard Moore counting; cf. Alon–Hoory–Linial, *Graphs Combin.* 18 (2002), 53–57.
- **S1.** Two distinct length-two paths from \(v\) cannot have the same endpoint, since that creates a \(4\)-cycle. **S2.** The edges inside \(N(v)\) form a matching: two meeting edges there would create a \(4\)-cycle through \(v\). Hence exactly \(2t(v)\) length-two endpoints are already in \(N(v)\). **S3.** If \(2r<g(G)\), nonbacktracking walks from \(v\) of length at most \(r\) are simple and have distinct endpoints; a repetition or two different paths to one endpoint would give a cycle of length at most \(2r\). After the first step there are at least two choices per step.
- **Boundary self-test:** The Petersen graph has \(g=5\) and \(d(v)=3\); both bounds predict \(n\ge10\). **Consistent:** equality holds for this counting test.
- **Track A encoding:** Not lossless alone; use as a pruning bound on the degree, triangle, or girth data.
- **Trap:** Do not assume triangle-freeness or cubicity. This count does not test for \(8\)-cycles.

### C4. Cubic majority with a constraint at equality

- **Formal statement:** Every E-minimal CE has \(|V_3|\ge 2n/3\). If equality holds, \(G[V_3]\) is a perfect matching, all high-degree vertices have degree \(4\), and the endpoints of each matching edge have exactly one common high-degree neighbor.
- **Models:** E-minimal.
- **Claim level:** CANDIDATE_LEMMA.
- **Provenance:** POSSIBLY ALREADY KNOWN — Carr, arXiv:2605.22844 (**PREPRINT**), for domination; Ducoffe–Dumitru, arXiv:2609.28594 (**PREPRINT**), reports a stronger strict bound, not used here.
- **S1.** Every vertex has a cubic neighbor; otherwise deleting it produces a smaller CE. **S2.** By C1, counting cross edges gives \(4|V_{\ge4}|\le 2|V_3|\). Equality saturates both degree bounds, giving the matching and degree-\(4\) assertions. **S3.** Deleting a matched pair would preserve minimum degree unless some high-degree vertex loses both endpoints. Two common neighbors would give a \(4\)-cycle.
- **Boundary self-test:** Add a perfect matching on the four-vertex side of \(K_{2,4}\). The ratio is \(2/3\), but each matched pair has two common high-degree neighbors. **Consistent:** the graph fails the equality filter and contains a \(4\)-cycle.
- **Track A encoding:** The ratio alone is not lossless; C1’s encoding is lossless and supports the matching and common-neighbor tests.
- **Trap:** Do not turn the weak inequality into a strict one by citing a preprint claim.

## Summary table

| id | one-line statement | model | claim level | provenance | Track A lossless? | main caveat |
|---|---|---|---|---|---|---|
| C1 | Every edge meets \(V_3\) | E-minimal | CANDIDATE_LEMMA | Markström, LOCKED | Yes | Needs size tie-break |
| C2 | Biconnected or two equal-order rooted blocks | Both | CANDIDATE_LEMMA | Ducoffe–Dumitru, PREPRINT overlap | Yes | Root identification, not splitting |
| C3 | Triangle-corrected count and girth budget | Both | CANDIDATE_LEMMA | Standard Moore counting | No | Not an \(8\)-cycle test |
| C4 | Cubic fraction at least \(2/3\), with equality constraints | E-minimal | CANDIDATE_LEMMA | Carr; Ducoffe–Dumitru, PREPRINT | Via C1 | Strictness not claimed |

## Next for ORCH/REFEREE/VERIFIER

Audit the root identification in C2 and pair deletion in C4. Check that Track A retains every nonisomorphic rooted block pair and runs the full forbidden-cycle test. No self-PASS.