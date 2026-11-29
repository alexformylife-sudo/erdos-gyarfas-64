<think>**Testing forced degree constraints**

**Checking K4–K5 join**

**Checking degree thresholds**

**Checking bridge-side membership**

**Checking conditional degree bounds**

**Checking membership statuses**

**Refining closure claim**

**Checking degree-based membership**

**Checking neighbor degree constraints**

**Checking bridge-exclusion results**

**Checking lemma scope**

**Clarifying contraction scope**

**Checking graph boundary cases**

**Checking no-CE boundary**

**Checking A-u connectivity**

**Checking neighbour degree constraints**

**Checking neighbour degree constraints**

**Checking component degree conditions**

</think>

OBSTRUCTION_NO_PROOF

**S1. Identify the sides.** *Hypotheses: strong closure via (B), and the D0 definition.* Suppose \(e=uv\) is a D0-bridge of \(G\). By (B), \(G\) is connected. If \(u\) and \(v\) were still connected in \(G-e\), a \(u\)-\(v\) path there could replace \(e\) on any path that used it, so \(G-e\) would still be connected. Also, every vertex can reach at least one of \(u,v\) without using \(e\): take a path to \(u\) and stop at the first endpoint of \(e\) it meets. Thus \(G-e\) has exactly two components. Write \(A\) for the vertex set of the component containing \(u\), and \(B\) for the one containing \(v\). The only edge of \(G\) between \(A\) and \(B\) is \(e\).

**S2. Neither side is a smaller CE.** *Hypotheses: (A), \(\delta(G)\ge 3\), weak closure, and the cycle condition on \(G\).* By (A), \(u\) and \(v\) have degree \(3\) in \(G\). On the \(A\) side, \(u\) loses exactly one incident edge and every other vertex keeps its degree. Hence \(\delta(G[A])=2\), with \(u\) the unique degree-\(2\) vertex. Likewise, \(\delta(G[B])=2\), with \(v\) the unique degree-\(2\) vertex. Each side belongs to \(F\) by weak closure, has strictly fewer vertices than \(G\), and inherits the absence of \(2^k\)-cycles for \(k\ge 2\). Each fails only the minimum-degree condition. V-minimality therefore gives no contradiction from either side.

**S3. Compute the degrees after deletion.** *Hypotheses: (A), simplicity, \(\delta(G)\ge 3\), and the partition in S1.* Let \(x,y\) be the two distinct neighbours of \(u\) in \(A\), and let \(p,q\) be the two distinct neighbours of \(v\) in \(B\). Put \(X=G[A\setminus\{u\}]\) and \(Y=G[B\setminus\{v\}]\). In \(X\), precisely \(x,y\) lose one from their degrees in \(G\); all other vertices retain their degrees. In \(Y\), precisely \(p,q\) lose one. Thus every component of \(X\) or \(Y\) has minimum degree at least \(2\). It fails the degree-\(3\) threshold exactly when it contains one of the respective listed neighbours whose degree in \(G\) is \(3\).

**S4. Audit the six deletions.** *Hypotheses: S1–S3 and the cycle condition on \(G\).* Every graph in the table is a subgraph of \(G\), so the absence of \(2^k\)-cycles is guaranteed in every row.

| Graph | Minimum-degree condition | Strictly smaller order? | Membership in \(F\) |
|---|---|---|---|
| \(G-e\) | Fails: \(u,v\) have degree \(2\). | **No**, necessarily. | Not guaranteed; both components do belong to \(F\). |
| \(G-u\) | Fails: \(v\) has degree \(2\) in the unchanged side \(G[B]\). | Yes. | Not guaranteed. |
| \(G-v\) | Fails: \(u\) has degree \(2\) in the unchanged side \(G[A]\). | Yes. | Not guaranteed. |
| \(G-\{u,v\}\) | Fails exactly when at least one of \(x,y,p,q\) has degree \(3\) in \(G\). | Yes. | Not guaranteed. If the degree condition passes, V-minimality forces nonmembership. |
| \(X=G[A\setminus\{u\}]\) | Fails exactly when \(x\) or \(y\) has degree \(3\) in \(G\). | Yes. | Not guaranteed. If the degree condition passes, V-minimality forces nonmembership. |
| \(Y=G[B\setminus\{v\}]\) | Fails exactly when \(p\) or \(q\) has degree \(3\) in \(G\). | Yes. | Not guaranteed. If the degree condition passes, V-minimality forces nonmembership. |

**S5. Check the components and the membership gap.** *Hypotheses: the two closure definitions, S1–S4, and V-minimality.* The components of \(G-e\) are the sides checked in S2. The components of \(G-u\) are \(G[B]\) and the components of \(X\); those of \(G-v\) are \(G[A]\) and the components of \(Y\). The components of \(G-\{u,v\}\) are precisely the components of \(X\) and \(Y\). All these components have smaller order and inherit the cycle condition. For a component of \(X\) or \(Y\), S3 gives the exact degree test; if it passes, membership in \(F\) would contradict V-minimality. Strong closure can supply that membership **if the parent graph is already in \(F\)**. It cannot establish membership of the parent, and neither closure axiom permits taking disjoint unions. In particular, membership is automatic in \(F_0\), but not supplied by the closure axioms for general \(F\).

**S6. Record the neighbour constraints that do follow.** *Hypotheses: (A), weak closure, strong closure where indicated, and V-minimality.*
- **If \(X\) is disconnected, then both \(x\) and \(y\) have degree \(3\) in \(G\).** Every component of \(X\) contains a neighbour of \(u\), since \(G[A]\) is connected. Thus there are exactly two components, one containing \(x\) and one containing \(y\). The only edge from the first component to its complement in \(G\) is \(ux\); for the second it is \(uy\). Both edges are D0-bridges, so (A) gives the claimed degrees. Weak closure also puts both components in \(F\), but each has a degree-\(2\) vertex by S3.
- **If \(X\in F\), then at least one of \(x,y\) has degree \(3\) in \(G\).** Otherwise \(X\) satisfies the degree condition by S3 and is a smaller CE in \(F\). In particular, this degree constraint holds for \(F_0\). It also holds if \(G-u\in F\): when \(X\) is connected, it is a component of \(G-u\), so strong closure gives \(X\in F\); when \(X\) is disconnected, the preceding bullet applies.
- The same two arguments apply to \(Y\) and \(p,q\). In the connected-\(X\) case for a general \(F\), the deletion argument does not supply \(X\in F\), so it does not establish the neighbour-degree bound there. Nor does the \(F_0\) argument establish that **both** neighbours have degree \(3\) when \(X\) is connected.

**S7. Locate the forbidden step.** *Basis: the stipulated scope and the failed tests above.* Suppressing \(u\) in \(G[A]\) means replacing \(x-u-y\) by \(xy\); that is expressly forbidden, not an ordinary vertex deletion. Contracting \(e\) is also expressly forbidden, including in \(F_0\), and the two closure axioms do not provide contraction closure for general \(F\). Finally, invoking Lemma 2.1 or Corollary 2.2 to put \(e\) on a cycle of length \(2^k+1\) would bypass the deletion obstruction: the rest of such a cycle would connect \(u\) to \(v\) in \(G-e\), contradicting S1. That invocation is excluded. These restrictions explain why the proposed reductions do not complete the proof; they do not establish the opposite conclusion.

**S8. Verdict on the candidate lemma.** *Basis: S2–S7.* The ordinary deletions do not produce a graph guaranteed to be a smaller CE in \(F\). The sides have guaranteed membership but fail the degree condition. Deleting the deficient endpoints does not guarantee the degree condition, and for general \(F\) does not guarantee membership either. Even in \(F_0\), where membership is automatic, the neighbour constraint in S6 leaves a degree-\(2\) vertex on each side after its endpoint is deleted. This is an obstruction to the proposed proof, not a proof that the bridge-exclusion statement is false.

**What is not claimed**
- No CE is asserted to exist, with or without a bridge. The Erdős–Gyárfás conjecture is not settled here.
- No schematic below is a model of all the hypotheses on a V-minimal CE. No finite or computational check is used.
- The candidate bridge-exclusion lemma is not proved, and Corollary 2.2 is not claimed closed.

**Boundary checks**

**S9. T-050 B4: bridge and cubic boundary — not a CE.** *Basis: the specified construction and the CE cycle condition.* Subdivide one edge in each of two disjoint copies of \(K_4\), and join the subdivision vertices by \(e\). The old vertices retain degree \(3\), and each subdivision vertex has two neighbours on its side and one across \(e\). The graph is connected and cubic, and deleting \(e\) separates the two sides, each with one degree-\(2\) vertex. In a copy whose subdivided edge was \(ab\), the cycle \(a,c,b,d,a\) avoids \(ab\) and survives, so the graph contains a \(C_4\). This realizes the degree and connectivity conclusions only. It also illustrates why the cubic class fails weak closure: the two sides are not cubic.

**S10. Mixed-degree boundary — both graphs are not CEs.** *Basis: the two specified joins and the CE cycle condition.* If the subdivision construction uses \(K_4\) and \(K_5\), both subdivision vertices still have degree \(3\) after joining. The two old neighbours of the subdivision vertex on the \(K_5\) side retain degree \(4\). A \(C_4\) avoiding the subdivided edge survives on each side. In the **unmodified join**, one edge directly joins an original vertex of \(K_4\) to an original vertex of \(K_5\). It is a D0-bridge, and its ends have degrees \(4\) and \(5\), respectively. Thus the unmodified join does **not** satisfy the degree conclusion L42.2. This is not a counterexample to (A): both cliques retain their \(C_4\)s.

**S11. Disconnected boundary — not a CE.** *Basis: strong closure, the component degree calculation, and the CE cycle condition.* Two disjoint copies of \(K_4\) have minimum degree \(3\) but contain \(C_4\)s. In the conditional argument for a disconnected CE, every vertex would retain its degree in its own component, so each component would have minimum degree at least \(3\), inherit the cycle condition, belong to \(F\) by strong closure, and have smaller order. That is where V-minimality acts in the disconnected case; it does not act the same way on the sides obtained by deleting a bridge.

**S12. Empty/no-CE boundary — no CE instance.** *Basis: the definition of a V-minimal CE within \(F\).* If \(F\) is empty or contains no CE, there is no \(G\) satisfying the starting hypothesis. The conditional audit then has no instance and makes no existence claim.

contraction-scope remains NOT CLOSED; do not lock; do not encode.