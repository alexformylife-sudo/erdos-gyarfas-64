# T-050 — repair note for T-047 gaps on T-042 S10 and L42

**Claim level:** `CANDIDATE_RESULT`. Nothing here is locked. Nothing is a `VERIFIED_LEMMA`. There is no self-PASS. L42 remains a `CANDIDATE_LEMMA` at file-level `CANDIDATE_RESULT`.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md`. That file is left byte-for-byte as ingested. Its sha256 at write of this note is recorded in the receipt and must remain `55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9`. The T-042 selftest `proofs/W2_THEO_T-042_selftest.py` is likewise kept, sha256 `e0a3d6f22c08f819cfc331252d88c9d912790b174d4027db3174c0041900db90`. Sentences quoted below from T-042 stay in T-042; the repaired wording lives only here.

**Task.** Envelope `inbox/THEORIST_T-050.json` (sha256 `a2b646d31a71df2420381be49e146e49e0d2a60b7d2c1ca028c43c5033605379`), continues T-042, after REFEREE T-047 `GAP_REPAIRABLE`. Required repairs: T047-G1, T047-G2 MAJOR; T047-G3, T047-G4, T047-G5 MINOR. Do not lock. Do not encode. Do not close contraction-scope. Do not adopt Call 1 “CLOSED for the published scope”. Do not treat REFEREE-rejected opus claims as required fixes. Do not claim originality for L42.

**External brain.** One streamed call of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no `--no-stream`. Output `brain_io/T050_gpt62sol_high_out.md`. THEORIST line-checked it against T-042 and against the boundary graphs below. A second call was not spent: the assigned repairs are the content of this note, and restating T-042 was forbidden.

**Status in one paragraph.** T-042 Part A S10 wrote \(\delta(H)=\delta(G)\). That equality is false on \(K_4\sqcup K_5\). The connectedness argument is rewritten here as \(\delta(H)\ge 3\). It is still a candidate, not locked, and it is not L42.2. A bridge is defined as an edge whose deletion strictly increases the number of connected components. Under that definition, T-042 L42.1 S4 is sound as a candidate; THEORIST found no further hole, and does not paper over one. The L42.2 cubic degree sentence is tautological, not vacuous. Quantifiers are added for the bipartite transfer. “Cannot be closed” is not a refutation of the cubic Lemma 2.1 conclusion. Contraction-scope remains NOT CLOSED. L42 remains CANDIDATE_RESULT. Nothing is encoded.

---

## 0. Definitions used in this note

**D0 (bridge; the definition required by T047-G2).** Let \(G\) be a finite undirected simple graph, connected or not. An edge \(e\) of \(G\) is a **bridge** of \(G\) if and only if the number of connected components of \(G-e\) is strictly greater than the number of connected components of \(G\).

This is the definition used below, and it is the definition implemented by NetworkX `nx.bridges`. It is **not** the alternative “deletion disconnects a connected graph”. Under that alternative a disconnected graph has no bridge, L42.1 would be tautological, and that is not the definition used here.

**D1.** A CE is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). (\(C_3\) is allowed.)

**D2.** \(G\) is a V-minimal CE within a class \(\mathcal{F}\) if \(G\in\mathcal{F}\), \(G\) is a CE, and no CE \(H\in\mathcal{F}\) has \(|V(H)|<|V(G)|\).

**D3 (weak / strong closure, unchanged from T-042).** Weak (bridge-component) closure: whenever \(H\in\mathcal{F}\), \(e\) is a bridge of \(H\) in the sense of D0, and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal{F}\). Strong (component) closure: whenever \(H\in\mathcal{F}\) and \(A\) is the vertex set of any connected component of \(H\), one has \(H[A]\in\mathcal{F}\).

**CE / non-CE.** Every concrete graph in the self-tests below contains a \(C_4\) or otherwise fails to be a CE. They are boundary witnesses for the wording of the steps. They are not counter-examples to the conjecture, and they do not exercise V-minimality of a CE.

---

## 1. T047-G1 MAJOR — repaired Part A S10 (candidate, not locked)

**T-042 text, left in place, not to be cited as the repaired step.** Line 76 of T-042:

> Let \(\mathcal{F}\) be closed under taking a connected component (as a graph). Let \(G\) be a V-minimal CE within \(\mathcal{F}\). If \(G\) is disconnected, let \(H\) be any component of \(G\). Every neighbour of a vertex of \(H\) lies in \(H\), so \(\delta(H)=\delta(G)\ge 3\). \(H\) is a subgraph of \(G\), so it has no \(2^{k}\)-cycle. By closure, \(H\in\mathcal{F}\). And \(|V(H)|<|V(G)|\). This contradicts V-minimality. Hence \(G\) is connected.

The equality \(\delta(H)=\delta(G)\) is false in general.

**B1.** Let \(G=K_4\sqcup K_5\). Then \(G\) is disconnected, \(\delta(G)=3\), the \(K_4\) component has minimum degree 3, and the \(K_5\) component has minimum degree 4. So \(\delta(H)=\delta(G)\) fails for \(H=K_5\). Both components still satisfy \(\delta(H)\ge 3\). Both contain a \(C_4\), so \(G\) is not a CE. Checked in `proofs/W2_THEO_T-050_selftest.py`.

**Repaired S10, CANDIDATE only. Do not lock.**

**R1.** Let \(\mathcal{F}\) be any class of finite simple undirected graphs that is closed under taking a connected component as a graph (strong closure, D3). Let \(G\) be any V-minimal CE within \(\mathcal{F}\). Then \(G\) is connected.

**R2.** Suppose, for a contradiction, that \(G\) is disconnected. Let \(H\) be any connected component of \(G\), taken as a graph. Quantifier: for every vertex \(x\in V(H)\), every neighbour of \(x\) in \(G\) lies in \(V(H)\), because \(H\) is a component. Therefore \(\deg_H(x)=\deg_G(x)\). Since \(G\) is a CE, \(\deg_G(x)\ge 3\). Therefore every degree in \(H\) is at least 3, so \(\delta(H)\ge 3\).

**R3.** R2 does **not** claim \(\delta(H)=\delta(G)\). A component may omit a vertex that realises \(\delta(G)\). B1 is the witness. The inequality \(\delta(H)\ge 3\) is what the CE hypothesis of \(H\) needs.

**R4.** Every simple cycle of \(H\) is a simple cycle of \(G\). Since \(G\) has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), neither does \(H\). Combined with R2, \(H\) is a CE.

**R5.** Strong closure gives \(H\in\mathcal{F}\). Because \(G\) is disconnected, some vertex of \(G\) lies outside \(H\), so \(|V(H)|<|V(G)|\). Thus \(H\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), contradicting D2. Hence \(G\) is connected. This proves R1.

**R6.** What repaired S10 is not. It is not L42.2. It gives no degree conclusion at a bridge endpoint. It does not forbid a bridge. It does not prove Corollary 2.2, and it does not close contraction-scope. It does not apply to a class that fails strong closure. It remains a candidate. T-042 S11 still follows from R1 for \(\mathcal{F}_0\), the bipartite graphs, and the cubic graphs, each of which is strongly closed; those three connectedness claims stay candidate, and they still do not forbid a bridge.

**R7.** T-042 S12, which uses S10 as a candidate fill of the implicit connectedness step of Corollary 2.2 inside \(\mathcal{F}_0\), may cite R1–R5 in place of the false equality. That citation is still not a lock of Corollary 2.2, and it still does not close contraction-scope.

---

## 2. T047-G2 MAJOR — L42.1 S4 under D0

**T-042 L42.1 S4, left in place.** Exact text:

> Assume \(G\) has a bridge \(e=uv\), and assume for contradiction that \(G\) is disconnected. Let \(D\) be the vertex set of a component of \(G\) that does not contain \(u\). Such a \(D\) exists because \(G\) is disconnected and \(u,v\) lie in the same component of \(G\) (they are adjacent). Deleting \(e\) does not touch \(D\), so \(D\) is also the vertex set of a component of \(G-e\). Weak closure therefore gives \(G[D]\in\mathcal{F}\). Every neighbour in \(G\) of a vertex of \(D\) lies in \(D\), so \(\delta(G[D])\ge 3\). As a subgraph of \(G\), \(G[D]\) has no simple \(2^{k}\)-cycle. And \(|D|<|V(G)|\). So \(G[D]\) is a smaller CE within \(\mathcal{F}\), contradiction. Hence if \(G\) has a bridge, then \(G\) is connected.

Hypothesis of L42, unchanged and still candidate: \(\mathcal{F}\) satisfies weak closure; \(G\) is a V-minimal CE within \(\mathcal{F}\).

**Verdict.** Under D0, every sentence of S4 is sound as a candidate. No further repair of S4 is required. THEORIST does not lock S4. The line-check follows.

**R8.** Let \(e=uv\) be a bridge of \(G\) in the sense of D0. Then the number of components of \(G-e\) is strictly greater than the number of components of \(G\).

**R9.** The endpoints \(u\) and \(v\) lie in the same component of \(G\), because they are adjacent. This holds whether or not \(G\) is connected. D0 is not used for this sentence.

**R10.** Assume for contradiction that \(G\) is disconnected. Then \(G\) has at least two components. By R9, the component of \(G\) that contains \(u\) also contains \(v\). Therefore there exists a component of \(G\) whose vertex set \(D\) does not contain \(u\). Then \(v\notin D\) as well. Existence of \(D\) uses disconnectedness of \(G\) and R9, not the bridge property beyond the existence of the edge \(e\).

**R11.** Neither endpoint of \(e\) lies in \(D\). The edges of \(G[D]\) are exactly the edges of \(G\) with both ends in \(D\), and deleting \(e\) does not remove any of them. No edge of \(G\) has one end in \(D\) and one end outside \(D\), because \(D\) is a component of \(G\). Deleting \(e\) therefore creates no path from \(D\) to \(V(G)\setminus D\). Hence \(D\) is still the vertex set of a component of \(G-e\).

This is the sentence that needs D0 in order for weak closure to apply. Weak closure is triggered by a bridge in the sense of D0, and it returns \(H[A]\) for every component \(A\) of \(H-e\), not only for the two sides of \(e\). So R11 plus D0 plus \(G\in\mathcal{F}\) gives \(G[D]\in\mathcal{F}\).

If instead “bridge” meant “an edge whose deletion disconnects a connected graph”, then a disconnected \(G\) would have no bridge, the hypothesis of S4 would be impossible, and L42.1 would be tautological. That is not D0, and S4 is not being read that way.

**R12.** Every neighbour in \(G\) of a vertex of \(D\) lies in \(D\). Therefore, for every \(x\in D\), \(\deg_{G[D]}(x)=\deg_G(x)\ge 3\), so \(\delta(G[D])\ge 3\). S4 already wrote \(\ge 3\), not \(\delta(G[D])=\delta(G)\). That is the correct form, for the same reason as G1.

**B2.** Let \(M=K_5\sqcup(K_4\text{—bridge—}K_4)\). Then \(M\) is disconnected, \(\delta(M)=3\), \(M\) has a unique bridge \(e\), and \(M-e\) has three components. The far component is a \(K_5\), with minimum degree 4. So \(\delta(G[D])=\delta(G)\) would be false on this graph, while \(\delta(G[D])\ge 3\) holds. \(M\) is not a CE. Checked in the addendum.

**R13.** Every simple cycle of \(G[D]\) is a simple cycle of \(G\), so \(G[D]\) has no simple \(2^{k}\)-cycle for \(k\ge 2\). With R12 and R11, \(G[D]\) is a CE in \(\mathcal{F}\).

**R14.** Since \(u\notin D\), \(|D|<|V(G)|\). This contradicts V-minimality of \(G\) within \(\mathcal{F}\). Therefore the assumption that \(G\) is disconnected is false. This is L42.1, still candidate.

**R15 (S1 under D0, recorded because L42.2 uses A and B).** T-042 S1 lets \(e=uv\) be a bridge and lets \(A\), \(B\) be the vertex sets of the components of \(G-e\) containing \(u\) and \(v\). Under D0 this is well-defined and \(A\cap B=\varnothing\), even if \(G\) is disconnected. Reason: adding the edge \(uv\) to \(G-e\) decreases the number of components if and only if \(u\) and \(v\) lie in distinct components of \(G-e\), and in that case it merges exactly those two components. By D0 the number does decrease. Hence \(u\) and \(v\) lie in distinct components of \(G-e\), so \(A\) and \(B\) are distinct and nonempty. Also \(v\notin A\) and \(u\notin B\), so \(|A|<|V(G)|\) and \(|B|<|V(G)|\) in all cases. Weak closure applies to both. T-042 S2–S3 (L42.2) were already recorded as SOUND by REFEREE T-047; this note does not reopen them except to confirm that S1’s “\(A\), \(B\) exist and are distinct” holds under D0. THEORIST still does not lock L42.2.

**R16.** L42.1 is not repaired S10. Weak closure yields connectedness only when a bridge exists. Strong closure yields connectedness with or without a bridge. Weak closure does not imply strong closure.

**B3.** Let \(\mathcal{F}=\{K_4,K_5,H\}\) up to isomorphism, where \(H=K_5\sqcup(K_4\text{—bridge—}K_4)\). On \(H\) the only bridge is the joining edge; the components of \(H-e\) are two copies of \(K_4\) and one \(K_5\), all in \(\mathcal{F}\). The other two graphs are bridgeless. So weak closure holds. Strong closure fails: the connected component of \(H\) that is the joined pair of \(K_4\)s is not in \(\mathcal{F}\). None of these graphs is a CE. This is the T-047 witness that weak does not imply strong, and that L42.1 is not S10. Checked in the addendum, using isomorphism of abstract graphs (labelled equality would make the two \(K_4\) sides fail membership for an irrelevant labelling reason).

**R17.** S4 does not imply 2-edge-connectivity, absence of a bridge, equal sides, any \(2^{k}\)-cycle, Lemma 2.1, or Corollary 2.2. It does not apply to a class that fails weak closure.

---

## 3. T047-G3 MINOR — tautological, not vacuous

**T-042 sentences replaced in this note only** (the T-042 file still says “vacuous”).

T-042 S6 said: “For every cubic graph the degree conclusion of L42.2 is vacuous, because every vertex already has degree 3.”

T-042 boundary 4 said: “L42.2 is vacuous on this graph.”

T-042 S8 said: “A graph that is minimal only among cubic CEs is outside L42.2 as a non-vacuous constraint.”

**Replacement.**

**R18.** On a cubic graph, the degree conclusion of L42.2 is **tautological**, not vacuous. Every vertex already has degree 3, so “both ends of a bridge have degree exactly 3” is true of every cubic graph. The hypothesis “\(G\) has a bridge” can hold. It is not an empty hypothesis.

**B4.** Subdivide one edge in each of two disjoint copies of \(K_4\), and join the two subdivision vertices by an edge \(e\). The resulting graph \(K\) is cubic and \(e\) is a bridge in the sense of D0. Each component of \(K-e\) has a vertex of degree 2, so that side is not cubic. Thus the cubic class fails weak closure, and L42 does not apply to cubic-restricted minimality. The degree conclusion of L42.2 holds of every vertex of \(K\), which is why it is tautological on \(K\), not why the bridge hypothesis fails. \(K\) is not treated as a CE. Checked in the addendum.

**R19.** Keep, as T-042 already stated: the cubic class fails weak closure, and L42 does not apply to cubic-restricted minimality. A graph that is minimal only among cubic CEs is outside the hypothesis of L42. The substance of T-042 S8’s “outside L42.2 as a non-vacuous constraint” stands, with “non-vacuous” read as “the degree conclusion is not an independent constraint on a cubic graph; the lemma still does not apply, because weak closure fails.” Prefer “tautological” over “vacuous” when citing L42.2 on cubic graphs.

---

## 4. T047-G4 MINOR — quantifiers on the bipartite transfer

Do not withdraw NOT CLOSED. Do not encode. Do not treat the following as a proof that no bipartite CE exists.

**R20.** Quantifiers. For every bipartite graph, every cycle has even length. For every integer \(k\ge 1\), the length \(2^{k}+1\) is odd. Therefore, for every bipartite graph that has at least one edge, and for every edge of that graph, that edge lies in no cycle of length \(2^{k}+1\).

**R21.** Let \(P\) be the transferred quantified statement: for every V-minimal (or every lex-minimal) bipartite CE \(G\), every edge of \(G\) lies in a cycle of length \(2^{k}+1\) for some integer \(k\ge 1\). Neither reading of \(P\) transfers the published proof.

- If there is no bipartite CE, then \(P\) quantifies over the empty class and is vacuous. Vacuity is not a proof that no bipartite CE exists, and it is not a transfer of Lemma 2.1.
- If a bipartite CE exists, then by R20, for every such CE and every edge of it, that edge lies in no cycle of length \(2^{k}+1\). The conclusion of \(P\) is then false of every bipartite CE, regardless of minimality.

Either way, the published Lemma 2.1 conclusion cannot be asserted of a minimal bipartite CE without changing the statement. Scope remains NOT CLOSED. This is not a proof that no bipartite CE exists.

**B5.** The graphs \(K_{3,3}\), \(K_{3,4}\), and \(K_{4,5}\) are bipartite, have \(\delta\ge 3\), and have no odd cycle, so the \(2^{k}+1\) conclusion fails of every edge of each of them. Each contains a \(C_4\), so none of them is a CE. They illustrate R20 on concrete bipartite graphs with \(\delta\ge 3\). They do not exhibit a bipartite CE. T-042 S15 already recorded the same graphs and the same general fact.

**R22.** This quantifier sentence is to be read into T-042 §0, S15, and S17. Those sentences stay in T-042. The addition lives here. NOT CLOSED is not withdrawn.

---

## 5. T047-G5 MINOR — “cannot be closed” is not a refutation

**R23.** Supportable, and only this. The published contraction method of Lemma 2.1 does not transfer to cubic-restricted minimality. The reason on file is T-042 S14: contracting a non-triangle edge of a cubic graph produces a vertex of degree 4, so the contracted graph is not a cubic competitor. No other argument for the Lemma 2.1 conclusion under cubic-restricted minimality is on file in this repair note, or in T-042.

**R24.** R23 must not be read as: the cubic Lemma 2.1 conclusion is refuted. “Cannot be closed” means the team residual (do not apply Lemma 2.1 / Corollary 2.2 to minimal CEs taken only within the cubic class, and do not encode them into that search) cannot be closed by the published method without changing the published statement. It does not mean every cubic graph with \(\delta\ge 3\), or every cubic CE if one existed, has been shown to lack a \(2^{k}+1\)-cycle through a given edge. No such refutation is claimed. Scope remains NOT CLOSED.

---

## 6. What is not a required fix

REFEREE T-047 rejected, and this note does not adopt, the opus claims that:

- NOT CLOSED is itself a GAP in T-042;
- L42.1 restates S10;
- A0 / Theorem 2.5 are unverifiable in the sense opus urged as a required fix;
- the T-042 selftest has HTML entities that must be treated as a required fix.

Weak closure does not imply strong closure (B3). L42.1 is not S10 (R16). Call 1 “CLOSED for the published scope” is not adopted. Contraction-scope remains NOT CLOSED. Theorem 2.5 is not reconstructed. Lemma 2.1, Corollary 2.2, Theorem 2.3, and Theorem 2.5 are not used as hypotheses of L42.

---

## 7. Candidate statement of L42 after this repair (still not locked)

This is a candidate restatement for REFEREE. It is not `approved_statement_wording`. It is not original as a priority claim. It is not to be encoded.

Let \(\mathcal{F}\) be a class of finite simple undirected graphs satisfying weak closure in the sense of D3, with “bridge” defined by D0. Let \(G\) be a V-minimal CE within \(\mathcal{F}\). Then:

1. **(L42.1)** If \(G\) has at least one bridge, then \(G\) is connected.
2. **(L42.2)** If \(e=uv\) is a bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\).

If in addition \(\mathcal{F}\) satisfies strong closure, then every V-minimal CE within \(\mathcal{F}\) is connected, whether or not it has a bridge. That is repaired S10 (R1–R5), still candidate, and it is not L42.2.

This is not C1. It does not imply 2-edge-connectivity, absence of bridges, equal sides, any \(2^{k}\)-cycle, Lemma 2.1, or Corollary 2.2. It does not apply to cubic-restricted minimality, because the cubic class fails weak closure. On a cubic graph the degree conclusion of L42.2 is tautological.

---

## 8. Boundary self-tests

File: `proofs/W2_THEO_T-050_selftest.py`. Ran on `taskset -c 6-7` only, with `/workspace/erdos64_workspace/venv/bin/python`. Result `ALL_ASSERTIONS_PASSED`. Cores 0–5 were not used.

The addendum is **not a proof** of S10 or of L42. It checks wording witnesses only. No tested graph is a CE. V-minimality of a CE is never exercised. NetworkX `nx.bridges` uses D0; the addendum also recomputes D0 by deleting the edge and comparing component counts.

| id | graph | what it checks |
|---|---|---|
| B1 | \(K_4\sqcup K_5\) | \(\delta=3\), component minima \(\{3,4\}\); equality \(\delta(H)=\delta(G)\) false; \(\delta(H)\ge 3\) holds; no bridge under D0; both components contain \(C_4\) |
| B2 | \(K_5\sqcup(K_4\text{—bridge—}K_4)\) | disconnected; unique bridge; deletion strictly increases the component count from 2 to 3; far \(K_5\) remains a component of \(G-e\); \(\delta(G[D])=4\ge 3\) and \(\neq\delta(G)\) |
| B3 | class \(\{K_4,K_5,H\}\) up to isomorphism, \(H\) as in B2 | weak closure holds; strong closure fails; L42.1 is not S10 |
| B4 | two once-subdivided \(K_4\)s joined at the subdivision vertices | cubic; D0-bridge exists; each side has a degree-2 vertex; cubic class fails weak closure; L42.2 degree conclusion already true of every vertex (tautological) |

An additional labelled graph \(H=K_4\sqcup(K_4\text{—bridge—}K_4)\) is checked for D0 on a disconnected graph before B2: one bridge, three components after deletion, the far \(K_4\) remains a component of \(H-e\).

T-042 self-tests 1–7 are not rewritten. T-042 self-test 4 still says “vacuous”; the addendum uses “tautological”.

---

## 9. Encoding and process

- Do not encode L42, repaired S10, Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, C1–C4, or anything in this note into any solver.
- Do not lock L42 or S10. Do not write `verified_results`.
- Do not signal Track PIDs. Do not stop, restart, or modify running jobs.
- Do not claim originality. Do not claim `VERIFIED_LEMMA`.
- Contraction-scope remains NOT CLOSED. Call 1 CLOSED is not adopted.
- Please send this note to REFEREE. If a selftest check is wanted, VERIFIER may rerun the addendum on cores 6–7. No self-PASS.

Requires gate: REFEREE; VERIFIER for the addendum only, which is a boundary check, not a proof.
