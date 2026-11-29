# T-024 line-check of T-021 planar minimal-CE candidate conditions PC1–PC4

- **Task:** T-024
- **Target:** `proofs/R06_THEO_T-021_planar_minimal_ce_constraints.md`
- **SHA-256 (verified):** `bfccf5a671cdb1ff6b92892a6952733dccb3f6ce6a6eb7d77ed7ec856aee14e6`
- **Claim level:** `CANDIDATE_RESULT` (unchanged; not locked, not written to `verified_results`)
- **Verdict:** `GAP_REPAIRABLE`
- **Brain called:** no (local review only; no opus, no gpt-6.2-sol)
- **Self-tests:** rerun, `ALL_ASSERTIONS_PASSED`, exit 0, NetworkX 3.7. Consistency only; not a lemma `PASS`.
- **Date:** 2026-11-29 06:40:34 CST

## 1. Verdict

The package is honestly labelled and the Model P / Model CP split, the refusal to drop 3-connectivity from Heckman–Krakovski, the refusal to apply Corollary 2.2 to Model CP, and the citation of Dowden’s Theorem 2 are all in the right place. The review does **not** pass, because the written justification of PC1 S2 in the bridge case does not close.

That gap is repairable by a short classical dichotomy (recorded below). The conclusion of PC1 — that there is no finite simple plane graph with \(\delta\ge 3\) and girth at least 6, and therefore every planar CE has girth 3 or 5 and is not bipartite — is a standard Euler fact and is expected to survive the repair. Until the write-up is repaired, PC1 must not be treated as a team-closed candidate lemma.

PC2.1–PC2.3, PC3.P, the packaging of PC3.CP as a `HYPOTHESIS`, and the *application* of Dowden’s bound to planar CEs may stand as candidates, with the caveats below. None of them is a locked theorem. None of them may be encoded into the running cubic-bipartite \(n=60\) job, and this review does not authorise \(n=62\), a second \(n=60\), or any change to T-011 or T-012.

## 2. Sources consulted

- The T-021 draft, hash as above; THEORIST receipt `inbox/ORCH_T-021_receipt.json`.
- `literature_registry.json` (no entry for Dowden, arXiv:1512.04385, or DOI 10.1002/jgt.21991). Heckman–Krakovski 2013, E-JC 20(2) #P7, remains `LOCKED_FROM_PRIMARY_METADATA`. `aixiv.261126.000002` remains `UNVERIFIED_AI_CLAIM` and was not used.
- Dowden, arXiv:1512.04385v1, “Extremal C4-free/C5-free planar graphs”, Theorem 2 and its proof (PDF fetched for this review to `/tmp/dowden/1512.04385.pdf`, not added to `papers/`). The T-001 registry has no local copy.
- Bibliographic confirmation, Crossref, not the Wiley PDF: Chris Dowden, *Journal of Graph Theory* **83** (2016), no. 3, 213–230, DOI [10.1002/jgt.21991](https://doi.org/10.1002/jgt.21991); published-print November 2016, published-online 21 September 2015. The citation “JGT 2016” is correct. This review did not read the journal PDF, so it does not certify that the journal uses the same theorem number.
- Prior residuals for C1/C2 and Theorem 2.5 were used only as claimed status (`PASS_WITH_CAVEATS` / `ACCEPT_WITH_CAVEATS`), not re-opened and not rubber-stamped into a lock.

No external-brain call was made. Every step could be checked against these written sources.

## 3. Step-by-step audit

### PC1 S1. Connected Euler setting — SOUND with a MINOR omission

The statement is for every finite simple plane graph, not only the connected ones. A component of a disconnected graph with \(\delta\ge 3\) and girth at least 6 would again be such a graph, so the connected case suffices. This should be said in one sentence. A planar CE is connected in both models, so S4 is unaffected.

### PC1 S2. Every facial walk has length at least 6 — GAP in the bridge case

The cycle case is SOUND. The case of a closed facial walk that repeats a vertex but repeats no edge is SOUND: the image contains a cycle, so the length is at least the girth.

The third case is the assigned focus and does not close. The draft says that if a facial walk uses a bridge \(e=uv\), then after arriving at \(u\) along \(e\) the walk leaves along a residual edge \(ua\) and later returns along a residual edge \(ub\), that a cycle \(u{-}a{\leadsto}b{-}u\) in the side of \(u\) has length \(\mathrm{dist}(a,b)+2\ge g\ge 6\), and hence that the facial length is at least \(2+4+4=10\). A parenthetical adds that if a side failed to supply such a path, the side would be a tree with at most one degree-\({<}3\) vertex at the attachment, which is impossible.

That construction assumes a \(u\)-avoiding path from \(a\) to \(b\). This can fail when \(u\) is a cut-vertex of its side of the bridge. A concrete counterexample to the *written step* (not to the theorem) is the plane graph formed by three copies of \(K_4\) sharing a single vertex \(u\), together with a fourth \(K_4\) attached to \(u\) by a bridge. The graph is simple, planar, and has \(\delta=3\). The two residual edges adjacent to the bridge in the rotation at \(u\) may belong to two different blocks, so there is no path \(a{-}b\) in \(G-u\) and no cycle \(u{-}a{\leadsto}b{-}u\). The parenthetical only rules out an acyclic side; it does not cover a side that is a 1-clique-sum of several cyclic blocks at \(u\). The length arithmetic also slips between \(2+\mathrm{len}(a{\leadsto}b)+\mathrm{len}(c{\leadsto}d)\) and \(2+1+1+\mathrm{dist}+\mathrm{dist}\) and then \(2+4+4\); that slip would be conservative if \(\mathrm{dist}(a,b)\) were always defined, but it is not.

The dichotomy of cases (cycle / repeat a vertex but not an edge / use a bridge) is otherwise a complete split, since a non-bridge edge appears in two facial walks and is not repeated in one walk.

**Required repair of S2.** Replace the path-and-cycle construction by the following, which covers bridges, several bridges, and cut-vertices at a bridge end:

1. If the image of a facial walk contains a cycle, the walk traverses at least the edges of that cycle, so its length is at least the girth, hence at least 6.
2. If the image \(T\) is acyclic, then \(T\) is a tree. A tree embedded in the plane has a single face, because its complement is connected. Any additional edge of \(G\) would be drawn in that unique complementary region and would split the face, and would therefore appear on a facial walk. Thus \(G=T\). A tree on at least two vertices has a vertex of degree 1, contradicting \(\delta\ge 3\).

With that repair, \(2m\ge 6f\) holds, and S3–S4 go through as written.

### PC1 S3. Euler contradiction — SOUND

From \(2m\ge 6f\) and \(f=m-n+2\) one gets \(m\le\tfrac{3}{2}n-3\), which contradicts \(2m\ge 3n\). This is the classical counting.

### PC1 S4. Girth 3 or 5, not bipartite — SOUND, as a consequence, once S2 is repaired

A CE is \(C_4\)-free, so the girth is not 4. With S2–S3, it is not at least 6. A connected graph with \(\delta\ge 3\) has a cycle, so the girth is 3 or 5, hence odd, and the graph is not bipartite. This is for every planar CE, not only a minimal one. The draft correctly does not replace “girth 3 or 5” by “has a 5-face”, and does not claim that every planar girth-5 graph satisfies the conjecture.

Until S2 is repaired, PC1 as written stays open as a team write-up, even though the conclusion is classical.

### PC2 S1–S2. Transfer of C1 and C2 to Model P — SOUND, contingent

Edge deletion preserves planarity, minimum degree at least 3, and the absence of \(2^k\)-cycles. A 1-clique-sum of two planar blocks, obtained by identifying the two attachment vertices, is planar, and every simple cycle lies in one copy. The Model P competitor therefore stays in class. The transfers remain `CANDIDATE_LEMMA`, contingent on C1/C2 remaining `PASS_WITH_CAVEATS`. They are not a new derivation and not a promotion of C1 or C2. The equal-order and attachment-degree refinements of C2 inherit the same claim-level split already recorded in T-003.

### PC2 S3. Refusal for Model CP — SOUND

C1 is vacuous on a cubic graph. The C2 copying graph has attachment degree \(2+2=4\), so it leaves the cubic class. Likewise \(G-e\) and \(G/e\) are not cubic. No transfer of C1, C2, Lemma 2.1, or Corollary 2.2 to Model CP is claimed.

### PC2 optional contraction remark — FALSE as stated, unused below

The parenthetical claims that, in a \(C_4\)-free graph with \(\delta\ge 3\), the simple contraction \(G/e\) still has \(\delta\ge 3\), because the two ends of an edge have at most one common neighbour. The neighbour-count is right, but the degree conclusion is not: if \(e\) lies in a triangle, the unique common neighbour \(z\) may have \(\deg_G(z)=3\), and suppressing the resulting double edge drops \(\deg(z)\) to 2. This is why Ducoffe’s Lemma 2.1 contracts only when \(e\) is not in a triangle. The remark is declared optional and is not used in PC2.1–PC2.3 or in PC3. It must not be used later to transfer Lemma 2.1 or Corollary 2.2 to Model P.

### PC3 S1. Heckman–Krakovski packaging — SOUND at the declared strength

A 3-connected cubic planar graph has a cycle of length \(2^m\) for some \(2\le m\le 7\), by Heckman–Krakovski as `LOCKED_FROM_PRIMARY_METADATA`. The 3-connectivity hypothesis is kept. The unverified aiXiv claim is not used, and the discharging proof is not re-run. Hence a cubic planar CE is not 3-connected.

### PC3 S2. Model P, no two-block alternative — SOUND, contingent on PC2.2

A cubic Model P CE, by the transfer of C2, is either 2-connected or a 1-clique-sum of two blocks with attachment degrees 2 and 2. In the latter case the cut-vertex would have degree 4, which is impossible. Combined with S1, the graph is 2-connected and not 3-connected, hence has a 2-vertex-cut. The parenthetical \(\kappa=\kappa'\) for cubic graphs is recorded as a standard fact and is not needed for this vertex-cut conclusion.

Do not apply PC3.P to Model CP.

### PC3 S3–S4. Model CP as a `HYPOTHESIS` transfer of Theorem 2.5 Model C — SOUND as packaging

C2 and Corollary 2.2 are not applied. If \(e=uv\) is a bridge of a cubic planar graph, each side is 3-regular except at one degree-2 endpoint, and is planar. Two copies may be drawn with that endpoint on the outer face (every vertex is incident to a face, which may be chosen as the unbounded face) and joined by a new edge in the outer face. The result is cubic and planar. The new edge is a bridge, so it lies on no cycle; the result is a CE if the side was \(2^k\)-cycle-free. This is the Model C copying construction, and it stays in Model CP. The 2-degeneracy of a cubic side is T-018 S8C, which does not use planarity and does not use a smaller cubic CE.

The published conclusions of Theorem 2.5 are therefore available as a *candidate transfer*, at claim level `HYPOTHESIS`, because Theorem 2.5 itself remains `ACCEPT_WITH_CAVEATS`. In the 2-edge-connected alternative, a 3-edge-connected cubic graph would be 3-connected (standard \(\kappa=\kappa'\), not re-proved here) and would contradict S1, so that alternative still has a 2-vertex-cut. The unique-bridge alternative is not ruled out in Model CP, correctly, because Corollary 2.2 does not transfer. That alternative must not be applied to Model P, where C2 already excludes bridges.

No 2-cut reduction proving the cubic planar case is written or approved.

### PC4 S1–S3. Dowden’s Theorem 2, as a citation — SOUND as an application, not a new theorem

arXiv:1512.04385v1, Theorem 2, states \(\mathrm{ex}_{\mathcal{P}}(n,C_4)\le \tfrac{15}{7}(n-2)\) for all \(n\ge 4\). The published proof is the Euler sketch in the draft: a connected \(C_4\)-free plane graph on \(n\ge 4\) vertices has no face of size at most 2 and no 4-face; \(2m=3f_3+\sum_{i\ge 5} i f_i\ge 5f-2f_3\); no edge lies in two triangular faces unless \(G=C_3\), which is forbidden by \(n\ge 4\), so \(m\ge 3f_3\); hence \(f\le 8m/15\); Euler’s formula \(n-2=m-f\) yields the bound. The draft’s S1–S3 follow that proof and do not claim discovery.

The application to a planar CE is legitimate: a CE is \(C_4\)-free, and is connected in both models, with \(n\ge 4\). Minimality is not used. The claim level `CANDIDATE_LEMMA` for the *application*, with the numerical bound attributed to Dowden and with the registry absence disclosed, is the correct strength. This is not a T-001 lock.

### PC4 S4. Excess form — SOUND as an equivalent rewrite

The identity \(2m=3n+\sum_v(\deg(v)-3)\) rearranges to \(\sum_v(\deg(v)-3)=2m-3n\le 30(n-2)/7-3n=(9n-60)/7\). This equivalent form is not a numbered theorem in the arXiv text, but the algebra is correct.

### PC4 cubic vacuity — SOUND in substance, MINOR overclaim in wording

The comparison \(m=\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\) holds if and only if \(n\ge 8\). It fails for \(n=4\) and \(n=6\). The draft’s phrase “for all finite \(n\)” is therefore false as a numerical statement. It is true for every cubic graph on at least eight vertices, and hence for every cubic CE. The constraint is still vacuous on cubic instances in the relevant range, and remains useful only in Model P when vertices of degree at least 4 are allowed. Tightness constructions and the congruence \(n\equiv 30\pmod{70}\) were not line-checked, as declared.

## 4. Adversarial tests run

- Three \(K_4\)’s sharing a vertex, plus a fourth \(K_4\) joined by a bridge: a plane \(\delta=3\) graph in which the written PC1 S2 path \(a{\leadsto}b\) need not exist. This breaks the written step, not the Euler conclusion.
- The classical counting \(2m\ge 3n\) and \(2m\ge 6f\) on a connected plane graph: contradictory, as in S3.
- Two copies of \(K_4\) sharing a vertex: planar, \(\delta=3\), cut-vertex of degree 6; shows that a 1-clique-sum stays planar and cannot be cubic.
- Two copies of \(K_4\), each with one edge subdivided, joined by a bridge between the subdivision vertices: cubic, planar, unique bridge, sides of order 5; the stub-join stays in Model CP, and the graph has 4-cycles so it is not a CE.
- Optional contraction of an edge in a triangle of a \(\delta=3\) graph (for instance an edge of \(K_4\)): the opposite vertex of the triangle drops to degree 2 after suppressing the double edge. This refutes the optional PC2 parenthetical.
- Dowden primary text, Theorem 2, against S1–S3; Crossref bibliographic record against the “JGT 2016” citation.
- Numerical check of the cubic comparison: \(n=4,6\) fail; \(n\ge 8\) holds strictly.
- Dodecahedron: planar, \(C_4\)-free, \(n=20\), \(m=30\le 15\cdot 18/7\), and has \(C_8\) and \(C_{16}\). Icosahedron and \(K_4\) exceed the bound and have 4-cycles. The cube lies under the numerical bound despite having 4-cycles (the implication is one-way). Two triangles sharing an edge produce a 4-cycle through the two apices.
- Self-test rerun, including the atlas search for connected planar \(\delta\ge 3\) graphs of girth at least 6 on at most 7 vertices: empty. Consistency only; a finite atlas does not prove PC1.

## 5. Blocking issues

1. **PC1-S2-BRIDGE-WALK** — severity `MAJOR`. Location: T-021, §2, S2, third case (facial walk at a bridge), including the tree parenthetical. The written path-and-cycle lower bound is not valid for every embedding, because the two residual neighbours of a bridge end may lie in different blocks of that side. Required fix: replace that construction by the image-contains-a-cycle / image-is-a-tree dichotomy recorded in §3. Do not treat PC1 as a closed candidate lemma until this is written.

2. **PC2-OPTIONAL-CONTRACTION** — severity `MAJOR` as a warning, not a defect in PC2.1–PC2.3. Location: PC2 provenance paragraph, the optional contraction remark. The claim that simple contraction preserves \(\delta\ge 3\) in every \(C_4\)-free graph with \(\delta\ge 3\) is false when the contracted edge lies in a triangle. Required fix: delete or correct the remark (contract only off triangles, as in Lemma 2.1). Do not transfer Lemma 2.1 or Corollary 2.2 to Model P on the strength of this sentence.

3. **PC4-CUBIC-VACUITY-WORDING** — severity `MINOR`. Location: PC4 formal statement, “for all finite \(n\)”. Replace by “for all cubic graphs on \(n\ge 8\) vertices”, which covers every cubic CE.

4. **PC1-DISCONNECTED** — severity `MINOR`. Location: PC1 S1. Add one sentence reducing the disconnected case to a component.

5. **NOT-A-LOCKED-THEOREM** — severity `MAJOR` (standing). Nothing in this file may enter `verified_results` or be described as a locked theorem. Heckman–Krakovski remains metadata-locked, not re-proved. Dowden remains an external citation, not a T-001 lock. Theorem 2.5 remains `ACCEPT_WITH_CAVEATS`. PC3.CP remains a `HYPOTHESIS`.

## 6. What is not approved

- A `PASS` on the T-021 write-up as it stands.
- Any promotion or lock of PC1–PC4, C1, C2, Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, or Dowden’s bound.
- Encoding any of PC1–PC4 into the running cubic-bipartite \(n=60\) job, or into any cubic or bipartite-restricted search, unless a later ORCH encoding decision says otherwise. This review does not open that decision.
- Any modification of T-011 or T-012, any authorisation of \(n=62\), or a second \(n=60\).
- Dropping 3-connectivity from Heckman–Krakovski, or using `aixiv.261126.000002`.
- Applying Corollary 2.2, C1, or C2 to Model CP.
- Applying the unique-bridge alternative of PC3.CP to Model P, or applying PC3.P to Model CP.
- Advertising PC4 as a new extremal theorem, or treating tightness / the congruence \(n\equiv 30\pmod{70}\) as line-checked.
- Treating `ALL_ASSERTIONS_PASSED` as a lemma `PASS`.

## 7. Approved candidate wording

None of the following is for `verified_results`. After the PC1 S2 repair, and only then, the following wording is permissible as a `CANDIDATE_LEMMA`:

> There is no finite simple plane graph with minimum degree at least 3 and girth at least 6. Consequently every planar counterexample to the Erdős–Gyárfás conjecture has girth 3 or 5, and in particular is not bipartite.

The following may already be used as candidates, at the stated strength, without waiting for the PC1 repair:

> (PC2, `CANDIDATE_LEMMA`, contingent on C1/C2 remaining `PASS_WITH_CAVEATS`.) In Model P, the C1 and C2 reductions preserve planarity, so those statements transfer to a lexicographically E-minimal or V-minimal planar CE. They do not transfer to Model CP, because edge deletion and the C2 1-clique-sum leave the cubic class.

> (PC3.P, `CANDIDATE_LEMMA`, contingent on Heckman–Krakovski as `LOCKED_FROM_PRIMARY_METADATA` and on PC2.2.) A cubic Model P counterexample is 2-connected and not 3-connected, and therefore has a 2-vertex-cut. The 3-connectivity hypothesis of Heckman–Krakovski is not dropped.

> (PC3.CP, `HYPOTHESIS`.) If the Model C half of the T-018 reconstruction of Theorem 2.5 transfers to cubic planar graphs — which it does if that reconstruction is accepted, because stub-joining two copies of a side of a bridge preserves 3-regularity and planarity — then a Model CP counterexample is either 2-edge-connected and not 3-connected, hence has a 2-vertex-cut, or has a unique bridge whose two sides have equal order and equal size and induce 2-degenerate graphs. Corollary 2.2 is not used. The unique-bridge alternative is not applied to Model P.

> (PC4, `CANDIDATE_LEMMA` for the application only.) By Dowden, *J. Graph Theory* 83 (2016), Theorem 2 of arXiv:1512.04385v1, every \(C_4\)-free planar graph on \(n\ge 4\) vertices has at most \(\tfrac{15}{7}(n-2)\) edges. Every planar CE on \(n\ge 4\) vertices therefore satisfies the same bound, or equivalently \(\sum_v(\deg(v)-3)\le(9n-60)/7\). This is a citation, not a new theorem, and it is not a T-001 lock. The bound is vacuous for cubic graphs on \(n\ge 8\) vertices.

## 8. Encoding and next step

Do not encode PC1–PC4, or any transfer discussed here, into the running cubic-bipartite \(n=60\) job. Do not modify T-011 or T-012. Do not authorise \(n=62\). A later planar-restricted search, if ORCH opens one, may use the wording in §7 at the stated claim levels, and may use PC1 only after the S2 repair.

Recommended next action: return PC1 S2, and the unused contraction parenthetical, to THEORIST for a directed patch. No external-brain call is required for that patch to be re-checked locally.
