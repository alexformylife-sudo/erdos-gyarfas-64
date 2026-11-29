# Adversarial line-check: candidate fill-in of a compressed sentence in Ducoffe–Dumitru Theorem 2.3, and MINOR wording repairs in a reconstruction of Theorem 2.5

## Official problem and definitions

The Erdős–Gyárfás conjecture asks: does every finite graph with minimum degree at least 3 contain a cycle of length \(2^k\) for some integer \(k\ge 2\)?

A counterexample (CE) is a finite simple undirected graph \(G\) with \(\delta(G)\ge 3\) and with no simple cycle of length \(2^k\) for any integer \(k\ge 2\). A *minimal* CE, or a minimal CE *within a class*, minimises \((|V|,|E|)\) lexicographically inside the relevant class. “Cycle” means a simple cycle.

## Scope of this review

Audit only the written steps in the candidate file below, against the primary text that follows. There are two parts.

- **Part A.** A fill-in of the published Theorem 2.3 sentence that, after the conclusion \(q=2\), asserts: “\(c\) has at least two neighbors in each component. If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\). Hence, \(c\) has exactly two neighbors in each component.” The candidate starts from the already-stated conclusion \(q=2\) and does not re-prove the \(q=3\) degree-count. Treat \(q=2\) as a standing hypothesis of the fill-in, not as something proved in this file. The fill-in is not a new theorem.

- **Part B.** Wording repairs, claimed to be MINOR only, in a previously written reconstruction of the omitted proof of Theorem 2.5. The candidate asserts that it does not reopen the main reconstruction steps and does not apply Corollary 2.2 to Theorem 2.5. Comparison excerpts from the earlier reconstruction are supplied only so you can check what changed.

Keep every conclusion at the level of a candidate result: do not recommend locking Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5 as theorems, and do not recommend encoding any of them into a running computational search. A prior review of any of these texts, if one exists, is *not* included here and is not authoritative. Ignore the candidate file’s own self-assessment, residual-closure claims, citations of earlier referee verdicts, and policy language as evidence of mathematical correctness. Self-tests in the candidate are on non-CEs and cannot be used to ACCEPT a lemma.

## Primary text, transcribed from arXiv:2609.28594v1

Source: Guillaume Ducoffe and Bogdan Dumitru, "Towards a more structured search for Erdős-Gyárfás counter-examples", arXiv:2609.28594v1, 23 Sep 2026. Local copies used for this transcription: papers/dd.pdf (p. 2–3) and papers/dd.html. In the PDF, \(2^k\) is sometimes rendered as 2k by text extraction; the HTML exponents are authoritative for cycle lengths. The HTML dump sometimes repeats each math token; those duplicates are not part of the paper.

Minimality in the paper is lexicographic in \((|V|,|E|)\) inside the relevant class.

**Lemma 2.1.** In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^k+1\), for some integer \(k\ge 1\).

Proof. Let \(e\in E\) be arbitrary. If \(e\) belongs to some triangle, then the result follows for \(k=1\). Otherwise, let \(G'=G/e\) be the graph that results from the contraction of the edge \(e\) (removing loops and multiple edges). Since \(e\) does not belong to a triangle, its two end-vertices do not have common neighbors in \(G\). Therefore, the minimum degree of \(G'\) is at least three. By minimality of \(G\), \(G'\) contains a cycle of length \(2^k\), for some integer \(k\ge 2\). As this cycle does not exist in \(G\), it must contain the vertex \(v_e\) resulting from the contraction of the edge \(e\). Therefore, there is a cycle of length \(2^k+1\) in \(G\) that contains the edge \(e\). □

**Corollary 2.2.** Any minimal counter-example is 2-edge connected.

Proof. Since by Lemma 2.1 every edge is in a cycle, there can be no bridge. □

**Theorem 2.3.** If \(G\) is a minimal counter-example, and it is not biconnected, then the following must hold: (1) There is a unique cut-vertex \(c\); (2) There are exactly two connected components \(A,B\) of \(G-c\); (3) Vertex \(c\) has exactly two neighbors \(a_1,a_2\) in \(A\), each of degree three; (4) Vertex \(c\) has exactly two neighbours \(b_1,b_2\) in \(B\), each of degree three; (5) \(|A|=|B|\); (6) \(|E(A)|=|E(B)|\); (7) Both the blocks \(G[A\cup\{c\}]\), \(G[B\cup\{c\}]\) are 2-degenerate.

Proof (published). Assume the existence of a cut-vertex \(c\) (if none exists, then \(G\) is biconnected, and so we are done). Consider the connected components \(C_1,C_2,\ldots,C_q\) of \(G-c\). By minimality of \(G\), the removal of any component \(C_j\) must result in vertex \(c\) having degree strictly less than 3. Therefore, \(q\le 3\). Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2. As a result, \(q=2\) holds. Furthermore, \(c\) has at least two neighbors in each component. If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\). Hence, \(c\) has exactly two neighbors in each component. In what follows, let \(A=C_1\), \(B=C_2\). Then \(N(c)=\{a_1,a_2,b_1,b_2\}\) for some \(a_1,a_2\in A\) and \(b_1,b_2\in B\). Since \(c\) has degree four, the minimality of \(G\) also implies that all its neighbors have degree three (otherwise, we could have removed any edge between \(c\) and one of its neighbors of degree at least four). Suppose now by contradiction \(|A|<|B|\). By replacing \(B\) with a disjoint copy \(A'\) of \(A\), connecting \(c\) to \(a'_1,a'_2\), we would get a smaller counter-example than \(G\). As a result, we obtain \(|A|=|B|\). By a similar reasoning, we also obtain \(|E(A)|=|E(B)|\). Note that \(G[A\cup\{c\}]\) does not contain any cycle whose length equals a power of two. Therefore, if \(G[A\cup\{c\}]\) would contain a subgraph \(H_A\) of minimum degree at least three, then the latter would contradict the minimality of \(G\). It implies that \(G[A\cup\{c\}]\) and, by similar reasoning, \(G[B\cup\{c\}]\), are 2-degenerate. Finally, we argue that there is no other cut-vertex \(c'\neq c\). Indeed, if such a \(c'\) would exist, then, say it is in \(A\). By the same reasoning as above, there are two equal-size connected components \(A',B'\) in \(G-c'\). However, say that \(c\in B'\). Then \(B\subseteq B'\). It implies that \(|A'|\le |A\setminus\{c'\}|=|A|-1<|B|<|B'|\). A contradiction. □

**Corollary 2.4.** If a minimal counter-example has an even number of vertices, then it is biconnected.

Proof. If \(G\) is a minimal counter-example and it is not biconnected, then, by Theorem 2.3, it has a unique cut-vertex \(c\) such that \(G-c\) is made of two equal-size connected components \(A\) and \(B\). In particular, the order of \(G\) is \(n=|A|+|B|+1=2|A|+1\), which is odd. □

**Preceding paragraph of Theorem 2.5, quoted.** Note that bipartite graphs and cubic graphs are not stable under edge contractions. Therefore, our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples. However, a slightly weaker result can be derived for cubic graphs, and also for bridge-addable classes of graphs that are both hereditary and closed under disjoint unions. Recall that a class of graphs is called bridge-addable if it is stable under adding an edge between two distinct connected components. In particular, bipartite graphs are hereditary, bridge-addable, and closed under disjoint unions.

**Theorem 2.5.** Let \(G\) be any minimal cubic counter-example, or any minimal counter-example within a class of graphs \(\mathcal{F}\) that is hereditary, bridge-addable, and closed under disjoint unions. Either \(G\) is 2-edge connected, or the following must hold: (1) There is a unique bridge \(e\); (2) The two connected components \(A,B\) of \(G\setminus e\) satisfy \(|A|=|B|\), and \(|E(A)|=|E(B)|\); (3) Both subgraphs \(G[A]\) and \(G[B]\) are 2-degenerate.

**Omission, quoted.** The proof is very similar to that of Theorem 2.3, and therefore it is omitted.


## Candidate to audit

The following write-up (T-032, file `proofs/R06_THEO_T-032_dd_residuals.md`) is the candidate. Treat every written step as unproven until you have checked it.

----- BEGIN CANDIDATE FILE -----

# T-032 — candidate fill-in of the after-\(q=2\) compression in Theorem 2.3, and MINOR cleanup of the Theorem 2.5 reconstruction

**Claim level:** `CANDIDATE_RESULT` (not a locked theorem, not a `VERIFIED_LEMMA`, no self-PASS, nothing written into `verified_results`).

**Task.** Two directed residuals only.

1. `THM-2-3-AFTER-Q2-AT-LEAST-TWO`. From the Ducoffe–Dumitru primary text and the existing T-016 / T-017 write-up, write a complete, line-checkable fill-in of the after-\(q=2\) sentence “\(c\) has at least two neighbors in each component” in Theorem 2.3. This is not a new theorem. It is not transferred to cubic- or bipartite-restricted minimal counterexamples.
2. `THM25-T023-MINOR-WRITEUP`. Correct only the T-023 MINOR write-up defects in the Theorem 2.5 reconstruction: the S7 definition order; the unused S4C and S8F parentheticals; the Section 2 typo “S10C”; and the unstated conventions (isomorphism-closure of \(\mathcal{F}\); hereditary as induced-subgraph closure; \(G\setminus e\) as edge deletion; S6 vacuous in Model C). The MAJOR caveats `THM25-RECONSTRUCTION`, `THM25-SCOPE`, and `NOT-A-LOCKED-THEOREM` are left standing. Cleaning these minors does not convert the reconstruction into a locked theorem or a `VERIFIED_LEMMA`.

**Sources (primary text, not re-typed from memory).** Guillaume Ducoffe and Bogdan Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies: `papers/dd.pdf`, `papers/dd.html`. Residuals and prior wording: `proofs/R04_THEO_T-016_dd_thm23_q3.md` (SHA-256 `4b8a2a9dc5111e27cb5a3beee0bd97c5cc5e4e63afc54492202ef8adef81556c`), `reports/R04_REF_T-017_thm23_q3.md`, `proofs/R05_THEO_T-018_dd_thm25.md` (SHA-256 `046dd370258b51545f50ee3b3934eeeb8352cdaab72d08278035de436a5b40dd`), `reports/R06_REF_T-023_thm25_opus.md`. Length statements follow the HTML.

**External brain.** One required call, not a local paraphrase alone. Model `gpt-6.2-sol`, `--reasoning-effort high`, default SSE streaming, no `--no-stream`, no `--emergency`, no `claude-opus-5-5`. Wall time 84.49 s. Prompt tokens 2741, completion tokens 4162, estimated cost \$0.19389, cumulative after this call \$1.2932. Output: `brain_io/T032_gpt62sol_high_out.md` (SHA-256 `9556af1461d1c2b0b921a6f278a10d33b410ac1bb8e2b0e19e97b23d102b84dc`). Prompt files: `brain_io/T032_system.txt`, `brain_io/T032_prompt.md`. The note below is a first-pass normalisation of that output: Part A is expanded for line-checkability, including a distinction the brain recorded between \((1,1)\) and the mixed pairs; Part B keeps the T-018 main lines that T-023 already judged SOUND, applies only the required wording repairs, and restates the MAJOR caveats unchanged.

**Originals left in place.** The T-016 and T-018 files named above were not modified. Their SHA-256 values match the T-017 and T-023 reports.

**Minimality convention (as in the paper).** A counterexample (CE) is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^{k}\) for any integer \(k\ge 2\). A *minimal* CE, or a minimal CE *within a class*, minimises \((|V|,|E|)\) lexicographically inside the relevant class.

**What this file is not.** It does not upgrade Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5 to locked or refereed theorems, and it writes nothing into `verified_results`. It does not authorise encoding those statements, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into T-020, the running cubic-bipartite \(n=60\) job, or any cubic- or bipartite-restricted search. It does not stop, restart, or modify T-020, T-011, or T-012, and it does not authorise \(n=62\) or a second \(n=60\).

---

## Part A. Residual `THM-2-3-AFTER-Q2-AT-LEAST-TWO`

### A.1. The published sentence and the residual

**Theorem 2.3, quoted in substance from the HTML.** If \(G\) is a minimal CE and is not biconnected, then it has a unique cut-vertex \(c\); \(G-c\) has exactly two components \(A,B\); \(c\) has exactly two neighbours in each component, each of degree three; \(|A|=|B|\) and \(|E(A)|=|E(B)|\); and both blocks are 2-degenerate.

**The already-filled \(q=3\) jump (not reopened).** After introducing the components \(C_1,\ldots,C_q\) of \(G-c\), the proof says: “By minimality of \(G\), the removal of any component \(C_j\) must result in vertex \(c\) having degree strictly less than 3. Therefore, \(q\le 3\). Furthermore, if \(q=3\), then every edge incident to \(c\) is a bridge, thus contradicting Corollary 2.2. As a result, \(q=2\) holds.” T-016 wrote the missing degree-count; T-017 accepted that fill-in as `ACCEPT_WITH_CAVEATS` and candidately closed `THM-2-3-Q3-THIN`. The present note starts from that candidate conclusion \(q=2\). It does not redo S1–S5 of T-016.

**The residual sentence, quoted.** “Furthermore, \(c\) has at least two neighbors in each component. If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\). Hence, \(c\) has exactly two neighbors in each component.”

T-017 recorded that the lower bound “at least two” is slightly compressed: a single neighbour in one side would already be a bridge, again by Corollary 2.2. That sentence sits *after* the \(q=3\) jump and was not filled there.

### A.2. Standing hypotheses and dependences

Let \(G\) be a minimal CE in the class of all finite simple graphs, or in a class that is stable under the operations used in Section 2 of the paper (edge- and vertex-deletions, edge contractions, and 1-clique-sums). Let \(c\) be a cut-vertex of \(G\), and assume, as concluded candidately by T-016 / T-017, that \(G-c\) has exactly two components \(C_1,C_2\). Write \(d_j=|N_G(c)\cap C_j|\). As in T-016, a minimal CE is connected, so \(d_j\ge 1\) for each \(j\), and there are no edges of \(G\) between \(C_1\) and \(C_2\).

**Dependence list.**

- The candidate conclusion \(q=2\), including \(d_j\ge 1\), from T-016 / T-017 (`THM-2-3-Q3-THIN` candidately closed; not re-proved here).
- Corollary 2.2, at its present candidate level (`ACCEPT_WITH_CAVEATS`, contraction-scope), for the lower bound. Lemma 2.1 is used only through that corollary, at its present candidate status.
- Unrestricted (or Section-2-stable) lexicographic minimality, and inheritance of \(2^k\)-cycle-freeness under subgraphs, for the upper bound. This is the published \(G[C_1\cup\{c\}]\) sentence, equivalently the degree-drop remark already used for \(q\le 3\).

The appeal to Corollary 2.2 is the one indicated by T-017. This note does not replace it by a different no-bridge argument, and it does not reopen T-003 C2.

### A.3. Candidate fill-in

#### A-S1. A unique attachment to one side is a bridge

Fix \(j\in\{1,2\}\) and suppose \(d_j=1\). Let \(x\) be the unique neighbour of \(c\) in \(C_j\). Every path in \(G\) from a vertex of \(C_j\) to a vertex of \(V(G)\setminus C_j\) must use \(c\), and the unique edge of \(G\) with one end in \(C_j\) and the other end equal to \(c\) is \(cx\). Deleting \(cx\) therefore separates \(C_j\) from the rest of \(G\). So \(cx\) is a bridge.

#### A-S2. The lower bound “at least two”, by Corollary 2.2

Corollary 2.2, at its present candidate level, says that a minimal CE in a class stable under the contraction used in Lemma 2.1 is 2-edge-connected, hence has no bridge. This contradicts A-S1. The same applies to either index \(j\), so \(d_1\ge 2\) and \(d_2\ge 2\).

This is the bridge argument, not the degree-drop argument. It is the compressed step in the published sentence “\(c\) has at least two neighbors in each component.”

#### A-S3. The upper bound “at most two”, by the published \(G[C_1\cup\{c\}]\) sentence

For either \(j\), let \(H_j=G[C_j\cup\{c\}]\). This is the graph obtained by deleting the other component of \(G-c\). Every vertex of \(C_j\) has the same degree in \(H_j\) as in \(G\), because it has no neighbour in the other component, and the edges from \(C_j\) to \(c\) are retained. The degree of \(c\) in \(H_j\) is \(d_j\). The graph \(H_j\) is \(2^k\)-cycle-free, as a subgraph of the CE \(G\). If \(d_j\ge 3\), then \(\delta(H_j)\ge 3\), so \(H_j\) would be a CE of strictly smaller order (the other component is nonempty). Minimality in a class closed under this vertex-deletion therefore gives \(d_j\le 2\).

This is the degree-drop remark in the form of the published sentence “If \(c\) has at least three neighbors in say \(C_1\), then the counter-example \(G[C_1\cup\{c\}]\) would contradict the minimality of \(G\).”

#### A-S4. Conclusion, and the boundary pairs

A-S2 and A-S3 together give \(d_1=d_2=2\), which is the published conclusion “exactly two neighbors in each component.”

The four pairs compatible with \(d_j\ge 1\) and \(q=2\) are as follows.

- The pair \((1,1)\) already fails \(\delta(G)\ge 3\) at \(c\), since \(\deg(c)=2\). It is excluded before any appeal to Corollary 2.2, although it also has singleton attachments of the kind forbidden by A-S1–A-S2.
- The mixed pairs \((1,2)\) and \((2,1)\) satisfy both \(\deg_G(c)=3\ge 3\) and the two degree-drop inequalities of A-S3 (removing the 2-neighbour side leaves \(\deg(c)=1\); removing the 1-neighbour side leaves \(\deg(c)=2\)). They are not excluded by A-S3. Each is excluded by A-S1–A-S2 on its singleton side.
- The pair \((2,2)\) is the only remaining possibility. In this pair, no edge incident to \(c\) is a bridge: each side of \(c\) contributes two edges, so \(G-c'\) stays connected for any single such edge \(c'\).

Thus the lower bound that T-017 flagged as compressed is needed precisely for the mixed pairs, and that is where Corollary 2.2 is used. The upper bound is independent of Corollary 2.2.

### A.4. Boundary self-tests

These checks test the arithmetic of A-S1–A-S4 on small non-CEs (each contains a \(C_4\) inside a \(K_4\) block). Consistency of the count on a non-CE is not a proof of Theorem 2.3. Implemented with NetworkX 3.7; see `proofs/R06_THEO_T-032_selftest.py`.

**Self-test A. Mixed attachments \((d_1,d_2)=(1,2)\).** Take two disjoint copies of \(K_4\), and add a new apex \(c\) with one neighbour in the first copy and two neighbours in the second. The graph has 9 vertices, minimum degree 3, and \(q=2\). Deleting either side leaves \(c\) with degree at most 2, so the degree-drop of A-S3 holds. The unique edge from \(c\) to the first copy is a bridge, as in A-S1. The graph is not a CE, because each \(K_4\) contains a 4-cycle.

**Self-test B. The \((2,2)\) shape.** Use the same two copies of \(K_4\), now joining \(c\) to two vertices of each. The graph has 9 vertices, \(\deg(c)=4\), and \(q=2\). Deleting either side leaves \(\deg(c)=2\). No edge incident to \(c\) is a bridge: each such edge lies in a triangle through the other neighbour of \(c\) on the same side, and the graph is 2-edge-connected. This is the configuration Theorem 2.3 claims after the present sentence. The graph still has 4-cycles and is not a CE.

**Self-test C. The pair \((1,1)\) is already excluded by minimum degree.** The same construction with one attachment to each \(K_4\) yields \(\deg(c)=2\), so the graph is not a CE and is not an instance of the standing hypotheses.

### A.5. Candidate assessment, not a self-PASS

On this reading, A-S1–A-S4 fill the compressed after-\(q=2\) sentence. The lower bound is the bridge-plus-Corollary-2.2 path indicated by T-017; the upper bound is the published \(G[C_1\cup\{c\}]\) minimality, equivalently the degree-drop already in the paper. There is no residual hole *inside* this dichotomy: under \(q=2\) and the standing hypotheses, the only surviving attachment pattern is \((2,2)\). Whether the residual is actually closed is for REFEREE to decide. This file remains a `CANDIDATE_RESULT`. It does not write `VERIFIED_LEMMA`, does not self-certify `PASS`, and does not ask that Theorem 2.3 be locked or entered into `verified_results`.

**Residual issues that this note does *not* claim to close.**

- **Scope.** The lower bound, *as written*, uses Corollary 2.2, hence Lemma 2.1, hence a class stable under the contraction of an edge. The authors already warn that bipartite graphs and cubic graphs are not stable under edge contractions, so the results of Section 2 do not automatically apply to minimal bipartite CEs or minimal cubic CEs. This fill-in is only as strong as Corollary 2.2 at its present candidate level, and it is not transferred to those restricted models. The upper bound of A-S3 uses only vertex-deletion minimality, but the “exactly two” conclusion needs both halves.
- **The rest of Theorem 2.3.** Equal order, equal size, uniqueness of the cut-vertex, cubic neighbours, and 2-degeneracy of the blocks are already in the preprint and are not re-argued here. The \(q=3\) degree-count is not revisited.
- **Corollary 2.2.** Remains `ACCEPT_WITH_CAVEATS`, not locked. If that corollary were later rejected, A-S2 would fail for the mixed pairs, and this residual would reopen.

---

## Part B. Residual `THM25-T023-MINOR-WRITEUP`

### B.1. Repair log

T-018 remains in place as the original reconstruction. T-019 and T-023 both accepted it as `ACCEPT_WITH_CAVEATS`; the residual `DUCOFFE-THM-2-5-OMITTED` is candidately closed. The edits below correct only the T-023 MINOR defects. They do not reopen S1–S9, do not apply Corollary 2.2 to Theorem 2.5, and do not swap S8C with S8F. Where T-023 already judged a main line SOUND, that main line is kept and only the defective wording is changed.

| T-023 item | action |
|---|---|
| S7 definition order | Rewritten in the order T-023 required: define \(C\) as the component of \(G\setminus f\) not containing \(u\), then deduce \(C\subseteq A\setminus\{u\}\) |
| S4C unused parenthetical | Deleted. The stub-joining construction itself is unchanged |
| S8F unused “pitfall” parenthetical | Deleted. The main 2-core line is kept. Adding edges cannot create a \(2^k\)-cycle in a subgraph of a \(2^k\)-cycle-free graph, so that parenthetical was misleading as well as unused |
| Section 2 typo “S10C” | Corrected to S8C |
| Unstated conventions, and S6 in Model C | Stated below. T-018 §1 already defined \(G\setminus e\) as edge deletion; T-018 §3 already used “hereditary” as induced-subgraph closure. The genuinely missing items were isomorphism-closure of \(\mathcal{F}\) and the observation that S6 is vacuous in Model C |

### B.2. Conventions (repaired checklist)

The two models and the standing notation of T-018 are retained. The following conventions are recorded explicitly, as T-023 asked.

- In Model F, the class \(\mathcal{F}\) is closed under isomorphism, so a disjoint copy of \(G[A]\) lies in \(\mathcal{F}\) whenever \(G[A]\) does. This is the standard convention used implicitly in S4F; it was not written in T-018.
- “Hereditary” is used as closure under induced subgraphs. The 2-core of a graph, obtained by iteratively deleting vertices of degree at most 2, is an induced subgraph, so the same steps apply if the authors meant the stronger convention “closed under all subgraphs.” (Already in T-018 §3; restated here.)
- \(G\setminus e\) means edge deletion with the vertex set retained. If \(e\) is a bridge of a connected graph, \(G\setminus e\) has exactly two components. \(E(A)\) means the edge-set of the induced subgraph \(G[A]\). (Already in T-018 §1; restated here.)
- S6 is vacuous in Model C: this is new relative to T-018, and is written into the repaired S6 below.

### B.3. Repaired wording

The following paragraphs replace only the named passages of T-018. The rest of that note is unchanged in substance and is not copied here.

**Section 2 cross-reference, repaired.** The 2-degeneracy of a cubic side is not argued by producing a smaller cubic CE; it uses the degree cap 3 together with connectedness of the side (S8C below). Those two 2-degeneracy arguments must not be swapped.

**S4C, repaired (unused parenthetical deleted).** Let \(A'\) and \(u'\) be as in S4F, and let \(G^{\star}\) again be obtained by adding the edge \(uu'\) to the disjoint union of \(G[A]\) and \(G[A']\). This graph is 3-regular: \(\deg_{G^{\star}}(u)=3\), and every other vertex already had degree 3 in its side. It is \(2^k\)-cycle-free by the same unique-bridge reason as in S4F. Thus \(G^{\star}\) is a cubic CE of order \(2|A|\) and size \(2|E(A)|+1\).

**S6, repaired (Model C vacuity noted).** Now \(|A|=|B|\), so \(G^{\star}\) has the same order as \(G\). If \(|E(A)|<|E(B)|\), then \(G^{\star}\) has size \(2|E(A)|+1<|E(A)|+|E(B)|+1=|E(G)|\), contradicting minimality of size at this order. Likewise \(|E(B)|\) cannot be strictly smaller than \(|E(A)|\). Therefore \(|E(A)|=|E(B)|\), again for every bridge.

The comparison is valid in both models, but it is vacuous in Model C. In a cubic graph, the handshaking lemma on the side \(G[A]\) gives
\[
2|E(A)|=\deg_{G[A]}(u)+\sum_{w\in A\setminus\{u\}}\deg_{G[A]}(w)=2+3(|A|-1)=3|A|-1,
\]
and likewise \(2|E(B)|=3|B|-1\). Thus equal order already implies equal size, and the size comparison does not add a constraint in Model C.

**S7, repaired (definition order).** Suppose \(f\neq e\) is a second bridge of \(G\). The edge \(f\) cannot meet both \(A\) and \(B\), because the only such edge is \(e\). After exchanging the sides if necessary, \(f\) lies in \(G[A]\). The graph \(G\setminus f\) has two components. One of them contains \(u\) and, via the edge \(e\) and the connected graph \(G[B]\), all of \(B\). Let \(C\) be the other component. Then \(C\subseteq A\setminus\{u\}\), so \(|C|<|A|\). The two sides of the bridge \(f\) are \(C\) and \(V(G)\setminus C\), and S5 applied to \(f\) gives them equal order, hence \(|C|=|V(G)|/2\). S5 applied to \(e\) gives \(|A|=|V(G)|/2\). This contradicts \(|C|<|A|\). Therefore \(e\) is the unique bridge of \(G\).

(This is the analogue of the cut-vertex uniqueness argument in Theorem 2.3, which likewise compares a second cut to the already-established equal order. It does not use Corollary 2.2, and it does not forbid the existence of this one bridge.)

**S7 hand check (two bridges, not a proof).** If \(G\setminus\{e,f\}\) has a nonempty middle block \(M\), with terminal blocks \(L\) and \(R\), then equal sides at both bridges would require \(|L|=|M|+|R|\) and \(|R|=|L|+|M|\), hence \(M=\emptyset\), contrary to the setup. This is consistent with S7 and does not replace it.

**S8F, repaired (misleading parenthetical deleted).** It is enough to treat \(G[A]\). If \(G[A]\) is not 2-degenerate, then iteratively deleting vertices of degree at most 2 leaves a nonempty 2-core \(H\), which is an induced subgraph of \(G[A]\) (hence of \(G\)) with \(\delta(H)\ge 3\). The graph \(H\) is \(2^k\)-cycle-free, and \(|V(H)|\le |A|<|V(G)|\) because \(B\) is nonempty. By hereditariness, \(H\in\mathcal{F}\). Thus \(H\) is a smaller CE in \(\mathcal{F}\), a contradiction. Therefore \(G[A]\), and likewise \(G[B]\), is 2-degenerate.

### B.4. MAJOR caveats, unchanged

These three T-023 MAJOR issues are not repaired by the wording changes above, and they are not claimed to be closable by any further rewrite of this reconstruction.

- **`THM25-RECONSTRUCTION`.** The authors did not write these steps. A similarity to Theorem 2.3 was used as a guide to the copying, equal-order, equal-size, uniqueness, and degeneracy *shape*, not as a licence to copy the appeal to Corollary 2.2. Keep the statement at `CANDIDATE_RESULT`. Do not lock it or write it into `verified_results`.
- **`THM25-SCOPE`.** Do not encode Theorem 2.5, Lemma 2.1, Corollary 2.2, Theorem 2.3, a strict \(>2/3\) bound, the T-003 C4 equality case, or Ducoffe–Dumitru (C2)/(C3) into T-020, the running cubic-bipartite \(n=60\) job, or any currently running search. Do not start a second \(n=60\). In Model C, published conclusion (3) is formal for any cubic graph with a bridge, so hard-wiring that clause is pointless; equal order, equal size, and uniqueness would still need a later, separate ORCH encoding decision. This note does not open that decision, and it does not alter T-020, T-011, or T-012.
- **`NOT-A-LOCKED-THEOREM`.** Cleaning these MINOR wording defects does not turn the reconstruction into a locked theorem or a `VERIFIED_LEMMA`. Theorem 2.5 remains a preprint candidate reconstruction at `CANDIDATE_RESULT`, with the same overall status `ACCEPT_WITH_CAVEATS` recorded by T-019 and T-023, pending any later REFEREE view of *this* wording pass. This file does not self-PASS that later view.

### B.5. Boundary checks for the repaired wording

These are arithmetic checks on non-CEs, not a lemma PASS. See `proofs/R06_THEO_T-032_selftest.py`.

- **Handshaking in Model C.** In a cubic graph with a bridge, each side \(A\) satisfies \(2|E(A)|=3|A|-1\). The right-hand side is even only when \(|A|\) is odd, which is consistent with \(G\) having even order. Once \(|A|\) is given, \(|E(A)|\) is determined, so equal order implies equal size and S6 adds no constraint in Model C.
- **Two-bridge middle block.** The system \(|L|=|M|+|R|\), \(|R|=|L|+|M|\) forces \(M=\emptyset\), as in the S7 hand check.

---

## Encoding guidance (Track A)

Prepare nothing from this note for T-020, the running cubic-bipartite \(n=60\) job, or any currently running cubic- or bipartite-restricted encoding. Do not hard-wire Lemma 2.1, Corollary 2.2, Theorem 2.3, or Theorem 2.5 into those searches. Do not stop, restart, or modify T-020, T-011, or T-012, and do not authorise \(n=62\) or a second \(n=60\). A later encoding decision, if any, is for ORCH and is not opened here.

---

## Next for ORCH / REFEREE

Please line-check Part A, especially A-S1–A-S4, against the same PDF/HTML, as a fill-in of `THM-2-3-AFTER-Q2-AT-LEAST-TWO`. Please also line-check the Part B wording repairs against the T-023 MINOR list, and confirm that the three MAJOR caveats were left standing. The question is whether the residuals are written completely and correctly as *candidates*, not whether the 2026 preprint becomes a locked theorem. No self-PASS. No external-brain call is required of REFEREE by this note; any later opus review is an ORCH decision.



----- END CANDIDATE FILE -----

## Comparison excerpts from the earlier Theorem 2.5 reconstruction (T-018)

These excerpts are the pre-repair wording of the passages that Part B claims to edit. They are supplied only for comparison. They are not a prior verdict, and they are not themselves on trial except insofar as you must check whether the claimed repairs were actually made and whether the main mathematical lines were preserved.


===== T-018 lines 29-40 =====
## 2. Why the Theorem 2.3 no-bridge path cannot be copied

Theorem 2.3 rules out a three-block cut-vertex, and ultimately forbids bridges in that setting, by appealing to Corollary 2.2, which itself rests on the contraction argument of Lemma 2.1. That path is unavailable here, for two independent reasons, both already flagged by the authors.

- Lemma 2.1 contracts an edge. The authors have just stated that cubic graphs and bipartite graphs are not stable under edge contraction, so Lemma 2.1 and Corollary 2.2 do not automatically apply to a CE that is merely minimal *within* the cubic class, or merely minimal within a class such as the bipartite graphs.
- The conclusion of Theorem 2.5 *allows* a unique bridge. An argument whose end-point is “there is no bridge” cannot be copied as a whole.

The replacements are as follows. **In the class \(\mathcal{F}\):** hereditariness supplies induced subgraphs (used for the 2-core and for the two sides of a bridge); closure under disjoint unions, together with bridge-addability, supplies the copying graph obtained by placing two copies of the smaller side side-by-side and adding a new bridge. **In the cubic class:** the class is not hereditary and not bridge-addable (adding a bridge would raise two degrees to 4). The replacement is a stub-joining copy: each side of a bridge in a cubic graph is 3-regular except for one vertex of degree 2, and joining two copies of that side at the degree-2 vertices is again cubic. The 2-degeneracy of a cubic side is not argued by producing a smaller cubic CE; it uses the degree cap 3 together with connectedness of the side (S10C below). Those two 2-degeneracy arguments must not be swapped.

“Minimal cubic counter-example” is read, in parallel with “minimal counter-example within a class \(\mathcal{F}\)”, as a CE that is lex-minimal among *cubic* CEs, not as a general-graph minimal CE that happens to be cubic. (A general-graph minimal CE, if Lemma 2.1 / Corollary 2.2 applied to it, would have no bridge at all, and the alternative in Theorem 2.5 would be vacuous.)

---

===== T-018 lines 83-112 =====
### S4C. Copying construction in Model C (reconstruction; replaces contraction and bridge-addability)

Let \(A'\) and \(u'\) be as above, and let \(G^{\star}\) again be obtained by adding the edge \(uu'\) to the disjoint union of \(G[A]\) and \(G[A']\). This graph is 3-regular: \(\deg_{G^{\star}}(u)=3\), and every other vertex already had degree 3 in its side. It is \(2^{k}\)-cycle-free by the same unique-bridge reason as in S4F. Thus \(G^{\star}\) is a cubic CE of order \(2|A|\) and size \(2|E(A)|+1\). (This construction does not require \(\mathcal{F}\)-axioms, and it does not stay inside a merely bridge-addable class that is not cubic: the input sides are not 3-regular, but the output is.)

### S5. Equal order (reconstruction, both models; analogue of the copying step in Theorem 2.3)

The construction of S4F or S4C, according to the model, applies to the bridge \(e\) and also, with the roles of \(A\) and \(B\) exchanged, to the other side. If \(|A|<|B|\), then \(G^{\star}\) is a CE in the same model of order \(2|A|<|A|+|B|=|V(G)|\), contradicting minimality. Likewise \(|B|\) cannot be strictly smaller than \(|A|\). Therefore \(|A|=|B|\). This holds for *every* bridge of \(G\), because \(e\) was arbitrary.

### S6. Equal size (reconstruction, both models; analogue of the equal-size sentence in Theorem 2.3)

Now \(|A|=|B|\), so \(G^{\star}\) has the same order as \(G\). If \(|E(A)|<|E(B)|\), then \(G^{\star}\) has size \(2|E(A)|+1<|E(A)|+|E(B)|+1=|E(G)|\), contradicting minimality of size at this order. Likewise \(|E(B)|\) cannot be strictly smaller than \(|E(A)|\). Therefore \(|E(A)|=|E(B)|\), again for every bridge.

### S7. Uniqueness of the bridge (reconstruction, both models; analogue of uniqueness of the cut-vertex in Theorem 2.3)

Suppose \(f\neq e\) is a second bridge of \(G\). The edge \(f\) cannot meet both \(A\) and \(B\), because the only such edge is \(e\). Say \(f\) lies in \(G[A]\). Let \(C\) be the component of \(G\setminus f\) that is contained in \(A\). Then \(C\) is a proper subset of \(A\): the endpoint \(u\) of \(e\) still has a path, in \(G\setminus f\), into \(B\), so \(u\notin C\) and \(B\subset V(G)\setminus C\). In particular \(|C|<|A|\). The two sides of the bridge \(f\) are \(C\) and \(V(G)\setminus C\), and by S5 they have equal order, so \(|C|=|V(G)|-|C|\), hence \(|C|=|A|\) because \(|V(G)|=2|A|\) by S5 applied to \(e\). This contradicts \(|C|<|A|\). Therefore \(e\) is the unique bridge of \(G\).

(This is the analogue of the cut-vertex uniqueness argument in Theorem 2.3, which likewise compares a second cut to the already-established equal order. It does not use Corollary 2.2, and it does not forbid the existence of this one bridge.)

### S8F. 2-degeneracy of both sides, Model F (reconstruction; analogue of the 2-degeneracy step in Theorem 2.3)

It is enough to treat \(G[A]\). If \(G[A]\) is not 2-degenerate, then iteratively deleting vertices of degree at most 2 leaves a nonempty 2-core \(H\), which is an induced subgraph of \(G[A]\) (hence of \(G\)) with \(\delta(H)\ge 3\). The graph \(H\) is \(2^{k}\)-cycle-free, and \(|V(H)|\le |A|<|V(G)|\) because \(B\) is nonempty. By hereditariness, \(H\in\mathcal{F}\). Thus \(H\) is a smaller CE in \(\mathcal{F}\), a contradiction. Therefore \(G[A]\), and likewise \(G[B]\), is 2-degenerate.

(The same conclusion holds if one starts from an arbitrary, not necessarily induced, subgraph of \(G[A]\) with minimum degree at least 3, and then passes to the induced subgraph on the same vertex set only after noting that one should not add edges: the 2-core route avoids that pitfall and stays inside \(\mathcal{F}\) under the induced reading of “hereditary.”)

### S8C. 2-degeneracy of both sides, Model C (reconstruction; *not* the Theorem 2.3 / Model F argument)

The Model F argument is not available: a 2-core of \(G[A]\) with minimum degree at least 3 need not be cubic, so it is not a smaller *cubic* CE. The replacement uses 3-regularity.

The graph \(G[A]\) is connected, \(\deg_{G[A]}(u)=2\), and \(\deg_{G[A]}(w)=3\) for all \(w\in A\setminus\{u\}\). Suppose \(H\) is a nonempty subgraph of \(G[A]\) with \(\delta(H)\ge 3\). No vertex of \(H\) can be \(u\), because \(\deg_{G[A]}(u)=2\). Every vertex \(w\) of \(H\) therefore has \(\deg_{G[A]}(w)=3\le\deg_{H}(w)\le\deg_{G[A]}(w)\), so \(\deg_{H}(w)=3\), and every edge of \(G[A]\) incident to \(w\) is an edge of \(H\). Consequently \(G[A]\) has no edge from \(V(H)\) to \(A\setminus V(H)\). But \(A\setminus V(H)\) is nonempty (it contains \(u\)) and \(G[A]\) is connected, a contradiction. Therefore no such subgraph \(H\) exists, and \(G[A]\) is 2-degenerate. The same holds for \(G[B]\).



## Questions you must answer

### Part A (A-S1 through A-S4)

1. Is the fill-in of “\(c\) has at least two neighbors in each component” complete and sound as a *candidate*, under the standing hypotheses \(q=2\), \(d_j\ge 1\), and unrestricted (or Section-2-stable) lexicographic minimality?

2. Does A-S1 correctly show that a unique attachment to one side is a bridge?

3. Is the lower bound via that bridge together with Corollary 2.2 correctly used to exclude the mixed pairs \((d_1,d_2)=(1,2)\) and \((2,1)\)? Does the pair \((1,1)\) already fail \(\delta\ge 3\) at \(c\), independently of Corollary 2.2?

4. Is the upper bound \(d_j\le 2\) exactly the published minimality of \(G[C_j\cup\{c\}]\), and do the two bounds together yield only \((d_1,d_2)=(2,2)\)?

5. Confirm the dependence and scope: Corollary 2.2 rests on the contraction argument of Lemma 2.1, which requires a class stable under that contraction. The primary text already warns that cubic graphs and bipartite graphs are not stable under edge contractions. Does the candidate incorrectly transfer the fill-in to cubic- or bipartite-restricted minimal CEs? If the lower bound depends on Corollary 2.2, the fill-in can be no stronger than that corollary.

### Part B (MINOR wording repairs only)

Check each of the following claimed repairs against the T-018 excerpts and the repaired wording in the candidate. For each item, say whether the repair is complete and correct, and whether the main mathematical line is preserved.

- S7 definition order: \(C\) should be defined as the component of \(G\setminus f\) that does not contain \(u\), and only then should one deduce \(C\subseteq A\setminus\{u\}\).
- The unused S4C parenthetical about a “merely bridge-addable class that is not cubic” should be deleted; the stub-joining construction itself should be unchanged.
- The unused S8F “pitfall” parenthetical should be deleted; the main 2-core line should be kept. (Adding edges cannot create a \(2^k\)-cycle in a subgraph of a \(2^k\)-cycle-free graph.)
- The Section 2 typo “S10C” should be corrected to S8C.
- The following conventions should be stated: isomorphism-closure of \(\mathcal{F}\); “hereditary” as induced-subgraph closure; \(G\setminus e\) as edge deletion; and that S6 is vacuous in the cubic model by the handshaking lemma.

A clean MINOR write-up does not, by itself, convert the Theorem 2.5 reconstruction into a locked theorem or close any MAJOR caveat.

### The three MAJOR caveats

State explicitly, for each of the following, whether the candidate left it standing, and whether it is closable by wording polish alone.

- **THM25-RECONSTRUCTION.** The authors did not write the reconstructed steps. Similarity to Theorem 2.3 is not a licence to treat the reconstruction as a published proof.
- **THM25-SCOPE.** The statement must not be encoded into a cubic- or bipartite-restricted computational search without a separate encoding decision. Lemma 2.1 and Corollary 2.2 do not automatically apply in those classes.
- **NOT-A-LOCKED-THEOREM.** Cleaning MINOR wording defects does not turn the reconstruction into a locked theorem.

## Required output format

Write a structured audit with these sections:

- verdict: ACCEPT | ACCEPT_WITH_CAVEATS | REJECT | GAP
- part_A_verdict: ACCEPT | ACCEPT_WITH_CAVEATS | REJECT | GAP, and residual_status for the after-\(q=2\) fill-in: CANDIDATELY_CLOSED | STILL_OPEN | REPLACED_BY_NEW_BLOCKING_ISSUE
- part_B_verdict: ACCEPT | ACCEPT_WITH_CAVEATS | REJECT | GAP, with a yes/no on each claimed MINOR repair
- major_caveats: for each of THM25-RECONSTRUCTION, THM25-SCOPE, and NOT-A-LOCKED-THEOREM, one of LEFT_STANDING | INCORRECTLY_CLOSED | MISSING, and whether it is closable by wording polish
- step_by_step_audit: a list of {step_id, status: SOUND | GAP | FALSE, critique}, covering at least A-S1, A-S2, A-S3, A-S4, and the repaired S4C, S6, S7, S8F, and Section 2 typo
- corollary_2_2_used: where Corollary 2.2 or Lemma 2.1 is used, and whether that use is within the contraction-stable class of Theorem 2.3
- blocking_issues: each with severity FATAL | MAJOR | MINOR, exact location, counterexample_or_gap, required_fix
- adversarial_tests: constructions or boundary cases you actually used, including any that fail or only give consistency on non-CEs
- approved_statement_wording: only if the Part A or overall verdict is ACCEPT or ACCEPT_WITH_CAVEATS; a precise non-overclaiming wording for the after-\(q=2\) fill-in, explicitly labelled as a candidate and not a locked theorem

Do not write a supportive summary in place of the audit.
