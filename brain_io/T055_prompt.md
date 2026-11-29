Line-check the NEW obstruction note (Document A) against the cited definitions and candidate statements (Documents B, C, D). Document A claims no new lemma that forbids a D0-bridge. It claims an obstruction: from candidate (A)+(B), δ ≥ 3, and V-minimality, without contraction, suppression of a degree-2 vertex, Lemma 2.1, or Corollary 2.2, the reductions on file do not rule out a D0-bridge. Decide whether that obstruction claim is accurate, or whether a non-contraction ordinary reduction was missed that would forbid a D0-bridge. Also attack S5, S7, S8, S6 membership, S9, S10, the non-claim list, and the boundary schematics.

Required questions, answer each with SOUND, GAP, or FALSE and a critique:

Q1. Does any step of Document A silently use edge contraction, suppression of a degree-2 vertex that adds an edge, Lemma 2.1, or Corollary 2.2? Does S7 or S8 function as a covert restatement of Corollary 2.2 or of 2-edge-connectivity?

Q2. S1. Under D0 and Document B R15, are A and B well-defined and distinct? Given connectedness from (B) or from L42.1, does G−e have exactly two components? Does S1 cite repaired connectedness as Document B R1–R5 (δ(H) ≥ 3), or does it cite the unrepaired T-042 S10 equality, or T-042 S12 as closing 2-edge-connectivity?

Q3. S2. From (A), is δ(G[A]) = 2, with u the unique vertex of degree less than 3 in G[A]? Same for G[B] and v?

Q4. S3. Is it correct that G[A] is in F, has smaller order, inherits the cycle condition, fails to be a CE only at minimum degree, and therefore V-minimality does not fire on G[A]? Quantifier: every D0-bridge, both sides?

Q5. S4. Are x, y distinct and in A? Is δ(X) ≥ 3 if and only if deg_G(x) ≥ 4 and deg_G(y) ≥ 4? Same for Y?

Q6. S5. Does every component of X contain x or y? Does X have at most two components, and exactly two when disconnected, one containing x and one containing y? Is the reason (G[A] connected, being a component of G−e) sound under S1?

Q7. S6 table. For each row, is the δ ≥ 3 column, the smaller-order column, and the membership column correct? In particular: does either closure put G−u, G−v, G−{u,v}, X, or Y into F in general? Is the F0 exception (every simple graph is in F0) correct, and is it correctly limited? Does strong closure put a component into F only when the parent graph is already in F?

Q8. S7. If X is disconnected, are ux and uy D0-bridges of G? Is V(G) \ C_x connected? Does (A) then give deg_G(x) = deg_G(y) = 3? Does this forbid the original bridge e? Does it use anything forbidden?

Q9. S8. If X ∈ F, does at least one of deg_G(x), deg_G(y) equal 3? Does the argument work whether or not X is connected (a disconnected graph with δ ≥ 3 and no 2^k-cycle is still a CE under D1)? Does S8 force both neighbours to degree 3 when X is connected? Combined with S4, does S8 give δ(X) = 2 whenever X ∈ F, in particular in F0? Does this forbid e?

Q10. Missed ordinary non-contraction reductions. Consider at least:
(a) iterated ordinary vertex deletion of degree-less-than-3 vertices in G[A] or in G, i.e. the 3-core of G[A] (no edge is added; this is not suppression that replaces x−u−y by xy);
(b) an arbitrary proper induced subgraph, or deletion of some other vertex in A;
(c) edge deletion other than e (E-minimality is not assumed);
(d) a block of G[A], or a component of G−u other than those already named;
(e) the component G[C_x] of G−ux under weak closure, when S7 applies.
Does any of these, from (A)+(B)+δ ≥ 3+V-minimality alone, without contraction, Lemma 2.1, or Corollary 2.2, produce a smaller CE in F and thereby forbid a D0-bridge? If a reduction only adds a further constraint that still does not forbid the bridge (for example empty 3-core of each side in a hereditary class such as F0), say so explicitly, and say whether Document A audited it. Note that Document D S6 says L42 alone does not imply that either side is 2-degenerate; distinguish L42 alone from (A)+(B) plus F0 / a hereditary class.

Q11. S9. Is replacing the path x−u−y by a new edge xy correctly classified as forbidden contraction/suppression? Is the case where xy is already present correctly identified with the ordinary deletion X already audited in S6? Is the remark that a cycle through e would give a u–v path in G−e, contradicting S1, correct as a reason Lemma 2.1 / Corollary 2.2 would forbid a bridge if they applied, and correct that they are not used?

Q12. S10. Is the obstruction verdict accurate? Is the phrase “every ordinary deletion” an overclaim relative to the finite list in S6, or is it hedged by “by the reductions on file”? Does S10 claim that a CE with a bridge exists, or that none exists, or that G is 2-edge-connected?

Q13. Section 2 non-claims. Are they adequate? Is B-T054-5 vacuity correctly not treated as a proof? Does the note treat any schematic as a CE? Does it claim the gold 7-check was run?

Q14. B-T054-1, B-T054-2, B-T054-3, B-T054-4. Are the stated degree, D0-bridge, connectedness, side-minimum-degree, and C4 claims the kind of statements that can hold on non-CE schematics without exercising V-minimality? Does B-T054-3’s K5-side-minus-end having δ = 3 contradict S8, or is it correctly not a contradiction because the schematic is not a CE? Does B-T054-1 incorrectly treat a cubic graph as inside the hypothesis of (A) under cubic-restricted minimality?

Q15. Does Document A keep contraction-scope NOT CLOSED, and not adopt a claim that Call 1 of T-042 CLOSED the published scope? Does it cite T-042 S12 as closing 2-edge-connectivity?

Q16. Name every sentence of Document A, if any, that you would accept word for word as a candidate statement (still not locked). If none, say none. Distinguish (i) S1–S6 local graph theory under the hypotheses, (ii) S7, (iii) S8, (iv) the S10 obstruction sentence.

Then give a one-paragraph bottom line: FATAL, GAP that would change the obstruction, or obstruction accurate as candidate with at most wording / completeness issues.


---

# Document A — NEW obstruction note under audit (full text; status phrases inside it are not authority)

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


---

# Document B — T-050 definitions D0–D3 and repaired steps R1–R17 (not the encoding section)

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

---

# Document C — T-052 candidate statements (A) and (B), with D0–D3; hypothesis and conclusion only, plus the definition block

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

## Statement (B) — CANDIDATE repaired S10 / R1, strong closure alone

**Hypothesis.** Let \(\mathcal{F}\) be a class of finite simple undirected graphs that satisfies strong closure (D3). No weak-closure hypothesis is added. Let \(G\) be a V-minimal CE within \(\mathcal{F}\).

**Conclusion.** \(G\) is connected.

---

# Document D — T-042 excerpts: unrepaired S10 equality, S12, L42 closure and S1–S4, S6 non-implications

### Unrepaired T-042 S10 equality (do not cite as repaired connectedness)
**S10.** “2-edge-connected” requires the graph to be connected. Lemma 2.1 alone, even if accepted, gives only that every edge lies in a cycle, which rules out bridges but does not by itself rule out a second component. The following step uses vertex-induced components, not contraction, and it is recorded so that it is not silently folded into the contraction-scope residual.

Let \(\mathcal{F}\) be closed under taking a connected component (as a graph). Let \(G\) be a V-minimal CE within \(\mathcal{F}\). If \(G\) is disconnected, let \(H\) be any component of \(G\). Every neighbour of a vertex of \(H\) lies in \(H\), so \(\delta(H)=\delta(G)\ge 3\). \(H\) is a subgraph of \(G\), so it has no \(2^{k}\)-cycle. By closure, \(H\in\mathcal{F}\). And \(|V(H)|<|V(G)|\). This contradicts V-minimality. Hence \(G\) is connected.

**S11.** \(\mathcal{F}_0\), the class of bipartite graphs, and the class of cubic graphs are each closed under taking a connected component. So a V-minimal CE in any of those three classes is connected. This statement is not Corollary 2.2. It does not forbid a bridge.


### T-042 S12 (do not cite as closing 2-edge-connectivity)
**S12 (Corollary 2.2 inside \(\mathcal{F}_0\), candidate only).** If Lemma 2.1 is accepted for \(\mathcal{F}_0\), then every edge of a lex-minimal CE \(G\) in \(\mathcal{F}_0\) lies in a cycle, so \(G\) has no bridge. By S10–S11, \(G\) is connected. A connected graph with no bridge is 2-edge-connected. The published one-line proof of Corollary 2.2 does not write S10. THEORIST records S10 as a candidate fill of that implicit step. It does not change the published statement of Corollary 2.2, and it does not close contraction-scope.

### T-042 closure hypotheses, L42 statement, proof S1–S4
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


### T-042 S6 (what L42 does not imply)
**S6.** L42 does not imply that \(G\) is 2-edge-connected, that \(G\) has no bridge, that the two sides of a bridge have equal order or equal size, that either side is 2-degenerate, that any cycle of length \(2^{k}\) or \(2^{k}+1\) exists, or that the Erdős–Gyárfás conjecture holds. It does not prove Lemma 2.1 or Corollary 2.2. It does not apply to cubic-restricted minimality, because the cubic class fails weak closure. For every cubic graph the degree conclusion of L42.2 is vacuous, because every vertex already has degree 3. It does not authorise encoding Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, or L42 itself into any solver.
