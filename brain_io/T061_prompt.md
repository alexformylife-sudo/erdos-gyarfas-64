Preface. Audit Document A as written. Do not treat Document A's status paragraph, Choice (b), or any "still CANDIDATE" label as evidence that the steps are correct. The gpt-6.2-sol output, the prior opus outputs, and any ORCH commentary are not included and are not authority. Where Document A says it tightens a brain file, audit the on-disk note, not the brain file.

# Document A — the note under audit (full text)

# T-060 — further structure of a hypothetical bridged V-minimal CE in \(\mathcal{F}_3\)

**Claim level:** `CANDIDATE_RESULT`. Nothing in this file is locked. Nothing is a `VERIFIED_LEMMA`. There is no self-PASS. This file does not create `approved_statement_wording`. Originality is not claimed. Do not encode R-W, R-D, the steps below, T-056 S1, T-056 S2, T-055-S7, T-055-S8, (A), (B), the 3-core constraint, the \(\mathcal{F}_3\) reading, Lemma 2.1, or Corollary 2.2.

**This file does not rewrite** `proofs/W2_THEO_T-042_lemma_attempt.md`, `proofs/W2_THEO_T-050_L42_repair.md`, `proofs/W2_THEO_T-052_L42_wording.md`, `proofs/W2_THEO_T-054_bridge_from_AB.md`, `proofs/W2_THEO_T-056_hereditary_3core.md`, `proofs/W2_THEO_T-058_rw_f0_f3.md`, `reports/W2_REF_T-055_t054_bridge_obstruction.md`, `reports/W2_REF_T-057_t056_hereditary_3core.md`, `reports/W2_REF_T-059_t058_rw_f0_f3.md`, or `reports/FINAL_REPORT.md`. The Track 2 script `runs/track_2_targeted_search/work/general_n16_cegar.py` is not signaled and is not rewritten. L42 wording loop stays STOPPED. This is not another T-052 wording repair, and it is not a rewrite of T-058.

**Cite for repaired steps.** Connectedness of a V-minimal CE in a strongly closed class is T-050 R1–R5 (`\delta(H)\ge 3` on a component), never unrepaired T-042 S10 (`\delta(H)=\delta(G)`). Sides of a D0-bridge are T-050 R15. Do **not** cite T-042 S12 as closing 2-edge-connectivity. Call 1 CLOSED is not adopted. Contraction-scope remains **NOT CLOSED**.

**Naming.** T-058 S1–S10 are that note’s own steps, not T-056 S1 or T-056 S2. T-055-S7 and T-055-S8 are the T-055 approved degree leads, still `CANDIDATE`. T-056 has no heading S7. T-056-S8 is the observation that a simple cycle cannot use the D0-bridge; it is not T-055-S8. \(\mathcal{F}_0\) is the class of all finite simple undirected graphs. \(\mathcal{F}_3\) is the class of finite simple undirected graphs of maximum degree at most 3. The cubic class is the class of 3-regular graphs. R-W and R-D are as in T-058 section 0. Approved-still-candidate sentences from T-058 are not reworded in that file; they may be quoted here.

**External brain.** Exactly one streamed call of `gpt-6.2-sol`, `--reasoning-effort high`, no `--emergency`, no model switch, no retry. Status OK, not `EMPTY_CONTENT`. Output `brain_io/T060_gpt62sol_high_out.md`. The file opens with a discarded think block; the first line of the answer is `CHOICE_B`. Prompt tokens 4243, completion tokens 7672, `estimated_usd` 0.34931, wall 154.97 s, timestamp UTC 2026-11-29T10:42:19 (18:42:19 CST, Asia/Shanghai). Ledger `SUM(estimated_usd)` after this call: 16.06314 over 32 lines. Hard stop 85. THEORIST line-checked every step below against T-050 R1–R5 and R15, T-056 S1 and S2, T-058 S2, S7, S8, S9, S10 and G2.1, the T-059 remaining \(\mathcal{F}_3\) question, and the local NetworkX checks in section 3. The brain file is not authority. Where this note tightens or replaces a sentence of the brain file, this note wins. In particular: the primary Boundary 4 graph is the on-file T-057 / T-058 construction, not the brain’s alternative order-18 graph (that alternative was checked and is recorded only as an extra local graph); the handshaking identity in S4 uses the S3 degree list, which uses simplicity of \(G\) and cubicity, even though the evenness of a degree sum does not itself use connectedness of \(G\).

**Status in one paragraph.** Choice **(b)**, still `CANDIDATE`. If a V-minimal CE in \(\mathcal{F}_3\) has a D0-bridge, then, as a candidate, \(G\) is cubic and connected, the two sides have equal odd order, \(n=2a\equiv 2\pmod{4}\), the D0-bridge is unique, each side minus its attachment is connected, and both sides have empty 3-core, equivalently are 2-degenerate. This does **not** forbid the bridge. It is not a statement about every CE, not existence of a CE, not the conjecture, not Corollary 2.2, and not 2-edge-connectivity of every CE. R-W leaves \(\mathcal{F}_3\) under \(\delta(G)\ge 3\), so it is not an \(\mathcal{F}_3\) reduction. R-D of a cubic side stays cubic and in \(\mathcal{F}_3\), and R-D does not forbid the bridge. T-056 S1 and S2 apply when \(\mathcal{F}=\mathcal{F}_3\) and still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\). No permitted \(\mathcal{F}_3\)-staying construction checked here yields a strictly smaller CE in \(\mathcal{F}_3\). Choice (a) is not taken. Choice (c) is not taken, because the forced structure is actually obtained, and it still does not fire V-minimality on a strictly smaller CE in \(\mathcal{F}_3\). No CE is claimed. The conjecture is not claimed. Local non-CE checks do not exercise V-minimality of a CE.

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

**Classes.** \(\mathcal{F}_0\) is hereditary, and therefore weakly and strongly closed. \(\mathcal{F}_3\) is hereditary: an induced subgraph cannot increase maximum degree. A CE in \(\mathcal{F}_3\) has \(\delta\ge 3\) and maximum degree at most 3, so it is 3-regular. The cubic class is not hereditary and is not weakly closed, as already recorded in T-058 section 0 and G2. Part 1 does not apply when \(\mathcal{F}\) is the class of cubic graphs. Part 1 does apply when \(\mathcal{F}=\mathcal{F}_3\).

Forbidden as a step or as a hypothesis, quoting T-054 line 22 and T-056 line 26: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex by adding an edge. T-058 line 35 writes “contraction of any edge of \(G\)” and says this is “as in T-054 and T-056”. Ordinary vertex deletion, with no edge added, is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected. S1 proves that every CE in \(\mathcal{F}_3\) is 3-regular. S2 proves that every V-minimal CE in \(\mathcal{F}_3\) is connected. S7 does not prove 2-edge-connectivity or 2-connectedness. It proves, as a candidate, only that a V-minimal CE in \(\mathcal{F}_3\) that has a D0-bridge has exactly that one D0-bridge.

---

## 1. T-060 G1, choice (b)

Throughout this section, unless a step says otherwise, \(G\) is a V-minimal CE in \(\mathcal{F}_3\) and \(e=uv\) is a D0-bridge of \(G\). Quantifier range of the candidate conclusion S10: every V-minimal CE in \(\mathcal{F}_3\). Several steps that do not use V-minimality hold for every cubic graph with a D0-bridge, whether or not it is a CE, and whether or not it is connected; those steps say so.

**S1. Cubicity.** Let \(G\) be any CE in \(\mathcal{F}_3\). Then \(\delta(G)\ge 3\) and the maximum degree is at most 3, so every degree equals 3. Thus \(G\) is cubic. This uses only the definitions of CE and of \(\mathcal{F}_3\). It does not use V-minimality, a bridge, (A), or T-050 R1–R5. Quantifier: every CE in \(\mathcal{F}_3\).

**S2. Connectedness, candidate.** The class \(\mathcal{F}_3\) is hereditary, hence strongly closed. Candidate T-050 R1–R5 therefore applies: if \(G\) were disconnected, a component \(C\), taken as a graph, would satisfy \(\delta(C)\ge 3\), because every neighbour in \(G\) of a vertex of \(C\) lies in \(C\). Every simple cycle of \(C\) is a simple cycle of \(G\), so \(C\) has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). Strong closure puts \(C\) in \(\mathcal{F}_3\). Because \(G\) is disconnected, \(|V(C)|<n\). Thus \(C\) would be a strictly smaller CE in \(\mathcal{F}_3\), contradicting V-minimality. Hence \(G\) is connected. The degree step is \(\delta(C)\ge 3\), never \(\delta(C)=\delta(G)\). Unrepaired T-042 S10 is not used. The same connectedness conclusion also follows from T-056 S1, still `CANDIDATE`, applied to the vertex set of a component: that set is a nonempty proper subset, the induced subgraph has minimum degree at least 3, and D-H puts it in \(\mathcal{F}_3\). Either route is sufficient. Quantifier: every V-minimal CE in \(\mathcal{F}_3\), with or without a bridge.

**S3. Side degrees.** Let \(e=uv\) be a D0-bridge of a cubic graph \(G\), connected or not, and let \(A,B,H\) be as in section 0. The only edge of \(G\) with one end in \(A\) and one end outside \(A\) is \(e\). Other components of \(G\), if any, contribute no vertex and no edge to \(H\). Hence \(\deg_H(u)=2\), and \(\deg_H(x)=3\) for every \(x\in A\setminus\{u\}\). The graph \(H\) is simple, because it is an induced subgraph of the simple graph \(G\), and \(H\) is connected, because \(A\) is a component of \(G-e\). The same holds for \(G[B]\) at \(v\). This uses D0, T-050 R15, and cubicity. It does not use V-minimality, connectedness of \(G\), (A), T-055-S7, T-055-S8, T-056 S1, or T-056 S2. Quantifier: every D0-bridge of every cubic graph.

**S4. Side parity.** By S3, every edge of \(H\) has both ends in \(A\), and

\[
2|E(H)|=2+3(a-1)=3a-1.
\]

The left side is even, so \(a\) is odd. The same argument makes \(b\) odd. The identity uses the S3 degree list, which uses simplicity of \(G\) and cubicity. The evenness of a degree sum does not use connectedness of \(G\), and other components do not enter the sum. V-minimality is not used. Also \(a\ge 5\) and \(b\ge 5\): the vertex \(u\) has two distinct neighbours in the simple graph \(H\), and each of those neighbours has degree 3, so \(a\ge 4\), and oddness then gives \(a\ge 5\). A simple graph on 1 or 3 vertices cannot have a vertex of degree 3. Quantifier: every D0-bridge of every cubic graph.

**S5. R-D stays in \(\mathcal{F}_3\) and preserves the CE cycle restriction.** Let \(D\) be R-D of \(H\) at \(u\). The new edge joins distinct vertices of disjoint simple copies, so \(D\) is simple. Each copy of \(u\) has degree \(2+1=3\), and every other vertex of \(D\) keeps degree 3, so \(D\) is cubic and lies in \(\mathcal{F}_3\). The new edge is a D0-bridge of \(D\): deleting it separates the two connected copies. No simple cycle of \(D\) uses that edge. Every simple cycle of \(D\) lies in one copy, hence is a simple cycle of \(H\), hence of \(G\). If \(G\) is a CE, then \(D\) is a CE in \(\mathcal{F}_3\) on \(2a\) vertices. This is the cubic-side case of T-058 S9, still `CANDIDATE`. The new edge is not an edge of \(G\). This step does not contract an edge of \(G\) and does not suppress a degree-2 vertex of \(G\) by adding an edge. Quantifier: every D0-bridge of every cubic CE, without V-minimality.

**S6. Equal sides, and \(n=2a\equiv 2\pmod{4}\), candidate.** If \(G\) is V-minimal in \(\mathcal{F}_3\), then S5 gives \(2a\ge n\) and \(2b\ge n\). Always \(a+b\le n\), because \(A\cap B=\emptyset\) and \(A\cup B\subseteq V(G)\). Therefore

\[
n\le 2\min(a,b)\le a+b\le n,
\]

so every inequality is an equality. Combined with S4, one has \(a=b\) odd and \(n=a+b=2a\equiv 2\pmod{4}\). In particular the hypothetical bridged V-minimal CE is connected: \(A\) and \(B\) exhaust \(V(G)\) and \(e\) joins them. The connectedness conclusion \(n=a+b\) here is for the hypothetical bridged V-minimal CE, and it is not a substitute for (B) on bridgeless graphs. It is not T-042 S12. It is not Corollary 2.2. When \(a=b\) and \(n=2a\), one has \(|V(D)|=n\), so V-minimality does not fire on \(D\). R-D does not forbid the bridge. Connectedness of \(G\) was not required as an input to this comparison; it is a conclusion in the bridged V-minimal case, and it also follows independently from S2. Quantifier: every V-minimal CE in \(\mathcal{F}_3\) that has a D0-bridge.

**S7. Unique bridge, and \(H-u\) connected, candidate.** Let \(f\neq e\) be another D0-bridge of the same \(G\). By S6, \(V(G)=A\cup B\) and the only edge between \(A\) and \(B\) is \(e\), so \(f\) lies in \(G[A]\) or in \(G[B]\). Say \(f\) lies in \(G[A]\). In \(G-f\) the edge \(e\) remains, so the component of \(G-f\) containing \(u\) contains every vertex of \(B\). The other end of \(f\) therefore lies in a component of \(G-f\) contained in \(A\setminus\{u\}\), a nonempty set of order at most \(a-1<a=n/2\). That contradicts S6 applied to \(f\), which requires both sides of \(f\) to have order \(a\). Hence \(e\) is the unique D0-bridge of \(G\). In particular \(H\) itself has no bridge: a bridge of \(H\) would have one end-component in \(H\) not containing \(u\), and that component would also be a new component of \(G\) after deleting the same edge, so the edge would be a D0-bridge of \(G\) other than \(e\). It follows that \(H-u\) is connected. Each component of \(H-u\) contains a neighbour of \(u\), because \(H\) is connected. The vertex \(u\) has only two neighbours, so \(H-u\) has at most two components. If it had two, those two neighbours would lie in different components, and each edge of \(H\) incident to \(u\) would be a bridge of \(H\), contradicting the previous sentence. The same holds for \(G[B]-v\). Quantifier: every V-minimal CE in \(\mathcal{F}_3\) that has a D0-bridge. This is not a statement about every CE, and it is not 2-edge-connectivity of every CE.

**S8. Empty 3-core of each side, still not a prohibition.** Let \(S\) be any nonempty subset of \(A\setminus\{u\}\). If \(\delta(H[S])\ge 3\), then every vertex of \(S\) has degree at least 3 in \(H[S]\), hence degree exactly 3 in \(H\) by S3, hence has all of its \(H\)-neighbours in \(S\). Then \(H\) has no edge from \(S\) to \(A\setminus S\). But \(H\) is connected, \(u\notin S\), and \(S\) is nonempty, a contradiction. Thus no nonempty induced subgraph of \(H\) avoiding \(u\) has minimum degree at least 3, and \(u\) itself has degree 2, so the 3-core of \(H\) is empty, equivalently \(H\) is 2-degenerate. The same holds for \(G[B]\). The only operation used is ordinary vertex deletion. This is a direct check under S3. It agrees with T-056 S2, still `CANDIDATE`, applied when \(\mathcal{F}=\mathcal{F}_3\). S1 and S2 still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\). Quantifier: every D0-bridge of every cubic graph; V-minimality is not used for this emptiness.

**S9. A smaller cubic copy-and-glue, not a CE reduction.** Let \(x,y\) be the two neighbours of \(u\) in \(H\). Form a graph \(R\) from two disjoint copies of \(H-u\) by adding two fresh edges that match \(\{x,y\}\) in the first copy to \(\{x,y\}\) in the second, in either pairing. By S7 both copies of \(H-u\) are connected, so \(R\) is connected. The fresh edges join distinct vertices of disjoint copies, so \(R\) is simple. In \(H-u\) the vertices \(x\) and \(y\) have degree 2 and every other vertex has degree 3; each fresh edge restores one deficient vertex, so \(R\) is cubic and lies in \(\mathcal{F}_3\). Its order is \(2(a-1)=n-2\). The same construction can be run with one copy from each side, or with two copies of \(G[B]-v\). The fresh edges are not edges of \(G\). This uses the same permitted-step reading as R-D in S5; it does not close contraction-scope. Every simple cycle of \(R\) that uses no fresh edge lies in one copy of \(H-u\), hence in \(G\). A simple cycle that uses a fresh edge must use both, because those two edges are the only edges between the copies, and it consists of a path of some length \(r\) between the matched pair in the first copy, a path of some length \(s\) in the second copy, and the two fresh edges, of total length \(r+s+2\). If \(G\) is a CE, no cycle in a copy has length \(2^{k}\). If also \(R\) had no simple cycle of length \(2^{k}\), then \(R\) would be a strictly smaller CE in \(\mathcal{F}_3\), contradicting V-minimality. Therefore, as a candidate, \(R\) is not a CE, and for each such pairing some two paths satisfy \(r+s+2=2^{k}\) for an integer \(k\ge 2\). This is further necessary structure. It is not a shrinking CE construction, and it does not forbid the bridge.

**S10. Choice.** Choice **(b)**. The written hypotheses force the structure in S1 through S9 of a hypothetical bridged V-minimal CE in \(\mathcal{F}_3\). They do not forbid the bridge. No permitted \(\mathcal{F}_3\)-staying construction in section 2 yields a strictly smaller CE in \(\mathcal{F}_3\), so (a) is not taken. The prohibition question remains open. The structure in S1 through S9 is recorded only as a candidate. Choice (c) is not taken, because the checked reductions fail to shrink a CE in \(\mathcal{F}_3\) for identified reasons, while the structure above is actually forced.

**S11. What this does not prove.** This does not forbid a D0-bridge of a V-minimal CE in \(\mathcal{F}_3\). It does not prove that every CE is 2-edge-connected. It does not prove that a non-minimal CE has no D0-bridge. It is not Corollary 2.2. It is not T-042 S12. It does not close contraction-scope. It does not adopt Call 1 CLOSED. It does not claim that a CE exists, and it does not claim the conjecture. It does not reopen the \(\mathcal{F}_0\) claim of T-058. Therefore, as a candidate, no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge: that sentence stays in T-058, still `CANDIDATE`, and is not transferred to \(\mathcal{F}_3\).

**S12. Dependencies of the structure.** Used: definitions of CE and of \(\mathcal{F}_3\); D0 / T-050 R15; simplicity of \(G\); T-050 R1–R5 or T-056 S1, still `CANDIDATE`, for S2; handshaking for S4; R-D as a fresh-edge construction staying in \(\mathcal{F}_3\) for S5–S6; V-minimality in \(\mathcal{F}_3\) for S6, S7, and S9. Not used as a bridge-forbidding step: (A); T-055-S7; T-055-S8; T-056 S1; T-056 S2; the 3-core process, except as an ordinary-deletion description in S8 and in section 2; contraction of an edge of \(G\); suppression of a degree-2 vertex of \(G\) by adding an edge; Lemma 2.1; Corollary 2.2; unrepaired T-042 S10; T-042 S12; R-W as an \(\mathcal{F}_3\) reduction. R-W is checked in section 2 only to record that it leaves \(\mathcal{F}_3\).

---

## 2. Attempted \(\mathcal{F}_3\)-staying reductions

**S13. Ordinary vertex deletion, permitted.** Let \(S\) be any nonempty proper subset of \(V(G)\). Then \(G[S]\in\mathcal{F}_3\) by D-H, and \(|S|<n\). By S2, \(G\) is connected, so some edge of \(G\) has one end in \(S\) and one end outside \(S\). That end in \(S\) has degree at most 2 in \(G[S]\). Thus \(\delta(G[S])\le 2\), so \(G[S]\) is not a CE. This agrees with T-056 S1, still `CANDIDATE`, and does not use T-056 S1 as the only premise. V-minimality does not fire.

**S14. The 3-core process on a side, permitted as ordinary deletions.** By S8 the process on either side ends at the empty graph. The empty graph is not a CE. V-minimality does not fire. This does not forbid the bridge.

**S15. Suppression of the degree-2 vertex in \(H\), not permitted.** Let \(x,y\) be the neighbours of \(u\). If \(xy\) is absent, deleting \(u\) and adding \(xy\) is suppression of a degree-2 vertex by adding an edge, equivalently contraction of the edge \(xu\) of \(G\), and is forbidden by the T-054 / T-056 clause quoted in section 0. Even apart from the ban, CE preservation is not guaranteed: a new cycle of length \(2^{k}\) through \(xy\) expands to a cycle of length \(2^{k}+1\) through \(u\) in \(H\), which a CE may contain. If \(xy\) is already present, adding a parallel edge is not a simple-graph operation, and retaining the existing edge is ordinary deletion of \(u\), which stays in \(\mathcal{F}_3\) but leaves \(x\) and \(y\) of degree 2, so is not a CE.

**S16. R-W, checked, not used as an \(\mathcal{F}_3\) reduction.** Under \(\delta(G)\ge 3\), T-058 S2 gives \(\deg_W(w)=2(\deg_G(u)-1)\ge 4\), so \(W\) leaves \(\mathcal{F}_3\). If \(G\) is a CE, then every simple cycle of \(W\) is a simple cycle of the same length in \(H\), hence in \(G\), and \(\delta(W)\ge 3\), so \(W\) would be a CE in \(\mathcal{F}_0\) of order \(2a-1=n-1\). V-minimality in \(\mathcal{F}_3\) does not fire on a graph that is not in \(\mathcal{F}_3\). If \(\deg_G(u)=2\), then \(\deg_W(w)=2\); that degree hypothesis is not met by a CE.

**S17. R-D, permitted, does not shrink.** By S5 and S6 the output is a CE in \(\mathcal{F}_3\) if \(G\) is, and has order \(n\). V-minimality does not fire. More generally, adding only fresh edges between disjoint whole copies of a side, with no other modification, cannot complete a single copy to a cubic simple graph, and two or more whole copies have at least \(2a=n\) vertices.

**S18. The construction of S9, permitted under the same reading as R-D, does not shrink a CE.** As already recorded in S9, the output stays in \(\mathcal{F}_3\) and has order \(n-2\), but if \(G\) is a V-minimal CE then the output is not a CE.

---

## 3. Boundary checks, none a CE

None of the graphs in this section is a CE. None of them exercises V-minimality of a CE. A finite check is not a general proof. Gold 7-check was not run.

**B1. Boundary 1.** Two once-subdivided copies of \(K_4\), joined at the subdivision vertices, as in T-057 / T-058. Local: order 10, cubic, hence in \(\mathcal{F}_3\), connected, one D0-bridge, ends of degree 3, both sides of order 5, both odd, \(n=10\equiv 2\pmod{4}\), \(2|E(H)|=14=3\cdot 5-1\), both sides empty 3-core, \(H-u\) connected, \(H\) has no bridge, contains a cycle of length 4, not a CE. R-W of a side has order 9, \(\deg(w)=4\), leaves \(\mathcal{F}_3\), contains a cycle of length 4, not a CE. R-D of a side has order 10, is cubic, stays in \(\mathcal{F}_3\), contains a cycle of length 4, not a CE. Both pairings of the S9 construction have order 8, are cubic, contain a cycle of length 4, and are not CEs. This realises \(a=5\), the smallest odd order allowed by S4.

**B2. Boundary 4, on-file construction.** The T-057 / T-058 cubic graph of order 18. Local: cubic, connected, one D0-bridge, both sides of order 9, both odd, \(n=18\equiv 2\pmod{4}\), \(2|E(H)|=26=3\cdot 9-1\), both sides empty 3-core, \(H-u\) connected, \(H\) has no bridge, no cycle of length 4, has a cycle of length 8, not a CE. R-W of a side has order 17, \(\deg(w)=4\), leaves \(\mathcal{F}_3\), has a cycle of length 8, not a CE. R-D of a side has order 18, is cubic, stays in \(\mathcal{F}_3\), has a cycle of length 8, not a CE. Both pairings of the S9 construction have order 16, are cubic, have a cycle of length 8, and are not CEs. An alternative order-18 cubic graph written in the brain file (an 8-cycle with chords \(1{-}3\), \(2{-}6\), \(5{-}7\), and an attachment adjacent to 0 and 4, joined to a second copy at the attachments) was line-checked only as an extra local graph: it likewise has sides of order 9, \(n\equiv 2\pmod{4}\), no cycle of length 4, a cycle of length 8, and is not a CE. It is not the on-file Boundary 4.

**B3. Disconnected cubic input.** Boundary 1 disjoint union \(K_4\). Local: order 14, cubic, not connected, contains a cycle of length 4, not a CE. The same D0-bridge has sides of order 5 and 5, both odd, and \(A\cup B\) is not \(V(G)\), so \(n\neq a+b\). The extra \(K_4\) does not enter either side degree sum. Here \(14\equiv 2\pmod{4}\) holds coincidentally and is not forced by S6, because S6 uses V-minimality of a CE. This checks that side parity does not use connectedness of \(G\).

**B4. Mixed degree, not in \(\mathcal{F}_3\).** Let \(J\) be \(K_4\) joined to \(K_5\) by one edge. Local: order 9, ends of degrees 4 and 5, maximum degree at least 4, so \(J\notin\mathcal{F}_3\), sides of orders 4 and 5, contains a cycle of length 4, not a CE. The side of order 4 is even, and the unique degree-2 formula of S4 does not apply, because the attachment in that side has degree 3. Oddness of both sides requires cubicity.

**B5. Ordinary deletion on Boundary 1.** Deleting one vertex of Boundary 1 leaves a graph in \(\mathcal{F}_3\) of minimum degree at most 2, which is not a CE.

---

## 4. G2. Wording qualifiers on T-058, new note only

These are wording qualifiers. They are not a new proof. T-058 is not rewritten.

- **T059-W1.** T-054 line 22 and T-056 line 26 forbid “any edge contraction, including suppressing a degree-2 vertex …”. T-058 line 35 writes “contraction of any edge of \(G\)” and says this is “as in T-054 and T-056”. Choice (i) reads that ban as not covering copy-identification, equivalently contraction of the new edge of R-D, which is not an edge of \(G\). T-058 S7 and S10 already do not declare that auxiliary contraction to be the forbidden contraction, and they keep NOT CLOSED. This note keeps the same reading. The narrowing is not a closure of contraction-scope. Contraction-scope remains NOT CLOSED.

- **T059-W2.** T-058 S7 line 61, “It is not an induced subgraph of \(G\)”, is false in general. Local non-CE of order 11, `brain_io/T059_ref_s7_induced.py`: R-W of the \(K_4\) side is isomorphic to an induced subgraph of \(G\). Prefer: R-W is not in general an induced subgraph of \(G\), or the construction is not the operation of taking an induced subgraph of \(G\).

- **T059-W3.** T-058 line 87, “No break attempt succeeded against the \(\mathcal{F}_0\) mathematical claim”, overstates. No tested graph is a CE, so none tested V-minimality of a CE. Prefer: none of these non-CE inputs tested the \(\mathcal{F}_0\) claim.

- **T059-W4, optional.** T-058 G2.2 must not be read as claiming that T-052 already says (A) applies to \(\mathcal{F}_3\). The cubic-class weak-closure failure is in T-052. The \(\mathcal{F}_3\) application of (A) is a T-058 new-note statement. T-052 is not rewritten. L42 wording loop stays STOPPED.

- **T059-W5, optional.** V-minimal CEs of \(\mathcal{F}_3\) are the V-minimal cubic CEs, so T-056 S1 and S2 conclusions still hold of those graphs via \(\mathcal{F}_3\). Do not transfer Lemma 2.1 or Corollary 2.2.

- **T059-W6, optional.** R-W leaves \(\mathcal{F}_3\) under \(\delta(G)\ge 3\). If \(\deg_G(u)=2\), then \(\deg_W(w)=2\). The degree hypothesis is already in T-058 S2, and is recorded again in S16 above.

- **T059-W7, optional.** T-057 offered only (i) and (ii). The T-058 sentence “Choice (iii) is not taken” was undefined in that offer. Not a mathematical hole in Choice (i).

- **T059-W8, optional.** R-D of a cubic \(G\) stays in \(\mathcal{F}_3\), by T-058 S9, and still does not forbid a bridge of a V-minimal CE in \(\mathcal{F}_3\). That is the content of S5–S6 and S10 above.

---

## 5. Encoding, process, and local checks

- Do not lock R-W, R-D, S1 through S18 of this note, T-056 S1, T-056 S2, T-055-S7, T-055-S8, (A), (B), the 3-core constraint, or the \(\mathcal{F}_3\) reading. Do not encode any of them. Do not encode Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, L42, PC1–PC4, or C1–C4 into any solver. Do not write `verified_results`.
- Do not signal Track PIDs. Do not run g420. Do not treat T-038, Track 2, or Track 3 as UNSAT or a bound. Do not run the gold 7-check as if any graph here were a CE.
- Do not cite unrepaired T-042 S10. Do not cite T-042 S12 as closing 2-edge-connectivity. Cite T-050 R1–R5.
- Do not adopt Call 1 CLOSED. Contraction-scope remains NOT CLOSED. L42 wording loop stays STOPPED.
- Do not claim a CE. Do not claim the conjecture. Do not claim Corollary 2.2 is closed. Do not claim that every CE is 2-edge-connected. Do not claim that the structure in S6–S9 forbids a D0-bridge in \(\mathcal{F}_3\).
- Local NetworkX only on cores 6–7, `prlimit --as=900000000`. Existing scripts were rerun, not modified: `brain_io/T057_ref_rw_check.py` sha256 `8ce694b51b97c79c19e2d6cb26f91a1ccda7c49fcd9810e5f585c5791eb35f3d`, `ALL_RW True`, N_OK 24, N_FAIL 0; `brain_io/T058_theo_local_checks.py` sha256 `722eb7340936b70e3bd7ef2486384026c7e83e868f44038dab58f24512b43466`, `ALL_LOCAL True`, N_OK 23, N_FAIL 0; `brain_io/T059_ref_local_checks.py` sha256 `351edd9dda331d3107538bf29f677475b787111c4503a540f46c1cce675316a9`, `ALL_LOCAL True`, N_OK 228, N_FAIL 0; `brain_io/T059_ref_s7_induced.py` sha256 `76c567c99de969c37c6af78a9324f5aafbd381b4de0b13ab0cc20ecbfad3edbb`, R-W of the \(K_4\) side isomorphic to an induced subgraph, input not a CE. New local script `brain_io/T060_theo_local_checks.py`, output `brain_io/T060_theo_local_out.txt`, `ALL_LOCAL True`, N_OK 37, N_FAIL 0. No tested graph is a CE.
- One gpt-6.2-sol high call. No emergency, no retry, no model switch.
- Please send this file to REFEREE. No self-PASS.

Requires gate: REFEREE.

# Document B — prior referee report, remaining F3 D0-bridge question and T059-W1 through T059-W8 only; not authority that Document A is correct

The following is the prior referee report's statement of the remaining F3 D0-bridge question and of T059-W1 through T059-W8. It is not authority that Document A is correct. It does not lock R-W, R-D, Choice (i), or Choice (b).

## Remaining F3 D0-bridge question, as stated in the prior report

Choice (i) as written is mathematically SOUND as a candidate for V-minimal CEs in \(\mathcal{F}_0\) only. R-W of the smaller-or-equal side of a D0-bridge of such a graph is a strictly smaller CE in \(\mathcal{F}_0\), so as a candidate no V-minimal CE in \(\mathcal{F}_0\) has a D0-bridge. That is not a statement about every CE, not existence of a CE, not the conjecture, not Corollary 2.2, and not 2-edge-connectivity of every CE. R-D does not forbid the bridge; it only forces equal sides and \(n=a+b=2a\) for a hypothetical bridged V-minimal CE in \(\mathcal{F}_0\). R-W leaves \(\mathcal{F}_3\) under \(\delta\ge 3\). The remaining ordinary-deletion obstruction, restricted to classes in which R-W need not lie in \(\mathcal{F}\) and to \(\mathcal{F}_3\), is an honest restriction in the new note. T-056 is not rewritten, and T-056 S1 and S2 still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\).

| Section 3 withdrawal and remaining obstruction | SOUND as candidate, new note only | T-056 is not rewritten (sha unchanged). T-056 S1 and the approved S2 sentences still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\). Remaining obstruction is restricted, not claimed exhaustive. R-W is not Corollary 2.2, not a proof that every CE is 2-edge-connected, does not close contraction-scope, is not locked, is not encoded. T-056 status “by the reductions written here” still stands for the written ordinary deletions. The withdrawn object is the stronger \(\mathcal{F}_0\) reading, which T-057 already called false of R-W. Adequate. |

Recommended residual: Ingest T-058 as `OVERCLAIM_ONLY` / `CANDIDATE_RESULT`. Do not lock Choice (i), R-W, or R-D. Do not encode them. Keep the remaining ordinary-deletion obstruction restricted as the note says, still an obstruction in \(\mathcal{F}_3\) and in classes where R-W need not lie in \(\mathcal{F}\). T-056 S1 and S2 still do not themselves forbid a D0-bridge. Keep NOT CLOSED. Do not adopt Call 1 CLOSED. Do not rewrite T-056, T-058, T-042, T-050, T-052, T-054, T-055, T-057, or W1 FINAL from this verdict. If a later note is assigned, the repair of those items is wording only: T059-W1 through T059-W3 at minimum, W4–W8 optional. Do not treat a wording repair as a new proof.

## T059-W1 through T059-W8 as recorded in the prior report

| issue_id | severity | exact_location | counterexample_or_gap | required_fix |
|---|---|---|---|---|
| T059-W1 | MINOR | T-058 line 35, also preface / S7 / S10 if read as already matching T-054 and T-056 | T-054 line 22 and T-056 line 26 forbid “any edge contraction, including suppressing a degree-2 vertex …”. Line 35 writes “contraction of any edge of \(G\)” and says this is “as in T-054 and T-056”. | If revised: quote the T-054 / T-056 clause verbatim. State that Choice (i) reads that ban as not covering copy-identification, equivalently contraction of the new edge of R-D, which is not an edge of \(G\). Keep NOT CLOSED. Do not declare that auxiliary contraction to be the forbidden contraction. Do not treat the narrowing as a closure of contraction-scope. Do not rewrite T-058, T-054, or T-056 from this report. |
| T059-W2 | MINOR | T-058 S7, line 61: “It is not an induced subgraph of \(G\).” | False as a general statement. Local: \(K_4\)-based join of order 11, R-W of the \(K_4\) side isomorphic to the induced other side. Not a CE. Does not break S1 through S5. | Write “is not in general an induced subgraph of \(G\)”, or that the construction is not the operation of taking an induced subgraph of \(G\). Do not rewrite T-058 from this report. |
| T059-W3 | MINOR | T-058 line 87 | “No break attempt succeeded against the \(\mathcal{F}_0\) mathematical claim.” No tested graph is a CE, so none tested V-minimality of a CE. Line 73 already says this. | If revised: “none of these non-CE inputs tested the \(\mathcal{F}_0\) claim.” |
| T059-W4 | MINOR | T-058 G2.2, line 106, “This is the scope sentence already in T-052.” | T-052 line 40 still says (A) does not apply to cubic-restricted minimality, and that a graph minimal only among cubic CEs is outside the hypothesis of (A). G2.2’s cubic-class / weak-closure sentence is the part that is in T-052. G2.2 must not be read as “T-052 already says (A) applies to \(\mathcal{F}_3\)”. | Do not rewrite T-052. L42 loop stays STOPPED. If a later note is assigned, say that the cubic-class weak-closure failure is in T-052, and that the F3 application of (A) is a new-note statement. |
| T059-W5 | MINOR | Preface line 13 and G2.3 | “Part 1 does not apply when \(\mathcal{F}\) is the cubic class” is true of the class parameter. G2.1 already records that V-minimal CEs of \(\mathcal{F}_3\) are the V-minimal cubic CEs, so T-056 S1 and S2 conclusions still hold of those graphs via \(\mathcal{F}_3\). | Optional qualifier only. Do not transfer Lemma 2.1 or Corollary 2.2. |
| T059-W6 | MINOR | S9 and preface “R-W leaves \(\mathcal{F}_3\)” | Uses \(\delta(G)\ge 3\). If \(\deg_G(u)=2\) then \(\deg_W(w)=2\). | State the degree hypothesis. Already present in S2. |
| T059-W7 | MINOR | S10 “Choice (iii) is not taken” | T-057 offered only (i) and (ii). | Drop or define. Not a mathematical hole. |
| T059-W8 | MINOR | S8 does not restate equal-sides for \(\mathcal{F}_3\) | R-D of a cubic \(G\) stays in \(\mathcal{F}_3\) by S9, so equal sides would still not forbid a bridge of a V-minimal CE in \(\mathcal{F}_3\). | Optional. Not a hole in Choice (i) for \(\mathcal{F}_0\). |

# Document C — T-058 section 0, S2, S7, S8, S9, S10, and G2, only to audit Document A against it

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

**S2. Degrees in \(W\).** Assume \(\delta(G)\ge 3\). Then \(\deg_H(u)=\deg_G(u)-1\ge 2\), so \(a\ge 3\). For every \(x\in A\setminus\{u\}\), \(\deg_H(x)=\deg_G(x)\ge 3\). In \(W\), every vertex other than \(w\) keeps the degree it had in its copy of \(H\), and

\[
\deg_W(w)=2(\deg_G(u)-1)\ge 4.
\]

Hence \(\delta(W)\ge 3\). This uses \(\delta(G)\ge 3\) and D0 / T-050 R15. It does not use (A): the ends need not have degree exactly 3. If \(\deg_G(u)\ge 4\), then \(\deg_W(w)\ge 6\).

**S7. Operation scope.** R-W is a copy-and-identify construction. It is not ordinary vertex deletion of \(G\). It is not an induced subgraph of \(G\). Saying so does not assert that the output can never be isomorphic to an induced subgraph of some other graph. Equivalently, \(W\) is R-D with the new joining edge contracted. That edge is not an edge of \(G\), not the bridge \(e\), and not an edge produced by suppressing a degree-2 vertex of \(G\). This note does **not** declare that auxiliary contraction to be the forbidden contraction. That is the content of choice (i) in S10. The observation does not settle contraction-scope. Contraction-scope remains NOT CLOSED.

**S8. R-D, equal sides, does not forbid the bridge.** Let \(D\) be R-D of \(H\) at \(u\). The new edge joins distinct vertices of disjoint simple copies, so \(D\) is simple. Deleting the new edge separates the two connected copies and leaves any other component of \(D\) unchanged, so the new edge is a D0-bridge of \(D\). No simple cycle of \(D\) uses that edge. Every simple cycle of \(D\) lies in one copy, hence is a simple cycle of \(H\), hence of \(G\). Each copy of \(u\) has degree \((\deg_G(u)-1)+1=\deg_G(u)\ge 3\), and every other vertex of \(D\) keeps its degree in \(G\). Thus if \(G\) is a CE, then \(D\) is a CE in \(\mathcal{F}_0\) on \(2a\) vertices. If \(G\) is V-minimal in \(\mathcal{F}_0\), then \(2a\ge n\). Always \(n\ge a+b\), so \(a\ge b\). The same construction on \(G[B]\) gives \(2b\ge n\) and hence \(b\ge a\). Therefore \(a=b\) and \(2a\ge n\ge a+b=2a\), so \(n=a+b=2a\). In particular a V-minimal CE in \(\mathcal{F}_0\) that had a D0-bridge would be connected and would have equal sides. When \(a=b\) and \(n=2a\), one has \(|V(D)|=n\), so V-minimality does not fire on \(D\). R-D does not forbid the bridge. R-D is not ordinary vertex deletion. This does not contradict T-042 S6, which is about L42 / weak closure alone, not about this construction. The connectedness conclusion \(n=a+b\) here is for the hypothetical bridged V-minimal CE, and it is not a substitute for (B) on bridgeless graphs. It is not T-042 S12. It is not Corollary 2.2.

**S9. Class scope.** Both R-W and R-D stay in \(\mathcal{F}_0\), because every finite simple graph is in \(\mathcal{F}_0\). D-H guarantees membership of the induced side \(H=G[A]\), not of either reconstructed graph. R-W leaves \(\mathcal{F}_3\), because \(\deg_W(w)\ge 4\). If \(G\) is cubic and \(e\) is a D0-bridge, then \(\deg_H(u)=2\), and R-D restores each copy of \(u\) to degree 3 and leaves every other degree equal to 3, so R-D stays cubic and stays in \(\mathcal{F}_3\). R-W stays in the class of bipartite graphs whenever \(H\) is bipartite: take a proper 2-colouring of each copy so that the two copies of \(u\) receive the same colour, then identify them. A hereditary class other than \(\mathcal{F}_3\) in which R-W need not stay is the class of graphs of maximum degree at most 4. Boundary local check: two copies of \(K_4\) joined by one edge. The input has maximum degree 4, the ends have degree 4, and the graph contains a cycle of length 4, so it is not a CE. R-W at either end has \(\deg(w)=6\), so it leaves that class, and the output still contains a cycle of length 4, so it is not a CE. If instead the end had degree 3, then \(\deg_W(w)=4\) and R-W would stay in that class. So this is a class in which R-W need not stay, not a class in which R-W never stays. Do not claim that R-W forbids a D0-bridge in every D-H class. For the bipartite class, which is hereditary and closed under R-W of a bipartite side, the same S1–S5 argument would apply to a V-minimal CE in that class. That extension is also only a candidate. It is not locked. It is not encoded. The \(K_{3,3}\) join below is not a CE and does not exercise it.

**S10. Choice.** Choice **(i)**. R-W holds as a candidate in \(\mathcal{F}_0\). This note withdraws, and only this note withdraws, the \(\mathcal{F}_0\) reading that nothing from the T-056 hypotheses produces a smaller CE. The remaining ordinary-deletion obstruction is restricted to classes in which R-W need not lie in \(\mathcal{F}\), and to \(\mathcal{F}_3\), where R-W leaves the class. R-D equal sides in \(\mathcal{F}_0\) are recorded in S8, and R-D still does not forbid the bridge. Choice (ii) is not taken: copy-identification is not declared to be the forbidden contraction of an edge of \(G\). Choice (iii) is not taken: the line-check did not find a hole in the \(\mathcal{F}_0\) argument. A class-membership failure outside \(\mathcal{F}_0\) is not a hole in the \(\mathcal{F}_0\) argument.

## 4. T057-G2. Cubic class versus \(\mathcal{F}_3\)

Do not rewrite the T-056 sentence in the T-056 file. The correction is only the following, in this note.

**G2.1. Part 1 S1 and S2 when \(\mathcal{F}=\mathcal{F}_3\).** \(\mathcal{F}_3\) is hereditary, so it satisfies D-H. Let \(G\) be a V-minimal CE in \(\mathcal{F}_3\). Let \(S\) be any nonempty proper subset of \(V(G)\). Then \(G[S]\in\mathcal{F}_3\) by D-H, \(G[S]\) has no simple cycle of length \(2^{k}\), and \(|S|<n\). If \(\delta(G[S])\ge 3\), then \(G[S]\) is a smaller CE in \(\mathcal{F}_3\), contradicting V-minimality in \(\mathcal{F}_3\). This is T-056 S1 for \(\mathcal{F}=\mathcal{F}_3\). Each side of a D0-bridge is a nonempty proper vertex set, and every nonempty induced subgraph of either side is a proper induced subgraph of \(G\). S1 therefore rules out a nonempty 3-core on either side. This is T-056 S2 for \(\mathcal{F}=\mathcal{F}_3\). The CEs in \(\mathcal{F}_3\) are exactly the cubic CEs, so V-minimality in \(\mathcal{F}_3\) is the same order comparison as minimum order among cubic CEs. Quantifier: every V-minimal CE in \(\mathcal{F}_3\). S1 and S2 still do not themselves forbid a D0-bridge, including in \(\mathcal{F}_3\). R-W does not supply that prohibition in \(\mathcal{F}_3\), because R-W leaves \(\mathcal{F}_3\).

**G2.2. Candidate (A) when \(\mathcal{F}=\mathcal{F}_3\).** \(\mathcal{F}_3\) is weakly closed: if \(H\in\mathcal{F}_3\) and \(e\) is a D0-bridge of \(H\), then each component of \(H-e\), viewed as an induced subgraph of \(H\), still has maximum degree at most 3. The hypothesis of (A) therefore holds for \(\mathcal{F}=\mathcal{F}_3\). On a CE in \(\mathcal{F}_3\), every vertex already has degree exactly 3, because \(\delta\ge 3\) and the maximum degree is at most 3. So the degree conclusion of L42.2 is tautological on every CE in \(\mathcal{F}_3\), without V-minimality. That tautology is not an empty-class statement: it is a degree identity forced by the definition of a CE in \(\mathcal{F}_3\). (A) does **not** apply when \(\mathcal{F}\) is the cubic class. That class fails weak closure, as recorded in section 0. This is the scope sentence already in T-052. It is not reworded there. L42 wording loop stays STOPPED. (A) is not a new proof of L42.2. (A) is not (B). (B) still covers the cubic class by T-050 R1–R5, because the cubic class is strongly closed; that is not Part 1, and it is not (A).

**G2.3. Correction sentence, new note only.** Part 1 does not apply when \(\mathcal{F}\) is the class of cubic graphs. Part 1 does apply when \(\mathcal{F}=\mathcal{F}_3\). This is a class-scope correction. It does not transfer Lemma 2.1 or Corollary 2.2. It does not amend T-056, T-052, or any other prior file.

**G2.4. Boundary 1 in either reading.** Boundary 1 contains a cycle of length 4, so it is not a CE when \(\mathcal{F}\) is the cubic class and not a CE when \(\mathcal{F}=\mathcal{F}_3\). V-minimality is not exercised. For \(\mathcal{F}\) equal to the cubic class, “outside (A)” means that the class fails the weak-closure hypothesis of (A). It is not a counterexample to the conclusions of (A). For \(\mathcal{F}=\mathcal{F}_3\), (A) is available at the class level, and Boundary 1 fails the graph-level hypothesis of being a CE, so it is not a V-minimal CE to which the conclusions of (A) would apply. As a member of \(\mathcal{F}_0\) it is still not a CE.

This is not a transfer of Lemma 2.1 or Corollary 2.2 to cubic-restricted minimality.

---

# Document D — T-050 D0 through D3, R1 through R5, and R15, as cited text

## 0. Definitions used in this note

**D0 (bridge; the definition required by T047-G2).** Let \(G\) be a finite undirected simple graph, connected or not. An edge \(e\) of \(G\) is a **bridge** of \(G\) if and only if the number of connected components of \(G-e\) is strictly greater than the number of connected components of \(G\).

This is the definition used below, and it is the definition implemented by NetworkX `nx.bridges`. It is **not** the alternative “deletion disconnects a connected graph”. Under that alternative a disconnected graph has no bridge, L42.1 would be tautological, and that is not the definition used here.

**D1.** A CE is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). (\(C_3\) is allowed.)

**D2.** \(G\) is a V-minimal CE within a class \(\mathcal{F}\) if \(G\in\mathcal{F}\), \(G\) is a CE, and no CE \(H\in\mathcal{F}\) has \(|V(H)|<|V(G)|\).

**D3 (weak / strong closure, unchanged from T-042).** Weak (bridge-component) closure: whenever \(H\in\mathcal{F}\), \(e\) is a bridge of \(H\) in the sense of D0, and \(A\) is the vertex set of any component of \(H-e\), one has \(H[A]\in\mathcal{F}\). Strong (component) closure: whenever \(H\in\mathcal{F}\) and \(A\) is the vertex set of any connected component of \(H\), one has \(H[A]\in\mathcal{F}\).

**CE / non-CE.** Every concrete graph in the self-tests below contains a \(C_4\) or otherwise fails to be a CE. They are boundary witnesses for the wording of the steps. They are not counter-examples to the conjecture, and they do not exercise V-minimality of a CE.

---

**Repaired S10, CANDIDATE only. Do not lock.**

**R1.** Let \(\mathcal{F}\) be any class of finite simple undirected graphs that is closed under taking a connected component as a graph (strong closure, D3). Let \(G\) be any V-minimal CE within \(\mathcal{F}\). Then \(G\) is connected.

**R2.** Suppose, for a contradiction, that \(G\) is disconnected. Let \(H\) be any connected component of \(G\), taken as a graph. Quantifier: for every vertex \(x\in V(H)\), every neighbour of \(x\) in \(G\) lies in \(V(H)\), because \(H\) is a component. Therefore \(\deg_H(x)=\deg_G(x)\). Since \(G\) is a CE, \(\deg_G(x)\ge 3\). Therefore every degree in \(H\) is at least 3, so \(\delta(H)\ge 3\).

**R3.** R2 does **not** claim \(\delta(H)=\delta(G)\). A component may omit a vertex that realises \(\delta(G)\). B1 is the witness. The inequality \(\delta(H)\ge 3\) is what the CE hypothesis of \(H\) needs.

**R4.** Every simple cycle of \(H\) is a simple cycle of \(G\). Since \(G\) has no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\), neither does \(H\). Combined with R2, \(H\) is a CE.

**R5.** Strong closure gives \(H\in\mathcal{F}\). Because \(G\) is disconnected, some vertex of \(G\) lies outside \(H\), so \(|V(H)|<|V(G)|\). Thus \(H\) is a CE in \(\mathcal{F}\) of smaller order than \(G\), contradicting D2. Hence \(G\) is connected. This proves R1.

**R15 (S1 under D0, recorded because L42.2 uses A and B).** T-042 S1 lets \(e=uv\) be a bridge and lets \(A\), \(B\) be the vertex sets of the components of \(G-e\) containing \(u\) and \(v\). Under D0 this is well-defined and \(A\cap B=\varnothing\), even if \(G\) is disconnected. Reason: adding the edge \(uv\) to \(G-e\) decreases the number of components if and only if \(u\) and \(v\) lie in distinct components of \(G-e\), and in that case it merges exactly those two components. By D0 the number does decrease. Hence \(u\) and \(v\) lie in distinct components of \(G-e\), so \(A\) and \(B\) are distinct and nonempty. Also \(v\notin A\) and \(u\notin B\), so \(|A|<|V(G)|\) and \(|B|<|V(G)|\) in all cases. Weak closure applies to both. T-042 S2–S3 (L42.2) were already recorded as SOUND by REFEREE T-047; this note does not reopen them except to confirm that S1’s “\(A\), \(B\) exist and are distinct” holds under D0. THEORIST still does not lock L42.2.

## Cited forbidden-step sentences, for auditing quotations in Document A section 0, G2 T059-W1, and S15

T-054 line 22:

Forbidden as a step or as a hypothesis: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex \(u\) on a path \(x-u-y\) by replacing that path with the edge \(xy\), and including contracting the bridge itself. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

T-056 line 26:

Forbidden as a step or as a hypothesis, as in T-054: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, and any edge contraction, including suppressing a degree-2 vertex by adding an edge. Ordinary vertex deletion is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

T-058 line 35:

Forbidden as a step or as a hypothesis, as in T-054 and T-056: Ducoffe–Dumitru Lemma 2.1, Corollary 2.2, Theorem 2.3, Theorem 2.5, contraction of any edge of \(G\), and suppressing a degree-2 vertex of \(G\) by adding an edge. Ordinary vertex deletion, with no edge added, is allowed. E-minimality is not assumed. A V-minimal CE is not assumed 3-regular, 2-connected, or 3-connected.

# Document E — T-056 status paragraph, section 0, S1, S2, and the sentence that S2 does not forbid the bridge, only to audit whether Document A cites them as still candidate

**Status in one paragraph.** Under closure by ordinary vertex deletion (any hereditary class, in particular \(\mathcal{F}_0\)), no proper induced subgraph of a V-minimal CE has minimum degree at least 3. Both sides of a D0-bridge are therefore 2-degenerate, equivalently their 3-cores are empty. That is T055-W4, written here as a candidate. It does **not** forbid the bridge. Weak closure alone does not give it, and weak plus strong closure still does not give it. Adding candidate (A), (B), S7, and S8 still does not, by the reductions written here, produce a smaller CE or force a simple cycle of length \(2^{k}\). The 3-core process on each side ends at the empty graph. Ordinary deletion of one end leaves the other end at degree 2. A 2-degenerate side need not contain a cycle of length 4, and the existence schematic in Boundary 3 is written so as not to contain a cycle of length 4 or of length 8, but it does contain a cycle of length 16, so it is not a CE and it does not prove that every graph of this shape has a \(2^{k}\)-cycle. This is an obstruction, not a proof that a bridged CE exists, and not a proof that none exists. The list of ordinary reductions is **not** proved exhaustive (T055-W3).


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

# Required output

Line-check every step of Document A. For each of section 0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, each of B1 through B5, and each G2 item T059-W1 through T059-W8 as recorded in Document A, give status SOUND, GAP, or FALSE, and a critique. Then give a verdict PASS, GAP_REPAIRABLE, FATAL_FLAW, or OVERCLAIM_ONLY, with blocking issues. Do not treat a local non-CE as a CE. Do not treat Choice (b) or CANDIDATE as evidence.

Q1. Is every CE in F3 cubic by the definitions only, without V-minimality?

Q2. Is connectedness of a V-minimal CE in F3 justified by Document D R1 through R5 with the degree step delta(C) >= 3, never delta(C) = delta(G)? Is the Document E S1 route also valid as still candidate? Does the quantifier cover every V-minimal CE in F3, with or without a bridge? Is "hereditary, hence strongly closed" true of F3 under Document D D3 and Document E D-H?

Q3. For every D0-bridge of every cubic graph, connected or not, is deg_H(u) = 2 and every other degree in H equal to 3? Is 2|E(H)| = 3a-1, a and b odd, a,b >= 5, without V-minimality or connectedness of G? Is a = 3 actually impossible, and is the "a >= 4 then oddness" chain complete?

Q4. Does R-D of a cubic side stay cubic and in F3, preserve the CE cycle restriction, have order 2a, and not forbid the bridge? Does V-minimality force a = b odd and n = a+b = 2a congruent to 2 mod 4? Is the derived connectedness a substitute for (B), for T-042 S12, or for Corollary 2.2? Document A says it is not. Attack that.

Q5. Is uniqueness of the D0-bridge sound as a candidate from applying S6 to a second bridge? Is "H has no bridge" sound? Is H-u connected sound? Does this prove 2-edge-connectivity or 2-connectedness of every CE, or of this G beyond exactly one D0-bridge? Document A says no. Attack that. Could H still have a cut vertex other than u?

Q6. Is empty 3-core / 2-degenerate of each side a direct ordinary-deletion check under S3, without V-minimality? Does it agree with Document E S2 as still candidate, without using that S2 as a bridge-forbidding step? Is the sentence "S1 and S2 still do not themselves forbid a D0-bridge, including in F3" true under either the Document A reading or the Document E reading?

Q7. Is R from two copies of H-u plus two fresh edges, either pairing, simple, cubic, in F3, of order n-2, and connected if H-u is? Must a simple cycle that uses one fresh edge use both, of length r+s+2? If G is a V-minimal CE, is R therefore not a CE, forcing some r+s+2 = 2^k? Is that a shrinking CE construction, or further structure that does not forbid? Does the fresh-edge reading silently close contraction-scope or use a forbidden suppression? Does "the same construction can be run with one copy from each side" actually work?

Q8. Is refusing (a) and (c) honest? Are dependencies and non-uses in S12 accurate? Was any forbidden step used: contraction of an edge of G, suppression adding an edge, Lemma 2.1, Corollary 2.2, (A), T-055 S7, T-055 S8, Document E S1 or S2 as a forbidding step, unrepaired T-042 S10, T-042 S12, R-W as an F3 reduction?

Q9. S13 through S18: does ordinary deletion drop delta to at most 2 and stay in F3 on a connected cubic G? Does the 3-core process end empty? Is suppression forbidden, and also not guaranteed to preserve the CE cycle restriction? Does R-W leave F3 under delta >= 3, and is it not used as an F3 reduction? Does R-D not shrink? Does S9 not shrink a CE? Is "adding only fresh edges between disjoint whole copies of a side cannot complete a single copy to a cubic simple graph" true? Does Document A claim the list of constructions is exhaustive?

Q10. Section 0 last sentence of the forbidden-step paragraph: does it avoid claiming 2-connectedness? Does section 0 quote the T-054 / T-056 contraction clause accurately, or does it repeat the T-058 narrowing? Does S15 cite the T-054 / T-056 clause or the narrowed T-058 clause?

Q11. G2: are T059-W1, W2, W3 recorded in the new note only, not as a new proof, and is T-058 not rewritten in these documents? Are optional W4 through W8 accurate against Document C?

Q12. Boundary B1 through B5. Is any treated as a CE? Is any treated as exercising V-minimality of a CE? Is vacuity treated as a proof? Does B3 correctly show that n equiv 2 mod 4 is not forced without V-minimality? Does B4 correctly show that oddness of both sides needs cubicity?

Q13. Non-claims. Does Document A claim that a CE exists, that none exists, that every CE is 2-edge-connected, that no V-minimal CE in F3 has a D0-bridge, that Corollary 2.2 is closed, that Call 1 is CLOSED, or that contraction-scope is closed? Does it cite Document D R1 through R5 and not unrepaired T-042 S10? Does it cite T-042 S12 as closing 2-edge-connectivity? Does it transfer the F0 sentence of T-058 to F3?

Q14. Does Document A lock or invite encoding of R-W, R-D, S1 through S18, T-056 S1, T-056 S2, T-055 S7, T-055 S8, (A), (B), the 3-core constraint, the F3 reading, Lemma 2.1, or Corollary 2.2?

Q15. Give any sentence of Document A you would pass word for word as a candidate only. Otherwise null. Still candidate. Not a locked theorem.
