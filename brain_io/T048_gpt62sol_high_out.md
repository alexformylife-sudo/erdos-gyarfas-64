<think>**Checking quotient girth**

**Tracing recorded C16 projection**

**Checking 3-edge cuts**

**Checking cycle summary**

</think>

**S1 — Scope.** Samples 01–06 are six writes of **one graph, \(G_{\rm pref}\)**; samples 07–08 are two writes of **one graph, \(G_{\rm c8}\)**. This is a one-versus-one comparison. The recorded hits are not cycle spectra. The two agreeing exhaustive enumerations certify these two graphs only, not the 102006-file pool; zero recorded \(C_4\) hits there do not prove absence. Both graphs are near misses, not counterexamples.

**S2 — Girth.** Both graphs have girth 3 and no \(C_4\). Their triangles are vertex-disjoint: six cover 18 vertices of \(G_{\rm pref}\), and five cover 15 vertices of \(G_{\rm c8}\). Each triangle in \(G_{\rm pref}\) has a three-edge boundary, since each of its vertices has one edge leaving it. None of those cuts is accompanied by a \(C_8\) anywhere in that graph.

**S3 — The recorded \(C_{16}\).** In \(G_{\rm pref}\) it traverses four whole triangles. Four of its five chords shortcut those triangle traversals; the fifth is \((4,5)\), of span 5. After triangle contraction, the recorded cycle follows the 8-cycle \(0,11,7,1,4,8,6,13,0\). Independently taking or not taking the four triangle shortcuts gives lengths 12 through 16 on that route, not 8. Off the recorded cycle, the two missed triangles are joined by \(3-2-17\), with \(20\) attached to \(21\).

**S4 — All \(C_{16}\)s.** The recorded cycle is at the high-chord end, not representative: among the 207 \(C_{16}\)s of \(G_{\rm pref}\), the counts for 0 through 5 chords are \(4,28,120,16,17,22\). Every vertex lies on a \(C_{16}\), with incidences ranging from 123 to 158. In particular, there are four induced \(C_{16}\)s, despite the recorded one having five chords.

**S5 — What the one-edge cut explains.** In \(G_{\rm c8}\), no cycle uses the bridge \((11,23)\), so the 11- and 13-vertex sides rule out a \(C_{16}\) **in this graph**. The bridge localizes the \(C_8\)s but does not explain their existence: the two 2-connected sides contain seven and ten, respectively, with one induced \(C_8\) on each side. The recorded one is on the 11-vertex side and has two chords. The \(11+13\) split is specific to this graph, not a general consequence of having a bridge.

**S6 — Avoidability and candidate.** \(G_{\rm pref}\) shows that six triangles and three-edge cuts can coexist with no \(C_8\). Since it has no bridge, it does not test whether a \(C_8\) can be avoided under a one-edge cut. In \(G_{\rm c8}\), \(C_8\) is present on both sides, not shown to be forced by the cut. **No candidate structural statement is justified by this pair.**