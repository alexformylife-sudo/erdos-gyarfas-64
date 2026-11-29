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
