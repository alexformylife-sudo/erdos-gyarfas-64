<think>**Analyzing root-deletion gluing**

**Seeking an eight-vertex example**

**Deriving a nine-vertex side**

**Analyzing p=0,q=4**

**Checking boundary 4**

**Checking suppression clause scope**

**Checking copy-and-glue alternatives**

**Exploring mirrored constructions**

**Checking connectivity argument**

**Checking disconnected cubic input**

**Deriving bridge structure**

**Deriving bridgeless side structure**

**Deriving copy-glue path relations**

**Marking T-050 as alternate**

**Checking uniqueness of e**

**Checking the boundary-1 example**

**Checking rim 4-cycles**

**Checking disconnected side parity**

**Marking contraction scope open**

**Checking CE inheritance**

</think>

CHOICE_B

**G1 — Necessary structure**

**S1. Cubicity and connectedness (definitions of CE, \(F_3\), and V-minimality; T-050 R1–R5, still CANDIDATE).** Let \(G\) be a hypothetical V-minimal CE in \(F_3\), and write \(n=|V(G)|\). For every vertex \(z\), \(3\le \deg_G(z)\le 3\), so \(G\) is cubic. The class \(F_3\) is hereditary and hence strongly closed. If \(G\) were disconnected, a component \(C\) would be a nonempty proper induced subgraph in \(F_3\). Each vertex of \(C\) keeps all its neighbours, so \(\delta(C)\ge3\), and every cycle in \(C\) is a cycle in \(G\). Thus \(C\) would be a smaller CE in \(F_3\). This is the component argument of T-050 R1–R5. The same component check could use T-056 S1, still CANDIDATE, but S1 is not needed as a premise here.

**S2. Side degrees (D0 and T-050 R15).** Let \(e=uv\) be any D0-bridge of \(G\), and let \(A,B\) be the distinct endpoint components of \(G-e\), with orders \(a,b\). Put \(H=G[A]\). The edge \(e\) is the only edge of \(G\) from \(A\) to its complement: any other such edge would remain in \(G-e\) and join its component \(A\) to another vertex. Accordingly, \(H\) is simple and connected, \(\deg_H(u)=2\), and \(\deg_H(x)=3\) for every \(x\in A\setminus\{u\}\). The same check applies to \(G[B]\) at \(v\). This step works for a D0-bridge in **any** cubic input, including a disconnected one. Other components contribute no edges to either side.

**S3. Side parity (handshaking lemma).** For either side, every edge contributes two to the sum of the degrees *within that side*. In particular,
\[
2|E(H)|=2+3(a-1)=3a-1.
\]
Thus \(a\) is odd, and the same argument makes \(b\) odd. Handshaking requires neither connectedness nor simplicity; the side degree calculation is in the stipulated simple-graph setting. Neither connectedness of \(G\) nor V-minimality is used for side parity. Also, \(u\) has two distinct neighbours, and any such neighbour has degree \(3\) in the simple side, so \(a\ge4\); oddness gives \(a\ge5\), and likewise \(b\ge5\).

**S4. R-D membership and CE preservation (construction R-D; CE definition).** For either side, take two disjoint copies and join their degree-\(2\) vertices by one fresh edge. For \(H\) this gives a simple connected graph \(D\) of order \(2a\). The joining edge has distinct endpoints in disjoint copies, so it creates neither a loop nor a parallel edge. It raises the two deficient degrees to \(3\) and leaves every other degree \(3\). Thus \(D\) is cubic and in \(F_3\). The joining edge is a D0-bridge of \(D\); a simple cycle cannot use it, since it is the only edge between the copies. Every cycle of \(D\) is therefore copied from \(H\) and occurs in \(G\). Hence \(D\) is a CE if \(G\) is. This uses the permitted fresh-edge construction, not any contraction or any closure assertion about the reconstruction.

**S5. Equal sides and order (V-minimality in \(F_3\)).** Applying S4 to both sides gives \(n\le2a\) and \(n\le2b\). Disjointness gives \(a+b\le n\), even without S1’s connectedness conclusion. Consequently
\[
n\le 2\min(a,b)\le a+b\le n.
\]
All inequalities are equalities. Thus \(a=b\) is odd and \(n=2a\equiv2\pmod4\). The equality \(n=a+b\) also proves connectedness in this *bridged* case: \(A\) and \(B\) exhaust the vertices and \(e\) joins them. R-D would give a V-minimality contradiction if one of its outputs had order below \(n\); after the equalities, both outputs have order \(n\), so no strict-order contradiction remains.

**S6. Uniqueness of the hypothetical bridge (D0 and S5 applied to every bridge).** If \(f\ne e\) were another D0-bridge, it would lie within \(A\) or \(B\); say within \(A\). In \(G-f\), the component containing \(u\) still contains all of \(B\), since \(e\) remains. The other endpoint component of \(f\) is therefore a nonempty subset of \(A\setminus\{u\}\), of order less than \(a=n/2\), contradicting S5 for \(f\). In particular, neither side has an internal bridge: removing such an edge from a side would separate a component not containing its attachment vertex, and that component would also be separated in \(G\). It follows that \(H-u\) is connected. Indeed, each component of \(H-u\) must contain a neighbour of \(u\); if there were two components, the two neighbours would be in different components and each incident edge of \(u\) would be a bridge of \(H\). The same holds at \(v\) on the other side.

**S7. Choice and claim level.** **(b), CANDIDATE_RESULT.** For a hypothetical bridged V-minimal CE in \(F_3\), the bridge is unique, both sides have equal odd order, and \(n\equiv2\pmod4\). In particular the parity chain is sound as a candidate. No tested construction below yields a guaranteed strictly smaller CE in \(F_3\); the attempted repairs are not lemmas asserting CE preservation.

**S8. What this does not prove.** This does not forbid the bridge, establish that a CE exists, settle the conjecture, establish Corollary 2.2, or prove 2-edge-connectivity of every CE. It does not reopen the F0 claim or L42.

**Attempted reductions**

**S9. Ordinary vertex deletion (permitted; heredity of \(F_3\)).** For every nonempty proper retained set \(S\subset V(G)\), connectedness of \(G\) gives an edge from \(S\) to its complement. Its endpoint in \(S\) has degree at most \(2\) in the simple induced graph \(G[S]\). The output stays in \(F_3\), has smaller order, and inherits the cycle exclusion if \(G\) is a CE, but it is not a CE because of minimum degree. The empty output does not supply a CE either. V-minimality does not fire.

**S10. The 3-core process on a side (permitted as ordinary deletions only).** Each stage is an induced subgraph of the side and stays simple and in \(F_3\). No nonempty vertex set of \(H\) can induce minimum degree at least \(3\): it would exclude \(u\), and each retained vertex would retain all its \(H\)-neighbours, since its degree in \(H\) is at most \(3\). This would give a nonempty proper set without a crossing edge in connected \(H\). Thus the process ends with the empty graph on either side. It supplies no CE and no V-minimality contradiction. This is a direct check, not use of T-056 S2 as a premise.

**S11. Suppression in \(H\) (not permitted under the stated ban).** Let \(x,y\) be the distinct neighbours of \(u\). If \(xy\) is absent, deleting \(u\) and adding \(xy\) is equivalent to contracting \(xu\) in \(H\), where \(xu\) is an edge of \(G\). The hypothetical output is simple, connected, cubic, and of order \(a-1<n\): paths formerly using \(xuy\) can use \(xy\), and the added edge restores the two lost degrees. But CE preservation is not established even apart from the ban. A new cycle of length \(2^k\) using \(xy\) expands to one of length \(2^k+1\) in \(H\), which the CE definition does not exclude. If \(xy\) is already present, adding a parallel edge is not a simple-graph operation; retaining just the existing edge gives \(H-u\), with \(x,y\) of degree \(2\). That ordinary deletion is permitted and stays in \(F_3\), but is not a CE. Neither case licenses a V-minimality contradiction.

**S12. R-W (checked, not used as an \(F_3\) reduction).** Under Choice (i)’s reading this is inspected as copy-identification, not as contraction of an edge of \(G\); general contraction-scope is not settled. The two copies share only the identified vertex \(w\), so the result is simple and connected, with \(2a-1=n-1\) vertices. The neighbours contributed by the two copies are disjoint, so \(\deg(w)=4\); every other degree is \(3\). A simple cycle lies in one copy, since visiting both would require passing through \(w\) twice. Thus the output would be a CE if \(G\) were, but it lies **outside** \(F_3\). V-minimality in \(F_3\) does not fire.

**S13. R-D (permitted).** By S4 the output is simple, connected, cubic, and a CE if \(G\) is. By S5 its order is \(n\) on either choice of side. Thus it stays in \(F_3\) but does not fire V-minimality at equal orders. More generally, fresh edges joining disjoint *whole* cubic sides without any other modification can only pair the deficient vertices if the result is to be cubic. One side alone cannot be completed in this way, and two or more whole sides have at least \(2a=n\) vertices.

**S14. Two-copy repair after deleting the attachments (permitted).** Take two disjoint copies chosen from the two sides, allowing the same side twice. Delete the attachment vertex in each copy, and match the two former neighbours in the first copy to the two in the second by two fresh edges, in either pairing. The copies before joining are connected by S6. The new edges have distinct endpoints in disjoint copies, so the output is simple and connected. Each of the four deficient vertices regains degree \(3\); all other degrees stay \(3\). This output is in \(F_3\) and has order \(2(a-1)=n-2\). The failure is CE preservation: a cycle using fresh edges uses both, and consists of a path between the former neighbours in each copy plus the two fresh edges. Conversely, any such pair of simple paths gives a simple cycle. For path lengths \(r,s\), the new length is \(r+s+2\); the original CE condition excludes powers of two at \(r+2\) and \(s+2\), not at \(r+s+2\). In fact, under the hypothetical V-minimality premise the smaller output **must** fail to be a CE, so for each such pair of copies some two paths must give \(r+s+2=2^k\) with \(k\ge2\). This is a necessary condition, not a shrinking CE reduction.

**Boundary self-checks**

**S15. Boundary 1 (two once-subdivided \(K_4\)s).** In each copy subdivide \(pq\) at \(u\), and join the two subdivision vertices. The sides are connected simple graphs of order \(5\), with degree \(2\) at the attachment and \(3\) elsewhere. The join gives a connected cubic graph of order \(10\) and is its D0-bridge. Both sides have empty 3-core by the degree-and-connectivity check of S10. With \(r,s\) the other two original vertices of a copy, \(p,r,q,s,p\) is a cycle of length 4. Thus the input is not a CE. R-W has order \(9\) and identified degree \(4\), leaves \(F_3\), and retains that cycle. R-D has order \(10\), is cubic in \(F_3\), and retains that cycle. Neither output is a CE. The sides are odd and \(10\equiv2\pmod4\).

**S16. Boundary 4 (an explicit order-18 instance).** Make a side from the cycle \(0,1,\ldots,7,0\), add chords \(1\!-\!3,2\!-\!6,5\!-\!7\), and add an attachment vertex adjacent to \(0,4\). The side is simple and connected, of order \(9\), with degree \(2\) at the attachment and \(3\) elsewhere; S10’s check gives empty 3-core. A cycle of length 4 through the attachment would require a common neighbour of \(0,4\) on the rim, and there is none. Without the attachment, a cycle of length 4 cannot use zero chords, or one chord (no chord has a rim path of length 3). The chords form a matching, so such a cycle could use at most two. There is no rim edge between the endpoint sets of \(1\!-\!3\) and \(5\!-\!7\); for either pair involving \(2\!-\!6\), one of \(2,6\) has no rim adjacency to the other chord’s endpoints. Thus no pair of chords gives a cycle of length 4. Joining two attachments gives a connected cubic graph of order \(18\) with a D0-bridge; no cycle crosses the bridge. It has no cycle of length 4 but has the rim cycle of length 8, so it is not a CE. R-W has order \(17\) with identified degree \(4\) and leaves \(F_3\); R-D is cubic of order \(18\) and stays in \(F_3\). Both retain a cycle of length 8 and are not CEs. Here the sides are odd and \(18\equiv2\pmod4\). The path \(0,1,3,4\) also checks the repair risks: suppression creates a cycle of length 4, and using that path in both copies in S14 creates a cycle of length 8 for either pairing.

**S17. Disconnected check (Boundary 1 disjoint union \(K_4\)).** The graph is simple and cubic of order \(14\). Deleting the joining edge increases the component count from two to three. Its endpoint sides still have orders \(5,5\) and the same degree sums; the other \(K_4\) contributes nothing to either sum. Here \(n\ne a+b\), even though \(14\equiv2\pmod4\). This checks that side parity does not use connectedness and that passing from the side orders to the total order requires a separate argument. This input contains a cycle of length 4 and is not a CE. None of the boundary checks exercises V-minimality of a CE.

**Wording qualifiers — new note only**

**S18. W1 (scope of the ban).** T-054 / T-056 say “any edge contraction, including suppressing a degree-2 vertex ...”. T-058 line 35 says “contraction of any edge of \(G\)” and attributes that wording to T-054 and T-056. Choice (i) reads the ban as not covering copy-identification, equivalently contraction of the new joining edge of R-D, which is not an edge of \(G\). This narrower reading does not close contraction-scope.

**S19. W2 (induced-subgraph wording).** Replace the categorical wording only in this qualifier: R-W is not the operation of taking an induced subgraph of \(G\); its output is **not in general** isomorphic to one. The order-11 local non-CE example is obtained by joining a \(K_4\) to a disjoint copy of its R-W output by a bridge at the chosen attachment in the \(K_4\). R-W of the \(K_4\) side is isomorphic to the induced other side.

**S20. W3 (scope of the tests).** T-058 line 87, “No break attempt succeeded against the F0 mathematical claim”, overstates what was tested. Prefer: “None of these non-CE inputs tested the F0 claim.” In particular, none tested V-minimality of a CE. W1–W3 are qualifiers in this new note, not rewrites of T-058.

**S21.** Do not adopt Call 1 CLOSED; contraction-scope remains NOT CLOSED; do not lock; do not encode.