A gpt output mentioned inside Document A is not included in this prompt and is not authority. Where Document A says its written Boundary 3 argument replaces a reason from that file, audit the written argument in Document A, not the replaced reason.

Line-check Document A. The other documents are the definitions and candidate steps Document A cites. They are not themselves under review except as Document A uses them. Do not treat any status sentence in Document A as proved.

NAMING. In Document A section 0, the two bullets "S7 lead" and "S8 lead" are the T-055 candidate degree sentences, under Document D T-054 section 0 and S1 through S6. Call them T-055-S7 and T-055-S8 below. Document A Part 2 heading **S8.** ("A simple cycle of G cannot use e") is a different statement. Call it T-056-S8. Do not conflate them. Document A S5's "S8, whose hypothesis X in F now holds" refers to T-055-S8, not to T-056-S8.

# Document A (the note under review)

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


# Document B (T-050 D0–D3 and R1–R17, as cited)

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


# Document C (T-052 D0–D3 and Statement (A) / Statement (B) hypothesis plus conclusion only)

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


# Document D (T-054 section 0 and S1–S10; then T-055 approved lead sentences and the recorded items T055-W3, T055-W4)

## T-054 section 0 and S1–S10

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


## T-055 approved leads and T055-W3, T055-W4

## approved_statement_wording

Still `CANDIDATE_RESULT`. Not locked. Not `verified_results`. These are the lead sentences of S7 and of S8 only, under the hypotheses of T-054 section 0 and S1 through S6 (both closures, G a V-minimal CE in F, e a D0-bridge, X = G[A∖{u}] as in S4). They do **not** forbid a D0-bridge. They are **not** Corollary 2.2. Headings, the words “candidate, still does not forbid a bridge”, the S7 closing “even less of a CE”, S10, and the status paragraph are **not** approved.

**S7 lead, word for word:**
```
If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).
```

**S8 lead, word for word:**
```
If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.
```

S10 first sentence: **null** (would not PASS word for word). Status-paragraph exhaustiveness: **null**. (A) and (B) themselves were already candidate-worded in T-053; this note does not create a new wording of them. L42 wording loop stays STOPPED.

| T055-W3 | MINOR | T-054 line 11 status paragraph; S10 first sentence (line 73) | “Every ordinary deletion” and “the reductions that would continue … are” are unaudited / exhaustive. Only the six-row table is on file. | Read S10’s hedge “by the reductions on file” as the standing sentence. Do not promote the status paragraph to “no non-contraction proof exists”. Do not lock. Optional: name the six graphs, and say the list is not proved exhaustive. Do not rewrite T-054 from this report. |
| T055-W4 | MINOR | S6 / S10; unaudited | In F0 or a hereditary class, the 3-core of G[A] (iterated ordinary vertex deletion, no edge added) would be a smaller CE if nonempty, so both sides would be 2-degenerate. Also, no proper induced subgraph of a V-minimal CE in F0 has δ≥3. Neither forbids a D0-bridge. B-T054-1 has empty 3-cores on both sides and still has the bridge (not a CE). T-042 S6 is about L42 / weak closure alone. | Record as an unaudited constraint, not as a forbidding reduction, and not as Corollary 2.2. Do not encode. Do not lock. |


# Document E (T-042 unrepaired S10, S12, L42 statement and S1–S6, only as the text Document A says not to cite as the repaired step / not to contradict)

Let \(\mathcal{F}\) be closed under taking a connected component (as a graph). Let \(G\) be a V-minimal CE within \(\mathcal{F}\). If \(G\) is disconnected, let \(H\) be any component of \(G\). Every neighbour of a vertex of \(H\) lies in \(H\), so \(\delta(H)=\delta(G)\ge 3\). \(H\) is a subgraph of \(G\), so it has no \(2^{k}\)-cycle. By closure, \(H\in\mathcal{F}\). And \(|V(H)|<|V(G)|\). This contradicts V-minimality. Hence \(G\) is connected.

**S12 (Corollary 2.2 inside \(\mathcal{F}_0\), candidate only).** If Lemma 2.1 is accepted for \(\mathcal{F}_0\), then every edge of a lex-minimal CE \(G\) in \(\mathcal{F}_0\) lies in a cycle, so \(G\) has no bridge. By S10–S11, \(G\) is connected. A connected graph with no bridge is 2-edge-connected. The published one-line proof of Corollary 2.2 does not write S10. THEORIST records S10 as a candidate fill of that implicit step. It does not change the published statement of Corollary 2.2, and it does not close contraction-scope.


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


# Questions. Answer each. Status must be SOUND, GAP, or FALSE. Give exact location in Document A. If you find a missed ordinary reduction that forbids a D0-bridge or forces a simple 2^k-cycle from the written hypotheses without contraction, suppression that adds an edge, Lemma 2.1, or Corollary 2.2, say so explicitly and write the reduction. Do not invent a CE. Do not treat a schematic that contains a cycle of length 4, 8, or 16 as a CE.

Q1. Document A D-H and D-C. Is the definition of hereditary / ordinary vertex deletion correct (no edge added)? Is F0 hereditary? Does every hereditary class satisfy both weak closure and strong closure, because a bridge-side and a component are induced subgraphs? Is the converse correctly denied? Is the 3-core definition (iterated deletion of current degree less than 3; unique maximal induced subgraph of minimum degree at least 3, or empty) equivalent to 2-degeneracy of the empty-core case, as written?

Q2. Part 1 S1. Let F satisfy D-H and let G be a V-minimal CE in F. For every nonempty proper S subset of V(G), is G[S] in F, free of simple 2^k-cycles, of smaller order, and therefore not of minimum degree at least 3? Does this use (A), (B), T-055-S7, T-055-S8, a bridge, or weak/strong closure as a separate axiom, or only D-H and V-minimality? Does it require G[S] to be connected? (A CE is not required to be connected.) Any hidden hypothesis (order of G, 3-regular, 2-connected, 3-connected)?

Q3. Part 1 S2. If e=uv is a D0-bridge, A the component of G-e containing u, C the 3-core of G[A]: if C is nonempty, is C a proper induced subgraph of G with minimum degree at least 3, contradicting S1? Is A proper and nonempty for a D0-bridge under R15 even if G were disconnected? Does the step use only iterated ordinary vertex deletion (no edge added) and D-H? Does it use (A)? Does S2 forbid the D0-bridge? The note says it does not. Attack that. Does "G[A] and G[B] fail delta >= 3 at the first vertex of the deletion order" follow from S1 without (A), or does it need something else? Under S2 alone, before (A), must the first deleted vertex be the bridge end?

Q4. S3 and Boundary 2. Does weak closure put G[A] in F but not an arbitrary induced subgraph of G[A]? Does strong closure, when G[A] is a component of G-e, give nothing new inside G[A]? Is Boundary 2's class F = {H, J} up to isomorphism weakly closed and strongly closed, with the 3-core of H equal to K4, and K4 not in F? Does that class contain a CE? Is it a valid membership-gap witness that weak plus strong closure need not put the 3-core in F, and that V-minimality need not fire on that 3-core? Is T-042 S6 ("L42 does not imply that either side is 2-degenerate") still not contradicted by S1 and S2?

Q5. Did any step in Document A silently use edge contraction, suppression of a degree-2 vertex that adds an edge, Lemma 2.1, or Corollary 2.2? Check S1, S2, S4, S5, S6, SG, T-056-S8, S9, S10, and Boundary 3's written argument, including the sentence that a cycle through s_i in H_i "corresponds to a cycle of K_i through ab, plus one".

Q6. S4. The note says "By (B), or by L42.1 once a bridge is assumed, G is connected. Cite T-050 R1–R5 for (B), never unrepaired T-042 S10." Under Part 2's hypotheses (D-H, hence both closures, and e a D0-bridge), is connectedness given by (B) / R1–R5? Is the phrase "or by L42.1 once a bridge is assumed" a valid alternative (T-052 (A) L42.1 / T-050 R8–R14) or a gap or a silent appeal to unrepaired T-042 S10? Is "G-e has exactly two components" correctly justified by the T055-W1 reason (a third component of G-e would already be a component of G)? Does (A) give deg u = deg v = 3, and is u the unique vertex of degree less than 3 in G[A], so the first 3-core deletion removes u and leaves X = G[A without u]? Are x, y (from T-054 S4) actually named in S4, or is that a missing definition before S5 uses them?

Q7. S5. Under D-H, is X in F? Do only x and y lose a neighbour, each exactly one, so delta(X) >= 2, and delta(X) >= 3 iff deg_G(x) >= 4 and deg_G(y) >= 4? Does T-055-S8 then give that at least one of those degrees equals 3, hence delta(X) = 2? If X is disconnected, does T-055-S7 give both degrees equal to 3? Does T-055-S7 need to be used for delta(X) = 2? Does any of this forbid e? Are T-055-S7 and T-055-S8 being treated as Corollary 2.2 or as 2-edge-connectivity? Same for Y and p, q.

Q8. S6. Is every later nonempty remainder in the 3-core process of G[A] a proper induced subgraph of G, hence of minimum degree less than 3 by S1, and in F by D-H? Does the process end at the empty graph? Does V-minimality fire on any remainder? Same for G[B]. Does this forbid the bridge or force a 2^k-cycle?

Q9. SG. Because delta(G) >= 3, is the 3-core of G equal to G, so the process cannot start by deleting u? If u is deleted anyway, does (A) give deg_(G-u)(v) = 2? Are the components of G-u exactly G[B] and the components of X? Does each of those have empty 3-core by S2 and S6, and is the 3-core of G-u therefore empty? Any gap if X is disconnected, or if a component of X had a nonempty 3-core that S6 somehow missed? Does this produce a smaller CE?

Q10. T-056-S8. Is it correct that a simple cycle of G cannot use e, because the rest would be a u–v path in G-e? Is that an appeal to Lemma 2.1 or Corollary 2.2? Does emptiness of the 3-core of a side produce a 2^k-cycle? Is it correct that 2-degeneracy alone does not imply a cycle of length 4, 8, or any 2^k (path, tree, C3, C5, C6, C7)? Does the note wrongly claim those graphs satisfy the extra constraints of a side? Under the extra constraints (unique degree-2 vertex, every other degree at least 3 in the side, two such sides joined into a graph of minimum degree at least 3), is a C4 not forced, as claimed? Is a C8 not proved forced and not proved avoidable among CEs, as claimed? Does any step in S1, S2, S4, S5, S6, SG force a 2^k-cycle in G[A] or G[B]?

Q11. S9. Is replacing the path a-w-b by a new edge ab correctly identified as suppression / contraction, forbidden? If ab is already present, is deleting w ordinary vertex deletion already covered by S1 and S6? Is the remark about a newly added edge and walks of length one greater a further reason not to treat suppression as ordinary deletion, and correctly not a proof of either side? Does the paragraph claim, or correctly refuse to claim, that these are the only reductions that could continue the argument?

Q12. S10 and the status paragraph. Is the obstruction accurate for the reductions written (the six rows of T-054 S6, the iterated 3-core of each side, and of G-u and of G-v)? Did the note miss a non-contraction ordinary reduction, from D-H plus candidate (A), (B), T-055-S7, T-055-S8, S1, S2, delta(G) >= 3, and V-minimality, that would forbid a D0-bridge or force a simple 2^k-cycle? Consider at least: ordinary edge deletion; deletion of a vertex other than a current degree-less-than-3 vertex; taking a block, a component of G-u, or an induced subgraph that is not a 3-core remainder; using that X in F and delta(X) = 2 together with the two neighbours of u; using both sides at once; G minus the bridge. If you find one, write it. If you do not, say that you found none, and that this does not prove none exists (T055-W3). Does S10 or the status paragraph claim the list is exhaustive? Does either claim a bridged CE exists, that none exists, or that no other non-contraction proof exists?

Q13. Boundary 3 written argument (not the brain-file reason, which the note says does not apply). Is each s_i v_i a D0-bridge? Is G connected and cubic? Is the 3-core of each side H_i empty, by the written argument (s_i has degree 2; a and b cannot lie in an induced subgraph of minimum degree at least 3; any nonempty proper induced subgraph of the connected cubic K_i has a vertex of degree at most 2)? Is the 3-core of G[B_i] empty, by the written deletion around the 16-cycle? Any hole when j = i (s_i is not in G[B_i])? Is the cycle list complete: no cycle uses a bridge; cycles in H_i not through s_i have length at least 9; cycles in H_i through s_i have length at least 10; the only other cycle is the 16-cycle? Does this establish no C4, no C8, and a C16? Is Boundary 3 treated as a CE? Does it prove that every graph of this shape has a 2^k-cycle? Does it prove a CE of this shape exists? Does the appeal to the Erdős–Sachs theorem (existence of a finite connected cubic graph of girth at least 9) get used only as existence of K, not as a CE?

Q14. Boundary 1, Boundary 4, Boundary 5. As written, are they treated as CEs? Does Boundary 1 realise empty 3-cores on both sides with a D0-bridge and a C4, and does that (if the local claims were granted) show S2 does not forbid the bridge, without exercising V-minimality of a CE? Does Boundary 5's K5-side nonempty 3-core contradict S1 or S2, given the graph is not a CE? Is "under D-H, a V-minimal CE cannot have a side of this second shape" correct given S2?

Q15. Boundary 6. Is vacuity treated as a proof that no CE exists, or that no CE has a bridge?

Q16. Cubic class. Does Document A explicitly put the cubic class outside Part 1, because it is not hereditary? Is that correct? Does it wrongly apply S1 or S2 to cubic-restricted minimality? The remark that (B) still covers the cubic class by R1–R5: is that a Part 1 claim?

Q17. Section 3 non-claims, section 5 hedges, connectedness citations. Are the non-claims adequate? Does any sentence cite unrepaired T-042 S10 as the repaired connectedness step, or cite T-042 S12 as closing 2-edge-connectivity? Is Call 1 CLOSED adopted? Is NOT CLOSED kept? Does the note claim PART1_OK as a locked lemma?

Q18. For each of the following Document A sentences, say whether you would accept it word for word as a candidate statement under the hypotheses the note actually uses, or not. Do not promote it.
(a) S1's "Therefore no proper induced subgraph of G has minimum degree at least 3."
(b) S2's "Hence the 3-core of G[A] is empty, equivalently G[A] is 2-degenerate." and the same for G[B].
(c) S2's "S2 does not forbid the bridge" as a claim about the argument, not about existence.
(d) S5's "Hence delta(X) = 2." and "This still does not forbid e."
(e) S10's last three sentences (not a proof a bridged CE exists; not a proof none exists; not a proof no other non-contraction proof exists; list not proved exhaustive).

End with a one-paragraph independent verdict: PASS, GAP_REPAIRABLE, FATAL_FLAW, or OVERCLAIM_ONLY, and the exact blocking issues if not PASS.
