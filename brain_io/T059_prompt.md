Preface. Audit Document A as written. Do not treat Document A's status paragraph, Choice (i), or any "still CANDIDATE" label as evidence that the steps are correct. The gpt-6.2-sol output and the prior opus output are not included and are not authority. No ORCH commentary is included.

# Document A — the note under audit (full text)

# T-058 — R-W in \(\mathcal{F}_0\), R-D equal sides, and \(\mathcal{F}_3\) versus the cubic class

**Claim level:** `CANDIDATE_RESULT`. Nothing in this file is locked. Nothing is a `VERIFIED_LEMMA`. There is no self-PASS. This file does not create `approved_statement_wording`. Originality is not claimed. Do not encode R-W, R-D, S1, S2, (A), (B), T-055-S7, T-055-S8, the 3-core constraint, Lemma 2.1, or Corollary 2.2.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md`, `proofs/W2_THEO_T-050_L42_repair.md`, `proofs/W2_THEO_T-052_L42_wording.md`, `proofs/W2_THEO_T-054_bridge_from_AB.md`, `proofs/W2_THEO_T-056_hereditary_3core.md`, `reports/W2_REF_T-055_t054_bridge_obstruction.md`, `reports/W2_REF_T-057_t056_hereditary_3core.md`, or `reports/FINAL_REPORT.md`. The Track 2 script `runs/track_2_targeted_search/work/general_n16_cegar.py` is not signaled and is not rewritten. L42 wording loop stays STOPPED. This is not another T-052 wording repair.

**Cite for repaired steps.** Connectedness of a V-minimal CE in a strongly closed class is T-050 R1–R5 (`\delta(H)\ge 3` on a component), never unrepaired T-042 S10 (`\delta(H)=\delta(G)`). Sides of a D0-bridge are T-050 R15. Do **not** cite T-042 S12 as closing 2-edge-connectivity. Call 1 CLOSED is not adopted. Contraction-scope remains **NOT CLOSED**.

**Naming.** T-055-S7 and T-055-S8 are the T-055 approved degree leads, still `CANDIDATE`. T-056 has no heading S7. T-056-S8 is the observation that a simple cycle cannot use the D0-bridge; it is not T-055-S8. \(\mathcal{F}_0\) is the class of all finite simple undirected graphs. \(\mathcal{F}_3\) is the class of finite simple undirected graphs of maximum degree at most 3. The cubic class is the class of 3-regular graphs. R-W and R-D are defined in section 0. Approved-still-candidate sentences from T-056 S2 and S10, and from T-055-S7 and T-055-S8, are not reworded here.

**External brain.** Exactly one streamed call of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no `--no-stream`, no model switch, no retry. Status OK, not `EMPTY_CONTENT`. Output `brain_io/T058_gpt62sol_high_out.md`, first line `CHOICE_I`. THEORIST line-checked every step below against T-050 R1–R5 and R15, T-052 (A), T-056 S1–S2, the T-057 report, and the local NetworkX checks in section 2. The brain file is not authority. Where this note tightens or replaces a sentence of the brain file, this note wins. In particular the brain's S15 does not claim that R-D of a side of the \(K_{3,3}\) join is cubic; the local check shows that R-D restores the ends to degree 4, so that R-D leaves \(\mathcal{F}_3\) and stays bipartite. REFEREE T-057 and its opus file are not authority for the choice; the choice is recorded only after the line-check in section 1.

**Status in one paragraph.** Choice **(i)**, still `CANDIDATE`. Under the line-check below, R-W of the smaller-or-equal side of a D0-bridge of a V-minimal CE in \(\mathcal{F}_0\) is a strictly smaller CE in \(\mathcal{F}_0\). Therefore, as a candidate, no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge. This withdraws, in this note only, the \(\mathcal{F}_0\) reading of the T-056 status paragraph that nothing from the listed hypotheses produces a smaller CE. It does not rewrite that paragraph in the T-056 file. R-W does not use (A), T-055-S7, T-055-S8, T-056 S1, T-056 S2, the 3-core process, contraction of an edge of \(G\), suppression of a degree-2 vertex of \(G\) that adds an edge, Lemma 2.1, or Corollary 2.2. Candidate (B) / T-050 R1–R5 is sufficient for connectedness of a V-minimal CE in \(\mathcal{F}_0\) and is not essential to the order comparison. R-W is not ordinary vertex deletion and is not an induced subgraph of \(G\). R-D, if admitted, forces equal sides in \(\mathcal{F}_0\) and does not forbid the bridge. R-W leaves \(\mathcal{F}_3\). R-W need not stay in a general D-H class. The remaining ordinary-deletion obstruction is therefore restricted to classes in which R-W need not lie in \(\mathcal{F}\), and to \(\mathcal{F}_3\). T-056 S1 and S2 remain SOUND as candidate under D-H and still do not themselves forbid a D0-bridge. R-W is not Corollary 2.2, is not 2-edge-connectivity of every CE, and does not close contraction-scope. Part 1 of T-056 does not apply when \(\mathcal{F}\) is the cubic class, and it does apply when \(\mathcal{F}=\mathcal{F}_3\). (A) applies when \(\mathcal{F}=\mathcal{F}_3\), and does not apply when \(\mathcal{F}\) is the cubic class. No CE is claimed. The conjecture is not claimed. Local non-CE checks do not exercise V-minimality of a CE.

---

## 0. Definitions used here

Let \(\mathcal{F}\) be a class of finite simple undirected graphs. CE, V-minimal CE, D0, weak closure, strong closure, and D-H are as in T-050 D0–D3 and T-056 section 0. Candidate (A) and candidate (B) are T-052 Statement (A) and Statement (B).

Let \(e=uv\) be a D0-bridge of a finite simple graph \(G\), connected or not. Deleting \(e\) splits the unique component of \(G\) that contained \(e\) into exactly two components, and leaves every other component of \(G\) unchanged. Write \(A\) for the vertex set of the component of \(G-e\) containing \(u\), and \(B\) for the vertex set of the component of \(G-e\) containing \(v\). By T-050 R15 the sides are distinct, so \(A\cap B=\emptyset\). The only edge of \(G\) with one end in \(A\) and one end in \(B\) is \(e\). There is no edge of \(G\) from \(A\) to \(V(G)\setminus (A\cup B)\). Write \(a=|A|\), \(b=|B|\), \(n=|V(G)|\), and \(H=G[A]\). Then \(H\) is connected, \(v\notin A\), and

\[
\deg_H(u)=\deg_G(u)-1,\qquad \deg_H(x)=\deg_G(x)\ \text{for every }x\in A\setminus\{u\}.
\]

The same holds with the roles of \(u,A\) and \(v,B\) exchanged.

**R-W.** Let \(H_1\) and \(H_2\) be disjoint copies of \(H\), and let \(u_1,u_2\) be the copies of \(u\). Form \(W\) from \(H_1\cup H_2\) by identifying \(u_1\) and \(u_2\) to a single new vertex \(w\). Equivalently, \(W\) is the graph R-D below with the new joining edge contracted. That joining edge is not an edge of \(G\).

**R-D.** Form \(D\) from two disjoint copies of \(H\) by adding a new edge between the two copies of \(u\).

**Classes.** \(\mathcal{F}_0\) is hereditary, and therefore weakly and strongly closed. \(\mathcal{F}_3\) is hereditary: an induced subgraph cannot increase maximum degree. A CE in \(\mathcal{F}_3\) has \(\delta\ge 3\) and maximum degree at most 3, so it is 3-regular. The cubic class is not hereditary: deleting a vertex of a 3-regular graph drops the degrees of its neighbours. The cubic class is not weakly closed: if \(e=uv\) is a D0-bridge of a cubic graph and \(A\) is the component of \(G-e\) containing \(u\), then \(\deg_{G[A]}(u)=2\), so \(G[A]\) is not cubic. Boundary 1 is a concrete witness of that failure, and it is not a CE.

Forbidden as a step or as a hypothesis, as in T-054 and T-056: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, contraction of any edge of \(G\), and suppressing a degree-2 vertex of \(G\) by adding an edge. Ordinary vertex deletion, with no edge added, is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

---

## 1. T057-G1 line-check and choice (i)

Throughout this section, unless a step says otherwise, \(G\) is a V-minimal CE in \(\mathcal{F}_0\) and \(e=uv\) is a D0-bridge of \(G\). Quantifier range of the candidate conclusion S5: every V-minimal CE in \(\mathcal{F}_0\). The steps S1–S3 that do not use V-minimality hold for every finite simple \(G\) of minimum degree at least 3 with a D0-bridge, whether or not \(G\) is a CE.

**S1. \(W\) is simple.** No edge of \(H\) joined \(u\) to itself, so identifying \(u_1\) and \(u_2\) creates no loop. The neighbour set of \(u_1\) in \(H_1\) and the neighbour set of \(u_2\) in \(H_2\) are disjoint, because the copies are disjoint except for the identification of the roots. So identifying them creates no parallel edge. \(H\) is an induced subgraph of the simple graph \(G\), so \(H\) is simple. Hence \(W\) is simple. This uses D0 / T-050 R15 and simplicity of \(G\). It does not use \(\delta(G)\ge 3\), a CE hypothesis, or V-minimality.

**S2. Degrees in \(W\).** Assume \(\delta(G)\ge 3\). Then \(\deg_H(u)=\deg_G(u)-1\ge 2\), so \(a\ge 3\). For every \(x\in A\setminus\{u\}\), \(\deg_H(x)=\deg_G(x)\ge 3\). In \(W\), every vertex other than \(w\) keeps the degree it had in its copy of \(H\), and

\[
\deg_W(w)=2(\deg_G(u)-1)\ge 4.
\]

Hence \(\delta(W)\ge 3\). This uses \(\delta(G)\ge 3\) and D0 / T-050 R15. It does not use (A): the ends need not have degree exactly 3. If \(\deg_G(u)\ge 4\), then \(\deg_W(w)\ge 6\).

**S3. Cut vertex, cycles, and CE membership in \(\mathcal{F}_0\).** The two copies of the connected graph \(H\) meet only at \(w\), so \(W\) is connected. Each copy of \(H-u\) is nonempty, because \(\deg_H(u)\ge 2\). Deleting \(w\) separates those two nonempty remainders, so \(w\) is a cut vertex of \(W\). A simple cycle of \(W\) that does not contain \(w\) lies in one copy. A simple cycle of \(W\) that contains \(w\) uses \(w\) exactly once, so deleting \(w\) from the cycle leaves a path in \(W-w\), and that path lies in one copy. Therefore every simple cycle of \(W\) is a simple cycle of the same length in \(H\), hence in \(G\). If \(G\) is a CE, then \(W\) has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), and by S2 one has \(\delta(W)\ge 3\), and \(W\in\mathcal{F}_0\). So \(W\) is a CE in \(\mathcal{F}_0\). This does not use V-minimality. It does not create a cycle that was not already a cycle of \(G\).

**S4. Order, without connectedness.** The identification removes exactly one of the two copies of \(u\), so \(|V(W)|=2a-1\). If \(a\le b\), then \(2a-1 < a+b\). Always \(a+b\le n\), because \(A\cap B=\emptyset\) and \(A\cup B\subseteq V(G)\). Thus if \(a\le b\), then \(2a-1 < n\). The last comparison does not use connectedness of \(G\). Candidate (B) / T-050 R1–R5 is sufficient to obtain \(a+b=n\) for a V-minimal CE in the strongly closed class \(\mathcal{F}_0\), by applying \(\delta(H)\ge 3\) to a component. That connectedness result is not essential to the order comparison. Unrepaired T-042 S10 is not used.

**S5. V-minimality in \(\mathcal{F}_0\), candidate.** If \(a\le b\), then by S3 and S4 the graph \(W\) is a CE in \(\mathcal{F}_0\) of order strictly less than \(n\), contradicting V-minimality of \(G\). If \(b\le a\), the same construction on \(G[B]\), rooted at \(v\), yields a CE in \(\mathcal{F}_0\) of order \(2b-1 < n\), again a contradiction. At least one of \(a\le b\) and \(b\le a\) holds. Therefore, as a candidate, no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge. This is a statement about V-minimal CEs in \(\mathcal{F}_0\). It is not a statement about every CE. It is not a statement that a CE exists. It is not the conjecture.

**S6. Dependencies.** Used: D0 / T-050 R15, simplicity of \(G\), \(\delta(G)\ge 3\), the CE cycle restriction inherited by subgraphs, membership of every finite simple graph in \(\mathcal{F}_0\), and V-minimality in \(\mathcal{F}_0\). Not used: (A); T-055-S7; T-055-S8; T-056 S1; T-056 S2; the 3-core process; contraction of an edge of \(G\); suppression of a degree-2 vertex of \(G\) by adding an edge; Lemma 2.1; Corollary 2.2. As S4 records, (B) / T-050 R1–R5 is not essential to the order comparison. If one prefers to quote connectedness, cite T-050 R1–R5, never unrepaired T-042 S10.

**S7. Operation scope.** R-W is a copy-and-identify construction. It is not ordinary vertex deletion of \(G\). It is not an induced subgraph of \(G\). Saying so does not assert that the output can never be isomorphic to an induced subgraph of some other graph. Equivalently, \(W\) is R-D with the new joining edge contracted. That edge is not an edge of \(G\), not the bridge \(e\), and not an edge produced by suppressing a degree-2 vertex of \(G\). This note does **not** declare that auxiliary contraction to be the forbidden contraction. That is the content of choice (i) in S10. The observation does not settle contraction-scope. Contraction-scope remains NOT CLOSED.

**S8. R-D, equal sides, does not forbid the bridge.** Let \(D\) be R-D of \(H\) at \(u\). The new edge joins distinct vertices of disjoint simple copies, so \(D\) is simple. Deleting the new edge separates the two connected copies and leaves any other component of \(D\) unchanged, so the new edge is a D0-bridge of \(D\). No simple cycle of \(D\) uses that edge. Every simple cycle of \(D\) lies in one copy, hence is a simple cycle of \(H\), hence of \(G\). Each copy of \(u\) has degree \((\deg_G(u)-1)+1=\deg_G(u)\ge 3\), and every other vertex of \(D\) keeps its degree in \(G\). Thus if \(G\) is a CE, then \(D\) is a CE in \(\mathcal{F}_0\) on \(2a\) vertices. If \(G\) is V-minimal in \(\mathcal{F}_0\), then \(2a\ge n\). Always \(n\ge a+b\), so \(a\ge b\). The same construction on \(G[B]\) gives \(2b\ge n\) and hence \(b\ge a\). Therefore \(a=b\) and \(2a\ge n\ge a+b=2a\), so \(n=a+b=2a\). In particular a V-minimal CE in \(\mathcal{F}_0\) that had a D0-bridge would be connected and would have equal sides. When \(a=b\) and \(n=2a\), one has \(|V(D)|=n\), so V-minimality does not fire on \(D\). R-D does not forbid the bridge. R-D is not ordinary vertex deletion. This does not contradict T-042 S6, which is about L42 / weak closure alone, not about this construction. The connectedness conclusion \(n=a+b\) here is for the hypothetical bridged V-minimal CE, and it is not a substitute for (B) on bridgeless graphs. It is not T-042 S12. It is not Corollary 2.2.

**S9. Class scope.** Both R-W and R-D stay in \(\mathcal{F}_0\), because every finite simple graph is in \(\mathcal{F}_0\). D-H guarantees membership of the induced side \(H=G[A]\), not of either reconstructed graph. R-W leaves \(\mathcal{F}_3\), because \(\deg_W(w)\ge 4\). If \(G\) is cubic and \(e\) is a D0-bridge, then \(\deg_H(u)=2\), and R-D restores each copy of \(u\) to degree 3 and leaves every other degree equal to 3, so R-D stays cubic and stays in \(\mathcal{F}_3\). R-W stays in the class of bipartite graphs whenever \(H\) is bipartite: take a proper 2-colouring of each copy so that the two copies of \(u\) receive the same colour, then identify them. A hereditary class other than \(\mathcal{F}_3\) in which R-W need not stay is the class of graphs of maximum degree at most 4. Boundary local check: two copies of \(K_4\) joined by one edge. The input has maximum degree 4, the ends have degree 4, and the graph contains a cycle of length 4, so it is not a CE. R-W at either end has \(\deg(w)=6\), so it leaves that class, and the output still contains a cycle of length 4, so it is not a CE. If instead the end had degree 3, then \(\deg_W(w)=4\) and R-W would stay in that class. So this is a class in which R-W need not stay, not a class in which R-W never stays. Do not claim that R-W forbids a D0-bridge in every D-H class. For the bipartite class, which is hereditary and closed under R-W of a bipartite side, the same S1–S5 argument would apply to a V-minimal CE in that class. That extension is also only a candidate. It is not locked. It is not encoded. The \(K_{3,3}\) join below is not a CE and does not exercise it.

**S10. Choice.** Choice **(i)**. R-W holds as a candidate in \(\mathcal{F}_0\). This note withdraws, and only this note withdraws, the \(\mathcal{F}_0\) reading that nothing from the T-056 hypotheses produces a smaller CE. The remaining ordinary-deletion obstruction is restricted to classes in which R-W need not lie in \(\mathcal{F}\), and to \(\mathcal{F}_3\), where R-W leaves the class. R-D equal sides in \(\mathcal{F}_0\) are recorded in S8, and R-D still does not forbid the bridge. Choice (ii) is not taken: copy-identification is not declared to be the forbidden contraction of an edge of \(G\). Choice (iii) is not taken: the line-check did not find a hole in the \(\mathcal{F}_0\) argument. A class-membership failure outside \(\mathcal{F}_0\) is not a hole in the \(\mathcal{F}_0\) argument.

---

## 2. Break attempts, still candidate

None of the graphs in this section is a CE. None of them exercises V-minimality of a CE. A finite check is not a general proof. Gold 7-check was not run.

**B1. Disconnected input.** Boundary 1 disjoint union \(K_4\). Local: order 14, not connected, contains a cycle of length 4, not a CE. The same D0-bridge has sides of order 5 and 5, and \(A\cup B\) is not \(V(G)\). R-W has order 9, and \(2a-1=9 < a+b=10 \le n=14\). R-D has order 10, and \(2a=10=a+b \le n=14\). Both outputs contain a cycle of length 4 and are not CEs. Connectedness of the input is not required for the order comparison. This does not produce a smaller CE from a CE, because the input is not a CE.

**B2. Unequal sides.** Boundary 5, T-054 B-T054-3. Local: order 11, \(\delta=3\), D0-bridge, ends of degree 3, sides of orders 5 and 6, contains a cycle of length 4, not a CE. The smaller side has order 5, a cycle of length 4, and \(\sum_x \binom{\deg(x)}{2} \ge 13 > \binom{5}{2}=10\), which is the written reason that some pair of vertices has two common neighbours. R-W on the smaller side has order 9, \(\delta\ge 3\), \(\deg(w)=4\). R-D on the smaller side has order 10. Both outputs contain a cycle of length 4 and are not CEs.

**B3. Mixed degrees, and a weakly and strongly closed class that is not hereditary.** Let \(J\) be \(K_4\) and \(K_5\) joined by one edge (the T-054 B-T054-2 shape). Local: order 9, bridge ends of degrees 4 and 5, contains a cycle of length 4, not a CE. Sides are \(K_4\) and \(K_5\). R-W on the smaller side has order 7, \(\deg(w)=6\), \(\delta\ge 3\). R-D on the smaller side has order 8. Both contain a cycle of length 4 and are not CEs. Let \(\mathcal{F}\) be the class of disjoint unions of components each isomorphic to \(K_4\), to \(K_5\), or to \(J\). This class is strongly closed by construction. It is weakly closed: the only D0-bridges of its members are the joining edges of \(J\)-components, and deleting such an edge yields the two allowed cliques and leaves other components unchanged. It is not hereditary, because an induced singleton is not in the class. Neither connected output of order 7 or 8 is isomorphic to \(K_4\), \(K_5\), or \(J\), so neither lies in this class. This breaks class membership. It does not break the \(\mathcal{F}_0\) argument. The class contains no CE, because every member contains a cycle of length 4. Vacuity of V-minimality in a class with no CE is not a nonexistence proof, and it is not a hole in S5.

**B4. Cubic input, and \(\mathcal{F}_3\).** Boundary 1. Local: order 10, cubic, hence in \(\mathcal{F}_3\), connected, D0-bridge, ends of degree 3, both sides of empty 3-core, contains a cycle of length 4, not a CE. The side \(G[A]\) has maximum degree at most 3, so it lies in \(\mathcal{F}_3\), and it is not cubic. R-W of a side has order 9, \(\deg(w)=4\), so it is not in \(\mathcal{F}_3\); it is simple, \(\delta\ge 3\), no simple cycle meets both copies, and it contains a cycle of length 4, so it is not a CE. R-D of a side has order 10, is cubic, hence stays in \(\mathcal{F}_3\), the new edge is a D0-bridge, and it contains a cycle of length 4, so it is not a CE. Boundary 4. Local, already on the T-057 script: order 18, cubic, D0-bridge, both sides empty 3-core, no cycle of length 4, has a cycle of length 8, not a CE. R-W of a side has order 17, \(\delta\ge 3\), \(\deg(w)=4\), no cycle meets both copies, has a cycle of length 8, not a CE. R-D of a side has order 18 and is cubic, not a CE. Empty 3-cores of the sides do not enter R-W or R-D. These graphs do not show that a V-minimal CE in \(\mathcal{F}_3\) has a D0-bridge, and they do not show that none has.

**B5. Bipartite hereditary class.** Join two copies of \(K_{3,3}\) by one edge, with the ends in opposite colour classes of a proper 2-colouring of the disjoint union. Local: order 12, bipartite, contains a cycle of length 4, not a CE. Each side is a \(K_{3,3}\), so the end has degree 3 in the side and degree 4 in the input. R-W of a side has order 11, \(\deg(w)=6\), is bipartite, no simple cycle meets both copies, contains a cycle of length 4, not a CE. R-D of a side has order 12, is bipartite, restores each copy of the end to degree 4, has maximum degree 4, so it leaves \(\mathcal{F}_3\), and it contains a cycle of length 4, not a CE. This supports S9 on bipartite membership of R-W. It does not exercise V-minimality of a bipartite CE.

**B6. Empty or no-CE class.** If \(\mathcal{F}\) contains no CE, then S1–S10 of this note and S1–S2 of T-056 have no instance. Vacuity is not a proof that a bridged V-minimal CE does not exist in a class that does contain CEs, and it is not a proof that one exists.

No break attempt succeeded against the \(\mathcal{F}_0\) mathematical claim. Several succeeded against class membership outside \(\mathcal{F}_0\). That is why choice (i) restricts the remaining ordinary-deletion obstruction, rather than claiming R-W in every D-H class.

---

## 3. What is withdrawn, and what remains an obstruction

- **Withdrawn in this note only, not by rewriting T-056.** The \(\mathcal{F}_0\) reading of the T-056 status paragraph that nothing from the listed T-056 hypotheses produces a smaller CE. Also the reading of T-056 “S2 does not forbid the bridge” as “nothing forbids the bridge in \(\mathcal{F}_0\)”. T-056 S2 itself, as a statement that S2 does not forbid the bridge, still stands: S2 does not use R-W and does not itself forbid the bridge.
- **Still SOUND as candidate under D-H, still not a bridge-forbidding step.** T-056 S1 and the two approved S2 sentences, word for word: “Hence the 3-core of \(G[A]\) is empty, equivalently \(G[A]\) is 2-degenerate. The same holds for \(G[B]\).” T-055-S7 and T-055-S8 remain as already worded, still candidate. They are not Corollary 2.2. They are not 2-edge-connectivity.
- **Still an obstruction, restricted.** The written ordinary vertex-deletion reductions (T-054 six-row table, T-056 S4–S6, SG, S8–S9, and S1, which under D-H already rules out every nonempty proper induced subgraph of \(\delta\ge 3\)) still do not forbid a D0-bridge and still do not force a simple \(2^{k}\)-cycle. That obstruction is now claimed only for classes in which R-W need not lie in \(\mathcal{F}\), and for \(\mathcal{F}_3\), where R-W leaves the class. It is not claimed for \(\mathcal{F}_0\). The four T-056 S10 hedge sentences remain, word for word, and they still apply to those written reductions. The list of constructions is not proved exhaustive. This note does not claim that no other non-contraction proof exists, and it does not claim that R-W is the only construction outside ordinary deletion.
- **Not claimed.** R-W is not Corollary 2.2. R-W is not a proof that every CE is 2-edge-connected. R-W does not close contraction-scope. R-W is not locked. R-W is not encoded. A V-minimal CE in \(\mathcal{F}_0\) being bridgeless, if later passed, would still not be Corollary 2.2 and would still not be Call 1 CLOSED.

---

## 4. T057-G2. Cubic class versus \(\mathcal{F}_3\)

Do not rewrite the T-056 sentence in the T-056 file. The correction is only the following, in this note.

**G2.1. Part 1 S1 and S2 when \(\mathcal{F}=\mathcal{F}_3\).** \(\mathcal{F}_3\) is hereditary, so it satisfies D-H. Let \(G\) be a V-minimal CE in \(\mathcal{F}_3\). Let \(S\) be any nonempty proper subset of \(V(G)\). Then \(G[S]\in\mathcal{F}_3\) by D-H, \(G[S]\) has no simple cycle of length \(2^{k}\), and \(|S|<n\). If \(\delta(G[S])\ge 3\), then \(G[S]\) is a smaller CE in \(\mathcal{F}_3\), contradicting V-minimality in \(\mathcal{F}_3\). This is T-056 S1 for \(\mathcal{F}=\mathcal{F}_3\). Each side of a D0-bridge is a nonempty proper vertex set, and every nonempty induced subgraph of either side is a proper induced subgraph of \(G\). S1 therefore rules out a nonempty 3-core on either side. This is T-056 S2 for \(\mathcal{F}=\mathcal{F}_3\). The CEs in \(\mathcal{F}_3\) are exactly the cubic CEs, so V-minimality in \(\mathcal{F}_3\) is the same order comparison as minimum order among cubic CEs. Quantifier: every V-minimal CE in \(\mathcal{F}_3\). S1 and S2 still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\). R-W does not supply that prohibition in \(\mathcal{F}_3\), because R-W leaves \(\mathcal{F}_3\).

**G2.2. Candidate (A) when \(\mathcal{F}=\mathcal{F}_3\).** \(\mathcal{F}_3\) is weakly closed: if \(H\in\mathcal{F}_3\) and \(e\) is a D0-bridge of \(H\), then each component of \(H-e\), viewed as an induced subgraph of \(H\), still has maximum degree at most 3. The hypothesis of (A) therefore holds for \(\mathcal{F}=\mathcal{F}_3\). On a CE in \(\mathcal{F}_3\), every vertex already has degree exactly 3, because \(\delta\ge 3\) and the maximum degree is at most 3. So the degree conclusion of L42.2 is tautological on every CE in \(\mathcal{F}_3\), without V-minimality. That tautology is not an empty-class statement: it is a degree identity forced by the definition of a CE in \(\mathcal{F}_3\). (A) does **not** apply when \(\mathcal{F}\) is the cubic class. That class fails weak closure, as recorded in section 0. This is the scope sentence already in T-052. It is not reworded there. L42 wording loop stays STOPPED. (A) is not a new proof of L42.2. (A) is not (B). (B) still covers the cubic class by T-050 R1–R5, because the cubic class is strongly closed; that is not Part 1, and it is not (A).

**G2.3. Correction sentence, new note only.** Part 1 does not apply when \(\mathcal{F}\) is the class of cubic graphs. Part 1 does apply when \(\mathcal{F}=\mathcal{F}_3\). This is a class-scope correction. It does not transfer Lemma 2.1 or Corollary 2.2. It does not amend T-056, T-052, or any other prior file.

**G2.4. Boundary 1 in either reading.** Boundary 1 contains a cycle of length 4, so it is not a CE when \(\mathcal{F}\) is the cubic class and not a CE when \(\mathcal{F}=\mathcal{F}_3\). V-minimality is not exercised. For \(\mathcal{F}\) equal to the cubic class, “outside (A)” means that the class fails the weak-closure hypothesis of (A). It is not a counterexample to the conclusions of (A). For \(\mathcal{F}=\mathcal{F}_3\), (A) is available at the class level, and Boundary 1 fails the graph-level hypothesis of being a CE, so it is not a V-minimal CE to which the conclusions of (A) would apply. As a member of \(\mathcal{F}_0\) it is still not a CE.

This is not a transfer of Lemma 2.1 or Corollary 2.2 to cubic-restricted minimality.

---

## 5. Optional T057-W1 through T057-W5, new note only

T-056 is not rewritten. These are hedges on that file, recorded here only.

- **T057-W1.** T-056 S1, the “therefore” sentence. Read it as: no nonempty proper induced subgraph of \(G\) has minimum degree at least 3. The quantifier sentence already has “nonempty”. The empty induced subgraph is not a CE.
- **T057-W2.** T-056 S3 and the status sentence “weak plus strong still does not give it”. Read them as: the T-056 argument does not give 2-degenerate sides, and does not put the 3-core in \(\mathcal{F}\), from weak plus strong closure alone. Do not read them as a CE-model of that failure. Boundary 2 remains a membership-gap witness and contains no CE. T-042 S6 is not contradicted.
- **T057-W3.** T-056 S4. Restate here, not in T-056, that under (A) one has \(N_G(u)=\{v,x,y\}\) and \(N_G(v)=\{u,p,q\}\), as in T-054 S4, which the T-055 leads assume. Connectedness in that step is (B) / T-050 R1–R5, or L42.1 once a bridge is assumed. Under D-H both are redundant for connectedness of a V-minimal CE, by S1 applied to a component. Unrepaired T-042 S10 is not used.
- **T057-W4.** T-056 S9. Read “walk” in the added-edge length remark as “cycle”. Suppression that adds an edge remains forbidden. Ordinary deletion of a degree-2 vertex whose two neighbours are already adjacent remains ordinary vertex deletion, already covered by S1 and S6. That paragraph does not mention R-W or R-D; those are this note.
- **T057-W5.** T-056 Boundary 3. Read “when \(v_j\) is deleted, \(s_j\) drops to degree 2” as holding for \(j\neq i\), because \(s_i\notin G[B_i]\). The emptiness conclusion still holds as written. Boundary 3 was not locally constructed, has a cycle of length 16, and is not a CE.

---

## 6. Encoding, process, and local checks

- Do not lock R-W, R-D, S1, S2, T-055-S7, T-055-S8, (A), (B), the 3-core constraint, or the \(\mathcal{F}_3\) reading. Do not encode any of them. Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1–PC4, or C1–C4 into any solver. Do not write `verified_results`.
- Do not signal Track PIDs. Do not run g420. Do not treat T-038, Track 2, or Track 3 as UNSAT or a bound. Do not run the gold 7-check as if any graph here were a CE.
- Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1–R5.
- Do not adopt Call 1 CLOSED. Contraction-scope remains NOT CLOSED.
- Do not claim a CE. Do not claim the conjecture. Do not claim Corollary 2.2 is closed. Do not claim R-W closes 2-edge-connectivity of every CE.
- Local NetworkX only on cores 6–7, `prlimit --as=900000000`. REFEREE script `brain_io/T057_ref_rw_check.py` was rerun, not modified, sha256 `8ce694b51b97c79c19e2d6cb26f91a1ccda7c49fcd9810e5f585c5791eb35f3d`, output `ALL_RW True`, N_OK 24, N_FAIL 0. New local script `brain_io/T058_theo_local_checks.py`, output `brain_io/T058_theo_local_out.txt`, `ALL_LOCAL True`, N_OK 23, N_FAIL 0. No tested graph is a CE.
- One gpt-6.2-sol high call. No emergency, no retry, no model switch.
- Please send this file to REFEREE. No self-PASS.

Requires gate: REFEREE.


# Document B — prior referee report, statement of T057-G1 and T057-G2 only, not authority that Document A is correct

# W2 REFEREE T-057 — adversarial review of T-056 hereditary 3-core / D0-bridge obstruction

**Date:** 2026-11-29 17:51 CST
**Envelope:** `inbox/REFEREE_T-057.json` sha256 `cb507f788b2b34247e3b25955718e4498dff9d9067978e3b565b193d6f06a182`
**Target:** `proofs/W2_THEO_T-056_hereditary_3core.md` sha256 `936daa1250830c090086a4babfa25621d0de5b9c20976455e294e895c21deb11` (not rewritten)
**T-056 receipt:** `inbox/ORCH_T-056_receipt.json` sha256 `404f9e3c587757521dc996763d0c533b575f21a7f19330e76753e7ad6bd92a94`
**T-056 gpt (not authority, not inserted into the opus prompt):** `brain_io/T056_gpt62sol_high_out.md` sha256 `3ad9eb7c9ecbf704f583d3b475c3367048ecbe7769d17f6bc355ac3f2429ad73`
**T-042:** `proofs/W2_THEO_T-042_lemma_attempt.md` sha256 `55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9` (unchanged, not rewritten)
**T-050:** `proofs/W2_THEO_T-050_L42_repair.md` sha256 `8cf64179415bdcf8ea5cb46e21179db5a6025b9d25ed5ff1e73b452bea5780fc` (unchanged, not rewritten)
**T-050 addendum:** `proofs/W2_THEO_T-050_selftest.py` sha256 `931643b22b3ccc030825de17f0fec6b16b91ab46fb00010b0e509eb771af99ac` (unchanged)
**T-052:** `proofs/W2_THEO_T-052_L42_wording.md` sha256 `abefa325f973f9fb6d37082845cb8475a8aea7521af5da9cef51152ed27ca80e` (unchanged, not rewritten)
**T-054:** `proofs/W2_THEO_T-054_bridge_from_AB.md` sha256 `89b6703c9d931b4b16cef3bf6e92efb48a424b08ba669465c1462bac2a8e47f5` (unchanged, not rewritten)
**T-055 report:** `reports/W2_REF_T-055_t054_bridge_obstruction.md` sha256 `f0039b7bfe257acb6fd5cb00656dcd782378ebe1a15d2b6e3c697f4f88abf3b1` (unchanged, not rewritten)
**W1 FINAL:** `reports/FINAL_REPORT.md` sha256 `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f` (unchanged, not rewritten)
**Live Track 2 script:** `runs/track_2_targeted_search/work/general_n16_cegar.py` sha256 `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94` (unchanged, not signaled)
**Claim level:** `CANDIDATE_RESULT`. Not locked. Not encoded. Not written to `verified_results`. Do not treat `PART1_OK` as a locked lemma. Do not treat the obstruction, or the missed construction below, as a locked theorem. L42 wording loop stays STOPPED. T053-W2 not in scope.

## Naming

T-055-S7 and T-055-S8 are the T-055 approved degree leads, still `CANDIDATE`, under T-054 section 0 and S1 through S6:

- T-055-S7: If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).
- T-055-S8: If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.

T-056 has no heading S7. T-056-S8 (Part 2 heading **S8.**) is the observation that a simple cycle cannot use the D0-bridge, the same observation as T-054 S9. It is not T-055-S8. T-056 S5's "S8, whose hypothesis \(X\in\mathcal{F}\) now holds" is T-055-S8. These are not conflated below.

## Verdict

`GAP_REPAIRABLE` on the T-056 note. Nothing is `FATAL_FLAW`. Part 1 S1 and S2 are SOUND as candidate under D-H. S2 does **not** itself forbid a D0-bridge. The written ordinary vertex-deletion reductions in Part 2 also do not forbid a D0-bridge and do not force a simple \(2^{k}\)-cycle. THEORIST's `PART1_OK_PART2_OBSTRUCTION` is accurate **as a candidate for those written reductions**, and S10's hedges ("by those reductions", list not proved exhaustive, not a proof that no other non-contraction proof exists) already say that.

It is **not** accurate as "these hypotheses, without contraction of an edge of \(G\), suppression that adds an edge, Lemma 2.1, or Corollary 2.2, do not rule out a D0-bridge" when \(\mathcal{F}=\mathcal{F}_0\). A missed construction does.

**T057-G1 MAJOR. R-W, vertex-sum of two copies of a side.** Let \(G\) be a V-minimal CE in \(\mathcal{F}_0\), and let \(e=uv\) be a D0-bridge. By (B) / T-050 R1–R5 (or by L42.1 once a bridge is assumed), \(G\) is connected, so \(|V(G)|=|A|+|B|\). Let \(H=G[A]\). Then \(\deg_H(u)=\deg_G(u)-1\ge 2\), and every other degree in \(H\) equals the degree in \(G\), hence is at least 3. Form \(W\) from two disjoint copies \(H_1,H_2\) of \(H\) by identifying the two copies of \(u\) into a single vertex \(w\).

- \(W\) is simple. \(\deg_W(w)=2(\deg_G(u)-1)\ge 4\). Every other degree is as in \(H\), at least 3. So \(\delta(W)\ge 3\).
- \(w\) is a cut vertex. A simple cycle uses \(w\) at most once, so it cannot meet both copies. Every simple cycle of \(W\) is a simple cycle of \(H\), hence of \(G\). So \(W\) has no simple \(2^{k}\)-cycle. \(W\) is a CE in \(\mathcal{F}_0\).
- \(|V(W)|=2|A|-1\). If \(|A|\le|B|\), then \(2|A|-1 < |A|+|B|\), contradicting V-minimality. The same construction on \(G[B]\) yields a contradiction if \(|B|\le|A|\). Always one of the two inequalities holds. Therefore no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge.

This uses V-minimality, D0 / T-050 R15, connectedness, and \(\delta(G)\ge 3\). It does **not** use (A), T-055-S7, T-055-S8, S1, S2, the 3-core process, edge contraction of \(G\), suppression of a degree-2 vertex of \(G\) that adds an edge, Lemma 2.1, or Corollary 2.2. It is **not** ordinary vertex deletion, and it is **not** an induced subgraph of \(G\). Equivalently, \(W\) is the doubling R-D below with the new joining edge contracted. If that auxiliary contraction is declared to be the forbidden "any edge contraction", then R-W is out of scope. REFEREE does **not** treat R-W as a contraction of an edge of \(G\), of the bridge \(e\), or as suppression of a degree-2 vertex of \(G\). R-W is still `CANDIDATE`. It is not locked. It is not encoded. It is not a `VERIFIED_LEMMA`. Local checks below confirm the construction on non-CEs only; they do not exercise V-minimality of a CE.

**R-D, doubling, does not forbid the bridge.** Two disjoint copies of \(H=G[A]\), joined by a new edge between the two copies of \(u\). The new edge is a D0-bridge, so every cycle lies in one copy. The result is a CE in \(\mathcal{F}_0\) on \(2|A|\) vertices, so V-minimality gives \(2|A|\ge|A|+|B|\), i.e. \(|A|\ge|B|\). The same on \(B\) gives \(|B|\ge|A|\), hence \(|A|=|B|\). When the sides are equal, R-D has the same order as \(G\), so V-minimality does not fire. R-D is also not ordinary vertex deletion. It still does not forbid a D0-bridge. It does not contradict T-042 S6, which is about L42 / weak closure alone, not about this construction.

**Class scope of R-W and R-D.** In \(\mathcal{F}_0\), both constructions stay in the class. In a general D-H class, neither is guaranteed to stay in \(\mathcal{F}\), because D-H is closure under induced subgraphs, not under copy-and-glue. Let \(\mathcal{F}_3\) be the class of graphs of maximum degree at most 3. \(\mathcal{F}_3\) is hereditary. Its CEs are exactly the cubic CEs, because \(\delta\ge 3\) and maximum degree at most 3 forces 3-regular. R-D of a side of a cubic graph stays in \(\mathcal{F}_3\) when \(\deg_H(u)=2\). R-W does not: \(\deg(w)=4\). So R-W does not forbid a D0-bridge of a V-minimal CE in \(\mathcal{F}_3\). R-D still only forces equal sides there.

Required fix for T057-G1: either (i) write R-W and R-D, restrict the remaining obstruction to ordinary vertex deletion / induced subgraphs (which S1 exhausts under D-H) and to classes in which R-W need not stay in \(\mathcal{F}\), and withdraw the F0 "nothing from these hypotheses forbids a D0-bridge" reading; or (ii) explicitly declare vertex identification of two copies, equivalently contraction of the new edge of R-D, to be the forbidden contraction, keep the written-reductions obstruction, and still record R-D's equal-sides constraint in \(\mathcal{F}_0\) if R-D is admitted. Do not lock R-W. Do not encode it. Do not rewrite T-056 from this report unless a new note is assigned. Do not treat R-W as closing Corollary 2.2 or contraction-scope. NOT CLOSED is unchanged. Call 1 CLOSED is not adopted.

**T057-G2 MAJOR, repairable wording. Cubic class versus \(\mathcal{F}_3\).** "The cubic class is not hereditary" is true of the class of 3-regular graphs: deleting a vertex drops degrees. Weak closure also fails for that class, so (A) does not apply to it. "Part 1 does not apply to cubic-restricted minimality" is **false as stated**. Cubic-restricted V-minimality (minimum order among cubic CEs) is exactly V-minimality in the hereditary class \(\mathcal{F}_3\). Part 1 S1 and S2 apply to that class. (A) also applies to a V-minimal CE in \(\mathcal{F}_3\), and L42.2 is tautological on a cubic graph. Boundary 1's "under cubic-restricted minimality this graph is outside (A), because the cubic class fails weak closure" is true for \(F=\) cubic graphs and false for \(\mathcal{F}_3\). B1 is not a CE in either reading, so V-minimality is not exercised. Required fix: say Part 1 does not apply when \(\mathcal{F}\) is the class of cubic graphs, and that it does apply when \(\mathcal{F}=\mathcal{F}_3\). Do not transfer Lemma 2.1 or Corollary 2.2 to cubic-restricted minimality. This is not such a transfer.

## Step-by-step audit

| Step | Status | Critique |
|---|---|---|
| D-H, D-C | SOUND | No edge added. \(\mathcal{F}_0\) is hereditary. Every hereditary class has both closures, because a bridge-side and a component are induced subgraphs. Converse false; Boundary 2 is a membership-gap witness. 3-core / 2-degenerate equivalence holds. |
| S1 | SOUND as candidate | Uses only D-H, V-minimality, and inheritance of the cycle condition. Does not use (A), (B), T-055-S7, T-055-S8, a bridge, or either closure as a separate axiom. \(G[S]\) need not be connected. No hidden 3-regular / 2-connected / 3-connected hypothesis. T057-W1 MINOR: the "therefore" sentence should keep "nonempty"; the quantifier sentence already has it. Empty is not a CE. |
| S2 | SOUND as candidate | Nonempty 3-core of \(G[A]\) is a proper induced subgraph with \(\delta\ge 3\), contradicting S1. \(A\) is nonempty and proper by R15 even if \(G\) were disconnected. Only iterated ordinary vertex deletion. Does not use (A). **Does not itself forbid the bridge.** Under D-H, S1 applied to \(S=A\) also gives \(\deg_G(u)=3\), so the first deleted vertex is \(u\); S2 does not need to say this, and nothing in S2 is wrong. Boundary 1 shows empty 3-cores on both sides with a D0-bridge on a non-CE; that does not show that no other construction forbids the bridge in \(\mathcal{F}_0\) (T057-G1). |
| S3 / Boundary 2 | SOUND as membership-gap; T057-W2 MINOR on the CE-conclusion wording | Weak closure puts \(G[A]\) in \(\mathcal{F}\), not an arbitrary induced subgraph of it. Strong closure gives nothing new inside the connected side \(G[A]\). Boundary 2 class \(\{H,J\}\) up to isomorphism is weakly and strongly closed; 3-core of \(H\) is \(K_4\), not in the class; both graphs contain a cycle of length 4; the class contains no CE. Valid witness that weak plus strong need not put the 3-core in \(\mathcal{F}\). Not a V-minimal CE with a nonempty 3-core on a side. Read "V-minimality need not fire" and the status "weak plus strong still does not give it" as "the argument does not give 2-degenerate sides / 3-core membership", not as a CE-model of failure. T-042 S6 is not contradicted: S1 and S2 use D-H, which is stronger than weak closure. |
| Silent contraction / Lemma 2.1 / Corollary 2.2 in written steps | SOUND (none found) | Checked S1, S2, S4, S5, S6, SG, T-056-S8, S9, S10, and the Boundary 3 written argument. The "plus one" sentence is cycle-length bookkeeping for one explicit subdivision of \(K_i\), not a reduction applied to a CE. R-W is not a step the note used; it is the missed construction in T057-G1. |
| S4 | SOUND; T057-W3 MINOR | Connectedness by (B) / R1–R5 (\(\delta(H)\ge 3\)), never unrepaired T-042 S10. "Or by L42.1 once a bridge is assumed" is a valid alternative (T-052 (A) L42.1 / T-050 R8–R14), not a silent appeal to unrepaired S10. It is redundant under D-H. Exactly two components of \(G-e\): T055-W1 reason is correct. (A) gives degree 3 at the ends; \(u\) is then the unique degree-less-than-3 vertex in \(G[A]\); first 3-core deletion leaves \(X=G[A\setminus\{u\}]\). \(x,y\) (and \(p,q\)) are not restated in T-056 S4; they are T-054 S4, which the T-055 leads assume. Restate \(N_G(u)=\{v,x,y\}\). |
| S5 | SOUND as candidate | \(X\in\mathcal{F}\) by D-H. Only \(x\) and \(y\) lose exactly one neighbour, so \(\delta(X)\ge 2\), and \(\delta(X)\ge 3\) iff both degrees in \(G\) are at least 4. T-055-S8 then gives \(\delta(X)=2\). T-055-S7 is not needed for that. If \(X\) is disconnected, T-055-S7 gives both degrees equal to 3. This still does not forbid \(e\). T-055-S7 and T-055-S8 are not Corollary 2.2 and are not 2-edge-connectivity. Same for \(Y\) and \(p,q\). Under D-H, T-055-S8 also follows from S1 applied to \(X\); that does not lock it, and it does not make the T-054/T-055 candidate status of the lead, stated for both closures rather than D-H, moot. |
| S6 | SOUND as candidate | Every later nonempty remainder is a proper induced subgraph, in \(\mathcal{F}\) by D-H, and has a vertex of degree less than 3 by S1. Process ends at the empty graph. V-minimality never fires. Does not forbid the bridge and does not force a \(2^{k}\)-cycle. Same for \(G[B]\). |
| SG | SOUND as candidate | 3-core of \(G\) is \(G\). \(G-u\) has degree 2 at \(v\) by (A). Components of \(G-u\) are \(G[B]\) and the components of \(X\). Empty 3-core of \(X\) follows from empty 3-core of \(G[A]\). 3-core of \(G-u\) is empty. Not a smaller CE. |
| T-056-S8 | SOUND as candidate | A cycle through \(e\) would give a \(u\)–\(v\) path in \(G-e\). Not Lemma 2.1, not Corollary 2.2. 2-degeneracy alone does not force a cycle of length 4, 8, or any \(2^{k}\). The note does not claim that a path, a tree, or \(C_3,C_5,C_6,C_7\) satisfies the side constraints. C4 is not forced by the side shape (Boundary 4). C8 is not proved forced and not proved avoidable among CEs. No step in S1, S2, S4, S5, S6, SG forces a \(2^{k}\)-cycle. |
| S9 | SOUND as a description of suppression versus ordinary deletion; heading does not list R-W / R-D | Replacing \(a\)-\(w\)-\(b\) by a new edge \(ab\) is suppression / contraction of \(wa\) or \(wb\), forbidden. If \(ab\) is already present, deleting \(w\) is ordinary vertex deletion covered by S1 and S6. The added-edge length remark is a further reason not to treat suppression as ordinary deletion, not a proof of either side. T057-W4 MINOR: "walk" should be "cycle". The paragraph correctly refuses exhaustiveness. It does not mention R-W or R-D (T057-G1). |
| S10 and status | SOUND as hedged for the reductions written; GAP relative to the question "does anything rule out a D0-bridge" in \(\mathcal{F}_0\) | Six rows of T-054 S6, iterated 3-core of each side, and of \(G-u\) and \(G-v\), each fail the CE conditions as stated. Under D-H, every induced-subgraph competitor is already covered by S1. Ordinary edge deletion keeps the order, so V-minimality does not fire. S10 does not claim the list is exhaustive, that a bridged CE exists, that none exists, or that no other non-contraction proof exists. Status "by the reductions written here" stands. The F0 reading of "still does not produce a smaller CE" is false of R-W (T057-G1). Title "remaining obstruction" over-reads for \(\mathcal{F}_0\) if R-W is admitted. |
| Boundary 3 written argument | SOUND as a non-CE schematic | Each \(s_iv_i\) is a D0-bridge. \(G\) connected and cubic. 3-core of each \(H_i\) empty by the written degree-drop inside the connected cubic \(K_i\), after excluding \(s_i,a,b\). 3-core of \(G[B_i]\) empty by deleting around the 16-cycle. T057-W5 MINOR: "when \(v_j\) is deleted, \(s_j\) drops to degree 2" should be \(j\neq i\), because \(s_i\notin G[B_i]\); conclusion still holds. Cycle list complete: no cycle uses a bridge; cycles in \(H_i\) not through \(s_i\) have length at least 9; through \(s_i\), at least 10; the only other cycle is the 16-cycle. No C4, no C8, has C16. Not treated as a CE. Does not prove every graph of this shape has a \(2^{k}\)-cycle. Does not prove a CE of this shape exists. Erdős–Sachs used only for existence of \(K\). Brain-file reason not audited; the note replaces it. Not locally constructed. Gold 7-check not run. |
| Boundary 1, 4, 5 | SOUND as non-CEs | Not treated as CEs. Local checks match the stated counts, D0, empty 3-cores, cycle lengths. Boundary 5 K5-side 3-core of order 5 does not contradict S1 or S2, because the graph is not a CE. "Under D-H, a V-minimal CE cannot have a side of this second shape" is correct by S2. Boundary 1 cubic sentence: T057-G2. |
| Boundary 6 | SOUND | Vacuity is not treated as a proof that no CE exists, or that no CE has a bridge. |
| Cubic class / section 3 last bullet | GAP | T057-G2. (B) still covers the cubic class by R1–R5; that is not a Part 1 claim, and that sentence is true. |
| Non-claims, hedges, citations | SOUND, with T057-G1/G2 additions needed | Does not cite unrepaired T-042 S10 as repaired connectedness. Does not cite T-042 S12 as closing 2-edge-connectivity. Call 1 CLOSED not adopted. NOT CLOSED kept. Does not lock PART1_OK. T055-W3 recorded: list of ordinary reductions not proved exhaustive. Should also name R-W / R-D as not analysed. L42 wording loop not reopened. |

## External brain

Exactly one `claude-opus-5-5` `--reasoning-effort high`. No `--emergency`. No retry. No model switch. Status OK, not `EMPTY_CONTENT`. Timestamp 2026-11-29T09:44:55.435495+00:00 (17:44:55 CST). Wall 429.31 s. Tokens 61358 / 43428. `estimated_usd` $2.35070. Output `brain_io/T057_opus_high_out.md` sha256 `248b0234e6b290c4b864c4d8573493ffae14a1fda5a90d2c6b3e2b667e4fa2d5`. System `brain_io/T057_system.txt` sha256 `4450cdd0f99e4776deddc4ecdc2f754ed91916086186018c33ccb29c9b275e37`. Prompt `brain_io/T057_prompt.md` sha256 `f4c31be4e1fd425b467f357701f3fcf93cc7979c03b4f59d4fae3a821d2d3154`. Zero-bias: Document A full T-056; Document B T-050 D0–D3 and R1–R17; Document C T-052 D0–D3 and (A)/(B) hypothesis plus conclusion only; Document D T-054 section 0 and S1–S10 plus T-055 approved leads and T055-W3 / T055-W4; Document E T-042 unrepaired S10, S12, L42 S1 through S6, only as cited text. No ORCH commentary. Gpt file not included, labeled not authority. Not rubber-stamped.

Opus verdict was `GAP_REPAIRABLE` with four blocking items. REFEREE independently line-checked R-W and R-D and accepts T057-G1 and T057-G2 as MAJOR. REFEREE does not accept the other two as MAJOR.

Opus accepted, and REFEREE agrees: Q1; S1 and S2 substance; S3 membership-gap and T-042 S6 not contradicted; Q5 no silent forbidden tool in the written steps; S4 connectedness / L42.1 / T055-W1; S5, S6, SG, T-056-S8 substance; S9 suppression versus ordinary deletion and the exhaustiveness refusal; S10 hedges; Boundary 3 cycle list and non-CE status; Boundary 4, 5, 6; Q17 citations, NOT CLOSED, Call 1 not adopted, PART1_OK not locked.

Opus rejected as blocking, and REFEREE agrees they should not block the written S1–S10 hedges: none of the Q-items that said the written ordinary deletions themselves forbid the bridge.

Opus rejected by REFEREE as more than the severity below:

- Q4 last sentence / status "weak plus strong still does not give it" as a blocking GAP. Boundary 2 is a valid membership-gap. Read as "the argument does not give it". T057-W2 MINOR.
- Q6 undefined \(x,y\) as a blocking GAP. They are T-054 S4, assumed by the T-055 leads. T057-W3 MINOR.
- F2 "(A), T-055-S7, T-055-S8 candidate labels are moot under D-H". Under D-H they follow from S1 in a few lines. That does not lock them, does not replace the T-054/T-055 hypotheses (both closures, not D-H), and is not a reason to rewrite those leads. Not a blocking issue. Do not lock. Do not encode.
- Any reading that R-W closes Corollary 2.2, closes contraction-scope, or is a locked theorem.
- Any required rewrite of T-042, T-050, T-052, T-054, T-055, or T-056 from this report.
- Q18 (c) without the T057-G1 caveat: S2's own conclusion does not forbid the bridge; that is not a proof that nothing else does in \(\mathcal{F}_0\).

## Local checks (NOT opus-backed)

Gold 7-check not run. No tested graph is a CE. Boundary 3 not constructed. `taskset -c 6-7`, `venv/bin/python`. D0 checked as component-count increase and against `nx.bridges`. Cycle lengths from `nx.simple_cycles`.

- `/tmp/t057/local_checks.py`, output `/tmp/t057/local_out.txt`: 68 checks, `ALL_LOCAL True`, 0 fail. Covers Boundary 1 (n=10, cubic, D0 joining edge, ends degree 3, sides \(\delta=2\) and empty 3-core, whole-graph 3-core is \(G\), cycle lengths include 4), Boundary 2 (\(H\) bridgeless, every edge on a triangle, 3-core \(K_4\); \(J\) only D0 is the joining edge, sides isomorphic to \(H\); \(K_4\) isomorphic to neither; both have a cycle of length 4), Boundary 4 (side n=9, unique degree-2 at \(s\), empty 3-core, cycle lengths 3,5,6,7,8,9; joined n=18, m=27, cubic, D0, \(X\) connected with \(\delta=2\), both neighbours of the end have degree 3 in \(G\), \(G-u\) has degree 2 at the other end and empty 3-core, has a cycle of length 8 and not of length 4), once-subdivided Petersen pair (n=22, girth 5, empty 3-cores, cycle of length 8, none of length 4), once-subdivided Heawood pair (n=30, girth 6, empty 3-cores, cycle of length 8, none of length 4), Boundary 5 (n=11, \(\delta=3\), D0, ends degree 3, K4-side empty 3-core, K5-side 3-core order 5, cycle of length 4), and every nonempty proper induced subgraph of \(K_4\), the 3-prism, and the Petersen graph has a vertex of degree at most 2.
- Copies under workspace, same bytes as `/tmp/t057/`: `brain_io/T057_ref_local_checks.py`, `brain_io/T057_ref_local_out.txt`, `brain_io/T057_ref_rw_check.py`. Not opus-backed.
- `/tmp/t057/rw_check.py`: 24 checks, `ALL_RW True`, 0 fail. On Boundary 1, R-W has order 9, \(\delta\ge 3\), \(\deg(w)=4\), is simple, no simple cycle meets both copies, still has a cycle of length 4, and is not in \(\mathcal{F}_3\); R-D has order 10, is cubic, the new edge is a D0-bridge, no simple cycle meets both copies. On Boundary 4, R-W has order 17, \(\delta\ge 3\), \(\deg(w)=4\), no cycle meets both copies, has a cycle of length 8. On Boundary 5, sides have orders 5 and 6; R-W on the smaller side has order 9 \(< 11\) and \(\delta\ge 3\); R-D on the smaller side has order 10. These confirm the construction, not V-minimality of a CE, and not that any tested graph is a CE.
- ORCH local `brain_io/T057_orch_local_checks.py` / `brain_io/T057_orch_local_out.txt` was not used as authority and was not required. REFEREE's own checks above are independent of it.

## approved_statement_wording

Still `CANDIDATE_RESULT`. Not locked. Not `verified_results`. Word for word only the following, under D-H and \(G\) a V-minimal CE in \(\mathcal{F}\). They do **not** forbid a D0-bridge by themselves. They are **not** Corollary 2.2.

S2, third and fourth sentences of the S2 paragraph, word for word:

```
Hence the 3-core of \(G[A]\) is empty, equivalently \(G[A]\) is 2-degenerate. The same holds for \(G[B]\).
```

S10, the four hedge sentences beginning "It is **not** a proof that a V-minimal CE with a D0-bridge exists", word for word:

```
It is **not** a proof that a V-minimal CE with a D0-bridge exists. It is **not** a proof that none exists. It is **not** a proof that no other non-contraction proof exists. The list is not proved exhaustive.
```

Null, would not PASS word for word: S10's "This is an obstruction to a non-contraction proof from those hypotheses by those reductions" if read without "by those reductions"; the status paragraph's F0 reading that nothing from the listed hypotheses produces a smaller CE; "Part 1 does not apply to cubic-restricted minimality"; S2's "S2 does not forbid the bridge" if read as "nothing forbids the bridge in \(\mathcal{F}_0\)"; the S1 "therefore" sentence without "nonempty"; headings; R-W itself (not a sentence of T-056). T-055-S7 and T-055-S8 remain as already worded in T-055, still candidate; this note does not create a new wording of them. (A) and (B) are not re-worded. L42 wording loop stays STOPPED.

## Spend and process

Dispatch SUM `estimated_usd` = $11.47399 (28 lines). This call $2.35070. Authoritative spend SUM `estimated_usd` = $13.82469 (29 lines). Ledger `cumulative_usd` on the last line is not a second authority. Hard stop $85. Ledger not rewritten. No Track PID signaled. Track 2 not retried. T-043B remains EMPTY x2. Cores 0–5 not used. Protected files listed above are unchanged. Do not lock or encode S1, S2, T-055-S7, T-055-S8, (A), (B), the 3-core constraint, R-W, R-D, Lemma 2.1, or Corollary 2.2. Do not write `verified_results`.

## Recommended next action

Ingest T-057 as `GAP_REPAIRABLE` / `CANDIDATE_RESULT`. Do not lock Part 1. Do not treat the Part 2 obstruction as a proof that a bridged CE exists or that none exists. Do not treat R-W as locked. Keep NOT CLOSED. Do not adopt Call 1 CLOSED. Cite T-050 R1–R5, not unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Do not rewrite T-042, T-050, T-052, T-054, the T-055 report, the T-056 note, or W1 FINAL from this receipt. If a follow-up note is assigned, it should settle T057-G1 (admit R-W in \(\mathcal{F}_0\), or explicitly class copy-identification as forbidden contraction and record that choice) and T057-G2 (\(\mathcal{F}_3\) versus the cubic class). Do not signal Track PIDs. Do not call any running search UNSAT or a bound.


# Document C — T-050 D0 through D3, R1 through R5, and R15, as cited text

## 0. Definitions used in this note

**D0 (bridge; the definition required by T047-G2).** Let \(G\) be a finite undirected simple graph, connected or not. An edge \(e\) of \(G\) is a **bridge** of \(G\) if and only if the number of connected components of \(G-e\) is strictly greater than the number of connected components of \(G\).

This is the definition used below, and it is the definition implemented by NetworkX `nx.bridges`. It is **not** the alternative “deletion disconnects a connected graph”. Under that alternative a disconnected graph has no bridge, L42.1 would be tautological, and that is not the definition used here.

**D1.** A CE is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). (\(C_3\) is allowed.)

**D2.** \(G\) is a V-minimal CE within a class \(\mathcal{F}\) if \(G\in\mathcal{F}\), \(G\) is a CE, and no CE \(H\in\mathcal{F}\) has \(|V(H)|<|V(G)|\).

**D3 (weak / strong closure, unchanged from T-042).** Weak (bridge-component) closure: whenever \(H\in\mathcal{F}\), \(e\) is a bridge of \(H\) in the sense of D0, and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal{F}\). Strong (component) closure: whenever \(H\in\mathcal{F}\) and \(A\) is the vertex set of any connected component of \(H\), one has \(H[A]\in\mathcal{F}\).
**R1.** Let \(\mathcal{F}\) be any class of finite simple undirected graphs that is closed under taking a connected component as a graph (strong closure, D3). Let \(G\) be any V-minimal CE within \(\mathcal{F}\). Then \(G\) is connected.

**R2.** Suppose, for a contradiction, that \(G\) is disconnected. Let \(H\) be any connected component of \(G\), taken as a graph. Quantifier: for every vertex \(x\in V(H)\), every neighbour of \(x\) in \(G\) lies in \(V(H)\), because \(H\) is a component. Therefore \(\deg_H(x)=\deg_G(x)\). Since \(G\) is a CE, \(\deg_G(x)\ge 3\). Therefore every degree in \(H\) is at least 3, so \(\delta(H)\ge 3\).

**R3.** R2 does **not** claim \(\delta(H)=\delta(G)\). A component may omit a vertex that realises \(\delta(G)\). B1 is the witness. The inequality \(\delta(H)\ge 3\) is what the CE hypothesis of \(H\) needs.

**R4.** Every simple cycle of \(H\) is a simple cycle of \(G\). Since \(G\) has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), neither does \(H\). Combined with R2, \(H\) is a CE.

**R5.** Strong closure gives \(H\in\mathcal{F}\). Because \(G\) is disconnected, some vertex of \(G\) lies outside \(H\), so \(|V(H)|<|V(G)|\). Thus \(H\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), contradicting D2. Hence \(G\) is connected. This proves R1.
**R15 (S1 under D0, recorded because L42.2 uses A and B).** T-042 S1 lets \(e=uv\) be a bridge and lets \(A\), \(B\) be the vertex sets of the components of \(G-e\) containing \(u\) and \(v\). Under D0 this is well-defined and \(A\cap B=\varnothing\), even if \(G\) is disconnected. Reason: adding the edge \(uv\) to \(G-e\) decreases the number of components if and only if \(u\) and \(v\) lie in distinct components of \(G-e\), and in that case it merges exactly those two components. By D0 the number does decrease. Hence \(u\) and \(v\) lie in distinct components of \(G-e\), so \(A\) and \(B\) are distinct and nonempty. Also \(v\notin A\) and \(u\notin B\), so \(|A|<|V(G)|\) and \(|B|<|V(G)|\) in all cases. Weak closure applies to both. T-042 S2–S3 (L42.2) were already recorded as SOUND by REFEREE T-047; this note does not reopen them except to confirm that S1’s “\(A\), \(B\) exist and are distinct” holds under D0. THEORIST still does not lock L42.2.


# Document D — T-056 status paragraph, section 0, S1, S2 and the sentence that S2 does not forbid the bridge, the cubic-restricted sentence, and the Boundary 1 paragraph, only to audit whether Document A restricts or corrects those readings without rewriting T-056

**Status in one paragraph.** Under closure by ordinary vertex deletion (any hereditary class, in particular \(\mathcal{F}_0\)), no proper induced subgraph of a V-minimal CE has minimum degree at least 3. Both sides of a D0-bridge are therefore 2-degenerate, equivalently their 3-cores are empty. That is T055-W4, written here as a candidate. It does **not** forbid the bridge. Weak closure alone does not give it, and weak plus strong closure still does not give it. Adding candidate (A), (B), S7, and S8 still does not, by the reductions written here, produce a smaller CE or force a simple cycle of length \(2^{k}\). The 3-core process on each side ends at the empty graph. Ordinary deletion of one end leaves the other end at degree 2. A 2-degenerate side need not contain a cycle of length 4, and the existence schematic in Boundary 3 is written so as not to contain a cycle of length 4 or of length 8, but it does contain a cycle of length 16, so it is not a CE and it does not prove that every graph of this shape has a \(2^{k}\)-cycle. This is an obstruction, not a proof that a bridged CE exists, and not a proof that none exists. The list of ordinary reductions is **not** proved exhaustive (T055-W3).

## 0. Hypotheses, closures, and cores

Let \(\mathcal{F}\) be a class of finite simple undirected graphs. CE, V-minimal CE, D0, weak closure, and strong closure are T-050 D0–D3. Candidate (A) and candidate (B) are T-052 Statement (A) and Statement (B). Candidate S7 and S8 are the T-055 approved lead sentences only, under T-054 section 0 and S1–S6:

- S7 lead: If \(X\) is disconnected, then \(\deg_G(x)=\deg_G(y)=3\).
- S8 lead: If \(X\in\mathcal{F}\), then at least one of \(\deg_G(x)\) and \(\deg_G(y)\) equals 3.

**D-H.** \(\mathcal{F}\) is *hereditary*, or closed under ordinary vertex deletion, if \(H\in\mathcal{F}\) and \(S\subseteq V(H)\) imply \(H[S]\in\mathcal{F}\). No edge is added. \(\mathcal{F}_0\) is hereditary. Every hereditary class satisfies both weak closure and strong closure, because a bridge-side and a component are induced subgraphs. The converse is false: weak plus strong closure does not imply D-H. Boundary 2 is a witness class, and it contains no CE.

**D-C.** The *3-core* of a finite graph \(H\) is the graph obtained by repeatedly deleting every vertex of current degree less than 3, equivalently the unique maximal induced subgraph of minimum degree at least 3, or empty if there is none. No edge is added. \(H\) is *2-degenerate* if and only if every nonempty subgraph of \(H\) has a vertex of degree at most 2, if and only if the 3-core of \(H\) is empty.

Forbidden as a step or as a hypothesis, as in T-054: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex by adding an edge. Ordinary vertex deletion is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

T055-W1, T055-W2, T055-W3 are recorded as hedges in section 5. T-054 is not rewritten.

Throughout this section, \(\mathcal{F}\) satisfies D-H, and \(G\) is a V-minimal CE within \(\mathcal{F}\).

**S1.** Let \(S\) be any nonempty proper subset of \(V(G)\). Then \(G[S]\in\mathcal{F}\) by D-H, \(G[S]\) is a subgraph of \(G\) so it has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), and \(|S|<|V(G)|\). If \(\delta(G[S])\ge 3\), then \(G[S]\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), contradicting D2. Therefore no proper induced subgraph of \(G\) has minimum degree at least 3. Quantifier: every nonempty proper vertex subset of every V-minimal CE in every D-H class. The empty induced subgraph is not a CE. This step does not use (A), (B), S7, S8, a bridge, weak closure as a separate axiom, or strong closure as a separate axiom. D-H implies both closures; the membership used is D-H itself.

**S2.** Let \(e=uv\) be a D0-bridge of \(G\). By T-050 R15, the ends lie in distinct components of \(G-e\). Let \(A\) be the vertex set of the component containing \(u\), and \(B\) the vertex set of the component containing \(v\). Then \(v\notin A\) and \(u\notin B\), so \(A\) and \(B\) are nonempty and proper. Let \(C\) be the 3-core of \(G[A]\). If \(C\) is nonempty, then \(V(C)\subseteq A\), so \(C=G[V(C)]\) is a proper induced subgraph of \(G\) with \(\delta(C)\ge 3\), contradicting S1. Hence the 3-core of \(G[A]\) is empty, equivalently \(G[A]\) is 2-degenerate. The same holds for \(G[B]\). The only operation used is iterated ordinary deletion of vertices of current degree less than 3. No edge is added. The closure actually used is D-H. Weak closure is not sufficient for this step, by S3. (A) is not used: S2 does not need the ends to have degree 3 in \(G\).

**S2 does not forbid the bridge.** \(G[A]\) and \(G[B]\) fail \(\delta\ge 3\) at the first vertex of the deletion order, and every later nonempty remainder also has a vertex of degree less than 3, by S1. V-minimality fires on none of them. Boundary 1 realises empty 3-cores on both sides together with a D0-bridge, on a graph that contains a cycle of length 4 and is not a CE. REFEREE T-055 already recorded that T055-W4 does not forbid the bridge. This note does not claim otherwise.

- that the cubic class is inside Part 1. The cubic class is not hereditary. Part 1 does not apply to cubic-restricted minimality. (B) still covers the cubic class by T-050 R1–R5; that is not Part 1.

**Boundary 1.** T-050 B4 / T-054 B-T054-1. Two once-subdivided \(K_4\)s joined at the subdivision vertices. Local check: 10 vertices, connected, cubic, the joining edge is a D0-bridge, both ends have degree 3, each side has minimum degree 2 and empty 3-core, the 3-core of the whole graph is the graph itself, and the graph contains a cycle of length 4. It is **not a CE**. Empty 3-cores on both sides do not remove the bridge. Under cubic-restricted minimality this graph is outside (A), because the cubic class fails weak closure. As a member of \(\mathcal{F}_0\) it is still not a CE.


# Task

Line-check Document A. Return a verdict PASS, OVERCLAIM_ONLY, GAP_REPAIRABLE, or FATAL_FLAW. For each question, answer SOUND, GAP, or FALSE, with a precise critique. List any blocking issues with exact location, counterexample or gap, and required fix. Do not lock anything. Do not recommend encoding. If you would pass a sentence of Document A word for word as a candidate only, quote it exactly; otherwise say null.

The files `brain_io/T058_gpt62sol_high_out.md` and `brain_io/T057_opus_high_out.md` are not included and are not authority. Where Document A tightens a brain-file claim, including the statement that R-D of a side of the K_{3,3} join restores the ends to degree 4, leaves F3, and stays bipartite, audit Document A as written. Local NetworkX checks mentioned in Document A are not authority and do not exercise V-minimality of a counterexample. No tested graph in Document A is claimed to be a counterexample; attack any place that treats one as a counterexample or as exercising that V-minimality.

## Questions

Q1. Is Choice (i) justified by Document A S1 through S5, as a candidate? Is W simple? Is delta(W) >= 3 without (A)? Does a >= 3 follow from delta(G) >= 3? Is every simple cycle of W a simple cycle of H of the same length? Is |V(W)| = 2a - 1, and is 2a - 1 < a + b <= n whenever a <= b, without needing connectedness of G? Does V-minimality then forbid a D0-bridge of a V-minimal CE in F0, as a candidate? Is the quantifier of S5 only V-minimal CEs in F0, not every CE, and not existence of a CE?

Q2. Did any step of Document A silently use contraction of an edge of G, suppression of a degree-2 vertex of G that adds an edge, Lemma 2.1, Corollary 2.2, (A), T-055 S7, T-055 S8, T-056 S1, T-056 S2, or the 3-core process?

Q3. Does admitting R-W silently close contraction-scope, close Corollary 2.2, or prove that every CE is 2-edge-connected? Document A says no. Attack that. Is S7's description accurate: R-W is not ordinary vertex deletion and not an induced subgraph of G; equivalently W is R-D with the new joining edge contracted; that edge is not an edge of G; the note does not declare that auxiliary contraction to be the forbidden contraction? Does saying so actually settle contraction-scope?

Q4. Document A S8. Is a = b and n = a + b = 2a SOUND as a candidate for a hypothetical bridged V-minimal CE in F0? Does R-D forbid the bridge? Is the derived connectedness n = a + b a substitute for (B), for T-042 S12, or for Corollary 2.2, including on bridgeless graphs? Document A says no. Attack that. Is D simple, is the new edge a D0-bridge, and does every simple cycle of D lie in one copy?

Q5. Document A S9. Does R-W always leave F3 when delta(G) >= 3? Does R-D of a cubic side stay cubic and stay in F3? Is the claim that R-D of a side of the K_{3,3} join restores the ends to degree 4, has maximum degree 4, leaves F3, and stays bipartite, correct for that graph? Is the bipartite S1 through S5 extension only a candidate, and is the colouring argument for R-W staying bipartite sound? Is the class of maximum degree at most 4 a class in which R-W need not stay, not a class in which R-W never stays? Did Document A overclaim that R-W forbids a D0-bridge in every D-H class?

Q6. Section 3. Is the remaining ordinary-deletion obstruction correctly restricted to classes in which R-W need not lie in F, and to F3? Is withdrawing the F0 reading only in the new note, without rewriting T-056, an adequate restriction of that reading? Do T-056 S1 and T-056 S2 still not themselves forbid a D0-bridge, including in F3? Is the list of constructions honestly not proved exhaustive?

Q7. G2.1 through G2.4. Is F3 hereditary? Are CEs in F3 exactly the cubic CEs? Do T-056 S1 and T-056 S2 apply when F = F3, and not when F is the cubic class? Does (A) apply when F = F3, with the degree conclusion of L42.2 tautological on every CE in F3 rather than an empty-class statement, and does (A) not apply when F is the cubic class? Is "This is the scope sentence already in T-052" accurate, given only Documents A and B, and given that Document A says T-052 is not reworded? Was Lemma 2.1 or Corollary 2.2 transferred? Is Boundary 1 a CE in either reading?

Q8. Break attempts B1 through B6. Is any treated as a CE? Is any treated as exercising V-minimality of a CE? Is vacuity treated as a proof? Is the sentence "No break attempt succeeded against the F0 mathematical claim" an overclaim, given that the inputs are not CEs?

Q9. Section 0. Is H connected because A is a component of G-e, even if G is disconnected? Is it true that deleting e splits exactly one component into exactly two and leaves other components unchanged? Is it true that there is no edge of G from A to V(G) minus (A union B)? Are the degree formulas for H correct?

Q10. Section 5, T057-W1 through T057-W5 recorded only in the new note. Is the claim that T-056 is not rewritten something you can check from these documents? Is the W3 sentence that under D-H both (B) and L42.1 are redundant for connectedness of a V-minimal CE, by T-056 S1 applied to a component, sound? Does it cite unrepaired T-042 S10?

Q11. Non-claims. Does Document A claim that a CE exists, that none exists, that every CE is 2-edge-connected, that Corollary 2.2 is closed, that Call 1 is CLOSED, or that no other non-contraction proof exists? Is the list of constructions proved exhaustive? Does it cite T-050 R1 through R5 and not unrepaired T-042 S10 as repaired connectedness? Does it cite T-042 S12 as closing 2-edge-connectivity? Does it claim that T-042 S6 is contradicted?

Q12. Does Document A lock or invite encoding of R-W, R-D, S1, S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2?

Q13. Give any sentence of Document A you would pass word for word as a candidate only. Otherwise null. Still candidate. Not a locked theorem.

