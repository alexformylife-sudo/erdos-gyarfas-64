# Independent line-check of Carr (2026) and Ducoffe–Dumitru (2026)
## T-009 — claim level: `CANDIDATE_RESULT` (not a locked theorem, no self-PASS)

**Task.** Independently line-check, from the primary arXiv texts, the 4/7 bound, the >2/3 bound, and the 1-clique-sum / contraction–deletion lemmas. Verdicts are only `ACCEPT`, `REJECT`, or `GAP`. An `ACCEPT` means: on this reading, the published argument supports the claim. It does **not** promote a 2026 preprint to a locked or refereed theorem, and it is not a `VERIFIED_LEMMA`.

**Sources used (downloaded 2026-11-28, not re-typed from memory).**

- Avery Carr, *Every Minimal Counterexample to the Erdős–Gyárfás Conjecture is Predominantly Cubic*, [arXiv:2605.22844v1](https://arxiv.org/abs/2605.22844), 13 May 2026. Local copies: `papers/carr.pdf`, `papers/carr.html`. Four pages; the whole note was read.
- Guillaume Ducoffe and Bogdan Dumitru, *Towards a more structured search for Erdős-Gyárfás counter-examples*, [arXiv:2609.28594v1](https://arxiv.org/abs/2609.28594), 23 Sep 2026. Local copies: `papers/dd.pdf`, `papers/dd.html`. Sections 1–3 and 5.2 were line-checked; the SAT searches in Section 5 were not reproduced and are not accepted as locked bounds.

**Minimality convention (both papers).** A counterexample (CE) is a finite simple undirected graph with \(\delta\ge 3\) and no simple cycle of length \(2^k\), \(k\ge 2\). A *minimal* CE minimises \((|V|,|E|)\) lexicographically: first order, then size. This is the same model as “E-minimal” in the T-003-RETRY draft (minimum order, then minimum size). Throughout, \(L=V_3=\{v:d(v)=3\}\), \(H=V_{\ge 4}=\{v:d(v)\ge 4\}\), \(\ell=|L|\), \(h=|H|\), \(n=\ell+h\).

**What this file is not.** It does not regenerate T-003-RETRY C1–C4. It does not use the withdrawn 2026 full-proof claims. It does not treat the computational frontiers (general \(n\le 40\), bipartite \(n\le 66\), cubic \(n\le 48\)) as theorems. No external-brain call was made; the budget was reserved and was not needed for these short arguments.

**Typesetting note.** In the Ducoffe–Dumitru PDF, `pdftotext` often renders \(2^k\) as `2k`. Verdicts below follow the arXiv HTML, where Lemma 2.1 is explicitly “a cycle of length \(2^{k}+1\)”.

---

## 1. Carr, arXiv:2605.22844v1

Carr’s standing definition (p. 1): a minimal CE is chosen “with minimum possible order and, subject to that, minimum possible size.”

### Carr-L0.1. Every proper subgraph has \(\delta\le 2\)

- **Quote (Lemma 0.1).** “Let \(G\) be a minimal counterexample to the Erdős–Gyárfás conjecture. Then \(\delta(H)\le 2\) for every proper subgraph \(H\subsetneq G\).”
- **Argument.** If a proper subgraph \(H\) had \(\delta(H)\ge 3\), then either \(H\) is itself a CE of strictly smaller lex-order (a proper subgraph has fewer vertices or fewer edges), or \(H\) contains a \(2^k\)-cycle, which would already lie in \(G\).
- **Verdict: ACCEPT.** The argument is complete for the stated minimality model. It applies to all proper subgraphs, not only induced or spanning ones.

### Carr-C0.1(1). Every vertex is adjacent to a degree-3 vertex

- **Quote (Corollary 0.1(1)).** “Every vertex of \(G\) is adjacent to a vertex of degree exactly 3.”
- **Argument.** \(G-v\) is a proper subgraph, so \(\delta(G-v)\le 2\) by Lemma 0.1. Vertices not adjacent to \(v\) keep degree at least 3. Hence some neighbour of \(v\) had degree exactly 3 in \(G\).
- **Verdict: ACCEPT.** The formal statement and the proof give *total* domination by \(V_3\): the argument does not except vertices already in \(V_3\). In particular every cubic vertex has a cubic neighbour, so \(|V_3|\ge 2\) and \(G[V_3]\) has minimum degree at least 1.
- **Wording caveat (not a proof error).** The paragraph before the corollary says that “the cubic vertices form a dominating set.” Ordinary domination is weaker than the statement actually proved. This informal weakening is not used as a hypothesis later, but it matters for the 4/7 count (see Carr-T0.1).

### Carr-C0.1(2). \(V_{\ge 4}\) is independent

- **Quote (Corollary 0.1(2)).** “The set of vertices of degree at least 4 forms an independent set.”
- **Argument.** If \(uv\) joins two vertices of degree at least 4, then \(\delta(G-uv)\ge 3\), contradicting Lemma 0.1.
- **Verdict: ACCEPT.** This recovers Markström, *Congr. Numer.* 171 (2004), §4, as Carr states. Corollary 0.2 (every regular minimal CE is cubic) follows immediately and is also **ACCEPT**.

### Carr-T0.1. The 4/7 bound

- **Quote (Theorem 0.1).** “Then at least \(4/7\) of the vertices of \(G\) have degree exactly 3.”
- **Argument.** By Corollary 0.1(2), every edge at a vertex of \(V_{\ge 4}\) meets \(V_3\), so \(e(V_3,V_{\ge 4})\ge 4|V_{\ge 4}|\). Each vertex of \(V_3\) has degree 3, so \(e(V_3,V_{\ge 4})\le 3|V_3|\). Hence \(4|V_{\ge 4}|\le 3|V_3|\), and \(|V|=|V_3|+|V_{\ge 4}|\le (7/4)|V_3|\), i.e. \(|V_3|\ge(4/7)|V|\).
- **Verdict: ACCEPT**, as a correct weaker bound. The algebra is right, and it uses only independence of \(V_{\ge 4}\).
- **Sharpness note (not a REJECT).** Carr’s own Corollary 0.1(1) gives the stronger cut estimate \(e(V_3,V_{\ge 4})\le 2|V_3|\), because each cubic vertex spends at least one edge inside \(V_3\). That is exactly the counting later written as Ducoffe–Dumitru Proposition 3.4, and it yields \(|V_3|\ge 2n/3\). Theorem 0.1 does not use this, so 4/7 is valid but not sharp relative to Carr’s own corollary. The 4/7 statement itself is not wrong.

### Carr background (not a target lemma)

The introduction lists the conjecture as “verified for restricted graph classes, including planar graphs, cubic claw-free graphs, …” Ordinary planar graphs of minimum degree 3 are not a settled case in the literature registry; the classical planar theorems are for *claw-free planar* graphs and for *3-connected cubic planar* graphs. This is a background inaccuracy and does not affect Lemmas 0.1–Theorem 0.1.

---

## 2. Ducoffe–Dumitru, arXiv:2609.28594v1

Their minimal CE is the same lex-order (p. 1). They also discuss minimal CEs *within a class* \(\mathcal{F}\). Several proofs use edge contraction; the authors correctly warn that those results need \(\mathcal{F}\) to be stable under the operations used, and therefore do **not** automatically transfer to minimal CEs *inside* the cubic class or the bipartite class.

### DD-L2.1. Every edge lies in a cycle of length \(2^k+1\)

- **Quote (Lemma 2.1, HTML).** “In a minimal counter-example \(G=(V,E)\), every edge is contained in a cycle of length \(2^{k}+1\), for some integer \(k\ge 1\).”
- **Argument.** If \(e\) lies in a triangle, take \(k=1\). Otherwise the ends of \(e\) have no common neighbour, so the contracted simple graph \(G/e\) still has minimum degree at least 3 and has fewer vertices. By minimality it has a \(2^k\)-cycle, \(k\ge 2\). That cycle cannot already exist in \(G\), so it uses the contracted vertex, and expanding it recovers a cycle of length \(2^k+1\) through \(e\).
- **Verdict: ACCEPT**, for a minimal CE in the class of all simple graphs (or any class closed under this contraction). The length is \(2^k+1\), not an arbitrary odd number.

### DD-C2.2. Every minimal CE is 2-edge-connected

- **Quote (Corollary 2.2).** “Any minimal counter-example is 2-edge connected.”
- **Argument.** Every edge lies in a cycle, so there is no bridge.
- **Verdict: ACCEPT**, as a corollary of Lemma 2.1 (any cycle, not just odd length, would suffice).

### DD-T2.3. The 1-clique-sum structure (and refinements)

- **Quote (Theorem 2.3).** If a minimal CE \(G\) is not biconnected, then: (1) unique cut-vertex \(c\); (2) \(G-c\) has exactly two components \(A,B\); (3)–(4) \(c\) has exactly two neighbours in \(A\) and two in \(B\), all four of degree 3; (5) \(|A|=|B|\); (6) \(|E(A)|=|E(B)|\); (7) both blocks \(G[A\cup\{c\}]\) and \(G[B\cup\{c\}]\) are 2-degenerate.
- **Abstract form.** “it is either biconnected or the 1-clique-sum of two biconnected graphs.” This is implied by (1)–(4); (5)–(7) are stronger.
- **S-check of the proof.**
  - \(G\) is connected: a component of a disconnected CE would be a smaller CE. (Used implicitly; standard.)
  - For any cut-vertex \(c\) and any component \(C_j\) of \(G-c\), the graph \(G-V(C_j)\) is a proper subgraph whose only possible degree drop is at \(c\). Minimality forces \(d(c)\) outside \(C_j\) to be at most 2, hence \(q\le 3\). If \(q=3\), then \(c\) has exactly one neighbour in each component, so every edge at \(c\) is a bridge, contradicting Corollary 2.2. Thus \(q=2\).
  - A single neighbour in one component would likewise be a bridge, so \(c\) has at least two neighbours on each side. Three or more neighbours in \(C_1\) would make \(G[C_1\cup\{c\}]\) a smaller CE. Hence exactly two neighbours on each side and \(d(c)=4\). (The “at least two” step is slightly implicit after the \(q=2\) sentence, but it is the same no-bridge fact.)
  - If a neighbour of \(c\) had degree at least 4, deleting that edge would keep minimum degree at least 3, contradicting size-minimality. So the four neighbours are cubic.
  - If \(|A|<|B|\), replace \(B\) by a disjoint copy of \(A\) attached to \(c\) at the two copied neighbours. Simple cycles cannot use both sides without repeating \(c\), so the new graph is a smaller-order CE. Thus \(|A|=|B|\). The same copying at equal order forces \(|E(A)|=|E(B)|\).
  - \(G[A\cup\{c\}]\) has no \(2^k\)-cycle; a subgraph of it with minimum degree at least 3 would be a smaller CE. So both blocks are 2-degenerate (equivalently: they have no subgraph of minimum degree at least 3).
  - Uniqueness of \(c\): if \(c'\in A\) were another cut-vertex, the same analysis would give two equal-order components of \(G-c'\). The component containing \(c\) would contain all of \(B\cup\{c\}\), hence would be strictly larger than \(A\), and the other component would sit in \(A\setminus\{c'\}\) and would be strictly smaller, a contradiction.
  - The two blocks are 2-connected: \(A\) is connected, \(c\) is not a cut-vertex of \(G[A\cup\{c\}]\), and no other cut-vertex of \(G\) exists, so none exists in the block either.
- **Verdict: ACCEPT**, including the equal-order, equal-size, attachment-degree, cubic-neighbour, uniqueness, and 2-degeneracy refinements. These are already in the preprint; they are not new to the T-003-RETRY draft.
- **Scope caveat.** The proof uses Corollary 2.2, hence Lemma 2.1, hence contraction. The authors state (p. 3) that the results of this section do not apply automatically to minimal CEs *within* the cubic or bipartite classes.

### DD-C2.4. Even order implies biconnected

- **Quote (Corollary 2.4).** “If a minimal counter-example has an even number of vertices, then it is biconnected.”
- **Argument.** In the cut-vertex case, \(n=2|A|+1\) is odd.
- **Verdict: ACCEPT**, as a corollary of Theorem 2.3, with the same scope caveat.

### DD-T2.5. A weaker bridge statement for cubic / bridge-addable classes

- **Quote (Theorem 2.5).** For a minimal cubic CE, or a minimal CE in a hereditary, bridge-addable class closed under disjoint unions: either the graph is 2-edge-connected, or it has a unique bridge whose two sides have equal order and equal size and are 2-degenerate.
- **Verdict: GAP.** The proof is omitted (“very similar to that of Theorem 2.3, and therefore it is omitted”). It is not accepted on this pass. Track A must not hard-wire Theorem 2.5 until a written proof is line-checked.

### DD-L3.2. Deletion reductions (R1, R2, and total domination on \(L\))

- **Quote (Lemma 3.2).** For any minimal CE: (1) no edge joins two vertices of \(H\); (2) every vertex of \(L\) has a neighbour in \(L\); (3) every neighbour of a vertex of \(H\) lies in \(L\); (4) every vertex of \(H\) has at least four neighbours in \(L\); (5) \(G\) contains no proper subgraph of minimum degree at least 3.
- **Argument.** Edge deletion creates no cycle, so every edge meets \(L\), which is (1) and (3), and then (4). Vertex deletion creates no cycle, which gives (2) (if \(v\in L\) had no neighbour in \(L\), then \(G-v\) would still have minimum degree at least 3). Proper subgraphs with minimum degree at least 3 would be smaller CEs or would place a \(2^k\)-cycle in \(G\), which is (5). The write-up of (2) is terse, but it is the same deletion as Carr’s Corollary 0.1(1) restricted to \(v\in L\); vertices of \(H\) are already adjacent to \(L\) by (4).
- **Verdict: ACCEPT.** These proofs use only deletions, so they apply to minimal CEs in any monotone class, including bipartite graphs, as the authors state. (1) is Carr-C0.1(2) / Markström; (2)+(4) give total domination by \(L\); (5) is Carr-L0.1.

### DD-P3.4. The weak \(2/3\) bound

- **Quote (Proposition 3.4).** “For any minimal counter-example \(G=(V,E)\), \(\ell\ge 2n/3\) holds.”
- **Argument.** By Lemma 3.2(2), each vertex of \(L\) has at most two neighbours in \(H\). Partition \(L=L_0\cup L_1\cup L_2\) by the number of \(H\)-neighbours. Then \(4h\le e(L,H)=|L_1|+2|L_2|\le 2\ell\), so \(\ell\ge 2h\), hence \(\ell\ge 2n/3\).
- **Verdict: ACCEPT.** This is the counting Carr had available from Corollary 0.1(1) but did not record. It is still only a weak inequality. The abstract’s “greater than \(2/3\)” is *not* this proposition; it is Theorem 3.7 below.

### DD-L3.5. The doubling / contraction multigraph \(M\) (source of (C3))

- **Quote (Lemma 3.5).** Form a multigraph \(M\) on vertex set \(H\) with as many edges \(xy\) as there are vertices \(v\in L_2\) with \(N(v)\cap H=\{x,y\}\). Then: (1) \(M\) is simple; (2) \(M\) has no cycle of length \(2^k\), \(k\ge 1\); (3) \(M\) is 2-degenerate. In particular \(|L_2|=|E(M)|\le 2h-3\) when \(h\ge 2\), and \(L_2=\varnothing\) when \(h\le 1\).
- **S-check.**
  - Two \(L_2\)-vertices with the same pair of \(H\)-neighbours give a 4-cycle, so \(M\) is simple.
  - A \(t\)-cycle in \(M\), \(t\ge 3\), expands (inserting one \(L_2\)-vertex per edge) to a \(2t\)-cycle in \(G\). Thus \(t\) cannot be a power of two; together with simplicity this is (2).
  - A subgraph \(M'\subseteq M\) with minimum degree at least 3 would itself be a simple CE on at most \(h=n-\ell<n\) vertices (\(\ell\ge 1\) by Lemma 3.2), contradicting minimality. So \(M\) is 2-degenerate.
  - The bound \(|L_2|\le 2h-3\) is Lemma 3.1 on \(M\), using that a nonempty-edge graph has \(\kappa\ge\iota+1\), hence \(2h-3\kappa+\iota\le 2h-3\).
- **Verdict: ACCEPT**, for general (or minor-closed) minimal CEs. The proof uses the auxiliary graph \(M\) as a *smaller-order* CE; it does not contract edges of \(G\) in this lemma’s items (1)–(3), but the later narrative (p. 8) groups Lemma 3.5 with contraction-based constraints because the same doubling idea is a cycle-halving reduction. For Track A soundness, the argument above does not require \(G/e\) to stay in a restricted class: \(M\) is built from \(G\), and the smaller CE is \(M'\) on \(H\), which need not be bipartite even if \(G\) is. The authors therefore correctly refuse to use (C3) in their bipartite encoding E3.
- **Corollary 3.6** (\(L=L_2\) is impossible): **ACCEPT**, as a short corollary of (3).

### DD-T3.7. The strict bound \(\ell\ge 2n/3+1\) (abstract “>2/3”)

- **Quote (Theorem 3.7).** “For any minimal counter-example \(G=(V,E)\), \(\ell\ge 2n/3+1\) holds.”
- **Argument.** Equivalent to \(h\le n/3-1\).
  - If \(h=0\), then \(n\ge 4\), so \(n/3-1>0\).
  - If \(h=1\), then \(n\ge 5\); the case \(n=5\) forces \(G[L]\) to be 2-regular on four vertices, hence a 4-cycle. So \(n\ge 6\) and \(n/3-1\ge 1\).
  - If \(h\ge 2\), then \(\ell\ge |L_1|+|L_2|=(|L_1|+2|L_2|)-|L_2|\ge 4h-(2h-3)=2h+3\) by (1) in Proposition 3.4 and Lemma 3.5, so \(n=\ell+h\ge 3h+3\).
- **Verdict: ACCEPT**, for general minimal CEs, as a consequence of Lemma 3.5. This is the statement that justifies “the fraction … must be greater than 2/3.” For integer \(h\), \(h\le n/3-1\) is equivalent to the encoding (C2) \(h\le\lfloor n/3\rfloor-1\). Because the \(h\ge 2\) case uses Lemma 3.5, the same bipartite-scope caveat applies: do not impose the strict bound on a *bipartite-minimal* CE without a contraction-free proof.
- **Theorem 3.8** (no \(2^j\)-subdivision of a \(\delta\ge 3\) multigraph): **ACCEPT** as a short separate lemma (a \(2^t\)-cycle in the core would give a \(2^{j+t}\)-cycle in \(G\); the core would be a smaller simple CE). Not required for the 4/7 or 1-clique-sum checks, but available as a contraction-style obstruction.

### DD encodings (R1)–(R2) and (C1)–(C3)

Quoted from §5.2:

- (R1) no edge joins two vertices of degree at least four — from Lemma 3.2(1). **ACCEPT** as a lossless constraint on any minimal CE in a monotone class.
- (R2) every degree-3 vertex has a degree-3 neighbour — from Lemma 3.2(2). **ACCEPT**, same scope.
- (C1) \(h\le\lfloor n/3\rfloor\) — from Proposition 3.4. **ACCEPT**, same scope.
- (C2) \(h\le\lfloor n/3\rfloor-1\) — from Theorem 3.7. **ACCEPT** as a constraint on *general* minimal CEs; **do not** use it for a bipartite-restricted search (the paper already uses E3 = (D),(R1),(R2),(C1),(B) without (C2) or (C3)).
- (C3) \(|L_2|\le\max\{0,2h-3\}\) — from Lemma 3.5. **ACCEPT** on the same general-graph scope as (C2); the paper’s implementation note is correct: under (R1), counting degree-3 vertices with exactly two neighbours of degree at least 4 is exactly \(|L_2|\).

Encoding E2 = (D),(R1),(R2),(C2),(C3) is the authors’ tight general-graph search; E1 uses the weaker (C1) and is valid more broadly. These soundness verdicts do **not** accept the computational non-existence claims of Theorem 5.1.

### DD computational claims (not accepted as theorems)

Theorem 5.1 and the tables asserting that every general graph of order at most 40, every bipartite graph of order at most 66, and every cubic graph of order at most 48 has a \(2^k\)-cycle, remain **PREPRINT_CLAIM**. This task did not replay the SAT/SMS searches. Track A may treat them as targets to reproduce, not as locked lower bounds.

---

## 3. Comparison with the T-003-RETRY C2 / C4 draft

The T-003-RETRY draft is `proofs/R01_THEO_T-003_minimal_ce_conditions_draft.md`. This section does not re-prove C1–C4; it only places C2 and C4 against the two preprints.

| T-003 item | Already in the preprints? | Status after this line-check |
|---|---|---|
| C2, 2-connected or two blocks meeting at one vertex | Yes: DD Theorem 2.3 / abstract 1-clique-sum | Not a new claim |
| C2, no bridge | Yes: DD Corollary 2.2 (and Carr Lemma 0.1 already forbids a bridge whose deletion keeps \(\delta\ge 3\), but the no-bridge theorem uses the contraction lemma) | Not new |
| C2, equal-order blocks and \(d_B(c)=2\) | Yes: DD Theorem 2.3(2),(5); \(d_B(c)=2\) is “exactly two neighbours in each component” | The T-003 draft flagged these as possible refinements; they are already in the preprint and should not be listed as original |
| C2 missed | DD also has unique cut-vertex, \(\|E(A)\|=\|E(B)\|\), all four neighbours of \(c\) cubic, and 2-degeneracy of both blocks | T-003 under-extracted the preprint |
| C4, total domination by \(V_3\) | Yes: Carr Corollary 0.1(1) formally; DD Lemma 3.2(2)+(4) | Not new. The T-003 note that this is stronger than “dominating set” is fair as a comment on Carr’s *informal* wording, but not as a new lemma |
| C4, \(\lvert V_3\rvert\ge 2n/3\) | Yes: DD Proposition 3.4; available already from Carr’s Corollary 0.1(1), though Carr wrote only 4/7 | Not new, and weaker than DD Theorem 3.7 |
| C4 equality case (\(\lvert V_3\rvert=2n/3\), perfect matching on \(V_3\), all of \(H\) of degree 4, exactly one common \(H\)-neighbour per matched pair) | Not stated as a theorem in either paper | If DD Theorem 3.7 is accepted, then \(\ell\ge 2n/3+1\), so equality \(\ell=2n/3\) **never occurs**. The T-003 equality-case analysis is then vacuous for a *general* minimal CE, and should be retired rather than encoded. It could at most be relevant in a class where Theorem 3.7 is not available (e.g. bipartite-minimal CEs, where only Proposition 3.4 / (C1) is claimed) |

C1 of T-003 (independence of \(V_{\ge 4}\)) is Markström / Carr-C0.1(2) / DD-L3.2(1), as already labelled there. C3 (Moore counting) is not in these two notes and is outside the present task.

---

## 4. What Track A may prepare, and what it may not

May be prepared as *candidate* lossless constraints for a search for a *general* minimal CE, still subject to REFEREE PASS and still labelled as preprint-based, not locked:

- (R1), (R2), (C1), and Carr’s Lemma 0.1 / DD Lemma 3.2(5);
- the 1-clique-sum alternative of Theorem 2.3, including equal order, equal internal size, unique cut-vertex, and attachment data;
- for a general-graph (not bipartite-restricted) minimal-CE search: (C2) and (C3).

Must not be hard-wired on this pass:

- Ducoffe–Dumitru Theorem 2.5 (proof omitted: GAP);
- (C2) or (C3) in a bipartite-restricted encoding (the authors already avoid this);
- the T-003 C4 equality case, as a general-graph constraint;
- any of the Section 5 computational lower bounds, as theorems.

---

## 5. Summary of verdicts

| id | statement | verdict | claim level after this check | main caveat |
|---|---|---|---|---|
| Carr-L0.1 | every proper subgraph has \(\delta\le 2\) | ACCEPT | CANDIDATE_RESULT, preprint / standard minimality | not a locked theorem |
| Carr-C0.1(1) | every vertex meets \(V_3\) (total domination) | ACCEPT | CANDIDATE_RESULT | informal “dominating set” is weaker than the proof |
| Carr-C0.1(2) | \(V_{\ge 4}\) independent | ACCEPT | CANDIDATE_RESULT; recovers locked Markström | — |
| Carr-T0.1 | \(\lvert V_3\rvert\ge 4n/7\) | ACCEPT | CANDIDATE_RESULT | valid but not sharp given Carr-C0.1(1) |
| DD-L2.1 | every edge in a \(2^k+1\)-cycle | ACCEPT | CANDIDATE_RESULT | uses contraction; not for cubic/bipartite-restricted minimality |
| DD-C2.2 | 2-edge-connected | ACCEPT | CANDIDATE_RESULT | same scope |
| DD-T2.3 | 1-clique-sum with equal parts, etc. | ACCEPT | CANDIDATE_RESULT | refinements are already in the preprint |
| DD-C2.4 | even order \(\Rightarrow\) biconnected | ACCEPT | CANDIDATE_RESULT | same scope |
| DD-T2.5 | unique-bridge alternative in cubic / bridge-addable classes | GAP | — | proof omitted |
| DD-L3.2 | (R1),(R2), and related deletions | ACCEPT | CANDIDATE_RESULT | monotone-class valid |
| DD-P3.4 | \(\ell\ge 2n/3\) | ACCEPT | CANDIDATE_RESULT | weak form only |
| DD-L3.5 | \(M\) is simple, \(2^k\)-cycle-free, 2-degenerate; (C3) | ACCEPT | CANDIDATE_RESULT | not for bipartite-restricted encodings |
| DD-T3.7 | \(\ell\ge 2n/3+1\) (hence \(>2/3\)) | ACCEPT | CANDIDATE_RESULT | this is the abstract’s strict bound; same scope as L3.5 |
| DD (C1)–(C3), (R1)–(R2) | search constraints as stated | ACCEPT with the scope in §2 encodings | CANDIDATE_RESULT | (C2),(C3) general-graph only |
| DD Thm 5.1 computations | \(n\le 40 / 66 / 48\) | not judged as theorems | PREPRINT_CLAIM | not reproduced here |

## Next for ORCH / REFEREE

REFEREE should line-check this file against the same PDFs, especially DD Theorem 2.3 (uniqueness of the cut-vertex) and Theorem 3.7 (the \(h\ge 2\) arithmetic). VERIFIER may later spot-check small non-CE graphs for the deletion and copying constructions, but must not treat Petersen, \(K_4\), or wheels as counterexamples. No self-PASS. Do not write `VERIFIED_LEMMA` or `status_verified` for any 2026 preprint claim on the strength of this note alone.
