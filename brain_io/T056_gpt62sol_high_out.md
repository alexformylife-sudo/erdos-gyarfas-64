<think>**Constructing a high-girth counterexample**

**Verifying a high-girth construction**

**Constructing an F-family**

**Assessing the example's status**

**Checking the 3-core claim**

**Selecting a high-girth example**

**Refining a cubic-graph boundary**

**Checking 2-degeneracy limits**

**Choosing high-girth cubic graph**

**Setting up cross-edge case**

**Checking cycle obstruction**

**Verifying bridge-component examples**

**Choosing cubic graph example**

</think>

PART1_OK_PART2_OBSTRUCTION

### Part 1

1. **V-minimality and hereditary closure.** For every nonempty proper vertex set \(S\subsetneq V(G)\), the induced graph \(G[S]\) belongs to \(F\) and inherits the absence of simple \(2^k\)-cycles for \(k\ge2\). Hence \(\delta(G[S])\le2\); otherwise \(G[S]\) would be a smaller CE in \(F\). The closure used is closure under ordinary vertex deletion, with no edge added.
2. **Apply this to the two sides.** Both \(A\) and \(B\) are proper vertex sets. Iteratively delete vertices of current degree less than \(3\) in each side. Any nonempty remainder is a proper induced subgraph of \(G\), so by step 1 it has a vertex eligible for deletion. Thus both 3-cores are empty, equivalently both sides are 2-degenerate.
3. **Contrast with T-042 S6.** Weak closure puts \(G[A]\) in \(F\), but a low-degree vertex deletion need not leave a component obtainable by deleting a bridge. Strong closure adds permission to take existing components, not to delete vertices within a connected graph. Even together, these operations need not reach the 3-core: in boundary check 2, the side is connected and bridgeless, and its nonempty proper 3-core is not in \(F\).

### Part 2 — Precise obstruction

1. **First deletion: (A), (B), heredity, S7 and S8.** By (B), \(G\) is connected; by (A), \(u\) and \(v\) have degree \(3\) in \(G\). Since \(e\) is the only edge between the sides, \(u\) is the unique degree-\(2\) vertex of \(G[A]\), and every other vertex there has degree at least \(3\). The first 3-core deletion removes \(u\), leaving \(X\in F\) by heredity. Only \(x\) and \(y\) lose a neighbor, each losing exactly one, so \(\delta(X)\ge2\). S8 gives \(\deg_G(x)=3\) or \(\deg_G(y)=3\), hence **\(\delta(X)=2\)**. If \(X\) is disconnected, S7 gives degree \(3\) in \(G\) for both \(x\) and \(y\), so both have degree \(2\) in \(X\). Thus S7 gives a stronger degree statement in that case, but is not needed for \(\delta(X)=2\).
2. **Later deletions: Part 1.** The same reasoning applies on the \(B\)-side with \(v\) and \(Y\). Neither deletion process ever reaches a nonempty remainder of minimum degree at least \(3\): each remainder is a proper induced subgraph of \(G\). Every nonempty remainder retains the cycle exclusion but fails the degree condition for being a CE. Ending with the empty graph supplies neither a smaller CE nor a cycle witness in \(G\).
3. **The whole graph: \(\delta(G)\ge3\) and (A).** The 3-core of \(G\) is \(G\) itself, so its 3-core process cannot start by deleting \(u\). If \(u\) is deleted anyway, \(v\) loses exactly the neighbor \(u\) and has degree \(2\) in \(G-u\). Thus \(G-u\) is not a smaller CE. By Part 1, continued low-degree deletion in \(G-u\) also ends with the empty graph.
4. **Cycle lengths: the bridge property and the boundary checks.** A simple cycle cannot use \(e\), since the rest of such a cycle would give a \(u\)-to-\(v\) path in \(G-e\). Consequently, any required cycle must lie entirely on one side. Even with the bridge and degree conditions, 2-degeneracy of both sides forces neither a 4-cycle nor an 8-cycle: boundary check 3 has neither. The deletion argument does not prove that some other \(2^k\)-cycle must occur. The 16-cycle in that check is a feature of the construction, not a consequence established for all such graphs.
5. **Why suppression does not fill the gap.** Ordinary deletion of a current degree-\(2\) vertex removes both incident edges and lowers the degrees of its neighbors. Replacing those edges by an edge between the neighbors when they are nonadjacent would instead be suppression, which is forbidden and is not licensed by hereditary closure. A cycle using the added edge would also lift to a cycle one edge longer, so the original cycle exclusion would not automatically transfer. This identifies the missing step in the proposed reduction; it does not establish that any bridge is possible or impossible in a V-minimal CE.

### What is not claimed

- Neither existence nor nonexistence of a V-minimal CE with a D0-bridge is proved. No claim is made about existence of a CE, the conjecture, or 2-edge-connectivity.
- No deletion list is claimed exhaustive, and this obstruction does not rule out a different proof without contraction. Corollary 2.2 is not closed here.

### Boundary checks

1. **Not a CE — the two subdivided \(K_4\) copies.** Subdivide one edge \(ab\) in each copy and join the two subdivision vertices by \(e\). The original vertices keep degree \(3\), and each subdivision vertex gets its third edge from \(e\). The graph is connected, and removing \(e\) separates the copies. On each side, deleting the subdivision vertex leaves \(K_4-ab\); deleting its degree-\(2\) vertices \(a,b\) leaves a single edge, which is then deleted by the degree rule. Both 3-cores are empty. The cycle \(a,c,b,d,a\) survives in each copy, so the graph is not a CE.
2. **Not a CE — weak and strong closure do not give core membership.** Let \(H\) be \(K_4\) with one extra vertex \(t\) adjacent to two distinct clique vertices, and let \(J\) join the extra vertices of two copies of \(H\) by a single edge. The class consisting of \(H\) and \(J\) up to isomorphism is strongly closed because both are connected. It is weakly closed because every edge of \(H\) lies on a triangle and the sole bridge of \(J\) has two copies of \(H\) as its sides. But the 3-core of \(H\) is \(K_4\), which is not in the class. Both \(H\) and \(J\) contain a 4-cycle and are not CEs.
3. **Not a CE — neither length \(4\) nor length \(8\) is forced.** By the Erdős–Sachs existence theorem, take a finite connected cubic graph of girth at least \(9\). At each vertex of a 16-cycle, attach a separate copy of that graph by subdividing one edge in the copy and joining its subdivision vertex to the cycle vertex. The resulting graph is connected and cubic, and each attachment edge is a bridge. Any nonempty proper induced subgraph of a connected cubic graph has a vertex of degree at most \(2\), because an edge to its complement leaves some vertex missing a neighbor. Applying this to every nonempty induced subgraph of either side shows that both sides of each attachment bridge are 2-degenerate. No cycle uses an attachment edge, and subdivision does not shorten cycles, so there is no 4-cycle or 8-cycle. The original 16-cycle makes the graph not a CE.

contraction-scope remains NOT CLOSED; do not lock; do not encode.