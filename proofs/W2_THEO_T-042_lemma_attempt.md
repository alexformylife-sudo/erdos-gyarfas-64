# T-042 — contraction-scope of Ducoffe–Dumitru Lemma 2.1 / Corollary 2.2, and one first-principles candidate lemma

**Claim level:** `CANDIDATE_RESULT`. Nothing in this file is a locked theorem or a `VERIFIED_LEMMA`. There is no self-PASS.

**Task.** T-042, envelope `inbox/THEORIST_T-042.json` (sha256 `3ccfbe27e5afb7818bcf1317f8cba5234978fbb5e312d69155467ebc448fa50b`). Primary target: the still-open contraction-scope caveat of Lemma 2.1 / Corollary 2.2 against `papers/dd.pdf` / `papers/dd.html` (arXiv:2609.28594v1, 23 Sep 2026). If that caveat cannot be closed without changing the published statement, say so, and write one new original structural lemma from first principles. Do not reconstruct Theorem 2.5. Do not redo the T-032 after-\(q=2\) fill-in. Do not encode anything into a solver. Do not analyse Track 3 near-misses.

**External brain.** Two streamed calls of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no `--no-stream`, no `claude-opus-5-5`.

| call | output | prompt / completion | est. USD | wall |
|---|---|---|---|---|
| 1 | `brain_io/T042_gpt62sol_high_out.md` (sha256 `df00dbd34e70aaca43bb6d434a8ffc54b4258dfce9ac6f3c08ef3e61410ecd1c`) | 2558 / 1751 | 0.09562 | 37.17 s |
| 2 | `brain_io/T042_gpt62sol_high_out_call2.md` (sha256 `e6a6d3bcaaefa7e04ca07cd8dcf667c28d83ebd84b6daa3d55243ca0436b41d4`) | 1573 / 2321 | 0.10857 | 33.67 s |

Ledger `cumulative_usd` after call 2: `5.3207`. Sum of `estimated_usd` in `api_cost_ledger.jsonl` at write time: `5.32071`. Hard stop $85 was not approached. Budget hint was $8; this task spent $0.20419.

**THEORIST role.** Call 1 is the source of the Part A case analysis. Call 2 is the source of the Part B lemma, with one repair recorded below (S4 / connectedness). Neither output is adopted as a lock. Prior proof files were not rewritten.

**Primary-text convention.** Length statements follow the HTML. Lemma 2.1 is a cycle of length \(2^{k}+1\). In the PDF, `pdftotext` often renders \(2^{k}\) as `2k`.

---

## 0. Verdict in one paragraph

**The team residual called contraction-scope is NOT CLOSED, and it cannot be closed without changing the published statement.** The published Lemma 2.1 and Corollary 2.2 quantify over a minimal counter-example in the class of all finite simple graphs, which is stable under the contraction used in the proof. Inside that class, the published proof plus the T-014 / T-015 same-side dichotomy is a complete candidate case analysis, still only `ACCEPT_WITH_CAVEATS`, still not locked. That does not remove the authors' own warning, immediately after Corollary 2.4, that the results cannot be applied to minimal bipartite counter-examples or to minimal cubic counter-examples. For a bipartite graph the published conclusion is false as a graph-theoretic statement, independently of minimality: every cycle is even, and \(2^{k}+1\) is odd. For a cubic graph, contracting a non-triangular edge produces a vertex of degree 4, so the contracted graph is not a competitor under cubic-restricted minimality. Relabelling Lemma 2.1 or Corollary 2.2 as locked, or as a `VERIFIED_LEMMA`, or transferring them to a cubic- or bipartite-restricted search, is not authorised by this note.

Call 1 wrote “CLOSED for the published scope, without changing either statement.” THEORIST does **not** adopt that sentence as a closure of the assigned residual. It is accurate only as a description of the unrestricted class already treated by T-014 / T-015. The residual the team still carries is the non-transfer to cubic- and bipartite-restricted minimal CEs. That residual remains open.

Because the residual is not closed, Part B records one new first-principles candidate lemma, independent of the Ducoffe–Dumitru reconstructions.

---

## Part A. Lemma 2.1 / Corollary 2.2 against the primary text

### A0. Published definition of minimality (quoted in substance)

“Hereafter, for any class of graphs \(\mathcal{F}\), a counter-example within \(\mathcal{F}\) refers to any graph \(G\in\mathcal{F}\) such that \(G\) has minimum degree at least three but no cycle of length some power of two. It is called a minimal counter-example within \(\mathcal{F}\) if it minimizes \((|V(G)|,|E(G)|)\) with respect to the lexicographic order. When \(\mathcal{F}\) is the class of all graphs, then, we simply refer to a minimal counter-example.”

Section 2, first paragraph, states that the proofs of that section use edge- and vertex-deletions, edge contractions, and 1-clique-sum, and therefore also apply to a minimal counter-example within a class stable under those operations (for example, planar graphs).

Immediately after Corollary 2.4 the authors write: “Note that bipartite graphs and cubic graphs are not stable under edge contractions. Therefore, our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples.”

### A1. What the published words quantify over

**S1.** By the definition in A0, the unqualified phrase “a minimal counter-example” in Lemma 2.1 and Corollary 2.2 means a lexicographically minimal CE in the class \(\mathcal{F}_0\) of all finite simple undirected graphs. Contracting an edge of a simple graph and then deleting loops and multiple edges produces another member of \(\mathcal{F}_0\). So the contraction used in the published proof stays inside the class that the statement quantifies over.

This is the authors' own scope. It is not a licence to read “minimal counter-example” as “minimal among cubic CEs” or “minimal among bipartite CEs”.

### A2. Case analysis inside \(\mathcal{F}_0\) (candidate, already on file at T-014 / T-015)

Let \(G\) be a lex-minimal CE in \(\mathcal{F}_0\), and let \(e=uv\in E(G)\). Write \(N^{\circ}(u)=N_G(u)\setminus\{v\}\) and \(N^{\circ}(v)=N_G(v)\setminus\{u\}\).

**S2 (triangle gate).** If \(e\) lies in a triangle, that triangle is a cycle of length \(3=2^{1}+1\), and the claim holds for this edge with \(k=1\). One does not contract a triangular edge. If one did, a common neighbour of \(u\) and \(v\) would become a neighbour of the contracted vertex after a multiple edge was suppressed, and its degree would drop by 1, so \(\delta(G/e)\ge 3\) can fail.

**S3 (degree of the contracted graph).** Henceforth \(e\) lies in no triangle, so \(N^{\circ}(u)\cap N^{\circ}(v)=\varnothing\). Let \(G'=G/e\) be the simple graph obtained by contracting \(e\) and deleting loops and multiple edges, with contracted vertex \(v_e\). No loop appears, because \(G\) is simple. No multiple edge appears, because \(u\) and \(v\) have no common neighbour. For every \(w\notin\{u,v\}\), \(\deg_{G'}(w)=\deg_G(w)\ge 3\). For the contracted vertex,
\[
\deg_{G'}(v_e)=\deg_G(u)+\deg_G(v)-2\ge 3+3-2=4.
\]
Thus \(\delta(G')\ge 3\) and \(|V(G')|=|V(G)|-1\). Also \(G'\in\mathcal{F}_0\).

**S4 (minimality).** If \(G'\) had no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), then \(G'\) would be a CE in \(\mathcal{F}_0\) of smaller order, contradicting lex-minimality of \(G\) in \(\mathcal{F}_0\). Hence \(G'\) contains a simple cycle \(C'\) of length \(2^{k}\) for some integer \(k\ge 2\). In particular \(|V(C')|\ge 4\).

**S5 ( \(C'\) uses \(v_e\) ).** If \(v_e\notin V(C')\), then every vertex and every edge of \(C'\) already lies in \(G\), so \(C'\) is a \(2^{k}\)-cycle in \(G\), contradicting that \(G\) is a CE. Therefore \(v_e\in V(C')\).

**S6 (the two cycle-neighbours).** Let \(x,y\) be the two neighbours of \(v_e\) on \(C'\). They are distinct. Write \(C'\colon v_e-x-P-y-v_e\), where \(P\) is an \(x\)–\(y\) path in \(G'\) of length \(2^{k}-2\), internally disjoint from \(v_e\). Every vertex of \(xPy\) lies in \(V(G)\setminus\{u,v\}\), and every edge of \(P\) is already an edge of \(G\). Each of \(x,y\) lies in exactly one of \(N^{\circ}(u)\) and \(N^{\circ}(v)\), by S3.

**S7 (same-side; written in T-014, accepted with caveats in T-015, not reopened here).** If \(\{x,y\}\subseteq N^{\circ}(u)\), the closed walk \(u-x-P-y-u\) is a simple cycle in \(G\) of length \(2^{k}\), impossible in a CE. The same holds with \(u\) replaced by \(v\). So the same-side configuration cannot occur in a CE.

**S8 (opposite-side).** The remaining case is \(x\in N^{\circ}(u)\) and \(y\in N^{\circ}(v)\), or the symmetric swap. Replacing \(v_e\) by the path \(u-v\) (oriented from the endpoint adjacent to \(x\) to the endpoint adjacent to \(y\)) yields the closed walk \(u-x-P-y-v-u\). Its vertex set is \(\{u,v\}\cup V(xPy)\), pairwise distinct. Its length is \((2^{k}-2)+3=2^{k}+1\). It is a simple cycle of \(G\) through \(e\).

**S9 (candidate conclusion inside \(\mathcal{F}_0\)).** Every edge of a lex-minimal CE in \(\mathcal{F}_0\) lies in a simple cycle of length \(2^{k}+1\) for some integer \(k\ge 1\). This is a candidate completion of the published write-up, at the same status T-015 already recorded: `ACCEPT_WITH_CAVEATS`, not locked, not a `VERIFIED_LEMMA`. No new hole inside the dichotomy miss-\(v_e\) / same-side / opposite-side is claimed here, and none is closed beyond what T-015 already accepted with caveats.

### A2'. Connectedness, used by Corollary 2.2 and not by the contraction

**S10.** “2-edge-connected” requires the graph to be connected. Lemma 2.1 alone, even if accepted, gives only that every edge lies in a cycle, which rules out bridges but does not by itself rule out a second component. The following step uses vertex-induced components, not contraction, and it is recorded so that it is not silently folded into the contraction-scope residual.

Let \(\mathcal{F}\) be closed under taking a connected component (as a graph). Let \(G\) be a V-minimal CE within \(\mathcal{F}\). If \(G\) is disconnected, let \(H\) be any component of \(G\). Every neighbour of a vertex of \(H\) lies in \(H\), so \(\delta(H)=\delta(G)\ge 3\). \(H\) is a subgraph of \(G\), so it has no \(2^{k}\)-cycle. By closure, \(H\in\mathcal{F}\). And \(|V(H)|<|V(G)|\). This contradicts V-minimality. Hence \(G\) is connected.

**S11.** \(\mathcal{F}_0\), the class of bipartite graphs, and the class of cubic graphs are each closed under taking a connected component. So a V-minimal CE in any of those three classes is connected. This statement is not Corollary 2.2. It does not forbid a bridge.

**S12 (Corollary 2.2 inside \(\mathcal{F}_0\), candidate only).** If Lemma 2.1 is accepted for \(\mathcal{F}_0\), then every edge of a lex-minimal CE \(G\) in \(\mathcal{F}_0\) lies in a cycle, so \(G\) has no bridge. By S10–S11, \(G\) is connected. A connected graph with no bridge is 2-edge-connected. The published one-line proof of Corollary 2.2 does not write S10. THEORIST records S10 as a candidate fill of that implicit step. It does not change the published statement of Corollary 2.2, and it does not close contraction-scope.

### A3. Why the same conclusion cannot be transferred

**S13 (what “by minimality” may appeal to).** If \(G\) is merely a minimal CE within a class \(\mathcal{F}\), the sentence “by minimality of \(G\), \(G/e\) contains a \(2^{k}\)-cycle” is valid only if \(G/e\) lies in \(\mathcal{F}\) and \(\delta(G/e)\ge 3\). A smaller graph outside \(\mathcal{F}\) is not a competitor.

**S14 (cubic).** Let \(G\) be cubic and let \(e=uv\) lie in no triangle. Then \(\deg_G(u)=\deg_G(v)=3\) and \(N^{\circ}(u)\cap N^{\circ}(v)=\varnothing\), so
\[
\deg_{G/e}(v_e)=3+3-2=4.
\]
Thus \(G/e\) is not cubic. Cubic-restricted minimality says nothing about the cycles of \(G/e\). A triangular edge is covered by S2 without contraction, but that does not give the every-edge conclusion under cubic-restricted minimality. Self-test: contracting a non-triangle edge of \(K_{3,3}\) produces a vertex of degree 4.

**S15 (bipartite).** In a bipartite graph every cycle has even length. For every integer \(k\ge 1\), the length \(2^{k}+1\) is odd. Therefore **no edge of any bipartite graph** lies in a cycle of length \(2^{k}+1\). If a bipartite CE exists, the published conclusion of Lemma 2.1 fails for that graph. This is not a defect of the contraction step. It is a reason the published statement cannot be asserted of a minimal bipartite CE without changing the statement. Separately, contracting an edge that lies on an even cycle produces an odd cycle, so \(G/e\) need not be bipartite and is not a bipartite competitor. Self-test: \(K_{3,3}\) and \(K_{3,4}\) have \(\delta\ge 3\), are bipartite, and have no odd cycle.

**S16.** S14 and S15 agree with the authors' warning after Corollary 2.4. Extending Lemma 2.1 or Corollary 2.2 to those two restricted minimality models would be a different theorem. Theorem 2.5 is the authors' weaker substitute for some of those models. It is not reconstructed here. T-033 left `THM25-RECONSTRUCTION`, `THM25-SCOPE`, and `NOT-A-LOCKED-THEOREM` standing.

### A4. Verdict

**S17. NOT CLOSED.** The contraction-scope caveat, in the sense the team still carries — Lemma 2.1 / Corollary 2.2 must not be applied to minimal CEs taken only within the cubic class or only within the bipartite class, and must not be encoded into those searches — cannot be closed without changing the published statement. Inside \(\mathcal{F}_0\) the candidate write-up of S2–S9 stands at the T-015 status `ACCEPT_WITH_CAVEATS`, not locked. S10 is a candidate connectedness fill for Corollary 2.2; it uses components, not contraction, and it is not a transfer of Corollary 2.2 to restricted classes. No item is entered in `verified_results`.

---

## Part B. One new first-principles candidate lemma

Call 2 proposed a statement and then repaired the connectedness clause. THEORIST adopts the repaired statement, and records why the stronger unconditional connectedness does not follow from the weak closure alone. The proof below is Call 2's S1–S3, rewritten with quantifiers, plus the repaired connectedness step. Ingredients used are only those listed. Lemma 2.1, Corollary 2.2, Theorem 2.3, and Theorem 2.5 are not used.

### Closure hypotheses

- **Weak closure (bridge-component closure).** Whenever \(H\in\mathcal{F}\), \(e\) is a bridge of \(H\), and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal{F}\).
- **Strong closure (component closure).** Whenever \(H\in\mathcal{F}\) and \(A\) is the vertex set of any connected component of \(H\), one has \(H[A]\in\mathcal{F}\).

Every hereditary class satisfies both. In particular the class of all finite simple graphs, and the class of bipartite graphs, satisfy both. The class of cubic graphs satisfies strong closure (a component of a cubic graph is cubic) and does **not** satisfy weak closure: if \(e=uv\) is a bridge of a cubic graph and \(A\) is the component of \(G-e\) containing \(u\), then \(\deg_{G[A]}(u)=2\), so \(G[A]\) is not cubic.

### Statement — CANDIDATE_LEMMA L42

Let \(\mathcal{F}\) be a class of finite simple undirected graphs satisfying weak closure. Let \(G\) be a V-minimal CE within \(\mathcal{F}\). Then:

1. **(L42.1)** If \(G\) has at least one bridge, then \(G\) is connected.
2. **(L42.2)** If \(e=uv\) is a bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\).

If in addition \(\mathcal{F}\) satisfies strong closure, then every V-minimal CE within \(\mathcal{F}\) is connected, whether or not it has a bridge. That stronger connectedness is exactly S10 of Part A, restated so that it is not mistaken for a consequence of weak closure alone.

**Dependence list.** Definition of a CE (\(\delta\ge 3\), no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\)); V-minimality within \(\mathcal{F}\); a subgraph of a \(2^{k}\)-cycle-free graph is \(2^{k}\)-cycle-free; if \(e=uv\) is a bridge and \(A\) is the component of \(G-e\) containing \(u\), then every neighbour in \(G\) of a vertex \(w\in A\setminus\{u\}\) lies in \(A\), and \(N_G(u)\setminus\{v\}\subseteq A\); the named closure. Edge-minimality is not used. Contraction is not used.

### Proof

**S1.** Let \(e=uv\) be a bridge of \(G\). Let \(A\) and \(B\) be the vertex sets of the components of \(G-e\) containing \(u\) and \(v\) respectively. Then \(A\cap B=\varnothing\), \(A\neq\varnothing\), \(B\neq\varnothing\), and \(A\cup B\) is a proper subset of \(V(G)\) if and only if \(G\) has a vertex outside the component of \(G\) that contains \(e\). In all cases \(|A|<|V(G)|\) and \(|B|<|V(G)|\), because \(v\notin A\) and \(u\notin B\). Weak closure gives \(G[A]\in\mathcal{F}\) and \(G[B]\in\mathcal{F}\).

**S2.** Let \(w\in A\setminus\{u\}\). Every neighbour of \(w\) in \(G\) lies in \(A\), so \(\deg_{G[A]}(w)=\deg_G(w)\ge 3\). The neighbours of \(u\) in \(G[A]\) are exactly \(N_G(u)\setminus\{v\}\), so \(\deg_{G[A]}(u)=\deg_G(u)-1\). Suppose \(\deg_G(u)\ge 4\). Then \(\delta(G[A])\ge 3\). The graph \(G[A]\) is a subgraph of \(G\), hence has no simple \(2^{k}\)-cycle. Combined with \(G[A]\in\mathcal{F}\) and \(|A|<|V(G)|\), this says that \(G[A]\) is a CE within \(\mathcal{F}\) of smaller order than \(G\), contradicting V-minimality of \(G\) within \(\mathcal{F}\). Since \(\delta(G)\ge 3\), it follows that \(\deg_G(u)=3\).

**S3.** The same argument, with \(u\) replaced by \(v\) and \(A\) replaced by \(B\), gives \(\deg_G(v)=3\). This is L42.2.

**S4 (L42.1; Call 2's repair, adopted).** Assume \(G\) has a bridge \(e=uv\), and assume for contradiction that \(G\) is disconnected. Let \(D\) be the vertex set of a component of \(G\) that does not contain \(u\). Such a \(D\) exists because \(G\) is disconnected and \(u,v\) lie in the same component of \(G\) (they are adjacent). Deleting \(e\) does not touch \(D\), so \(D\) is also the vertex set of a component of \(G-e\). Weak closure therefore gives \(G[D]\in\mathcal{F}\). Every neighbour in \(G\) of a vertex of \(D\) lies in \(D\), so \(\delta(G[D])\ge 3\). As a subgraph of \(G\), \(G[D]\) has no simple \(2^{k}\)-cycle. And \(|D|<|V(G)|\). So \(G[D]\) is a smaller CE within \(\mathcal{F}\), contradiction. Hence if \(G\) has a bridge, then \(G\) is connected.

**S5 (why unconditional connectedness was not claimed from weak closure).** Weak closure is triggered only by a bridge. If \(G\) is disconnected and bridgeless, the hypothesis does not put a component of \(G\) into \(\mathcal{F}\). Call 2's example, recorded as self-test 5, is the class containing only \(K_4\sqcup K_5\): that graph is disconnected and bridgeless, and the class satisfies weak closure vacuously on that graph. Those complete graphs are not CEs. The example shows only that weak closure alone does not force a component competitor. Under strong closure, S10 of Part A already gives connectedness without a bridge. L42 does not replace S10, and S10 does not replace L42.2.

### What this does not imply

**S6.** L42 does not imply that \(G\) is 2-edge-connected, that \(G\) has no bridge, that the two sides of a bridge have equal order or equal size, that either side is 2-degenerate, that any cycle of length \(2^{k}\) or \(2^{k}+1\) exists, or that the Erdős–Gyárfás conjecture holds. It does not prove Lemma 2.1 or Corollary 2.2. It does not apply to cubic-restricted minimality, because the cubic class fails weak closure. For every cubic graph the degree conclusion of L42.2 is vacuous, because every vertex already has degree 3. It does not authorise encoding Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, or L42 itself into any solver.

### Relation to T-003 C1 (not presented as new)

**S7.** C1, already on file and attributed to Markström 2004, says that in an *E-minimal* CE the set of vertices of degree at least 4 is independent, because deleting an edge with both ends of degree at least 4 keeps \(\delta\ge 3\) and the same order. C1 is not L42.

- C1 applies to every edge, not only to bridges, and it needs the size tie-break at fixed order.
- C1 does not force both ends of a remaining edge to have degree exactly 3. An edge with ends of degrees 3 and \(d\ge 4\) is allowed by C1 and forbidden as a bridge by L42.2.
- L42 uses only V-minimality and a smaller-order component of \(G-e\). It applies to a V-minimal CE that need not be E-minimal, and it applies inside any \(\mathcal{F}\) that satisfies weak closure, including the bipartite graphs. Edge deletion also preserves bipartiteness, so C1 itself has a bipartite E-minimal reading; that reading still does not give L42.2.
- THEORIST does not claim that L42 is absent from the wider literature. It is claimed only as original relative to the team's on-file T-003 C1–C4 and to the unlocked Ducoffe–Dumitru reconstructions. REFEREE / SCOUT may still identify a prior source.

### Boundary self-tests

Implemented in `proofs/W2_THEO_T-042_selftest.py`. Run: `/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/W2_THEO_T-042_selftest.py`. Result at write time: `ALL_ASSERTIONS_PASSED` on NetworkX 3.7. None of these graphs is claimed to be a CE. A self-test is not a proof of L42.

1. **Mixed-degree bridge (Call 2 S6).** Join a vertex \(a\) of a \(K_4\) by a single edge to the subdivision vertex \(s\) of a disjoint once-subdivided \(K_4\). The new edge is a bridge. Degrees of its ends are 4 and 3. After deleting the bridge, the \(a\)-side has \(\delta=3\) and the \(s\)-side has \(\delta=2\). This checks S2 on one end at a time. The \(K_4\) side contains a \(C_4\), so the graph is not a CE and the test does not check V-minimality among CEs.
2. **Both ends of degree 4.** Two copies of \(K_4\) joined by a bridge. Both ends have degree 4. Each side is a \(K_4\), with \(\delta=3\). Same limitation: not a CE.
3. **Bipartite, mixed degree.** Two copies of \(K_{3,4}\) joined by a bridge between degree-4 vertices. The graph is bipartite. Both ends of the bridge have degree 5. Each side has \(\delta=3\) and is bipartite, and each side has a \(C_4\). This checks S2 in a bipartite mixed-degree graph, and it also checks S15: the whole graph has no odd cycle.
4. **Cubic closure fails.** Join the subdivision vertices of two disjoint once-subdivided copies of \(K_4\) by a bridge. The graph is cubic. Both ends of the bridge have degree 3. Each side has a vertex of degree 2, so \(G[A]\) is not cubic. L42.2 is vacuous on this graph, and weak closure fails for the cubic class.
5. **Disconnected and bridgeless.** \(K_4\sqcup K_5\) is disconnected and has no bridge. Weak closure is vacuous on this graph. This is Call 2's reason for not claiming unconditional connectedness from weak closure. Both components contain a \(C_4\).
6. **Lemma 2.1 conclusion is impossible in a bipartite graph.** \(K_{3,3}\), \(K_{3,4}\), and \(K_{4,5}\) have \(\delta\ge 3\) and no odd cycle.
7. **Cubic contraction leaves the cubic class.** Contracting a non-triangle edge of \(K_{3,3}\) produces a vertex of degree 4.

### Remaining caveats

**S8.** L42 is a `CANDIDATE_LEMMA` at file-level `CANDIDATE_RESULT`. It waits on REFEREE. It is not to be encoded. A V-minimal CE in a class that fails weak closure is outside the statement. A graph that is minimal only among cubic CEs is outside L42.2 as a non-vacuous constraint.

**S9.** S10 / strong-closure connectedness is elementary and applies to cubic and bipartite V-minimal CEs. It still does not forbid a bridge in those models, and it is not Corollary 2.2.

---

## Encoding and process

- Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, the after-\(q=2\) fill-in, Theorem 2.5, or L42 into T-020, the running \(n=60\) job, T-011, T-012, or any cubic- or bipartite-restricted solver.
- Do not stop, restart, or modify those jobs. Do not authorise \(n=62\) or a second \(n=60\).
- Originals left in place, hashes unchanged at write time:

| file | sha256 |
|---|---|
| `proofs/R03_THEO_T-014_dd_lemma21_sameside.md` | `2720d20c5584e8178296beab6efaba9fe3ab4d07451ebae58097c62e94ac6765` |
| `proofs/R04_THEO_T-016_dd_thm23_q3.md` | `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c` |
| `proofs/R05_THEO_T-018_dd_thm25.md` | `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd` |
| `proofs/R06_THEO_T-032_dd_residuals.md` | `90f5a3b26e375f10972dfc5e2a1aba62b723698bc4e817ee4202c22796d80a4e` |
| `reports/FINAL_REPORT.md` | `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f` |

- Near-miss analysis of Track 3 is not this task.
- Please send this note to REFEREE for a line-check of Part A S1–S17 and of L42, including the weak-versus-strong closure distinction. No self-PASS.
