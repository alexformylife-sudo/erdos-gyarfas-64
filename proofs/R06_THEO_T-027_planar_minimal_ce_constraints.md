# T-027 — directed repair of the T-021 planar minimal-CE candidate conditions

**Claim level of this artifact: `CANDIDATE_RESULT` (maximum allowed). Nothing below is a theorem or a `VERIFIED_LEMMA`. No self-PASS. Nothing is written into `verified_results`.**

**Task.** Directed repair of `proofs/R06_THEO_T-021_planar_minimal_ce_constraints.md` after REFEREE T-024 (`GAP_REPAIRABLE`; retry 1 of at most 2). The original T-021 file is left in place (SHA-256 `bfccf5a671cdb1ff6b92892a6952733dccb3f6ce6a6eb7d77ed7ec856aee14e6`). Close PC1 S2; delete or correct the unused PC2 contraction parenthetical; apply the two MINOR wording fixes (PC4 cubic vacuity; PC1 S1 disconnected reduction). Keep claim_level at `CANDIDATE_RESULT`. Do not lock; do not encode into the running cubic-bipartite \(n=60\) job; do not modify T-011 or T-012; do not authorise \(n=62\).

**External brain.** Not used and not authorised. Budget \$0.

**T-027 repairs (and only these).**
1. **PC1 S2.** The T-021 path-and-cycle lower bound at a bridge is withdrawn. It is replaced by the image-contains-a-cycle / image-is-a-tree dichotomy recorded in T-024. Until that dichotomy was written, PC1 was not treated as a closed candidate lemma. The present write-up of PC1 is resubmitted as a `CANDIDATE_LEMMA` for a REFEREE re-check of the repaired S2; it is not a self-PASS.
2. **PC2 optional contraction remark.** The T-021 claim that simple contraction preserves \(\delta\ge 3\) in every \(C_4\)-free graph with \(\delta\ge 3\) is withdrawn as false. Contracting a triangular edge can drop a degree-3 common neighbour to degree 2 after the double edge is suppressed. Lemma 2.1 and Corollary 2.2 are not transferred to Model P on the strength of that sentence. PC2.1–PC2.3 are otherwise left as in T-021 / T-024 (`ACCEPT_WITH_CAVEATS` / contingent `CANDIDATE_LEMMA`).
3. **PC4 cubic vacuity.** The comparison \(m=\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\) holds if and only if \(n\ge 8\). The bound is vacuous for all cubic graphs on \(n\ge 8\) vertices, which covers every cubic CE. It is not advertised as a new theorem or as a T-001 lock.
4. **PC1 S1.** One sentence reduces a disconnected graph to a component.

**Sources consulted (not re-typed from memory).**
- REFEREE report `reports/R06_REF_T-024_planar_pc.md` and receipt `inbox/ORCH_T-024_receipt.json`.
- The original T-021 note, hash as above.
- `literature_registry.json` and `reports/R01-SCOUT-001_lit_lock.json` (T-001 lock, T-022 refresh note in `research_state.json`: no material change).
- T-003 draft `proofs/R01_THEO_T-003_minimal_ce_conditions_draft.md` and REFEREE status: C1–C3 and weak C4 are `PASS_WITH_CAVEATS`, not promoted.
- Ducoffe–Dumitru reconstructions: Lemma 2.1 / Corollary 2.2 / Theorem 2.3 / Theorem 2.5 are `ACCEPT_WITH_CAVEATS` only, not locked; contraction-scope remains for merely cubic or merely bipartite restricted minimality. Reports: `reports/R02_REF_T-005_review.md`, `R03_REF_T-015_lemma21_sameside.md`, `R04_REF_T-017_thm23_q3.md`, `R05_REF_T-019_thm25.md`. The after-\(q=2\) compression in Theorem 2.3 is not reopened.
- Chris Dowden, *Extremal \(C_4\)-free/\(C_5\)-free planar graphs*, Journal of Graph Theory 83(3) (2016), 213–230; [arXiv:1512.04385](https://arxiv.org/abs/1512.04385). Theorem 2 of the arXiv text, including the Euler proof, was read from the arXiv abstract page. This bound is **not** a new result of T-021.

**What this file is not.** It is not a proof of the Erdős–Gyárfás conjecture for all planar graphs. It does not redo the Heckman–Krakovski discharging argument. It does not use the unverified 2026 aiXiv/Lean claim `aixiv.261126.000002`. It does not authorise encoding any condition here, or Lemma 2.1 / Corollary 2.2 / Theorem 2.3 / Theorem 2.5 / a strict \(>2/3\) bound / C4 equality, into the running \(n=60\) job or into T-012. It does not touch those jobs and does not authorise \(n=62\).

---

## 0. Literature already on the table (do not treat as new)

A **counterexample (CE)** is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^k\) for any integer \(k\ge 2\). In particular every CE is \(C_4\)-free (and therefore \(K_4\)-free, since \(K_4\) contains a 4-cycle). “Cycle” means a simple cycle. Lexicographic minimality means: first minimise \(|V|\), then \(|E|\).

**Already locked or listed, and not re-proved here.**

1. Heckman–Krakovski, *Electron. J. Combin.* 20(2) (2013), #P7. Every 3-connected cubic planar graph contains a cycle of length \(2^m\) for some \(2\le m\le 7\). Registry status: `LOCKED_FROM_PRIMARY_METADATA` (peer-reviewed; the T-001 pass did not re-read every page of the discharging proof). The exponent range cannot be reduced to \(2\le m\le 4\): Exoo, arXiv:1403.5636, constructed a 3-connected cubic planar graph on 420 vertices with no cycle of length 4, 8 or 16. **Consequence, used as a hypothesis below:** a planar CE, if one exists, is not both 3-connected and cubic. The registry records the official conjecture as still open for planar graphs that are not 3-connected cubic.
2. Daniel–Shauger, *Congr. Numer.* 153 (2001), 129–139. Every planar claw-free graph with \(\delta\ge 3\) contains a cycle whose length is a power of two. Status: `LOCKED_AS_OFFICIAL_PAGE_LISTING`; the 2001 PDF was not fetched. Inherited only: a planar CE would have to contain an induced claw. This is **not** one of the four conditions derived below.
3. Markström, *Congr. Numer.* 171 (2004), §4: general \(\delta\ge 3\) graphs on at most 15 vertices, and cubic graphs on at most 28 vertices, have a \(2^k\)-cycle (`LOCKED_FROM_PRIMARY_TEXT`). Among the four smallest cubic graphs with no \(C_4\) and no \(C_8\) (\(n=24\); all still have \(C_{16}\)), exactly one is planar (the Markström graph). There is **no dedicated computational \(n\)-bound for planar graphs with \(\delta\ge 3\)** in the registry (`NO_DEDICATED_COMPUTATIONAL_N_BOUND`). Preprint computational bounds (\(n\le 40/66/48\), etc.) remain `PREPRINT_CLAIM` and are not used as planar locks.
4. The 2026 aiXiv posting `aixiv.261126.000002` (authors listed as “Astra 6.2, Gemini 4 Neon”) claims that every cubic planar graph has a cycle in \(\{C_4,C_8,C_{16},C_{32}\}\), dropping 3-connectivity, with Lean 4 certificates. Registry status: `UNVERIFIED_AI_CLAIM`. **It is not used below.**

**Already written as candidates, not locked, and not re-proved here.** C1 (in an E-minimal CE, \(V_{\ge 4}\) is independent and \(V_3\neq\varnothing\)) and C2 (a V-minimal CE is 2-connected, or is a 1-clique-sum of two equal-order 2-connected blocks with attachment degree 2; in particular it has no bridge) are `PASS_WITH_CAVEATS`. Lemma 2.1, Corollary 2.2, Theorem 2.3 and Theorem 2.5 are `ACCEPT_WITH_CAVEATS` reconstructions. Their contraction-scope caveat is: those contraction arguments do not apply to a CE that is merely minimal within the cubic class, or merely minimal within the bipartite class. Planarity is a different restriction, and is checked separately in PC2–PC3.

**A published planar extremal bound, used as a citation, not as a new theorem.** Dowden (JGT 2016 / arXiv:1512.04385, Theorem 2): every \(C_4\)-free planar graph on \(n\ge 4\) vertices has at most \(\frac{15}{7}(n-2)\) edges. The Euler proof in the arXiv text is the standard face-handshaking plus the observation that two triangular faces cannot share an edge in a \(C_4\)-free graph on \(n\ge 4\). Tightness for infinitely many \(n\) (including \(n\equiv 30\pmod{70}\)) is stated by Dowden and is not needed here. (Some later surveys also point to an earlier upper bound of Wang–Lih, 2007; that paper was not fetched in this pass and is not locked.)

---

## 1. Two minimality models

The phrase “planar (V- or E-)minimal counterexample” is ambiguous about the universe. The two models are kept separate throughout. A reduction that leaves the cubic class may be used in Model P and must not be used in Model CP.

- **Model P.** \(G\) is a CE, \(G\) is planar, and \(G\) is lexicographically minimal among all planar CEs (equivalently: among planar simple graphs with \(\delta\ge 3\) and no \(2^k\)-cycle). Non-cubic planar graphs are allowed as competitors, so a reduction that produces a smaller *planar* CE with \(\delta\ge 3\), even if it is not cubic, contradicts minimality in this model.
- **Model CP.** \(G\) is a cubic planar CE, lexicographically minimal among cubic planar CEs. Only reductions that remain 3-regular and planar may be used.

In both models a component of a disconnected graph is planar (and, in Model CP, cubic), so a minimal example is connected. This is S1 of C2, restricted to a planarity-preserving operation, and is not claimed as new.

---

## 2. Candidate PC1. A planar CE has girth 3 or 5, and is not bipartite

- **Formal statement.** There is no finite simple plane graph with \(\delta\ge 3\) and girth at least 6. Consequently every planar CE has girth 3 or 5, and in particular is not bipartite.
- **Models:** every planar CE, hence both Model P and Model CP. The argument is Eulerian and does not use minimality, except that “CE” supplies \(\delta\ge 3\) and the absence of 4-cycles.
- **Claim level:** `CANDIDATE_LEMMA` for the present write-up, resubmitted after the T-027 repair of S2. This is not a self-PASS and is not treated as a team-closed lemma until REFEREE re-checks the repaired S2.
- **Provenance:** Classical Euler + handshaking. Do not claim originality. This is not in the registry as a named special case of the conjecture, because the conclusion is already that every planar graph of minimum degree 3 has a cycle of length 3, 4 or 5, and a CE cannot use the length 4. The T-021 bridge-case construction is withdrawn; the dichotomy in S2 follows the wording required by T-024.

**S-steps.**

- **S1.** The formal statement is for every finite simple plane graph, not only the connected ones. If \(G\) were disconnected, any component would itself be a simple plane graph with minimum degree at least 3 and girth at least 6, so it is enough to derive a contradiction in the connected case. (A planar CE is already connected in both models, by §1, so S4 is unaffected.) Now let \(G\) be a finite simple connected plane graph with \(\delta(G)\ge 3\) and girth \(g\ge 6\). Write \(n=|V(G)|\), \(m=|E(G)|\), and let \(f\) be the number of faces, including the outer face. Euler’s formula gives \(n-m+f=2\). The handshaking lemma for degrees gives \(2m\ge 3n\).
- **S2.** The handshaking lemma for faces gives \(2m=\sum \ell(F)\), the sum of the lengths of the facial walks. The claim is that every facial walk has length at least 6, hence \(2m\ge 6f\). Let \(W\) be a facial walk of \(G\), and let \(T\) be the image of \(W\) (the subgraph consisting of the vertices and edges that \(W\) traverses). The image \(T\) is connected, because it is the image of a walk. Exactly one of the following holds.
  - If the image \(T\) contains a cycle, then \(W\) traverses at least the edges of that cycle, so the length of \(W\) is at least the length of the cycle, hence at least the girth, hence at least 6. This covers, in particular: a facial walk that is itself a cycle; a closed facial walk that repeats a vertex but repeats no edge; and a facial walk that uses one or more bridges, whenever the image still contains a cycle (for instance when a bridge end is a cut-vertex at which several cyclic blocks meet).
  - If the image \(T\) is acyclic, then \(T\) is a tree. A tree embedded in the plane has a single face, because its complement is connected. (Equivalently, Euler’s formula on \(T\) gives \(n_T-(n_T-1)+f_T=2\), so \(f_T=1\).) Any additional edge of \(G\) would be drawn in that unique complementary region and would split the face, and would therefore appear on a facial walk of \(G\). In particular, no facial walk of the connected graph \(G\) could then have image exactly \(T\). Thus \(G=T\). A tree on at least two vertices has a vertex of degree 1, contradicting \(\delta\ge 3\). (A tree on one vertex has degree 0, which is likewise a contradiction.) Therefore this case cannot occur under the hypotheses of S1.

  In all remaining cases the length of \(W\) is at least 6, so \(2m\ge 6f\).

  **T-027 repair note.** The T-021 write-up of a facial walk at a bridge assumed a \(u\)-avoiding path \(a\rightsquigarrow b\) in the side of a bridge \(e=uv\), and a parenthetical that only ruled out an acyclic side. That construction fails when \(u\) is a cut-vertex of its side. A concrete counterexample to the *written step* (not to the Euler conclusion) is the plane graph formed by three copies of \(K_4\) sharing a single vertex \(u\), together with a fourth \(K_4\) attached to \(u\) by a bridge: the two residual edges adjacent to the bridge in the rotation at \(u\) may belong to two different blocks, so there is no path \(a{-}b\) in \(G-u\). The dichotomy above replaces that construction, covers bridges, several bridges, and cut-vertices at a bridge end, and does not use a \(u\)-avoiding path.
- **S3.** From \(2m\ge 6f\) and \(f=m-n+2\) one gets \(2m\ge 6m-6n+12\), hence \(m\le \tfrac{3}{2}n-3\). From \(2m\ge 3n\) one gets \(m\ge \tfrac{3}{2}n\). These cannot hold together. Therefore no such graph \(G\) exists.
- **S4.** A planar CE is simple, has \(\delta\ge 3\), and is \(C_4\)-free. By S1–S3 it cannot have girth at least 6. Being \(C_4\)-free, it also cannot have girth 4. Hence its girth is 3 or 5. In either subcase it has an odd cycle, so it is not bipartite.

**Boundary self-tests.** (NetworkX 3.7; script `proofs/R06_THEO_T-027_selftest.py`, which extends the T-021 script.)

1. \(C_6\) is planar of girth 6, but has \(\delta=2\). The degree hypothesis in S1 is necessary.
2. The cube graph is planar, 3-regular, and has girth 4 (it has 4-cycles). Consistent with S4: it is not a CE, and it does not contradict S3 because the girth is not at least 6.
3. The dodecahedral graph is planar, 3-regular, and has girth 5: so girth 5 does occur for planar graphs with \(\delta\ge 3\). It is \(C_4\)-free, but it has both an 8-cycle and a 16-cycle, so it is not a CE. This does not contradict S4.
4. The pentagonal prism and the hexagonal prism are planar and 3-regular, and both have girth 4.
5. \(K_{3,3}\) is 3-regular of girth 4, and is not planar.
6. Among all connected graphs in the NetworkX atlas (\(n\le 7\)) that are planar and have \(\delta\ge 3\), none has girth at least 6.
7. Three copies of \(K_4\) sharing a vertex \(u\), plus a fourth \(K_4\) joined to \(u\) by a bridge: the graph is simple, planar, and has \(\delta=3\). The vertex \(u\) is a cut-vertex of its side of the bridge, and two residual neighbours of \(u\) that lie in different blocks have no path in \(G-u\). This is the T-024 counterexample to the withdrawn T-021 step, not to the Euler conclusion. The image of a facial walk through the bridge contains a 3-cycle, so the repaired dichotomy uses the cycle-image case and does not need a \(u\)-avoiding path. The graph has girth 3, so it is not a candidate for S1’s hypotheses.

**Track A encodability.** Lossless as a constraint on any planar CE, independently of minimality. Encoding: a planar generator may assume the graph is not bipartite, and that it has a cycle of length 3 or 5. Equivalently, a SAT/CEGAR search for a planar CE may forbid bipartiteness and may forbid girth at least 6. **Do not encode this into the running cubic-bipartite \(n=60\) job, which is not a planar-restricted search.** (In fact a cubic bipartite planar \(C_4\)-free graph is already ruled out by S4; that is a statement about a different universe from T-011.)

**Trap.** Do not replace “girth 3 or 5” by “has a 5-face” in a graph that may have triangles. Do not claim that every planar graph of girth 5 satisfies the conjecture (the dodecahedron has \(C_8\) and \(C_{16}\), but that is a single example, not a proof). Do not use this as a proof for all planar graphs: triangles are allowed, and a planar CE, if one exists, may be a girth-3 graph with no \(2^k\)-cycle.

---

## 3. Candidate PC2. C1 and C2 transfer to Model P, and do not transfer to Model CP

- **Formal statement.**
  - **(PC2.1)** In Model P, if \(G\) is E-minimal (lexicographic), then \(V_{\ge 4}\) is an independent set and \(V_3\neq\varnothing\). This is C1, transferred.
  - **(PC2.2)** In Model P, if \(G\) is V-minimal, then \(G\) is 2-connected, or else \(G\) is a 1-clique-sum of two equal-order 2-connected blocks with attachment degree 2; in particular \(G\) has no bridge. This is C2, transferred, and it inherits the same claim-level split as C2 (the dichotomy “2-connected or a 1-clique-sum of two 2-connected blocks” is the part written as `CANDIDATE_LEMMA` in T-003; the equal-order and attachment-degree refinements remain at the T-003/`PASS_WITH_CAVEATS` strength, not a new lock).
  - **(PC2.3)** Neither transfer applies to Model CP, because the C1 edge-deletion and the C2 block-copying constructions leave the cubic class.
- **Models:** PC2.1–PC2.2 for Model P only; PC2.3 records the refusal for Model CP.
- **Claim level:** `CANDIDATE_LEMMA` for the transfers themselves, contingent on C1/C2 remaining `PASS_WITH_CAVEATS`. Not a new derivation of C1 or C2, and not a promotion of those statements.
- **Provenance:** T-003 S-steps, plus the observation that the two reductions preserve planarity. Simple edge-contraction also preserves planarity, but it does **not** automatically preserve \(\delta\ge 3\), even in a \(C_4\)-free graph: if the contracted edge lies in a triangle, the unique common neighbour \(z\) may have \(\deg_G(z)=3\), and suppressing the resulting double edge drops \(\deg(z)\) to 2. This is why Ducoffe–Dumitru Lemma 2.1 contracts only when the edge is not in a triangle. The T-021 parenthetical that claimed otherwise is withdrawn. That sentence is **not** used to transfer Lemma 2.1 or Corollary 2.2 to Model P; those reconstructions remain `ACCEPT_WITH_CAVEATS` with a residual contraction-scope discussion, and they are not used as a hypothesis below. PC3 uses only C2’s transfer, not Corollary 2.2.

**S-steps.**

- **S1 (edge deletion preserves planarity).** Let \(e=xy\) be an edge of a planar graph \(G\) with \(\deg(x),\deg(y)\ge 4\). Then \(G-e\) is planar, still has minimum degree at least 3, and has no new cycle. If \(G\) is a CE then so is \(G-e\). In Model P this contradicts E-minimality at the same order. Hence no such edge exists: \(V_{\ge 4}\) is independent, and \(V_3\neq\varnothing\). This is C1’s S1–S2, with the single added remark that \(G-e\) stays in the planar class.
- **S2 (components and 1-clique-sums preserve planarity).** A component of a planar graph is planar. The graph obtained from two copies of a planar block by identifying the two attachment vertices is a 1-clique-sum of planar graphs, hence planar, and has minimum degree at least 3 when C2’s degree hypotheses hold. Every simple cycle of the 1-clique-sum lies in one copy, so if the block is \(2^k\)-cycle-free then so is the sum. Therefore C2’s S1–S4 run verbatim inside Model P.
- **S3 (Model CP refusal).** If \(G\) is cubic, C1 is vacuous (\(V_{\ge 4}=\varnothing\)). The C2 copying graph in S2 has attachment degree \(2+2=4\) at the identified vertex, so it is not cubic, and is not a competitor in Model CP. Likewise \(G-e\) and \(G/e\) are not cubic. No transfer of C1, C2, Lemma 2.1, or Corollary 2.2 to Model CP is claimed.

**Boundary self-tests.**

1. Two copies of \(K_4\) sharing a single vertex: planar, \(\delta=3\), one cut-vertex of degree 6, two blocks. C2’s S2 predicts that a leaf block with attachment degree 3 would itself be a smaller \(\delta\ge 3\) graph. The graph is not a CE (\(K_4\) has a 4-cycle). The construction is planar, which is the only new geometric check.
2. Deleting an edge between two degree-\(\ge 4\) vertices in a planar graph (for instance a rim chord of a 5-wheel, or an edge of the icosahedral graph) leaves a planar graph of minimum degree at least 3. Those examples have 4-cycles, so they test only planarity and the degree drop, not the CE property.
3. (Model CP contrast.) Identifying the two degree-2 endpoints of two copies of a “side of a bridge in a cubic graph” *by an edge*, rather than by a vertex, stays cubic and planar; that is the Theorem 2.5 Model C construction, used in PC3, and is not a C2 transfer.
4. (Withdrawn contraction remark.) Let \(H\) be the plane graph on vertices \(\{0,\ldots,9\}\) with edges \(01,02,07,08,12,16,23,35,39,45,46,48,56,59,78,79\). It is planar, has \(\delta=3\), contains the triangle \(012\), and is \(C_4\)-free. The unique common neighbour of the edge \(01\) is the degree-3 vertex 2. Contracting \(01\) and suppressing the resulting double edge at 2 drops \(\deg(2)\) from 3 to 2. The same degree drop occurs on contracting an edge of \(K_4\) (this second example is not \(C_4\)-free, and is recorded only because it is the T-024 test). Simple contraction therefore cannot be used, as a blanket rule, to transfer Lemma 2.1 or Corollary 2.2 to Model P.

**Track A encodability.** For a *future planar-restricted* search in Model P, C1 and the C2 dichotomy are as encodable as they were for general-graph E-/V-minimal CEs, with the same caveats (do not impose 3-regularity; do not treat C2’s equal-order refinements as locked). **Do not encode them into the running cubic-bipartite \(n=60\) job.** A Model CP search must not be given C1/C2 as if they had transferred.

**Trap.** Do not silently apply Corollary 2.2 to Model CP. Do not transfer Lemma 2.1 or Corollary 2.2 to Model P by appealing to a blanket preservation of \(\delta\ge 3\) under simple contraction. Do not treat this section as a promotion of C1–C2 or of Theorem 2.3.

---

## 4. Candidate PC3. Cubic planar dichotomy (Heckman–Krakovski plus the transfers)

- **Formal statement.**
  - **(PC3.P)** Assume Heckman–Krakovski as in §0, and assume PC2.2. Then a *cubic* Model P counterexample is 2-connected but not 3-connected, and therefore has a 2-vertex-cut. (In particular it is not 3-edge-connected; for cubic graphs, vertex-connectivity equals edge-connectivity, which is recorded as a standard fact and is not re-proved here.)
  - **(PC3.CP)** Assume Heckman–Krakovski as in §0, and assume that the Model C (cubic) half of the T-018 reconstruction of Theorem 2.5 transfers to Model CP, on the ground that stub-joining two copies of a side of a bridge preserves both 3-regularity and planarity. Then a Model CP counterexample is either (i) 2-edge-connected and not 3-connected, hence has a 2-vertex-cut, or (ii) has a unique bridge whose two sides have equal order and equal size and induce 2-degenerate graphs.
- **Models:** PC3.P for cubic graphs in Model P; PC3.CP for Model CP. The two alternatives must not be swapped.
- **Claim level:** `CANDIDATE_LEMMA` for PC3.P, contingent on HK (`LOCKED_FROM_PRIMARY_METADATA`) and on PC2.2. `HYPOTHESIS` for the Theorem 2.5 transfer in PC3.CP (Theorem 2.5 itself remains `ACCEPT_WITH_CAVEATS`, not locked).
- **Provenance:** Packaging of Heckman–Krakovski with C2 / Theorem 2.5; not a new discharging proof. The cubic obstruction to C2’s two-block alternative is a degree count (\(2+2=4\neq 3\)).

**S-steps.**

- **S1 (HK).** If \(G\) is 3-connected, cubic, and planar, then by Heckman–Krakovski it has a cycle of length \(2^m\) for some \(2\le m\le 7\), so it is not a CE. Hence any cubic planar CE fails 3-connectivity.
- **S2 (Model P, no two-block alternative).** Let \(G\) be cubic and a Model P CE. By PC2.2, either \(G\) is 2-connected, or \(G\) is a 1-clique-sum of two blocks with attachment degrees 2 and 2. In the latter case the unique cut-vertex would have degree \(2+2=4\) in \(G\), contradicting 3-regularity. Therefore \(G\) is 2-connected. Combined with S1, \(G\) is not 3-connected, so it has a 2-vertex-cut.
- **S3 (Model CP, stub-join remains in class).** C2 does not apply (PC2.3). If \(e=uv\) is a bridge of a cubic planar graph, each component of \(G\setminus e\) induces a connected graph that is 3-regular except at the unique degree-2 endpoint. Taking two copies of a side and adding an edge between the two degree-2 vertices produces a cubic graph. The two copies may be drawn in the plane with the new edge in the outer face, so the result is planar. Cycles cannot use the new edge (it is a bridge), so the result is a CE if the side was \(2^k\)-cycle-free. This is the Model C copying construction of the T-018 write-up of Theorem 2.5, and it stays inside Model CP. The 2-degeneracy of a cubic side is the T-018 degree-cap argument (S8C), which does not use planarity and does not use a smaller cubic CE. Therefore the published conclusions of Theorem 2.5 are available as a *candidate transfer* to Model CP: either \(G\) is 2-edge-connected, or it has a unique bridge with equal-order, equal-size, 2-degenerate sides.
- **S4 (Model CP plus HK).** If a Model CP CE is 3-edge-connected, then (cubic) it is 3-connected, contradicting S1. Hence in the 2-edge-connected alternative of S3 one still has a 2-vertex-cut. The unique-bridge alternative of S3 is not ruled out in Model CP, because the no-bridge path of Corollary 2.2 does not transfer to Model CP.

**Boundary self-tests.**

1. Two copies of \(K_4\) sharing a vertex: planar, \(\delta=3\), but the cut-vertex has degree 6, not 3. This illustrates S2: a 1-clique-sum cannot be cubic if each attachment degree is at least 2 and there are two blocks (in this example the attachment degrees are 3 and 3). The graph has 4-cycles, so it is not a CE.
2. Two copies of \(K_4\), each with one edge subdivided, joined by a bridge between the subdivision vertices: cubic, planar, \(n=10\), unique bridge, sides of order 5. This is the T-018 self-test for Theorem 2.5 Model C, and it remains planar. It has 4-cycles in the \(K_4\) sides, so it tests only that the stub-join stays cubic and planar, not the CE property.
3. The dodecahedral graph is 3-connected, cubic, and planar, and (as HK predicts) has a \(2^k\)-cycle; here \(C_8\) and \(C_{16}\) were found by exhaustive search on 20 vertices. This does not re-prove HK.
4. The Exoo 420-vertex graph is a 3-connected cubic planar graph with no \(C_4\), \(C_8\) or \(C_{16}\); HK still supplies a longer \(2^m\)-cycle with \(m\le 7\). It is a near-miss, not a CE, and is not inspected here.

**Track A encodability.** For a *future cubic planar* search: in Model P, require a 2-vertex-cut (and 2-connectivity); in Model CP, allow in addition the unique-bridge configuration of Theorem 2.5. Both encodings are lossless only if the corresponding candidate statement holds. **Do not encode either alternative into the running cubic-bipartite \(n=60\) job, even though the narrative mentions cubic graphs.** Do not treat a 3-connected cubic planar generator as a search for a CE: HK already excludes that subclass, at metadata strength.

**Trap.** Do not drop 3-connectivity from Heckman–Krakovski by appealing to `aixiv.261126.000002`. Do not apply PC3.P to Model CP, and do not apply the unique-bridge alternative of PC3.CP to Model P. Do not claim a 2-cut reduction that would prove the cubic planar case outright; no such reduction is written here.

---

## 5. Candidate PC4. The Dowden bound as an edge-budget on a planar CE

- **Formal statement.** Every planar CE \(G\) on \(n\ge 4\) vertices satisfies
  \[
  m\le \frac{15}{7}(n-2).
  \]
  Equivalently, the total excess \(\sum_v(\deg(v)-3)\) is at most \(\frac{9n-60}{7}\). The comparison \(m=\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\) holds if and only if \(n\ge 8\); it fails for \(n=4\) and \(n=6\). The bound is therefore vacuous for all cubic graphs on \(n\ge 8\) vertices, which covers every cubic CE, and the constraint is useful only when vertices of degree at least 4 are allowed (Model P, non-cubic).
- **Models:** every planar CE on \(n\ge 4\) vertices (Dowden’s theorem is for all \(C_4\)-free planar graphs, and a CE is \(C_4\)-free). Minimality is not used.
- **Claim level:** `CANDIDATE_LEMMA` for the *application* to planar CEs. The numerical bound itself is a published theorem of Dowden and is not claimed as new. The T-001 registry did not list it; it is recorded here as a cited external theorem, not as a lock produced by this team’s line-check of the Journal of Graph Theory PDF (only the arXiv statement and the Euler proof of Theorem 2 were read).
- **Provenance:** Dowden, JGT 2016, Theorem 2 / arXiv:1512.04385. The short Euler sketch below is for the reader’s convenience and follows that proof; it is not an independent discovery.

**S-steps (sketch of Dowden’s Theorem 2, applied to a CE).**

- **S1.** Let \(G\) be a connected \(C_4\)-free plane graph on \(n\ge 4\) vertices, with \(m\) edges and \(f\) faces. A CE is such a graph (and is connected in both models, §1). There is no face of length 4, and, \(G\) being simple and connected with \(n\ge 4\), no face of length at most 2. Thus
  \[
  2m=3f_3+\sum_{i\ge 5} i f_i\ge 3f_3+5(f-f_3)=5f-2f_3,
  \]
  so \(f\le 2(m+f_3)/5\).
- **S2.** Two triangular faces cannot share an edge: the two third vertices together with the shared edge would form a 4-cycle (whether or not those two vertices are adjacent; if they are adjacent one has a \(K_4\), which itself contains a 4-cycle). For \(n\ge 4\) this yields \(m\ge 3f_3\), hence \(f_3\le m/3\). Substituting into S1 gives \(f\le 8m/15\).
- **S3.** Euler’s formula, in the form \(n-2=m-f\), then gives \(n-2\ge m-8m/15=7m/15\), so \(m\le \tfrac{15}{7}(n-2)\).
- **S4.** The excess identity \(2m=3n+\sum_v(\deg(v)-3)\) rearranges to
  \[
  \sum_v(\deg(v)-3)=2m-3n\le \frac{30(n-2)}{7}-3n=\frac{9n-60}{7}.
  \]
  (For \(n=16\), the locked general-order lower bound, the right-hand side equals 12.)

**Boundary self-tests.**

1. The dodecahedral graph is planar, \(C_4\)-free, \(n=20\), \(m=30\), and \(\tfrac{15}{7}(18)\approx 38.57\), so \(30\le 38.57\). It is not a CE (it has \(C_8\) and \(C_{16}\)).
2. The icosahedral graph is planar, \(n=12\), \(m=30\), and \(\tfrac{15}{7}(10)\approx 21.43\). Here \(30>21.43\), which is consistent because the icosahedron has 4-cycles; the bound is not claimed for graphs that contain a \(C_4\).
3. \(K_4\) has a 4-cycle, \(m=6\), and \(\tfrac{15}{7}(2)\approx 4.29\), so it also exceeds the bound, as it must.
4. Two triangles sharing an edge form a 4-cycle through the two apices (NetworkX: edges of the diamond yield a 4-cycle). This is the geometric fact used in S2.
5. The cube has \(m=12\) and \(\tfrac{15}{7}(6)\approx 12.86\), so it lies under the numerical bound even though it is not \(C_4\)-free; the implication is one-way. The cube has \(n=8\), which is the first even order at which the cubic comparison is valid.
6. The cubic comparison \(\tfrac{3}{2}n < \tfrac{15}{7}(n-2)\) fails for \(n=4\) and \(n=6\), and holds for every even \(n\ge 8\). The T-021 phrase “for all finite \(n\)” is therefore withdrawn.

**Track A encodability.** Lossless for any planar CE on \(n\ge 4\) vertices, independently of minimality, *if* Dowden’s theorem is accepted. Encoding: \(m\le \lfloor 15(n-2)/7\rfloor\), or a bound on the excess of the degree sequence. The constraint is vacuous for 3-regular instances on \(n\ge 8\) vertices, hence for every cubic CE. **Do not encode it into the running non-planar \(n=60\) job.**

**Trap.** Do not advertise this as a new extremal theorem. Do not treat the tightness constructions (or the congruence \(n\equiv 30\pmod{70}\)) as having been line-checked here. Do not replace the bound by the weaker triangulation budget \(m\le 3n-6\), which is true of all simple planar graphs and does not use \(C_4\)-freeness.

---

## 6. Summary table

| ID | Statement (short) | Model | Claim level | Provenance | Encodable? | Caveat |
|---|---|---|---|---|---|---|
| PC1 | Girth is 3 or 5; not bipartite | every planar CE | CANDIDATE_LEMMA | Classical Euler | Yes, for a planar search | Not a proof of the planar conjecture; do not touch \(n=60\) |
| PC2 | C1 and C2 transfer by planarity-preserving reductions | Model P only | CANDIDATE_LEMMA, contingent | T-003 + planarity of deletion and 1-clique-sum | Yes, for a future Model P search | Does not transfer to Model CP; does not promote C1/C2 |
| PC3.P | A cubic Model P CE is 2-connected and has a 2-vertex-cut | cubic, Model P | CANDIDATE_LEMMA, contingent on HK + PC2.2 | Heckman–Krakovski + degree count \(2+2\neq 3\) | Yes, for a future cubic planar Model P search | HK not re-proved; aixiv claim not used |
| PC3.CP | 2-edge-connected with a 2-cut, or unique equal 2-degenerate bridge | Model CP | HYPOTHESIS (Thm 2.5 transfer) | T-018 Model C + planarity of stub-join + HK | Yes, for a future Model CP search only | Thm 2.5 not locked; unique-bridge alternative remains in CP |
| PC4 | \(m\le 15(n-2)/7\); excess \(\le(9n-60)/7\) | every planar CE, \(n\ge 4\) | CANDIDATE_LEMMA (application) | Dowden, JGT 2016, Thm 2 | Yes, for a planar search; vacuous for cubic \(n\ge 8\) | Not a new bound; arXiv proof read, journal PDF not line-checked |

---

## 7. What was not attempted

- No complete proof of the conjecture for planar graphs, and no discharging extension of Heckman–Krakovski off the 3-connected cubic case.
- No reopening of C1–C4, of the after-\(q=2\) compression in Theorem 2.3, or of the T-019 typo residual.
- PC2.1–PC2.3, PC3.P, PC3.CP, and the application of Dowden’s bound were left at their T-024 candidate strengths, except for the required wording fixes above. Lemma 2.1 and Corollary 2.2 were not transferred to Model P.
- Daniel–Shauger (planar claw-free) is inherited as an official-page listing only; it is not rewritten as a new condition, because the 2001 PDF was not fetched.
- The unverified aiXiv/Lean claim that drops 3-connectivity for cubic planar graphs is not used.
- Nothing was encoded into T-011 or T-012, and \(n=62\) was not authorised.
- No external-brain call was made.

---

## 8. Suggested next step

Send this patched file to REFEREE for a local re-check of the repaired PC1 S2, and of the PC2 contraction correction, the PC4 cubic-vacuity wording, and the PC1 S1 disconnected reduction. Keep the claim at `CANDIDATE_RESULT`. Do not treat the present write-up as a self-PASS. Leave T-011 and T-012 untouched, and do not encode any of PC1–PC4 into the running \(n=60\) job. No external-brain call is required for that re-check.
