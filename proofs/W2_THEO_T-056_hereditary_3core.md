# T-056 — hereditary closure, empty 3-core of each side of a D0-bridge, and the remaining obstruction

**Claim level:** `CANDIDATE_RESULT`. Nothing in this file is locked. Nothing is a `VERIFIED_LEMMA`. There is no self-PASS. This file does not create `approved_statement_wording`. Originality is not claimed. (A), (B), S7, and S8 remain candidate, as ingested from T-053 and T-055.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md`, `proofs/W2_THEO_T-050_L42_repair.md`, `proofs/W2_THEO_T-052_L42_wording.md`, `proofs/W2_THEO_T-054_bridge_from_AB.md`, `reports/FINAL_REPORT.md`, or `reports/W2_REF_T-055_t054_bridge_obstruction.md`. It does not restate T-054 or T-055 as the deliverable. It does not reopen L42 wording. L42 wording loop stays STOPPED.

**Cite for repaired steps.** Connectedness of a V-minimal CE in a strongly closed class is T-050 R1–R5 (`\delta(H)\ge 3` on a component), never unrepaired T-042 S10 (`\delta(H)=\delta(G)`). Sides of a D0-bridge are T-050 R15. Do **not** cite T-042 S12 as closing 2-edge-connectivity. Call 1 CLOSED is not adopted. Contraction-scope remains **NOT CLOSED**.

**External brain.** Exactly one streamed call of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no `--no-stream`, no model switch, no retry. Status OK, not `EMPTY_CONTENT`. Output `brain_io/T056_gpt62sol_high_out.md`. THEORIST line-checked every step below against T-050, T-052, T-054, T-055, and the local NetworkX checks in section 4. The brain file is not authority. Where this note tightens or replaces a sentence of the brain file, this note wins. In particular the brain’s reason for Boundary 3 (“apply the cubic proper-induced fact to every induced subgraph of either side”) does not apply as written, because a side of the bridge is not cubic. The written argument under Boundary 3 replaces that reason. The first line of the brain file is `PART1_OK_PART2_OBSTRUCTION`. This note keeps that status as a candidate.

**Status in one paragraph.** Under closure by ordinary vertex deletion (any hereditary class, in particular \(\mathcal{F}_0\)), no proper induced subgraph of a V-minimal CE has minimum degree at least 3. Both sides of a D0-bridge are therefore 2-degenerate, equivalently their 3-cores are empty. That is T055-W4, written here as a candidate. It does **not** forbid the bridge. Weak closure alone does not give it, and weak plus strong closure still does not give it. Adding candidate (A), (B), S7, and S8 still does not, by the reductions written here, produce a smaller CE or force a simple cycle of length \(2^{k}\). The 3-core process on each side ends at the empty graph. Ordinary deletion of one end leaves the other end at degree 2. A 2-degenerate side need not contain a cycle of length 4, and the existence schematic in Boundary 3 is written so as not to contain a cycle of length 4 or of length 8, but it does contain a cycle of length 16, so it is not a CE and it does not prove that every graph of this shape has a \(2^{k}\)-cycle. This is an obstruction, not a proof that a bridged CE exists, and not a proof that none exists. The list of ordinary reductions is **not** proved exhaustive (T055-W3).

---

## 0. Hypotheses, closures, and cores

Let \(\mathcal{F}\) be a class of finite simple undirected graphs. CE, V-minimal CE, D0, weak closure, and strong closure are T-050 D0–D3. Candidate (A) and candidate (B) are T-052 Statement (A) and Statement (B). Candidate S7 and S8 are the T-055 approved lead sentences only, under T-054 section 0 and S1–S6:

- S7 lead: If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).
- S8 lead: If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.

**D-H.** \(\mathcal{F}\) is *hereditary*, or closed under ordinary vertex deletion, if \(H\in\mathcal{F}\) and \(S\subseteq V(H)\) imply \(H[S]\in\mathcal{F}\). No edge is added. \(\mathcal{F}_0\) is hereditary. Every hereditary class satisfies both weak closure and strong closure, because a bridge-side and a component are induced subgraphs. The converse is false: weak plus strong closure does not imply D-H. Boundary 2 is a witness class, and it contains no CE.

**D-C.** The *3-core* of a finite graph \(H\) is the graph obtained by repeatedly deleting every vertex of current degree less than 3, equivalently the unique maximal induced subgraph of minimum degree at least 3, or empty if there is none. No edge is added. \(H\) is *2-degenerate* if and only if every nonempty subgraph of \(H\) has a vertex of degree at most 2, if and only if the 3-core of \(H\) is empty.

Forbidden as a step or as a hypothesis, as in T-054: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex by adding an edge. Ordinary vertex deletion is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

T055-W1, T055-W2, T055-W3 are recorded as hedges in section 5. T-054 is not rewritten.

---

## 1. Part 1 — T055-W4 as a candidate (does not forbid a D0-bridge)

Throughout this section, \(\mathcal{F}\) satisfies D-H, and \(G\) is a V-minimal CE within \(\mathcal{F}\).

**S1.** Let \(S\) be any nonempty proper subset of \(V(G)\). Then \(G[S]\in\mathcal{F}\) by D-H, \(G[S]\) is a subgraph of \(G\) so it has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), and \(|S|<|V(G)|\). If \(\delta(G[S])\ge 3\), then \(G[S]\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), contradicting D2. Therefore no proper induced subgraph of \(G\) has minimum degree at least 3. Quantifier: every nonempty proper vertex subset of every V-minimal CE in every D-H class. The empty induced subgraph is not a CE. This step does not use (A), (B), S7, S8, a bridge, weak closure as a separate axiom, or strong closure as a separate axiom. D-H implies both closures; the membership used is D-H itself.

**S2.** Let \(e=uv\) be a D0-bridge of \(G\). By T-050 R15, the ends lie in distinct components of \(G-e\). Let \(A\) be the vertex set of the component containing \(u\), and \(B\) the vertex set of the component containing \(v\). Then \(v\notin A\) and \(u\notin B\), so \(A\) and \(B\) are nonempty and proper. Let \(C\) be the 3-core of \(G[A]\). If \(C\) is nonempty, then \(V(C)\subseteq A\), so \(C=G[V(C)]\) is a proper induced subgraph of \(G\) with \(\delta(C)\ge 3\), contradicting S1. Hence the 3-core of \(G[A]\) is empty, equivalently \(G[A]\) is 2-degenerate. The same holds for \(G[B]\). The only operation used is iterated ordinary deletion of vertices of current degree less than 3. No edge is added. The closure actually used is D-H. Weak closure is not sufficient for this step, by S3. (A) is not used: S2 does not need the ends to have degree 3 in \(G\).

**S2 does not forbid the bridge.** \(G[A]\) and \(G[B]\) fail \(\delta\ge 3\) at the first vertex of the deletion order, and every later nonempty remainder also has a vertex of degree less than 3, by S1. V-minimality fires on none of them. Boundary 1 realises empty 3-cores on both sides together with a D0-bridge, on a graph that contains a cycle of length 4 and is not a CE. REFEREE T-055 already recorded that T055-W4 does not forbid the bridge. This note does not claim otherwise.

**S3. Contrast with T-042 S6.** T-042 S6 says that L42 / weak closure alone does not imply that either side is 2-degenerate. That stands, and it is not contradicted by S1–S2.

- Weak closure, applied to the D0-bridge \(e\), puts \(G[A]\) and \(G[B]\) in \(\mathcal{F}\). It does not put an arbitrary induced subgraph of \(G[A]\) in \(\mathcal{F}\). The 3-core of \(G[A]\) is obtained by ordinary vertex deletion inside \(G[A]\), not by taking a component of \(G-e\).
- Strong closure puts each component of a graph already in \(\mathcal{F}\) into \(\mathcal{F}\). If \(G[A]\) is connected, as it is when it is a component of \(G-e\), strong closure gives nothing new inside \(G[A]\). It does not license deleting a degree-2 vertex.
- Even both closures together need not put the 3-core in \(\mathcal{F}\). Boundary 2 is a class with both closures whose member \(H\) has 3-core \(K_4\), and \(K_4\) is not in the class. That class contains no CE, so it is a membership-gap witness, not a V-minimal CE with a nonempty 3-core on a side. Under D-H the 3-core would be in \(\mathcal{F}\) and S1 would apply. Under weak plus strong alone, V-minimality need not fire on that 3-core.

---

## 2. Part 2 — obstruction, still candidate

Add the T-054 section 0 hypothesis that \(\mathcal{F}\) has both closures, and now also D-H. In particular \(\mathcal{F}\) may be \(\mathcal{F}_0\). Let \(G\) be a V-minimal CE in \(\mathcal{F}\). Suppose \(e=uv\) is a D0-bridge. Use candidate (A), (B), S7, S8, and S1–S2. Do not use contraction, suppression that adds an edge, Lemma 2.1, or Corollary 2.2.

**S4.** By (B), or by L42.1 once a bridge is assumed, \(G\) is connected. Cite T-050 R1–R5 for (B), never unrepaired T-042 S10. By T-050 R15 and the T055-W1 reason recorded in section 5, \(G-e\) has exactly two components, with vertex sets \(A\) and \(B\), and the only edge of \(G\) with one end in \(A\) and one end in \(B\) is \(e\). By (A), \(\deg_G(u)=\deg_G(v)=3\). As in T-054 S2, \(\delta(G[A])=2\) and \(u\) is the unique vertex of degree less than 3 in \(G[A]\). The first 3-core deletion in \(G[A]\) therefore removes \(u\) and leaves \(X=G[A\setminus\{u\}]\).

**S5.** \(X\in\mathcal{F}\) by D-H, not merely in the \(\mathcal{F}_0\) exception of T-054 S6. Only \(x\) and \(y\) lose a neighbour, each losing exactly one, so \(\delta(X)\ge 2\), and \(\delta(X)\ge 3\) if and only if \(\deg_G(x)\ge 4\) and \(\deg_G(y)\ge 4\). S8, whose hypothesis \(X\in\mathcal{F}\) now holds, gives that at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3. Hence \(\delta(X)=2\). If \(X\) is disconnected, S7 gives both degrees equal to 3, so both of \(x\) and \(y\) have degree 2 in \(X\). S7 is not needed for \(\delta(X)=2\). The same holds for \(Y\) and \(p,q\). This still does not forbid \(e\). S7 and S8 are not Corollary 2.2, and they are not 2-edge-connectivity.

**S6.** Every later nonempty remainder in the 3-core process of \(G[A]\) is a proper induced subgraph of \(G\), hence has a vertex of degree less than 3 by S1, and lies in \(\mathcal{F}\) by D-H. Each such remainder inherits the absence of \(2^{k}\)-cycles and fails only \(\delta\ge 3\). The process ends at the empty graph. The empty graph is not a CE, and it is not a cycle in \(G\). V-minimality never fires. The same holds for \(G[B]\).

**SG. 3-core of \(G\), and \(G-u\).** Because \(\delta(G)\ge 3\), the 3-core of \(G\) is \(G\) itself, so the process cannot start by deleting \(u\). If \(u\) is deleted anyway, \(v\) loses only the neighbour \(u\) and has degree 2 in \(G-u\), by (A). Thus \(G-u\) is not a smaller CE. The components of \(G-u\) are \(G[B]\) and the components of \(X\). Each of those has empty 3-core by S2 and S6, so the 3-core of \(G-u\) is empty. The same holds for \(G-v\). This is the T-054 S6 row for \(G-u\), now also under D-H, and it still fails \(\delta\ge 3\).

**S8. A simple cycle of \(G\) cannot use \(e\).** If a cycle used \(e\), the rest of the cycle would be a \(u\)–\(v\) path in \(G-e\), contradicting that \(A\) and \(B\) are distinct components of \(G-e\). This is the path observation already in T-054 S9. It is not an appeal to Lemma 2.1 or Corollary 2.2. Consequently any \(2^{k}\)-cycle of \(G\) would have to lie entirely in \(G[A]\) or entirely in \(G[B]\). Emptiness of the 3-core of a side does not produce such a cycle. 2-degeneracy of a graph does not imply a cycle of length 4, or of length 8, or of any length \(2^{k}\): a path, a tree, and a cycle of length 3, 5, 6, or 7 are 2-degenerate and contain no \(2^{k}\)-cycle for \(k\ge 2\). Those graphs do not satisfy the extra constraints of a side (unique degree-2 vertex, every other degree at least 3, and two such sides joined into a graph of minimum degree at least 3). Under those extra constraints:

- A cycle of length 4 is **not** forced. Boundary 1 has one. Boundary 4, locally checked, has none, and still has a cycle of length 8, and is not a CE.
- A cycle of length 8 is **not proved** to be forced, and is **not proved** to be avoidable among CEs. Boundary 3 is an existence schematic, not locally constructed, whose written cycle list has no cycle of length 4 and no cycle of length 8, and does have a cycle of length 16. It is not a CE. It does not prove that every graph of this shape has a \(2^{k}\)-cycle. It does not prove that a CE of this shape exists.
- No step in S1–S2 or S4–SG forces a \(2^{k}\)-cycle in \(G[A]\) or in \(G[B]\).

**S9. What would continue the argument, and why it is out of scope.** Let \(w\) be a current degree-2 vertex in the elimination, with neighbours \(a,b\). Ordinary deletion of \(w\) removes \(wa\) and \(wb\) and does not add \(ab\). Replacing the path \(a-w-b\) by the edge \(ab\), when \(ab\) is not already present, is suppression of a degree-2 vertex, which is contraction of \(wa\) or of \(wb\), and is forbidden. If \(ab\) is already present, deleting \(w\) is ordinary vertex deletion, already covered by S1 and S6: the remainder still has a vertex of degree less than 3 whenever it is a proper induced subgraph of \(G\). Contracting \(e\) is forbidden. Invoking Lemma 2.1 or Corollary 2.2 is forbidden. A cycle that used a newly added edge would correspond to a walk through \(w\) that is one edge longer, so the absence of \(2^{k}\)-cycles in \(G\) would not automatically pass to the suppressed graph; that is a further reason not to treat suppression as an ordinary deletion, and it is not a proof of either side. This paragraph does **not** say that these are the only reductions that could continue the argument (T055-W3).

**S10.** From (A)+(B)+S7+S8+S1–S2+\(\delta(G)\ge 3\)+V-minimality, the ordinary deletions written here — the six rows of T-054 S6, and now the iterated 3-core deletion of each side and of \(G-u\) and of \(G-v\) — each fail at least one of \(\delta\ge 3\), strictly smaller order, or, outside D-H, membership in \(\mathcal{F}\). Under D-H, membership holds, and \(\delta\ge 3\) still fails on every nonempty proper induced subgraph. This is an obstruction to a non-contraction proof from those hypotheses by those reductions. It is **not** a proof that a V-minimal CE with a D0-bridge exists. It is **not** a proof that none exists. It is **not** a proof that no other non-contraction proof exists. The list is not proved exhaustive.

---

## 3. What this does not claim / does not prove

This list is a list of non-claims. It is not a theorem that the listed statements are independent of the hypotheses. A model of the full hypothesis would be a CE, and whether any CE exists is open.

This note does not claim, and does not prove, any of the following:

- that a CE exists, with or without a D0-bridge;
- that every V-minimal CE in a D-H class has a D0-bridge, or that none has;
- that \(G\) is 2-edge-connected;
- that every graph with a D0-bridge, \(\delta\ge 3\), degree-3 ends, and 2-degenerate sides contains a \(2^{k}\)-cycle;
- Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5, or that Corollary 2.2 is closed;
- that contraction-scope is closed;
- the Erdős–Gyárfás conjecture;
- that S1, S2, S7, S8, or the 3-core constraint is locked, or that any of them may be encoded;
- that the cubic class is inside Part 1. The cubic class is not hereditary. Part 1 does not apply to cubic-restricted minimality. (B) still covers the cubic class by T-050 R1–R5; that is not Part 1.

Do not read S1, S2, S7, or S8 as a proof of 2-edge-connectivity. Do not read Part 1 as forbidding a D0-bridge.

---

## 4. Boundary checks (none is a CE; gold 7-check not run)

No schematic in this section is a CE. THEORIST did not run `code/gold_accept.py` or `verifiers/independent_eg_verifier.py`. A graph is not called a CE unless that gold 7-check says so, and it has not been asked to. Local NetworkX checks used `/workspace/erdos64_workspace/venv/bin/python` under `taskset -c 6-7` and `prlimit --as=900000000`. D0 was checked as component-count increase and against `nx.bridges`. Cycle lengths were taken from `nx.simple_cycles`, not from `cycle_basis` alone. Presence of a cycle of length 4, 8, or 16 is already enough to say the graph is not a CE. These checks are not a proof of S1–S10, and they do not exercise V-minimality of a CE. Boundary 3 was not constructed locally.

**Boundary 1.** T-050 B4 / T-054 B-T054-1. Two once-subdivided \(K_4\)s joined at the subdivision vertices. Local check: 10 vertices, connected, cubic, the joining edge is a D0-bridge, both ends have degree 3, each side has minimum degree 2 and empty 3-core, the 3-core of the whole graph is the graph itself, and the graph contains a cycle of length 4. It is **not a CE**. Empty 3-cores on both sides do not remove the bridge. Under cubic-restricted minimality this graph is outside (A), because the cubic class fails weak closure. As a member of \(\mathcal{F}_0\) it is still not a CE.

**Boundary 2.** Membership gap for weak plus strong closure, not a CE. Let \(H\) be \(K_4\) together with one extra vertex \(t\) adjacent to two distinct vertices of the \(K_4\) (the edge of the \(K_4\) between those two vertices is kept). Let \(J\) be two disjoint copies of \(H\) with the two extra vertices joined by one edge. Let \(\mathcal{F}=\{H,J\}\) up to isomorphism. Local check: \(H\) is connected, has no D0-bridge, every edge of \(H\) lies on a triangle, \(\deg(t)=2\), and the 3-core of \(H\) is \(K_4\). \(J\) is connected, its only D0-bridge is the joining edge, and both sides of that bridge are isomorphic to \(H\). So \(\mathcal{F}\) is strongly closed (both graphs are connected) and weakly closed (the only bridge-sides are copies of \(H\)). \(K_4\) is isomorphic to neither \(H\) nor \(J\), so the 3-core of \(H\) is not in \(\mathcal{F}\). Both graphs contain a cycle of length 4. They are **not CEs**. The class contains no CE, so this does not exercise V-minimality. It shows that S2’s membership of the 3-core uses D-H, not weak plus strong closure. T-042 S6 is not contradicted.

**Boundary 3.** Existence schematic from the brain file, not locally constructed, not a CE. By the Erdős–Sachs theorem there exists a finite connected cubic graph \(K\) of girth at least 9. Let \(C=v_0v_1\ldots v_{15}v_0\) be a cycle of length 16, disjoint from 16 copies \(K_0,\ldots,K_{15}\) of \(K\). For each \(i\), subdivide one edge of \(K_i\) by a new vertex \(s_i\), and add the edge \(s_iv_i\). Let \(G\) be the resulting graph. The following is a candidate written argument, not a computer check.

- \(G\) is connected and cubic, so \(\delta(G)=3\). Each edge \(s_iv_i\) is a D0-bridge: one component of \(G-s_iv_i\) is the subdivided copy of \(K_i\).
- Let \(H_i\) be \(K_i\) with one edge \(ab\) subdivided by \(s_i\). Then \(s_i\notin C\) for any induced subgraph \(C\) of \(H_i\) with \(\delta(C)\ge 3\), because \(\deg_{H_i}(s_i)=2\). If \(a\in V(C)\), then \(\deg_C(a)\le \deg_{H_i-s_i}(a)=2\). Likewise \(b\notin V(C)\). So \(V(C)\subseteq V(K_i)\setminus\{a,b\}\), and \(C=K_i[V(C)]\). Since \(K_i\) is connected and cubic and \(V(C)\) is nonempty and proper, some vertex of \(C\) has a neighbour in \(V(K_i)\setminus V(C)\), hence has degree at most 2 in \(C\). Contradiction. Therefore the 3-core of each side \(H_i\) is empty.
- Let \(B_i=V(G)\setminus V(H_i)\). In \(G[B_i]\), \(\deg(v_i)=2\), and every other vertex has degree 3. Deleting \(v_i\) drops \(v_{i-1}\) and \(v_{i+1}\) to degree 2. Iterating around the cycle of length 16 deletes every \(v_j\). When \(v_j\) is deleted, \(s_j\) drops to degree 2, and the copy \(H_j\) then empties by the previous paragraph. So the 3-core of \(G[B_i]\) is empty.
- No cycle of \(G\) uses any edge \(s_iv_i\), because each is a D0-bridge. A cycle lying in one \(H_i\) and not through \(s_i\) is a cycle of \(K_i\), of length at least 9. A cycle in \(H_i\) through \(s_i\) corresponds to a cycle of \(K_i\) through \(ab\), plus one, of length at least 10. A cycle that is not contained in any \(H_i\) cannot enter the interior of any \(H_j\), because the only edge leaving \(H_j\) is \(s_jv_j\). The only remaining cycle is \(C\) itself, of length 16. Hence \(G\) has no cycle of length 4 and no cycle of length 8, and it has a cycle of length 16. It is **not a CE**.
- The cycle of length 16 is a feature of this construction. This schematic does not prove that every graph with a D0-bridge, \(\delta\ge 3\), degree-3 ends, and 2-degenerate sides has a \(2^{k}\)-cycle. It does not prove that a CE of that shape exists. Gold 7-check was not run.

**Boundary 4.** Locally checked, not a CE. Take the cycle \(12345\). Add \(v\) adjacent to 1 and 2, add \(w\) adjacent to 3 and 4, add \(t\) adjacent to \(v\) and \(w\), add \(s\) adjacent to \(t\) and 5. This side has 9 vertices, minimum degree 2 at the unique vertex \(s\), every other degree 3, empty 3-core, and cycle lengths 3, 5, 6, 7, 8, 9. Join two copies of this side by an edge between the two copies of \(s\). Local check: 18 vertices, 27 edges, connected, cubic, the joining edge is a D0-bridge, both ends have degree 3, each side has minimum degree 2 and empty 3-core, the 3-core of the whole graph is the graph itself, \(X\) is connected with minimum degree 2, both neighbours of the end in the side have degree 3 in \(G\) (so S8 holds and S7’s hypothesis fails), \(G-u\) has degree 2 at the other end and empty 3-core, and the graph contains a cycle of length 8 and does not contain a cycle of length 4. It is **not a CE**. It shows that the shape does not force a cycle of length 4. It does not show that the shape avoids every \(2^{k}\)-cycle. The same local pattern holds for two once-subdivided Petersen graphs joined at the subdivision vertices (22 vertices, girth 5, empty 3-cores on both sides, cycle of length 8, not a CE) and for two once-subdivided Heawood graphs joined the same way (30 vertices, girth 6, empty 3-cores on both sides, cycle of length 8, not a CE).

**Boundary 5.** T-054 B-T054-3, locally rechecked. Subdivide one edge of a \(K_4\) and one edge of a \(K_5\), and join the subdivision vertices. 11 vertices, connected, \(\delta=3\), D0-bridge, ends of degree 3, cycle of length 4, not a CE. The \(K_4\) side has empty 3-core. The \(K_5\) side has minimum degree 2 at the end and 3-core of order 5. This does not contradict S1–S2, because the graph is not a CE. Under D-H, a V-minimal CE cannot have a side of this second shape.

**Boundary 6.** If \(\mathcal{F}\) contains no CE, there is no V-minimal CE in \(\mathcal{F}\), and S1–S10 have no instance. Vacuity is not a proof that no CE exists, and it is not a proof that no CE has a bridge.

Local supporting check, not a proof of S1: every proper induced subgraph of \(K_4\), of the 3-prism, and of the Petersen graph has a vertex of degree at most 2. That is the cubic special case of the degree drop used in Boundary 3. It is not V-minimality.

---

## 5. Optional hedges of T-055, recorded only in this new note

- **T055-W1.** T-054 S1, line 28. The conclusion “\(G-e\) has exactly two components, \(V(G)=A\cup B\)” is kept. The written reason “\(e\) is the only \(A\)–\(B\) edge” does not by itself exclude a third component of \(G-e\). Correct reason, used in S4 above: a third component of \(G-e\) would contain neither \(u\) nor \(v\), hence would already be a component of \(G\), contradicting connectedness of \(G\). T-054 is not rewritten.
- **T055-W2.** T-054 S6, line 49. Read the closure sentence as: strong closure yields membership of a component only from membership of its parent; it does not put a vertex-deleted subgraph into \(\mathcal{F}\). Under D-H, the vertex-deleted subgraph is in \(\mathcal{F}\). That is S5, and it still does not produce a smaller CE.
- **T055-W3.** T-054 S10 first sentence, and the T-054 status paragraph. Only the six-row table was audited there. This note adds the iterated 3-core deletion and does **not** prove that every ordinary deletion has now been listed. Do not read S10 of this note, or the status paragraph of T-054, as “no non-contraction proof exists”. The standing sentence remains: by the reductions on file, including now S1–S2, S4–S6, SG, and S8–S9, the listed hypotheses do not rule out a D0-bridge.

---

## 6. Encoding and process

- Do not lock (A), (B), S7, S8, S1, S2, or the 3-core constraint. Do not encode any of them. Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, PC1–PC4, or C1–C4 into any solver. Do not write `verified_results`.
- Do not signal Track PIDs. Do not run g420. Do not treat any search as UNSAT or a bound.
- Do not cite unrepaired T-042 S10 as the repaired connectedness step. Do not cite T-042 S12 as closing 2-edge-connectivity.
- Do not adopt Call 1 CLOSED. Contraction-scope remains NOT CLOSED.
- Do not claim a CE. Do not claim the conjecture. Do not claim Corollary 2.2 is closed.
- L42 wording loop stays stopped. This file is not another T-052 wording repair. T053-W2 MINOR was not assigned and is not addressed here.
- Please send this file to REFEREE. No self-PASS.

Requires gate: REFEREE.
