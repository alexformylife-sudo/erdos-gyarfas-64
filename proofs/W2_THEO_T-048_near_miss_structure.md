# W2 T-048: local structure of the T-046 n=24 cubic near-miss packet

- Author: THEORIST
- Written: 2026-11-29, Asia/Shanghai (CST, UTC+8)
- Claim level of this file: **CANDIDATE_RESULT**, and every structural remark inside it is at most **EMPIRICAL** about two named finite graphs, or **HEURISTIC_INSIGHT**. There is **no CANDIDATE_LEMMA** in this file.
- **Inspiration only. Not a theorem. Not a lemma. Not a counterexample. Not a bound. Not to be encoded.**
- External brain: one call, `gpt-6.2-sol`, `--reasoning-effort high`, output `brain_io/T048_gpt62sol_high_out.md`. No second call. No `--emergency`. No model switch. Did not read `.env.secret`. Did not print `EXT_API_KEY`.
- Did not write into `near_misses/`. Did not signal any Track PID. Did not encode. Did not lock L42, Lemma 2.1, Cor 2.2, Thm 2.3, Thm 2.5, C1–C4, or any C2/C4 refinement. Those statements are **not used as hypotheses** below.
- Packet: `runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet/`
- Report read: `reports/W2_EXP_T-046_near_miss_sample.md`
- Self-check (these eight files only): `proofs/W2_THEO_T-048_selftest.py` → `ALL_ASSERTIONS_PASSED`

## 0. Status in one paragraph

The eight packet JSON files contain **two** distinct edge-sets, not eight. Samples 01–06 are six writes of one cubic n=24 graph \(G_{\rm pref}\). Samples 07–08 are two writes of one cubic n=24 graph \(G_{\rm c8}\). Both remain `near_miss_not_a_counterexample`. Independent exhaustive simple-cycle enumeration on these two graphs agrees with NetworkX `simple_cycles` and shows: \(G_{\rm pref}\) has girth 3, no \(C_4\), no \(C_8\), and 207 copies of \(C_{16}\); \(G_{\rm c8}\) has girth 3, no \(C_4\), 17 copies of \(C_8\), a unique bridge, and no cycle of length \(\ge 14\) (so no \(C_{16}\)). Those spectra certify **these two graphs only**. They do not certify the 102006-file Track 3 pool, and they do not prove that a recorded “C16-only” or “C8-only” profile is a cycle spectrum. **No precise candidate structural statement is justified** by a one-versus-one comparison of near-misses.

## 1. Labels that stay in force

S0. Quantifiers. Every count below is a count in \(G_{\rm pref}\) or in \(G_{\rm c8}\), or a count of JSON files in the packet directory. None of it is a count of isomorphism types in the Track 3 pool.

S1. Source labels. Each of the eight JSON files has `"label": "near_miss_not_a_counterexample"` and `"claim_level": "EMPIRICAL_OBSERVATION"`. T-046 recorded `cycle_profile_cycle_detect_not_gold`. A recorded hit is one simple cycle that `cycle_detect` reported. It is not gold, and it is not the set of all cycles of that length.

S2. Detector versus enumerator. For each of the eight files, the recorded vertex list is a simple cycle in that file’s edge set (self-test). That does **not** make the recorded hit-length set equal to the cycle spectrum. On \(G_{\rm pref}\) the recorded profile is \(\{16\}\) and the exhaustive spectrum also has no \(C_4\) and no \(C_8\), but it has 207 cycles of length 16, not one. On \(G_{\rm c8}\) the recorded profile is \(\{8\}\) and the exhaustive spectrum has 17 cycles of length 8 and none of length 16. Agreement on “no recorded \(C_4\)/\(C_8\)” for \(G_{\rm pref}\) is an accident of this one graph, not a validation of `cycle_detect` on the pool. T-046 itself reports 0 recorded \(C_4\) hits among 102006 files at sample time, with `timed_out_lengths` empty, and still does not call that an absence proof. This note does not either.

S3. Not counterexamples. A graph is a counterexample to Erdős–Gyárfás only if it is finite, simple, undirected, has \(\delta\ge 3\), and has no simple cycle of length \(2^k\) for any \(k\ge 2\). \(G_{\rm pref}\) has a \(C_{16}\). \(G_{\rm c8}\) has a \(C_8\). Neither is a counterexample. Heuristic non-discovery of a clean graph is not absence of a counterexample at n=24.

## 2. The packet is two graphs

S4. File hashes of the eight JSON files (sha256), matching T-046 `manifest.json` and the self-test:

| packet | sha256 | sa_steps | recorded hits | edge-set |
|---|---|---|---|---|
| 01 | `872c5bf8a0ef5fe8ff43539133a24fb693c73853acdf544026931c135679fe59` | 6091200 | [16] | \(G_{\rm pref}\) |
| 02 | `95169163e087d24265c0fb5b007e3be94c22fe49fa1316311d5b12f36827044a` | 8953200 | [16] | \(G_{\rm pref}\) |
| 03 | `0ec3d2a14ac66435a42c9f70419fd02856b58a3509a13aa2bcc578dcf425adde` | 11815200 | [16] | \(G_{\rm pref}\) |
| 04 | `adb56f33268ed10de24713df8428bfe6d950204fe8e5194d55d5dd8e7c5171d3` | 14677200 | [16] | \(G_{\rm pref}\) |
| 05 | `dd159dc190b45a054b6877e1ce7ba197b2edb57fbaa62869ae0622c05a5f5aea` | 17539200 | [16] | \(G_{\rm pref}\) |
| 06 | `3799a8ac019a446daca9c09128e733d41f6b4a0650f1c9b4c4c975c17e6dd348` | 20401200 | [16] | \(G_{\rm pref}\) |
| 07 | `0efd906bf50c059762dbdd8e10c7a991db2969f653301cbdac36c08cdd01d660` | 138800 | [8] | \(G_{\rm c8}\) |
| 08 | `3c78dc0d79d5021cbc6ff87417bf98d8d3eb102fe99f8b9d2332af74117e5ced` | 6091000 | [8] | \(G_{\rm c8}\) |

S5. Edge-set identity. Sorting each file’s undirected edges and hashing the tuple gives prefix `883f20eff3f7e17e` for 01–06 and prefix `cc9612625e3fdfbc` for 07–08. Pairwise, 01–06 have identical edge lists; 07–08 have identical edge lists. \(G_{\rm pref}\) is not isomorphic to \(G_{\rm c8}\). T-046’s spread-by-`sa_steps` therefore did not produce six independent preferred graphs or two independent contrast graphs. Any “recurring across the six preferred samples” sentence would be a recurrence of one graph with itself.

S6. Common data of both edge-sets: n=24, 3-regular, m=36, connected, not bipartite, girth 3. Regularity here is a fact about these two files. It is not an assumption that a minimal counterexample is 3-regular.

## 3. \(G_{\rm pref}\) (samples 01–06)

Edges:
(0,5), (0,11), (0,14), (1,4), (1,7), (1,20), (2,3), (2,7), (2,17), (3,9), (3,16), (4,5), (4,15), (5,14), (6,12), (6,18), (6,19), (7,11), (8,10), (8,15), (8,20), (9,11), (9,16), (10,15), (10,19), (12,16), (12,19), (13,18), (13,22), (13,23), (14,23), (17,21), (17,22), (18,23), (20,21), (21,22).

Recorded `cycle_detect` hit, verified as a simple cycle:
\(C_{16}^{\rm rec}=(0,11,7,1,4,15,8,10,19,12,6,18,13,23,14,5)\).

S7. Connectivity of this graph. Connected, no bridge, no cut-vertex, vertex-connectivity 3, edge-connectivity 3, not 4-connected. This is not a statement about minimal counterexamples.

S8. Exhaustive simple-cycle counts on this graph only, matching NetworkX `simple_cycles` and an independent backtrack:

| length | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 6 | 0 | 2 | 4 | 2 | 0 | 10 | 41 | 76 | 98 | 118 | 130 | 138 | 207 | 348 | 470 | 512 | 468 | 336 | 166 | 48 | 6 |

So girth is 3, and this graph has no \(C_4\) and no \(C_8\). That is not a pool claim.

S9. Triangles. The six 3-cycles are vertex-disjoint and cover 18 vertices:
\((0,5,14),\ (3,9,16),\ (6,12,19),\ (8,10,15),\ (13,18,23),\ (17,21,22)\).
Off-triangle vertices: \(\{1,2,4,7,11,20\}\). Because the graph is cubic and the triangles are vertex-disjoint, each triangle is incident to exactly three edges that leave it. Those three edges form a 3-edge cut separating the triangle from the rest of the graph. The graph still has no \(C_8\). So, **in this one graph**, the presence of six triangles and six 3-edge cuts of that kind does not force a \(C_8\).

S10. How the recorded \(C_{16}\) sits.
- It contains four entire triangles: \((0,5,14),\ (6,12,19),\ (8,10,15),\ (13,18,23)\). It misses \((3,9,16)\) and \((17,21,22)\).
- It has five chords: \((0,14)\) span 2, \((10,15)\) span 2, \((6,19)\) span 2, \((18,23)\) span 2, and \((4,5)\) span 5. It is not induced. The four span-2 chords are exactly the third edge of each of the four traversed triangles.
- Vertices off \(C_{16}^{\rm rec}\): \(\{2,3,9,16,17,20,21,22\}\). The induced subgraph on them is the two missed triangles, the path \(3-2-17\) joining them, and the pendant edge \(20-21\) at 21. (Vertices 2 and 20 also have edges into the recorded cycle.)
- Contract each triangle of \(G_{\rm pref}\) to a vertex, named by the least label in the triangle. The result \(H_{\rm pref}\) is a simple 3-regular graph on 12 vertices with 18 edges. The recorded \(C_{16}\) projects to the 8-cycle \((0,11,7,1,4,8,6,13)\) in \(H_{\rm pref}\). This is an observation about this contraction of this graph. It is not a reduction theorem, and it is not Lemma 2.1.
- On the recorded route, independently replacing any subset of the four triangle traversals \(v_{i-1},v_i,v_{i+1}\) by the chord \(v_{i-1}v_{i+1}\) yields a simple cycle of length in \(\{12,13,14,15,16\}\), never length 8. So **this** recorded \(C_{16}\), together with its triangle shortcuts, does not by itself produce a \(C_8\). That does not explain why the rest of the graph also has no \(C_8\).

S11. The recorded \(C_{16}\) is not typical of the 207. Chord-count histogram of all \(C_{16}\)s: 0 chords: 4; 1: 28; 2: 120; 3: 16; 4: 17; 5: 22. Four of the 207 are induced. Every vertex lies on at least one \(C_{16}\) (per-vertex incidence from 123 to 158). Looking only at the recorded hit would have overstated how chordal “the” \(C_{16}\) is.

S12. Short odd and even cycles other than \(C_3\), for the record:
- \(C_5\): \((1,4,15,8,20),\ (2,3,9,11,7)\).
- \(C_6\): \((0,5,4,1,7,11),\ (1,4,15,10,8,20),\ (1,7,2,17,21,20),\ (2,3,16,9,11,7)\).
- \(C_7\): \((0,11,7,1,4,5,14),\ (1,7,2,17,22,21,20)\).

## 4. \(G_{\rm c8}\) (samples 07–08)

Edges:
(0,5), (0,19), (0,22), (1,2), (1,12), (1,20), (2,3), (2,19), (3,4), (3,19), (4,5), (4,11), (5,20), (6,10), (6,18), (6,23), (7,8), (7,10), (7,16), (8,14), (8,16), (9,13), (9,15), (9,18), (10,15), (11,22), (11,23), (12,20), (12,22), (13,17), (13,21), (14,15), (14,17), (16,21), (17,21), (18,23).

Recorded `cycle_detect` hit, verified as a simple cycle:
\(C_8^{\rm rec}=(0,19,3,2,1,12,20,5)\), with chords \((2,19)\) span 2 and \((1,20)\) span 2. Not induced.

S13. Connectivity of this graph. Unique bridge \((11,23)\). Cut-vertices \(\{11,23\}\). Vertex-connectivity 1, edge-connectivity 1. Not 2-connected. Do not treat this as evidence about whether a minimal counterexample can have a bridge.

S14. Exhaustive simple-cycle counts on this graph only:

| length | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | \(\ge 14\) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 5 | 0 | 7 | 12 | 13 | 17 | 22 | 21 | 14 | 7 | 2 | 0 |

So girth is 3, there is no \(C_4\), there are 17 copies of \(C_8\), and there is no \(C_{16}\). Still not a counterexample, because of the \(C_8\)s. The five triangles are vertex-disjoint and cover 15 vertices:
\((1,12,20),\ (2,3,19),\ (6,18,23),\ (7,8,16),\ (13,17,21)\).

S15. The 1-edge cut. Let \(A=\{0,1,2,3,4,5,11,12,19,20,22\}\) and \(B=\{6,7,8,9,10,13,14,15,16,17,18,21,23\}\). Then \(G_{\rm c8}-(11,23)\) has exactly the components \(G[A]\) and \(G[B]\).
- \(A\): n=11, m=16. Degree of 11 in \(G[A]\) is 2; every other vertex has degree 3. 2-connected, no bridge in \(G[A]\). Two triangles, no \(C_4\), seven \(C_8\)s, no \(C_{16}\) (also \(|A|=11<16\)).
- \(B\): n=13, m=19. Degree of 23 in \(G[B]\) is 2; every other vertex has degree 3. 2-connected, no bridge in \(G[B]\). Three triangles, no \(C_4\), ten \(C_8\)s, no \(C_{16}\) (also \(|B|=13<16\)).

S16. A simple cycle cannot use a bridge. Therefore every cycle of \(G_{\rm c8}\) lies entirely in \(A\) or entirely in \(B\), the 17 \(C_8\)s split as 7+10, none of them uses \((11,23)\), and every cycle has length at most 13. The recorded \(C_8\) lies in \(A\). This is the ordinary bridge fact applied to this graph. It is not a new lemma.

S17. Does the 1-edge cut force a \(C_8\), or only localize it? In this graph the cut localizes cycles and, because the sides have 11 and 13 vertices, it also forbids \(C_{16}\). It does **not** show that a \(C_8\) is forced. Each of the two 2-connected sides already contains \(C_8\)s, including one induced \(C_8\) on each side:
- in \(A\): \((0,5,4,3,2,1,12,22)\);
- in \(B\): \((6,10,7,16,21,13,9,18)\).
\(G_{\rm pref}\) is a cubic n=24 graph with no bridge and no \(C_8\), so “cubic n=24” does not force \(C_8\). \(G_{\rm pref}\) has no bridge, so it does not test whether a cubic n=24 graph with a bridge can avoid \(C_8\). Sample size of “cubic n=24 with a bridge” in this packet is one, and that one has \(C_8\) on both sides.

S18. Do not upgrade “this bridge forbids \(C_{16}\)”. For a 3-regular graph with a bridge, each side \(S\) of the bridge has one vertex of degree 2 in \(G[S]\) and the rest of degree 3, so \(3(|S|-1)+2\) is even and \(|S|\) is odd. For n=24 the possible side pairs are \(3+21,\ 5+19,\ 7+17,\ 9+15,\ 11+13\). A cycle cannot use the bridge, so a \(C_{16}\) is possible only if some side has at least 16 vertices, i.e. only for \(3+21,\ 5+19,\ 7+17\). Both \(9+15\) and \(11+13\) forbid a \(C_{16}\) in that graph. The brain prompt said only that a 21-vertex side could in principle contain a \(C_{16}\), which is true, but it understated that \(9+15\) also cannot contain a \(C_{16}\). Even after that correction, “cubic n=24 plus a bridge implies no \(C_{16}\)” is **false as a general statement**, because it fails to cover \(3+21,\ 5+19,\ 7+17\). No example of those three splits is in this packet. Nothing here proves or disproves existence of a \(C_{16}\) in such a side.

S19. The 17 \(C_8\)s of \(G_{\rm c8}\), with chords (span in parentheses). All verified in the self-test as the full set.

In \(A\):
- \((0,5,4,3,2,1,12,22)\) none
- \((0,5,20,12,1,2,3,19)\) \((1,20,2),\ (2,19,2)\)
- \((0,19,3,2,1,20,12,22)\) \((2,19,2),\ (1,12,2)\)
- \((0,19,3,4,5,20,12,22)\) \((0,5,4)\)
- \((1,2,3,4,11,22,12,20)\) \((1,12,2)\)
- \((1,2,19,3,4,5,20,12)\) \((1,20,2),\ (2,3,2)\)
- \((1,2,19,3,4,11,22,12)\) \((2,3,2)\)

In \(B\):
- \((6,10,7,8,14,15,9,18)\) \((10,15,4)\)
- \((6,10,7,16,21,13,9,18)\) none
- \((6,10,15,14,17,13,9,18)\) \((9,15,4)\)
- \((7,8,14,15,9,13,21,16)\) \((8,16,2)\)
- \((7,8,14,17,13,9,15,10)\) \((14,15,4)\)
- \((7,8,16,21,13,9,15,10)\) \((7,16,2)\)
- \((7,8,16,21,17,14,15,10)\) \((7,16,2),\ (8,14,4)\)
- \((7,10,15,9,13,17,21,16)\) \((13,21,2)\)
- \((7,10,15,14,17,13,21,16)\) \((17,21,2)\)
- \((8,14,15,9,13,17,21,16)\) \((14,17,4),\ (13,21,2)\)

## 5. Candidate statement

**None is justified.**

S20. Why not. The preferred class in the packet is one graph. The contrast class is one graph. Both have \(\delta=3\), both have girth 3, both have no \(C_4\), and they differ in connectivity, in the presence of \(C_8\), and in the presence of \(C_{16}\). That is not enough to isolate a mechanism that would later be proved for an infinite class, or even for all cubic n=24 graphs. In particular the following tempting sentences are **not** proposed, and are not supported:

- “A cubic n=24 near-miss that records only \(C_{16}\) is \(C_4\)-free and \(C_8\)-free.” False as a reading of the packet: the six preferred files are one graph, and `cycle_detect` is not gold on the other 71551 recorded-C16-only files.
- “Six vertex-disjoint triangles, or a 3-edge cut around a triangle, force or forbid a \(C_8\).” \(G_{\rm pref}\) has six such triangles and no \(C_8\); \(G_{\rm c8}\) has five and has \(C_8\). No forcing direction is visible.
- “A bridge forces a \(C_8\), or forbids a \(C_{16}\), in a cubic n=24 graph.” The cut forbids \(C_{16}\) only for side pairs \(9+15\) and \(11+13\) (S18). Forcing of \(C_8\) is not shown even in \(G_{\rm c8}\) (S17).
- “The recorded \(C_{16}\) is how \(C_{16}\) sits in these graphs.” It is one of 207, and it is at the high-chord end of the histogram (S11).

S21. External-brain conclusion, adopted after the checks in §3–§4 and the S18 correction. `brain_io/T048_gpt62sol_high_out.md` S1–S6 also says that no candidate structural statement is justified by this pair. THEORIST did not upgrade that sentence and did not add a candidate of its own. Call 2 was not used.

S22. Encoding ban. Nothing in this file is a solver constraint, a pruning rule, or a locked lemma. Do not encode “no C8 when six triangles”, “bridge implies no C16”, “recorded C16-only implies C4-free”, or the 11+13 / 9+15 side arithmetic, into Track A or Track 3.

## 6. Boundary self-checks (not a general proof)

These are checks of the two packet graphs and of the elementary bridge arithmetic. They are not boundary tests of a lemma, because no lemma is proposed.

B1. Non-isomorphic pair, one 3-connected and bridgeless, one of connectivity 1 with a bridge. Mixed connectivity inside the packet, both cubic. No mixed-degree graph and no disconnected graph is in the packet; none was invented.

B2. \(G_{\rm pref}\): C4=0 and C8=0 by two independent exhaustive enumerators. Still has 207 C16s, so not a CE. Recorded C16 projects to an 8-cycle of the triangle-contraction, and triangle-shortcuts of that C16 give lengths 12–16 only.

B3. \(G_{\rm c8}\): unique bridge, sides 11 and 13, all 17 C8s inside the sides, max cycle length 13. Not a CE.

B4. Cubic bridge-side parity: n_i odd; n=24 side pairs as in S18; C16 possible only if some side has size at least 16.

B5. All eight JSON labels remain `near_miss_not_a_counterexample`. File sha256 values match the manifest.

Reproduce: `/workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/proofs/W2_THEO_T-048_selftest.py`

## 7. What this does not do

- Does not close or reopen the T-042 contraction-scope residual.
- Does not lock or originate L42.
- Does not treat finite computation as a proof of the conjecture, or as an absence proof for the Track 3 pool.
- Does not recommend a Track A encoding.
