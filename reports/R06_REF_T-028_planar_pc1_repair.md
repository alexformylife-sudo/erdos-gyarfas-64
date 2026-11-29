# T-028 local re-check of the T-027 repair of PC1 S2 (and the three wording fixes)

- **Task:** T-028 (local re-check only; retry 1 after T-024)
- **Target:** `proofs/R06_THEO_T-027_planar_minimal_ce_constraints.md`
- **SHA-256 (verified):** `1113f04cf2e035f7170e8bfd02dd486b6f7261631cd0b7200979af498c90a2ec`
- **Prior gate:** T-024, `reports/R06_REF_T-024_planar_pc.md`, verdict `GAP_REPAIRABLE`
- **Original T-021 file:** left in place and unmodified; SHA-256 still `bfccf5a671cdb1ff6b92892a6952733dccb3f6ce6a6eb7d77ed7ec856aee14e6`
- **Claim level:** `CANDIDATE_RESULT` (unchanged; not locked, not written to `verified_results`)
- **Verdict:** `ACCEPT_WITH_CAVEATS`
- **PC1 closed as a candidate lemma:** yes, as a `CANDIDATE_LEMMA` only, after the repaired S2 was checked. Not a self-PASS and not a locked theorem.
- **Brain called:** no (forbidden for this task; not needed)
- **Self-tests:** rerun of `proofs/R06_THEO_T-027_selftest.py`, `ALL_ASSERTIONS_PASSED`, exit 0, NetworkX 3.7. Consistency only; not a lemma `PASS`.
- **Date:** 2026-11-29 06:57:04 CST

## 1. Verdict

The T-024 blocking write-up gap in PC1 S2 is closed. The withdrawn path-and-cycle lower bound at a bridge has been replaced by the required dichotomy: if the image of a facial walk contains a cycle, the length is at least the girth, hence at least 6; if the image is a tree, then \(G\) itself is a tree, contradicting \(\delta\ge 3\). That dichotomy covers the T-024 counterexample to the old step (three copies of \(K_4\) sharing a vertex \(u\), plus a fourth \(K_4\) attached to \(u\) by a bridge). PC1 may now be used as a `CANDIDATE_LEMMA`. It is not a locked theorem, and the package as a whole remains at `CANDIDATE_RESULT`.

The three required wording fixes are in place and correct: PC1 S1 reduces a disconnected graph to a component; the PC2 contraction remark is withdrawn and is not used to transfer Lemma 2.1 or Corollary 2.2 to Model P; the PC4 cubic comparison is stated as holding if and only if \(n\ge 8\) in the cubic universe, and as vacuous for every cubic CE.

PC2.1–PC2.3, PC3.P, the packaging of PC3.CP as a `HYPOTHESIS`, and the application of Dowden’s bound remain at their T-024 candidate strengths. PC3 is byte-identical to the T-021 write-up. This review does not drop 3-connectivity from Heckman–Krakovski, does not use `aixiv.261126.000002`, does not apply Corollary 2.2 to Model CP, does not encode anything into the running \(n=60\) job, and does not authorise \(n=62\) or any change to T-011 or T-012.

No further directed patch is required for the T-024 blocking issues. Two residual MINOR documentation notes are recorded below; they do not reopen the gate.

## 2. Sources consulted

- The T-027 patched draft, hash as above; THEORIST receipt `inbox/ORCH_T-027_receipt.json`. The original T-021 file, hash as above, used only as a baseline for the diff; it was not edited.
- T-024 report `reports/R06_REF_T-024_planar_pc.md` and receipt `inbox/ORCH_T-024_receipt.json`. This review was not a rubber stamp of either T-024 or T-027: the repaired S2 was re-checked against the written argument, and the T-024 counterexample and the corrected contraction example were rebuilt independently.
- `literature_registry.json`. Since T-024, a T-026 post-lock append (2026-11-28T22:44:04Z) has added Dowden 2016 Theorem 2 as `LOCKED_FROM_PRIMARY_TEXT` from `papers/dowden.pdf` (SHA-256 `1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf`, verified on the local file). The original T-001 lock timestamps were left unchanged. T-026 explicitly did not lock T-021/T-027 PC1–PC4, and the journal version-of-record PDF was not obtained. Heckman–Krakovski 2013 remains `LOCKED_FROM_PRIMARY_METADATA`. `aixiv.261126.000002` remains `UNVERIFIED_AI_CLAIM` and was not used.
- PC4 S1–S3 were not re-litigated. The T-024 line-check of arXiv:1512.04385v1 Theorem 2 still stands; the local PDF hash matches the T-026 registry record.

No external-brain call was made.

## 3. Step-by-step audit of the repair

### PC1 S1. Disconnected reduction — SOUND (MINOR closed)

The formal statement is for every finite simple plane graph. The patched S1 now says that a component of a disconnected graph with \(\delta\ge 3\) and girth at least 6 is again such a graph, so it is enough to obtain a contradiction in the connected case, and that a planar CE is already connected in both models, so S4 is unaffected. This is the sentence required by T-024. Euler’s formula is then applied only in the connected form \(n-m+f=2\).

### PC1 S2. Image-contains-a-cycle / image-is-a-tree — SOUND

The T-021 path-and-cycle construction, and the parenthetical that only ruled out an acyclic side, are withdrawn. Let \(W\) be a facial walk and let \(T\) be its image. The image is connected, because it is the image of a walk. Exactly one of the following holds.

1. If \(T\) contains a cycle \(C\), then every edge of \(C\) is an edge of \(T\), hence is traversed by \(W\) at least once. The length of \(W\) is therefore at least the length of \(C\), hence at least the girth, hence at least 6. This covers a facial walk that is itself a cycle; a closed facial walk that repeats a vertex but repeats no edge; and a facial walk that uses one or more bridges whenever the image still contains a cycle.

2. If \(T\) is acyclic, then \(T\) is a tree. A tree embedded in the plane has a single face: its complement is connected, or equivalently Euler’s formula on \(T\) gives \(n_T-(n_T-1)+f_T=2\), so \(f_T=1\). If the connected graph \(G\) properly contains \(T\), then \(G\) has an additional edge (an additional vertex would also force one, by connectedness). That edge is drawn in the unique complementary region of \(T\) and splits the face. Every face of \(G\) is then a subregion of that unique face, and therefore has at least one non-\(T\) edge on its boundary. In particular, no facial walk of \(G\) can have image exactly \(T\), contradicting the choice of \(W\). Thus \(G=T\). A tree on at least two vertices has a vertex of degree 1, and a tree on one vertex has degree 0, both contradicting \(\delta\ge 3\). So this case cannot occur under the hypotheses of S1.

The remaining occurring cases therefore satisfy \(2m\ge 6f\). The same dichotomy also covers a facial walk that merely traverses a bridge twice and returns (the image is then a single-edge tree, which forces \(G=K_2\)).

A minor looseness in the sentence “would therefore appear on a facial walk of \(G\)” is harmless: the needed statement is the next sentence, that no facial walk of \(G\) can then have image exactly \(T\), and that statement is justified by the unique-face splitting already written. This is not a gap.

**Coverage of the T-024 counterexample.** The plane graph formed by three copies of \(K_4\) sharing a vertex \(u\), together with a fourth \(K_4\) attached to \(u\) by a bridge, was rebuilt independently: \(n=14\), \(m=25\), simple, planar, \(\delta=3\), girth 3, unique bridge, and \(u\) is a cut-vertex of its side. Residual neighbours of \(u\) that lie in different blocks have no path in \(G-u\), so the withdrawn \(u\)-avoiding path does not exist. The image of a facial walk through the bridge contains a 3-cycle of one of the \(K_4\) blocks, so the repaired dichotomy uses the cycle-image case and does not need that path. The graph has girth 3, so it is not a candidate for S1’s hypotheses and is not a counterexample to the Euler conclusion. The official self-test records the same incidences.

### PC1 S3–S4 — SOUND, and PC1 is now a closed `CANDIDATE_LEMMA`

S3 is the classical counting already accepted in T-024: \(2m\ge 6f\) and \(f=m-n+2\) give \(m\le\tfrac{3}{2}n-3\), which contradicts \(2m\ge 3n\). S4 is then a consequence: a planar CE is simple, has \(\delta\ge 3\), and is \(C_4\)-free, so the girth is not 4 and cannot be at least 6; a connected graph with \(\delta\ge 3\) has a cycle, so the girth is 3 or 5, hence odd, and the graph is not bipartite. This is for every planar CE, not only a minimal one. The draft still does not replace “girth 3 or 5” by “has a 5-face”, and does not claim that every planar girth-5 graph satisfies the conjecture.

With S2 repaired, PC1 is accepted as a `CANDIDATE_LEMMA`. It is a classical Euler fact, not a new theorem, and it is not written into `verified_results`.

### PC2 contraction remark — SOUND (MAJOR warning closed)

The T-021 claim that simple contraction preserves \(\delta\ge 3\) in every \(C_4\)-free graph with \(\delta\ge 3\) is withdrawn as false. The patched provenance paragraph states the T-024 reason: if the contracted edge lies in a triangle, the unique common neighbour \(z\) may have degree 3, and suppressing the resulting double edge drops \(\deg(z)\) to 2; this is why Lemma 2.1 contracts only off triangles. The sentence is not used to transfer Lemma 2.1 or Corollary 2.2 to Model P. A concrete \(C_4\)-free plane example on 10 vertices, given in the self-tests, was rebuilt independently: it is planar, has \(\delta=3\), contains the triangle \(012\), is \(C_4\)-free, and after contracting the edge \(01\) and suppressing the double edge, \(\deg(2)\) drops from 3 to 2.

PC2.1–PC2.3 are otherwise unchanged in substance and remain `ACCEPT_WITH_CAVEATS` / contingent `CANDIDATE_LEMMA`. The Model CP refusal remains SOUND. The trap paragraph correctly forbids a blanket transfer of Lemma 2.1 or Corollary 2.2 to Model P.

### PC3.P and PC3.CP — unchanged, still at their T-024 strengths

The PC3 section is identical to the T-021 text. Heckman–Krakovski’s 3-connectivity hypothesis is kept. The unverified aiXiv claim is not used. Corollary 2.2 is not applied to Model CP. The unique-bridge alternative remains in Model CP only. PC3.P stays `ACCEPT_WITH_CAVEATS`. PC3.CP stays `HYPOTHESIS`.

### PC4 cubic vacuity wording — SOUND (MINOR closed)

The comparison \(m=\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\) is now stated to hold if and only if \(n\ge 8\), and to fail for \(n=4\) and \(n=6\). The bound is vacuous for all cubic graphs on \(n\ge 8\) vertices, which covers every cubic CE, and is useful only when vertices of degree at least 4 are allowed. The T-021 phrase “for all finite \(n\)” is withdrawn. This is the wording required by T-024.

A residual arithmetic clarification, not a gap: the inequality holds for every integer \(n\ge 7\) (it already holds at \(n=7\)), and fails for all integers \(n\le 6\). In the cubic universe \(n\) is even, so “if and only if \(n\ge 8\)” is the correct restriction, and the self-test checks every even order from 4 to 20. T-026’s registry note already records the integer threshold \(n\ge 7\). No further patch is required.

The application of Dowden’s Theorem 2 remains a `CANDIDATE_LEMMA` for the application only, not a new theorem and not a T-001 lock of PC4. The T-026 append locks the published numerical bound from the arXiv primary text; it does not promote the T-027 packaging.

## 4. Adversarial tests run

- Rebuilt the T-024 counterexample (three \(K_4\)s sharing \(u\), plus a fourth \(K_4\) joined by a bridge): planar, \(\delta=3\), girth 3, \(u\) is a cut-vertex, no path in \(G-u\) between residual neighbours in different blocks. The repaired S2 uses the cycle-image case. This breaks the withdrawn step, not the Euler conclusion.
- Rebuilt the patched 10-vertex \(C_4\)-free contraction example: planar, \(\delta=3\), \(C_4\)-free, contracting a triangular edge drops the opposite degree-3 vertex to degree 2.
- Checked the cubic comparison for \(n=4,\ldots,15\): the strict inequality fails for \(n\le 6\) and holds for \(n\ge 7\), hence for every even \(n\ge 8\).
- Reran `proofs/R06_THEO_T-027_selftest.py`: `ALL_ASSERTIONS_PASSED`, exit 0, NetworkX 3.7, including the T-024 counterexample and the contraction example. Consistency only.
- Confirmed that the original T-021 file is unmodified (hash unchanged) and that the PC3 section of T-027 is identical to T-021.
- Confirmed `papers/dowden.pdf` SHA-256 matches the T-026 registry record. The journal PDF was not read in this review.

## 5. Blocking issues

The T-024 issues `PC1-S2-BRIDGE-WALK` (MAJOR), `PC2-OPTIONAL-CONTRACTION` (MAJOR), `PC4-CUBIC-VACUITY-WORDING` (MINOR), and `PC1-DISCONNECTED` (MINOR) are closed by the patch.

Standing, not a write-up defect in the repair:

- `NOT-A-LOCKED-THEOREM` (MAJOR, standing). The artifact remains at `CANDIDATE_RESULT`. PC1 is a `CANDIDATE_LEMMA` only. Heckman–Krakovski is metadata-locked, not re-proved. Dowden’s numerical bound is a published theorem, now recorded as a T-026 post-lock append from the arXiv PDF, not a project theorem and not a lock of PC4. Theorem 2.5 remains `ACCEPT_WITH_CAVEATS`. PC3.CP is a `HYPOTHESIS`. Do not write any of these statements into `verified_results`.

Residual notes, not required repairs:

- `PC4-N7-ARITHMETIC` (MINOR). “If and only if \(n\ge 8\)” is exact for even (cubic) orders; the inequality already holds at \(n=7\).
- `PC4-REGISTRY-APPEND` (MINOR). T-027 still says “the T-001 registry did not list it,” which is accurate for the original T-001 lock and slightly incomplete about the T-026 append. Documentation only.

## 6. Encoding and next step

Do not encode PC1–PC4, or any transfer discussed here, into the running cubic-bipartite \(n=60\) job. Do not modify T-011 or T-012. Do not authorise \(n=62\) or a second \(n=60\). Do not treat `ALL_ASSERTIONS_PASSED` as a lemma `PASS`.

A later planar-restricted search, if ORCH opens one, may use the wording in §7 at the stated claim levels, including PC1 as a `CANDIDATE_LEMMA`. This review does not open that encoding decision.

Recommended next action: accept the repaired PC1 as a `CANDIDATE_LEMMA` at claim level `CANDIDATE_RESULT`. No further directed patch is required for the T-024 blocking issues. Do not lock, do not encode into the running \(n=60\) job, do not modify T-011 or T-012, and do not authorise \(n=62\). No external-brain call is required.

## 7. Approved candidate wording (not for `verified_results`)

> (PC1, `CANDIDATE_LEMMA`.) There is no finite simple plane graph with minimum degree at least 3 and girth at least 6. Consequently every planar counterexample to the Erdős–Gyárfás conjecture has girth 3 or 5, and in particular is not bipartite.

> (PC2, `CANDIDATE_LEMMA`, contingent on C1/C2 remaining `PASS_WITH_CAVEATS`.) In Model P, the C1 and C2 reductions preserve planarity, so those statements transfer to a lexicographically E-minimal or V-minimal planar CE. They do not transfer to Model CP, because edge deletion and the C2 1-clique-sum leave the cubic class. Lemma 2.1 and Corollary 2.2 are not transferred to Model P by a blanket appeal to simple contraction.

> (PC3.P, `CANDIDATE_LEMMA`, contingent on Heckman–Krakovski as `LOCKED_FROM_PRIMARY_METADATA` and on PC2.2.) A cubic Model P counterexample is 2-connected and not 3-connected, and therefore has a 2-vertex-cut. The 3-connectivity hypothesis of Heckman–Krakovski is not dropped.

> (PC3.CP, `HYPOTHESIS`.) If the Model C half of the T-018 reconstruction of Theorem 2.5 transfers to cubic planar graphs — which it does if that reconstruction is accepted, because stub-joining two copies of a side of a bridge preserves 3-regularity and planarity — then a Model CP counterexample is either 2-edge-connected and not 3-connected, hence has a 2-vertex-cut, or has a unique bridge whose two sides have equal order and equal size and induce 2-degenerate graphs. Corollary 2.2 is not used. The unique-bridge alternative is not applied to Model P.

> (PC4, `CANDIDATE_LEMMA` for the application only.) By Dowden, *J. Graph Theory* 83 (2016), Theorem 2 of arXiv:1512.04385v1, every \(C_4\)-free planar graph on \(n\ge 4\) vertices has at most \(\tfrac{15}{7}(n-2)\) edges. Every planar CE on \(n\ge 4\) vertices therefore satisfies the same bound, or equivalently \(\sum_v(\deg(v)-3)\le(9n-60)/7\). This is a citation, not a new theorem. The published bound is recorded in the registry as a T-026 post-lock append from the arXiv primary text, not as a T-001 lock and not as a lock of this application. The bound is vacuous for cubic graphs on \(n\ge 8\) vertices.
