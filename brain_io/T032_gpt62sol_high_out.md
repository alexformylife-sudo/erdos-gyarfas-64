# T-032 candidate residuals (CANDIDATE_RESULT)

## Part A. After q=2, at least two neighbours

**Formal statement.** Inside the proof of Theorem 2.3, let \(G\) be a minimal CE in the unrestricted class, let \(c\) be the cut vertex under consideration, and start at the point where \(G-c\) has exactly two components \(C_1,C_2\). With \(d_j=|N_G(c)\cap V(C_j)|\ge 1\), the fill-in for the quoted passage is \(d_1=d_2=2\).

**Dependences.** The already-concluded \(q=2\) setup, including \(d_j\ge1\); Corollary 2.2 for the lower bound, at **ACCEPT_WITH_CAVEATS** (contraction-scope), with Lemma 2.1 used only through that corollary and at its present candidate status; unrestricted lexicographic minimality and inheritance of cycle exclusion under subgraphs for the upper bound.

**S1 (single attachment).** Suppose \(d_j=1\), and let \(x\) be the unique neighbour of \(c\) in \(C_j\). There is no edge from \(C_j\) to the other component of \(G-c\). Thus \(cx\) is the only edge between \(V(C_j)\) and its complement. Deleting \(cx\) separates these sets, so \(cx\) is a bridge.

**S2 (lower bound).** Corollary 2.2, at its present candidate status, excludes that bridge. This applies to either \(j\), so \(d_1,d_2\ge2\). This is the bridge argument, not the degree-drop argument.

**S3 (upper bound).** For either \(j\), set \(H_j=G[V(C_j)\cup\{c\}]\). Every vertex of \(C_j\) retains all its neighbours, since it has none in the other component of \(G-c\). The degree of \(c\) in \(H_j\) is \(d_j\). If \(d_j\ge3\), then \(H_j\) has minimum degree at least \(3\) and, as a subgraph of \(G\), has no forbidden cycle. It would be a CE of strictly smaller order, since the other component is nonempty. Unrestricted minimality therefore gives \(d_j\le2\). This is the degree-drop argument in the form of the published \(G[C_1\cup\{c\}]\) sentence.

**S4 (conclusion and boundary pairs).** S2 and S3 give \((d_1,d_2)=(2,2)\). The pair \((1,1)\) already fails \(\delta(G)\ge3\) at \(c\); it also has singleton attachments of the kind excluded by S1–S2. The pairs \((1,2)\) and \((2,1)\) satisfy both \(\deg_G(c)\ge3\) and the two degree-drop inequalities, so neither is excluded by S3. Each is excluded by S1–S2 on its singleton side.

**Boundary self-tests (non-CEs only).**

**S5 (mixed attachment).** Take two disjoint copies of \(K_4\), and add \(c\) with one neighbour in the first and two in the second. The graph has minimum degree \(3\), and deleting either side leaves \(c\) with degree at most \(2\). The edge to the first side is a bridge, as in S1. The \(4\)-cycles in the copies make this a non-CE.

**S6 (\((2,2)\) shape).** Use the same two copies of \(K_4\), joining \(c\) to two vertices of each. Deleting either side leaves \(c\) with degree \(2\). Each edge at \(c\) lies in a triangle through the other neighbour on its side, so none is a bridge. The graph still has \(4\)-cycles and is not a CE.

**Remaining caveats.** The lower-bound fill-in is only as strong as Corollary 2.2 with its standing contraction-scope caveat. Neither that dependency nor the unrestricted minimality comparison is asserted to transfer to cubic- or bipartite-restricted minimal CEs. The earlier \(q=3\) count is not revisited. **Claim level: CANDIDATE_RESULT.**

## Part B. Theorem 2.5 MINOR write-up cleanup

**Formal scope.** The following replaces only the specified wording in T-018. Keep its Model F and Model C hypotheses, and its setup of a connected \(G\) with a bridge \(e=uv\) whose deletion gives sides \(A\ni u\) and \(B\ni v\).

**Dependences.** Retain S4F’s doubled-side construction and class-membership justification, and S5’s equal-order conclusion for either bridge, at their existing candidate level. The edits below do not use Corollary 2.2.

**Conventions.** In Model F, \(\mathcal F\) is closed under isomorphism, so a disjoint copy of \(G[A]\) is also in \(\mathcal F\) whenever \(G[A]\) is. “Hereditary” means closed under induced subgraphs; the stronger all-subgraphs reading also suffices. \(G\setminus e\) means edge deletion with the vertex set retained. Write \(E(A)=E(G[A])\).

**S4C (replacement).** Take two disjoint copies of \(G[A]\). In each copy, the copy of \(u\) has degree \(2\) and every other vertex has degree \(3\), since \(e\) was the only edge between the sides. Join the two copies of \(u\) by an edge. This fills the two degree deficits and is the sole edge between the copies, so every simple cycle stays in one copy and is a cycle of \(G\). Thus \(G^*\) is a cubic CE of order \(2|A|\) and size \(2|E(A)|+1\).

**S6 (replacement).** By S5, \(|A|=|B|\). If \(|E(A)|\ne |E(B)|\), relabel so that \(|E(A)|<|E(B)|\). Doubling \(A\) by the applicable S4 construction gives a CE in the same model, of order \(2|A|=|V(G)|\) and size
\[
2|E(A)|+1<|E(A)|+|E(B)|+1=|E(G)|.
\]
This contradicts lexicographic minimality, so the sides have equal size. The comparison is valid but vacuous in Model C: handshaking gives \(2|E(A)|=3|A|-1\), and likewise for \(B\), so equal order already implies equal size.

**S7 (replacement).** Suppose \(f\ne e\) is a second bridge of \(G\). Since \(e\) is the only edge between \(A\) and \(B\), after exchanging the sides if necessary, \(f\) lies in \(G[A]\). The graph \(G\setminus f\) has two components. One contains \(u\) and, via \(e\) and the connected graph \(G[B]\), all of \(B\). Let \(C\) be the vertex set of the other component. Then \(C\subseteq A\setminus\{u\}\), so \(|C|<|A|\). But S5 applied to \(f\) gives \(|C|=|V(G)|/2\), and S5 applied to \(e\) gives \(|A|=|V(G)|/2\). This is a contradiction. Therefore \(e\) is the unique bridge of \(G\).

**S8F (replacement).** If \(G[A]\) is not 2-degenerate, it has a nonempty subgraph of minimum degree at least \(3\). Iteratively delete vertices of current degree at most \(2\) from \(G[A]\). No vertex of that subgraph can be the first of its vertices deleted, since it would still have at least three neighbours in the subgraph. The resulting induced remainder is therefore nonempty and has minimum degree at least \(3\). It belongs to \(\mathcal F\) by induced heredity, has no forbidden cycle because it is a subgraph of \(G\), and has order at most \(|A|<|V(G)|\). This contradicts minimality in Model F. Hence \(G[A]\) is 2-degenerate, and the same argument with the sides exchanged applies to \(G[B]\).

**Section 2 cross-reference (replacement).** “The 2-degeneracy of a cubic side is not argued by producing a smaller cubic CE; it uses the degree cap 3 together with connectedness of the side (S8C below).”

**S7 boundary self-test (two-bridge hand check).** Label the terminal blocks after deleting both bridges \(L,R\) and the nonempty middle block \(M\). Equal sides at the two bridges would give \(|L|=|M|+|R|\) and \(|R|=|L|+|M|\). Adding forces \(|M|=0\), contrary to the setup. This checks the size comparison only.

### MAJOR caveats, unchanged

- **THM25-RECONSTRUCTION** — The authors did not write these steps. Keep **CANDIDATE_RESULT**; do not lock or write into `verified_results`.
- **THM25-SCOPE** — Do not encode Theorem 2.5, Lemma 2.1, Corollary 2.2, or Theorem 2.3 into any running cubic or bipartite search.
- **NOT-A-LOCKED-THEOREM** — Cleaning these MINOR wording defects does not turn the reconstruction into a locked theorem or a `VERIFIED_LEMMA`.

### What this file does not do

- No self-PASS and no lock.
- No encoding into T-020 / n=60 / T-011 / T-012.
- No transfer of Theorem 2.3 to cubic- or bipartite-restricted minimal CEs.
- No replacement of the originals: T-016 and T-018 remain in place.