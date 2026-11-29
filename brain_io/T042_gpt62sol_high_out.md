<think>**Checking bipartite contraction cases**

**Clarifying minimality assumptions**

**Verifying cycle bridge logic**

**Analyzing bridge contractions**

</think>

CANDIDATE_RESULT

## Part A

Can the contraction-scope caveat be closed for Lemma 2.1 and Corollary 2.2 as published, without changing their statements?

### A1. Published scope

**S1.** The paper defines the unqualified term explicitly: “When \(\mathcal F\) is the class of all graphs, then, we simply refer to a minimal counter-example.” Thus “a minimal counter-example” in Lemma 2.1 and Corollary 2.2 means a lexicographically minimal CE among all finite simple graphs. Contracting an edge and suppressing loops and parallel edges stays within that class.

### A2. Completeness inside that scope

**S2.** If \(e=uv\) lies in a triangle, that triangle has length \(3=2^1+1\), so no contraction is needed. Otherwise \(u\) and \(v\) have no common neighbour. In \(G/e\), each vertex other than \(v_e\) retains its degree: it loses no adjacency unless it was adjacent to one endpoint, in which case that adjacency is replaced by one to \(v_e\). The merged vertex has degree \(\deg_G(u)+\deg_G(v)-2\ge4\). Thus \(G/e\) has minimum degree at least three and one fewer vertex. The paper’s appeal to minimality is valid: \(G/e\) must contain a cycle of length \(2^k\), \(k\ge2\).

**S3.** The already-written lift dichotomy completes the cycle argument. A cycle avoiding \(v_e\) would already occur in \(G\). If its two neighbours at \(v_e\) both came from \(u\), replacing \(v_e\) by \(u\) gives a simple cycle of the same forbidden length; if both came from \(v\), replacing \(v_e\) by \(v\) does the same. These cases are excluded. In the opposite-side case, replace \(v_e\) by the edge \(uv\), oriented from the endpoint adjacent to the predecessor to the endpoint adjacent to the successor. Neither endpoint occurs elsewhere on the lifted cycle, which is therefore simple and has length \(2^k+1\).

**S4.** There is no further hole in Lemma 2.1 after that dichotomy is supplied. Corollary 2.2’s one-line proof leaves connectedness implicit: if \(G\) were disconnected, any component would be a smaller simple graph retaining minimum degree at least three and containing no forbidden cycle, contrary to minimality. Once connectedness is supplied, each edge’s cycle gives a path between its endpoints avoiding that edge, so deleting the edge cannot disconnect \(G\).

### A3. Restricted minimality

**S5.** Under minimality within \(\mathcal F\), the inference “by minimality of \(G\)” can force a forbidden cycle only in a lexicographically smaller competitor that belongs to \(\mathcal F\) and has minimum degree at least three. A smaller graph outside \(\mathcal F\) is not a competitor.

**S6.** In a cubic graph, a nontriangular edge has two degree-three endpoints with disjoint external neighbourhoods, so the contracted vertex has degree \(3+3-2=4\). The contraction is not cubic, and cubic-restricted minimality gives no conclusion about its cycles. A triangular edge is covered directly, but that does not establish the every-edge conclusion under cubic-restricted minimality.

**S7.** In a bipartite graph, every cycle alternates between the two parts and has even length. Thus no edge can lie in a cycle of length \(2^k+1\) for \(k\ge1\). If a bipartite CE exists, the published every-edge conclusion fails for it. Moreover, contracting an edge on an even cycle turns that cycle into a simple odd cycle, so such a contraction is outside the bipartite class and cannot serve as a competitor. This agrees with the authors’ warning that “our results above cannot be applied to minimal bipartite counter-examples, nor to minimal cubic counter-examples.”

### A4. Verdict

**S8. CLOSED for the published scope, without changing either statement.** The contraction stays inside the class quantified over by the unqualified definition; the existing lift dichotomy completes Lemma 2.1’s argument, and the component check supplies the connectedness implicit in Corollary 2.2. This closes only the scope question: neither result is transferred to cubic- or bipartite-restricted minimality, and neither result’s review status is upgraded.