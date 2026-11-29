# T-054 — obstruction to ruling out a D0-bridge from candidate (A)+(B) alone, without contraction, Lemma 2.1, or Corollary 2.2

**Claim level:** `CANDIDATE_RESULT`. Nothing in this file is locked. Nothing is a `VERIFIED_LEMMA`. There is no self-PASS. (A) and (B) remain candidate, as ingested from T-053 (`OVERCLAIM_ONLY`). This file does not create `approved_statement_wording`. Originality is not claimed.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md`, `proofs/W2_THEO_T-050_L42_repair.md`, or `proofs/W2_THEO_T-052_L42_wording.md`. It does not rewrite `reports/FINAL_REPORT.md`. It does not restate the T-052 / T-053 wording split as the deliverable. The question below is new.

**Cite for repaired steps.** Connectedness of a V-minimal CE in a strongly closed class is T-050 R1–R5 (`\delta(H)\ge 3` on a component), never unrepaired T-042 S10 (`\delta(H)=\delta(G)`). Sides of a D0-bridge are T-050 R15. L42.1 under D0 is T-050 R8–R14. L42.2 is T-042 S1–S3 as confirmed under D0 by T-050 R15. Do **not** cite T-042 S12 as closing 2-edge-connectivity. Call 1 CLOSED is not adopted. Contraction-scope remains **NOT CLOSED**.

**External brain.** Exactly one streamed call of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no `--no-stream`, no model switch, no retry. Output `brain_io/T054_gpt62sol_high_out.md`. Status OK, not `EMPTY_CONTENT`. THEORIST line-checked every step below against T-050, T-052 (A) and (B), and two local NetworkX boundary graphs. The brain file is not authority. Where the note tightens a sentence of the brain file, the note wins.

**Status in one paragraph.** Under both closures, candidate (B) makes a V-minimal CE \(G\) connected, and candidate (A) makes both ends of any D0-bridge have degree 3. Each side of such a bridge then has minimum degree 2, so it is not a CE, and V-minimality does not fire on it. Deleting the bridge, deleting one end, or deleting both ends, does not produce a graph that is guaranteed to be a smaller CE in \(\mathcal{F}\). In \(\mathcal{F}_0\), membership of every simple graph is automatic, and a further candidate degree constraint on the two neighbours of an end still leaves a degree-2 vertex after that end is deleted. The reductions that would continue the argument are edge contraction (including suppression of a degree-2 vertex) and Lemma 2.1 / Corollary 2.2. Those are the forbidden tools. This is an obstruction to a non-contraction proof from (A)+(B)+\(\delta\ge 3\)+V-minimality. It is **not** a proof that a CE with a bridge exists, and it is **not** a proof that no such CE exists.

---

## 0. Hypotheses of the question

Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies **both** weak closure and strong closure in the sense of T-050 D3. In particular \(\mathcal{F}\) may be \(\mathcal{F}_0\), the class of all finite simple undirected graphs. Let \(G\) be a V-minimal CE within \(\mathcal{F}\) (T-050 D1, D2). Bridge means D0.

- Candidate **(B)**, T-052 Statement (B), T-050 R1–R5: \(G\) is connected.
- Candidate **(A)**, T-052 Statement (A): if \(e=uv\) is a D0-bridge of \(G\), then \(\deg_G(u)=\deg_G(v)=3\). L42.1 of (A) also gives connectedness once a D0-bridge is assumed, from weak closure alone. Either (B) or L42.1 is enough for connectedness in the presence of a bridge. This note uses (B) when connectedness is used without assuming a bridge, and uses R15 / L42.1 when a bridge is already assumed.

Forbidden as a step or as a hypothesis: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex \(u\) on a path \(x-u-y\) by replacing that path with the edge \(xy\), and including contracting the bridge itself. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

---

## 1. Attempted competitor graphs, and why V-minimality does not fire

**S1.** Suppose, for the rest of this section, that \(e=uv\) is a D0-bridge of \(G\). By (B), or by L42.1, \(G\) is connected. By T-050 R15, the endpoints \(u\) and \(v\) lie in distinct components of \(G-e\). Let \(A\) be the vertex set of the component of \(G-e\) containing \(u\), and \(B\) the vertex set of the component containing \(v\). Because \(G\) is connected and \(e\) is the only edge of \(G\) with one end in \(A\) and one end in \(B\), \(G-e\) has exactly two components, and \(V(G)=A\cup B\), \(A\cap B=\varnothing\). Also \(v\notin A\), \(u\notin B\), so \(|A|<|V(G)|\) and \(|B|<|V(G)|\). Weak closure gives \(G[A]\in\mathcal{F}\) and \(G[B]\in\mathcal{F}\).

**S2.** By (A), \(\deg_G(u)=\deg_G(v)=3\). Let \(w\in A\setminus\{u\}\). Every neighbour of \(w\) in \(G\) lies in \(A\), because the only edge from \(A\) to \(B\) is \(e=uv\) and \(w\neq u\). So \(\deg_{G[A]}(w)=\deg_G(w)\ge 3\). The neighbours of \(u\) in \(G[A]\) are exactly \(N_G(u)\setminus\{v\}\), so \(\deg_{G[A]}(u)=\deg_G(u)-1=2\). Therefore \(\delta(G[A])=2\), and \(u\) is the unique vertex of degree less than 3 in \(G[A]\). The same holds for \(G[B]\) with \(v\).

**S3.** \(G[A]\) is a subgraph of \(G\), so it has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). It lies in \(\mathcal{F}\) by S1, and it has smaller order than \(G\). It fails the CE condition only at minimum degree. V-minimality of \(G\) therefore does not contradict the existence of \(G[A]\). The same holds for \(G[B]\). This is exactly why L42.2 stops at degree 3 rather than forbidding the bridge. Quantifier: this holds for every D0-bridge of \(G\), and for both sides of that bridge.

**S4.** Write \(N_G(u)=\{v,x,y\}\) and \(N_G(v)=\{u,p,q\}\). Simplicity of \(G\) and \(\deg_G(u)=3\) give that \(x\) and \(y\) are distinct and lie in \(A\); likewise \(p\) and \(q\) are distinct and lie in \(B\). Let \(X=G[A\setminus\{u\}]\) and \(Y=G[B\setminus\{v\}]\). In \(X\), the degrees of \(x\) and of \(y\) equal \(\deg_G(x)-1\) and \(\deg_G(y)-1\), and every other vertex of \(X\) keeps its degree in \(G\). Hence \(\delta(X)\ge 2\), and \(\delta(X)\ge 3\) if and only if \(\deg_G(x)\ge 4\) and \(\deg_G(y)\ge 4\). The same holds for \(Y\) with \(p,q\).

**S5.** Every component of \(X\) contains \(x\) or \(y\). Reason: \(G[A]\) is connected, being a component of \(G-e\). If a component \(C\) of \(X\) contained neither \(x\) nor \(y\), then no vertex of \(C\) would be adjacent to \(u\), so \(C\) would already be a component of \(G[A]\), contradicting connectedness of \(G[A]\). Consequently \(X\) has at most two components. If \(X\) is disconnected, it has exactly two components, one containing \(x\) and one containing \(y\). The same holds for \(Y\) with \(p,q\).

**S6.** Audit of the natural deletions. Every graph in this list is a subgraph of \(G\), so the cycle condition is inherited in every row. “Smaller order” means strictly fewer vertices than \(G\).

| Graph | \(\delta\ge 3\) | Smaller order | Membership in \(\mathcal{F}\) |
|---|---|---|---|
| \(G-e\) | Fails: \(\deg_{G-e}(u)=\deg_{G-e}(v)=2\) | No: same order | Not given by either closure. Both components are in \(\mathcal{F}\) by weak closure, and each fails \(\delta\ge 3\) by S2. |
| \(G-u\) | Fails: \(\deg_{G-u}(v)=2\), because the side \(G[B]\) is unchanged | Yes | Not given by either closure |
| \(G-v\) | Fails: \(\deg_{G-v}(u)=2\) | Yes | Not given by either closure |
| \(G-\{u,v\}\) | Holds iff \(\deg_G(z)\ge 4\) for every \(z\in\{x,y,p,q\}\) | Yes | Not given by either closure. In \(\mathcal{F}_0\), membership holds, and then S8 says the degree condition cannot hold. |
| \(X=G[A\setminus\{u\}]\) | Holds iff \(\deg_G(x)\ge 4\) and \(\deg_G(y)\ge 4\) | Yes | Not given by either closure. In \(\mathcal{F}_0\), membership holds, and then S8 says the degree condition cannot hold. |
| \(Y=G[B\setminus\{v\}]\) | Holds iff \(\deg_G(p)\ge 4\) and \(\deg_G(q)\ge 4\) | Yes | Same as the \(X\) row, with \(p,q\) |

The components of \(G-u\) are \(G[B]\) together with the components of \(X\). The components of \(G-\{u,v\}\) are the components of \(X\) together with the components of \(Y\). Strong closure would put a component of a graph into \(\mathcal{F}\) only if that parent graph is already in \(\mathcal{F}\). Neither closure puts an arbitrary vertex-deleted subgraph into \(\mathcal{F}\). Exception: every simple graph is in \(\mathcal{F}_0\), so the membership column is automatic when \(\mathcal{F}=\mathcal{F}_0\). That exception is used in S8, and it still does not produce a smaller CE, by S8.

**S7 (candidate, still does not forbid a bridge).** If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).

- Let \(C_x\) be the vertex set of the component of \(X\) containing \(x\), and \(C_y\) the one containing \(y\). These exist and are distinct by S5.
- The only edge of \(G\) with one end in \(C_x\) and one end outside \(C_x\) is \(ux\). There is no edge of \(X\) from \(C_x\) to \(C_y\); there is no edge from \(C_x\) to \(B\), because the only edge from \(A\) to \(B\) is \(uv\) and \(u\notin C_x\); the only neighbour of \(u\) in \(C_x\) is \(x\), because \(N_G(u)\cap A=\{x,y\}\) and \(y\notin C_x\).
- Therefore \(C_x\) is a component of \(G-ux\), and \(V(G)\setminus C_x\) remains connected: \(u\) is adjacent to \(y\) and to \(v\), \(C_y\) is connected, and \(G[B]\) is connected. So the number of components increases from 1 to 2, and \(ux\) is a D0-bridge of \(G\). Likewise \(uy\) is a D0-bridge of \(G\).
- Candidate (A), applied to the D0-bridge \(ux\), gives \(\deg_G(u)=\deg_G(x)=3\). Applied to \(uy\), it gives \(\deg_G(y)=3\).

The same holds for \(Y\) and \(p,q\). This step uses (A) and the existence of the original bridge \(e\) (so L42.1 already gives connectedness). It does not use contraction, Lemma 2.1, or Corollary 2.2. It makes each component of a disconnected \(X\) have a degree-2 vertex, so it makes a disconnected \(X\) even less of a CE. It does not forbid \(e\).

**S8 (candidate, \(\mathcal{F}_0\) and any \(\mathcal{F}\) that already contains \(X\)).** If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.

- Suppose not. Then \(\deg_G(x)\ge 4\) and \(\deg_G(y)\ge 4\), so \(\delta(X)\ge 3\) by S4. \(X\) is a subgraph of \(G\), so it has no simple \(2^{k}\)-cycle for \(k\ge 2\). \(X\in\mathcal{F}\) by hypothesis of this step, and \(|V(X)|<|V(G)|\). Thus \(X\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), whether or not \(X\) is connected, contradicting D2.
- In particular this holds for every V-minimal CE in \(\mathcal{F}_0\), because every simple graph is in \(\mathcal{F}_0\). The same holds for \(Y\) and \(p,q\).
- This does **not** force both neighbours to have degree 3 when \(X\) is connected. S7 forces both only when \(X\) is disconnected.
- Combined with S4, S8 says that if \(X\in\mathcal{F}\), then \(\delta(X)=2\). V-minimality therefore still does not fire on \(X\). In \(\mathcal{F}_0\) this is forced, and the bridge is still not ruled out.

**S9.** What would continue the argument, and why it is out of scope.

- Suppress \(u\) in \(G[A]\): replace the path \(x-u-y\) by the edge \(xy\) (or keep \(xy\) if it is already present and only delete \(u\)). Replacing the path by a new edge is contraction of \(xu\) or of \(uy\), which is forbidden. If \(xy\) is already present, deleting \(u\) is ordinary vertex deletion, already audited in S6: it is \(X\), and S7–S8 say \(\delta(X)=2\) whenever \(X\in\mathcal{F}\), in particular in \(\mathcal{F}_0\).
- Contract the bridge \(e\). Forbidden.
- Invoke Lemma 2.1 or Corollary 2.2 to place \(e\) on a cycle of length \(2^{k}+1\). A cycle through \(e\) would give a \(u\)–\(v\) path in \(G-e\), contradicting S1. That is exactly why those published statements, if they applied, would forbid a bridge. They are not used. Using them would be citing the contraction-scope residual, which remains NOT CLOSED, and would not be a non-contraction proof from (A)+(B).

**S10.** Verdict. From (A)+(B)+\(\delta(G)\ge 3\)+V-minimality, every ordinary deletion either fails \(\delta\ge 3\), or fails to have smaller order, or is not guaranteed to lie in \(\mathcal{F}\). In \(\mathcal{F}_0\), where membership is automatic, S8 still forces a degree-2 vertex in \(X\) and in \(Y\). No further degree constraint on the neighbours of \(u\) in \(A\), beyond S7 and S8, is proved here. No step above uses contraction, Lemma 2.1, or Corollary 2.2. Therefore these hypotheses do not, by the reductions on file, rule out a D0-bridge. This is an obstruction to that proof. It is not a proof that a V-minimal CE with a D0-bridge exists, and it is not a proof that none exists.

---

## 2. What this does not claim / does not prove

This list is a list of non-claims. It is not a theorem that the listed statements are independent of (A)+(B). A model of the full hypothesis would be a CE, and whether any CE exists is open.

This note does not claim, and does not prove, any of the following:

- that a CE exists, with or without a D0-bridge;
- that every V-minimal CE in a class with both closures has a D0-bridge;
- that every such CE has no D0-bridge;
- that \(G\) is 2-edge-connected;
- Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5;
- that Corollary 2.2 is closed, or that contraction-scope is closed;
- the Erdős–Gyárfás conjecture;
- that S7 or S8 is locked. Both are candidate observations inside the obstruction. They are not encoded. They are not a replacement for Corollary 2.2.

Do not read S7 or S8 as a proof of 2-edge-connectivity.

---

## 3. Boundary checks (none is a CE; gold 7-check not run)

No schematic in this section is a CE. THEORIST did not run `code/gold_accept.py` or `verifiers/independent_eg_verifier.py` on any of them. A graph is not called a CE unless that gold 7-check says so, and it has not been asked to. Local NetworkX checks of B-T054-1, B-T054-2, and B-T054-3 confirm degree, D0, and the presence of a \(C_4\). B-T054-4 is the same complete-graph fact already used in T-050 B1. Presence of a \(C_4\) is already enough to say the graph is not a CE. These checks are not a proof of S1–S10, and they do not exercise V-minimality of a CE.

**B-T054-1.** T-050 B4. Take two disjoint copies of \(K_4\). Subdivide one edge in each copy. Join the two subdivision vertices by an edge \(e\). Local check: the graph has 10 vertices, is connected, is cubic, \(e\) is a D0-bridge (component count 1 to 2), both ends of \(e\) have degree 3, each side has minimum degree 2 with the former subdivision vertex of degree 2 in that side, and the graph contains a cycle of length 4. It is **not a CE**. It realises, on a non-CE, the degree and connectivity conclusions of (A) and (B) together with a D0-bridge. That is not a model of a V-minimal CE, and it is not a proof that a CE with a bridge exists. It also shows why the cubic class fails weak closure: each side is not cubic. Under cubic-restricted minimality B4 is outside the hypothesis of (A), because the cubic class fails weak closure. As a member of \(\mathcal{F}_0\), which has both closures, B4 is still not a CE, so neither (A) nor (B) is exercised on it.

**B-T054-2.** Unmodified join of \(K_4\) to \(K_5\) by one edge \(e\) between a vertex of each. Local check: 9 vertices, connected, \(\delta=3\), \(e\) is a D0-bridge, the ends have degrees 4 and 5, the sides have minimum degree 3 and 4, and the graph contains a \(C_4\). It is **not a CE**. It does **not** satisfy the degree conclusion of L42.2. That is the L42.2 competitor shape: each side would be a smaller graph of minimum degree at least 3. It is not a counterexample to (A), because it is not a CE, so V-minimality of a CE is not exercised.

**B-T054-3.** Mixed-degree subdivision. Subdivide one edge of a \(K_4\) and one edge of a \(K_5\), and join the two subdivision vertices by an edge \(e\). Local check, run after the brain call, not a gold 7-check: 11 vertices, connected, \(\delta=3\), \(e\) is a D0-bridge, both ends of \(e\) have degree 3. On the \(K_4\) side the two neighbours of the end have degree 3, so that side minus the end has minimum degree 2. On the \(K_5\) side the two neighbours of the end have degree 4, so that side minus the end has 5 vertices and minimum degree 3. The graph contains a \(C_4\). It is **not a CE**. If a V-minimal CE in \(\mathcal{F}_0\) had a bridge side whose two neighbours of the end both had degree at least 4, S8 would be contradicted on that side. This schematic does not contradict S8, because it is not a CE. This sentence does not claim S8 is locked.

**B-T054-4.** Disconnected non-CE: \(K_4\sqcup K_4\). Minimum degree 3, contains \(C_4\), not a CE, no D0-bridge. This is the shape on which (B) / T-050 R1–R5 acts: each component keeps every degree, so each component would be a smaller CE if the disconnected graph were a CE. That is not the shape of a side of a D0-bridge, where the endpoint drops to degree 2 (S2).

**B-T054-5.** If \(\mathcal{F}\) contains no CE, there is no V-minimal CE in \(\mathcal{F}\), and the audit of S1–S10 has no instance. Vacuity here is not a proof that no CE exists, and it is not a proof that no CE has a bridge.

---

## 4. Encoding and process

- Do not lock (A), (B), S7, or S8. Do not encode any of them. Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, C1–C4, or anything in this note into any solver. Do not write `verified_results`.
- Do not signal Track PIDs. Do not run g420. Do not treat any search as UNSAT or a bound.
- Do not cite unrepaired T-042 S10 as the repaired connectedness step. Do not cite T-042 S12 as closing 2-edge-connectivity.
- Do not adopt Call 1 CLOSED. Contraction-scope remains NOT CLOSED.
- Do not claim a CE. Do not claim the conjecture. Do not claim Corollary 2.2 is closed.
- L42 wording loop stays stopped. This file is not another T-052 wording repair. T053-W2 MINOR was not assigned and is not addressed here.
- Please send this file to REFEREE. No self-PASS.

Requires gate: REFEREE.
