Line-check the NEW wording note (Document A) against the cited proof steps (Documents B, C, D). There is no new proof step claimed in Document A. Decide, separately, whether you would accept Statement (A) word for word, and whether you would accept Statement (B) word for word, as candidate statements whose proofs are exactly the cited steps. Also attack every scope sentence, the heading CANDIDATE_LEMMA, the relation paragraphs, and the bipartite / cubic / NOT CLOSED paragraphs.

Required questions, answer each with SOUND, GAP, or FALSE and a critique:
Q1. Are (A) and (B) now separate? Does (A) add a strong-closure hypothesis? Does (B) add a weak-closure hypothesis?
Q2. Does Statement (A), hypothesis plus conclusions L42.1 and L42.2, match the proof in Document B R8-R15 plus Document C S1-S3, under D0 only and weak closure only?
Q3. Does Statement (B), hypothesis plus conclusion "G is connected", match Document B R1-R5, with the degree step delta(H) >= 3 rather than delta(H) = delta(G)?
Q4. Is the claim that F0, the bipartite graphs, and the cubic graphs are each strongly closed SOUND? Does (B) therefore apply to V-minimal CEs in each of those three classes, including the cubic class? Does (B) forbid a bridge?
Q5. Does Document A incorrectly present Document B section 7 (the "in addition" sentence that conjoins weak and strong closure) as R1?
Q6. Is the sentence "(A) does not apply to cubic-restricted minimality" SOUND, and is it kept off (B)? Is the cubic L42.2 tautology remark SOUND, and is it kept off (B) and off R1?
Q7. Are the non-claim paragraphs explicitly not a proved independence? Are "equal order" and "equal size" defined?
Q8. Bipartite P: empty case vacuously true; nonempty case conclusion false of every bipartite CE; neither is a proof of nonexistence; P is not to be written as equivalent to nonexistence. Is that SOUND? Must contraction-scope stay NOT CLOSED? Must Call 1 CLOSED not be adopted?
Q9. Cubic "cannot be closed" is not a refutation of the Lemma 2.1 conclusion, and is not a statement that (B) fails on the cubic class. SOUND?
Q10. Is the heading CANDIDATE_LEMMA an overclaim of lock, verification, or originality, given the file's claim-level paragraph?
Q11. Is "(A) is not C1" SOUND against Document D?
Q12. Would you accept Statement (A) hypothesis+conclusions word for word? Would you accept Statement (B) hypothesis+conclusion word for word? If not, quote the exact words that block acceptance.
Q13. Any other overclaim or gap in Document A, including the dependence paragraphs.

Return a structured audit. Do not write an approved locked theorem. Keep NOT CLOSED. Do not adopt CLOSED.

====================
DOCUMENT A. Wording note under audit.
====================

# T-052 — split candidate wording of L42 (weak closure) and repaired S10 / R1 (strong closure alone)

**Claim level:** `CANDIDATE_RESULT`. Neither statement below is locked. Neither is a `VERIFIED_LEMMA`. There is no self-PASS. There is no `approved_statement_wording`. This file does not create one. Originality is not claimed.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md` or `proofs/W2_THEO_T-050_L42_repair.md`. Cite T-050 R1–R5, D0–D3, R8–R15, and R18–R21 for the repaired steps. Do **not** cite unrepaired T-042 S10 (`\delta(H)=\delta(G)`) as the repaired connectedness step. T-042 still contains that equality and the word “vacuous”.

**Task.** Envelope `inbox/THEORIST_T-052.json`. Continues T-050. REFEREE T-051 ingested as `OVERCLAIM_ONLY` / `CANDIDATE_RESULT`, with `approved_statement_wording` null. Required here: T051-W1, T051-W2, T051-W3. T051-W4 skipped (optional, does not affect either statement). Brain not used: no mathematical hole in R1 versus L42 was found; this is the wording split REFEREE already specified.

**Why T-050 section 7 is not restated as-is.** That section states L42 under weak closure, then says: if in addition \(\mathcal{F}\) satisfies strong closure, every V-minimal CE in \(\mathcal{F}\) is connected, and calls that repaired S10. The “in addition” sentence sits under the L42 hypothesis, so it requires **both** closures. Repaired S10 / R1 requires only strong closure. The combined sentence is true, but it does not restate R1, and it does not cover the cubic class. The two statements are therefore written separately below.

---

## 0. Definitions, as in T-050 (not restated from unrepaired T-042 S10)

**D0.** An edge \(e\) of a finite undirected simple graph \(G\), connected or not, is a bridge of \(G\) if and only if the number of connected components of \(G-e\) is strictly greater than the number of connected components of \(G\).

**D1.** A CE is a finite simple undirected graph with \(\delta\ge 3\) and with no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\).

**D2.** \(G\) is a V-minimal CE within \(\mathcal{F}\) if \(G\in\mathcal{F}\), \(G\) is a CE, and no CE in \(\mathcal{F}\) has smaller order.

**D3.** Weak closure: whenever \(H\in\mathcal{F}\), \(e\) is a D0-bridge of \(H\), and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal{F}\). Strong closure: whenever \(H\in\mathcal{F}\) and \(A\) is the vertex set of any connected component of \(H\), one has \(H[A]\in\mathcal{F}\).

**Side of a D0-bridge.** If \(e=uv\) is a D0-bridge of \(G\), the two sides of \(e\) are the components of \(G-e\) containing \(u\) and containing \(v\). They are distinct (T-050 R15). “Equal order” means those two components have equally many vertices. “Equal size” means they have equally many edges. This note does not prove either equality.

---

## Statement (A) — CANDIDATE_LEMMA L42, weak closure and D0 only

**Hypothesis.** Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies weak closure (D3), with bridge in the sense of D0. No strong-closure hypothesis is added. Let \(G\) be a V-minimal CE within \(\mathcal{F}\) (D1, D2).

**Conclusion.**

1. **(L42.1)** If \(G\) has at least one D0-bridge, then \(G\) is connected.
2. **(L42.2)** If \(e=uv\) is a D0-bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\).

**Dependence, still candidate.** L42.1 is T-050 R8–R14, which rechecks T-042 L42.1 S4 under D0. L42.2 is T-042 S1–S3 under T-050 R15 (the sides \(A\), \(B\) are well-defined and distinct under D0). REFEREE T-051 recorded both as SOUND as candidate, not locked. This file adds no new proof step.

**Scope of (A).**

- (A) does **not** apply to cubic-restricted minimality. The cubic class fails weak closure: if \(e=uv\) is a D0-bridge of a cubic graph and \(A\) is the component of \(G-e\) containing \(u\), then \(\deg_{G[A]}(u)=2\). A graph that is minimal only among cubic CEs is therefore outside the hypothesis of (A).
- On any cubic graph, the degree conclusion of L42.2 is tautological, because every degree is already 3. That tautology is a remark about (A) on cubic graphs. It is **not** a statement about (B), and it is not applied to R1.
- (A) does not claim connectedness of a disconnected bridgeless V-minimal CE. L42.1’s hypothesis then fails. Connectedness without a bridge is (B), and (B) needs strong closure.
- (A) is not C1. C1 is an E-minimality statement about independence of the vertices of degree at least 4. (A) is not repaired S10 / R1.

---

## Statement (B) — CANDIDATE repaired S10 / R1, strong closure alone

**Hypothesis.** Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies strong closure (D3). No weak-closure hypothesis is added. Let \(G\) be a V-minimal CE within \(\mathcal{F}\).

**Conclusion.** \(G\) is connected.

**Dependence, still candidate.** T-050 R1–R5. The degree step is \(\delta(H)\ge 3\) for a component \(H\) of \(G\), not \(\delta(H)=\delta(G)\). Witness that the equality is false: \(K_4\sqcup K_5\), which is not a CE. Do not cite unrepaired T-042 S10 for this step. REFEREE T-051 recorded R1–R5 as SOUND as candidate, not locked. This file adds no new proof step.

**Scope of (B).**

- (B) covers \(\mathcal{F}_0\) (all finite simple undirected graphs), the class of bipartite graphs, and the class of cubic graphs, because each of those three classes is strongly closed. A connected component of a graph in \(\mathcal{F}_0\) is in \(\mathcal{F}_0\); a component of a bipartite graph is bipartite; a component of a cubic graph is cubic, since degrees in a component are preserved. T-042 S11 pointed at these three classes; the repaired step to cite is T-050 R1–R5, not unrepaired T-042 S10.
- (B) still does **not** forbid a bridge. Connectedness is not 2-edge-connectivity.
- (B) is not L42.2. It gives no degree conclusion at a bridge endpoint.
- (B) is not Corollary 2.2. It does not close contraction-scope. A class that fails strong closure is outside (B). T-050 B3 is a labelled-up-to-isomorphism class that is weakly closed and not strongly closed; it contains no CE, and it shows only that weak closure does not imply strong closure.
- Do **not** apply to (B) the sentence “(A) does not apply to cubic-restricted minimality.” That sentence is about (A) only. Do **not** apply the cubic L42.2 tautology to (B).

---

## How (A) and (B) relate, and how they do not

- (A) uses weak closure and, for L42.1, the existence of a D0-bridge. (B) uses strong closure alone, and does not mention a bridge.
- A class that satisfies both closures is inside both hypotheses. The cubic class satisfies strong closure and fails weak closure, so it is inside (B) and outside (A). That is the T051-W1 defect of the T-050 section 7 “in addition” sentence: requiring both closures drops the cubic class, which R1 covers.
- L42.1 is not (B). (B) is not L42.2.
- Weak closure does not imply strong closure (T-050 B3). This file does **not** claim a proved independence of the two closure hypotheses in the class of CEs. No CE is exhibited.

---

## What (A) does not claim / does not prove

The following is a list of non-claims. It is **not** a theorem that these properties are independent of (A). A model of the hypothesis of (A) would be a CE, and whether any CE exists is open, so independence cannot be exhibited here.

(A) does not claim, and this note does not prove, any of the following:

- that \(G\) is 2-edge-connected;
- that \(G\) has no D0-bridge;
- that the two sides of a D0-bridge have equal order, or equal size, in the sense of section 0;
- that any simple cycle of length \(2^{k}\) exists, or that any simple cycle of length \(2^{k}+1\) exists;
- Lemma 2.1;
- Corollary 2.2;
- the Erdős–Gyárfás conjecture.

(B) likewise does not claim, and this note does not prove, that a V-minimal CE in a strongly closed class has no bridge, is 2-edge-connected, or satisfies L42.2, Lemma 2.1, or Corollary 2.2.

Do not read these paragraphs as proved independence.

---

## T051-W2 — the two G4 bullets, kept; NOT CLOSED kept

Let \(P\) be the transferred quantified statement: for every V-minimal (or every lex-minimal) bipartite CE \(G\), every edge of \(G\) lies in a cycle of length \(2^{k}+1\) for some integer \(k\ge 1\). Keep both of the following, unchanged in substance from T-050 R21:

- If there is no bipartite CE, then \(P\) quantifies over the empty class and is **vacuously true**. Vacuity is not a proof that no bipartite CE exists, and it is not a transfer of the published proof of Lemma 2.1.
- If a bipartite CE exists, then by T-050 R20, for every such CE and every edge of it, that edge lies in no cycle of length \(2^{k}+1\). The conclusion of \(P\) is then false of every bipartite CE, regardless of minimality.

The T-050 sentence “either way, the published Lemma 2.1 conclusion cannot be asserted of a minimal bipartite CE without changing the statement” is loose in the empty case, where \(P\) is vacuously true. What stands, and what this file keeps, is:

- the published proof does not transfer to bipartite-restricted minimality;
- if a bipartite CE exists, the published conclusion is false of it as a graph statement (every cycle even, \(2^{k}+1\) odd for every integer \(k\ge 1\));
- neither bullet is a proof that no bipartite CE exists;
- \(P\) is not to be written as equivalent to “no bipartite CE exists”, and is not a proof of a bipartite form of the conjecture.

Contraction-scope remains **NOT CLOSED**. Call 1 “CLOSED for the published scope” is not adopted. Do not encode \(P\), Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, (A), or (B) into any solver. \(K_{3,3}\), \(K_{3,4}\), and \(K_{4,5}\) illustrate R20 and each contains a \(C_4\), so none of them is a CE.

The published contraction method also does not transfer to cubic-restricted minimality (T-050 R23–R24, T-042 S14). “Cannot be closed” is not a refutation of the Lemma 2.1 conclusion under cubic-restricted minimality. No other argument for that conclusion is on file in this note. That residual stays NOT CLOSED. It is not a statement that (B) fails on the cubic class: (B) is the strong-closure connectedness candidate only.

---

## T051-W4

Skipped. Optional. Does not affect (A) or (B). The T-050 addendum was not rewritten. REFEREE already recorded that both components of \(K_4\sqcup K_5\) contain a \(C_4\); asserting that in code would not change either candidate statement.

---

## Encoding and process

- Do not lock (A) or (B). Do not encode them. Do not write `verified_results`.
- Do not cite unrepaired T-042 S10 as the repaired step. Cite T-050 R1–R5 for (B).
- Do not signal Track PIDs. Do not use cores 0–5. No selftest was added in this task, so none was run.
- Do not claim `VERIFIED_LEMMA`. Do not claim originality. SCOUT has not cleared priority for L42.
- Do not adopt Call 1 CLOSED. Keep contraction-scope NOT CLOSED.
- Do not adopt opus claims REFEREE rejected in T-047 or T-051.
- Please send this file to REFEREE. No self-PASS. Even a later PASS of the wording would still require SCOUT before any originality or lock.

Requires gate: REFEREE.


====================
DOCUMENT B. Cited repair note (definitions, R1-R24, boundary table, section 7). The unrepaired T-042 S10 equality is quoted there only as the text not to be cited as the repaired step.
====================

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


====================
DOCUMENT C. Cited L42 proof steps S1-S4 from the earlier note, plus that note's closure definitions. That earlier note still contains the unrepaired S10 equality and the word "vacuous"; those are not the repaired steps. L42.2 is S1-S3; L42.1 is S4, rechecked under D0 in Document B.
====================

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


====================
DOCUMENT D. On-file C1 (E-minimal, high-degree vertices independent). For the comparison "(A) is not C1" only.
====================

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

