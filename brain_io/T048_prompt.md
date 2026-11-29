# T-048: local structure of the T-046 Track 3 n=24 cubic near-miss packet. Inspiration only.

## Task
From the ACTUAL edge lists below, describe recurring local structure:
- girth appearance;
- how the recorded C16 sits (and how the full C16 set sits);
- whether C8 looks avoidable or forced in small cuts.

Then: at most ONE precise candidate structural statement that could later be proved, or say none is justified.
Do not assert it as a lemma. Do not encode. Do not treat the graphs as counterexamples.

## Packet fact that must not be ignored
The 8 JSON files are NOT 8 distinct graphs.

- Samples 01, 02, 03, 04, 05, 06 have IDENTICAL edge sets (edge_sha256 prefix 883f20eff3f7e17e). They differ only in sa_steps / written_cst / json sha256. So the "preferred recorded-C16-only" class in this packet is ONE graph, called G_pref below, written six times.
- Samples 07, 08 have IDENTICAL edge sets (edge_sha256 prefix cc9612625e3fdfbc). The "C8 contrast" class in this packet is ONE graph, called G_c8 below, written twice.

Do not speak of "six independent preferred graphs" or "a recurring pattern across six samples". Any recurrence claim has sample size 1 vs 1.

All eight JSON files are still labelled near_miss_not_a_counterexample. cycle_detect recorded one cycle per file; that detector is not gold. THEORIST then ran NetworkX `simple_cycles` on these two edge sets and independently re-enumerated exact lengths by backtrack. The two counts agree for every length that was checked. Those counts certify only G_pref and G_c8, not the 102006-file pool (histogram at sample time: recorded-hit sets {"16": 71551, "8": 29762, "8,16": 693}; 0 recorded C4 hits, which is still not an absence proof for the pool).

## Common data
- n = 24, 3-regular, m = 36, simple undirected.
- Vertices labelled 0..23 as in the JSON.

## G_pref = samples 01–06
Recorded cycle_detect hit (verified as a simple cycle in the edge set):
C16: (0, 11, 7, 1, 4, 15, 8, 10, 19, 12, 6, 18, 13, 23, 14, 5)

Edges (36):
(0,5), (0,11), (0,14), (1,4), (1,7), (1,20), (2,3), (2,7), (2,17), (3,9), (3,16), (4,5), (4,15), (5,14), (6,12), (6,18), (6,19), (7,11), (8,10), (8,15), (8,20), (9,11), (9,16), (10,15), (10,19), (12,16), (12,19), (13,18), (13,22), (13,23), (14,23), (17,21), (17,22), (18,23), (20,21), (21,22)

Independent exhaustive simple-cycle counts (this graph only):
C3=6, C4=0, C5=2, C6=4, C7=2, C8=0, C9=10, C10=41, C11=76, C12=98, C13=118, C14=130, C15=138, C16=207, C17=348, C18=470, C19=512, C20=468, C21=336, C22=166, C23=48, C24=6.
So girth 3. No C4 and no C8 ON THIS GRAPH (exhaustive, not a pool claim). Has C16, hence not a CE.

Connectivity of this graph: connected, 3-connected, 3-edge-connected, not 4-connected. No bridge, no cut-vertex. Not bipartite.

The 6 triangles are vertex-disjoint, covering 18 vertices:
(8,10,15), (3,9,16), (13,18,23), (6,12,19), (17,21,22), (0,5,14).
Off-triangle vertices: {1,2,4,7,11,20}.

Contracting each triangle to a vertex yields a 12-vertex 3-regular simple graph H_pref with edges:
(1,7), (1,20), (2,3), (2,7), (2,17), (3,11), (4,0), (4,1), (4,8), (6,3), (6,8), (6,13), (7,11), (11,0), (13,0), (13,17), (20,8), (20,17)
(supervertices named by the least label in the triangle, plus the six off-triangle vertices). This is an observation about G_pref, not a reduction theorem.

Recorded C16:
- Contains four entire triangles: (8,10,15), (13,18,23), (6,12,19), (0,5,14). Misses triangles (3,9,16) and (17,21,22).
- 5 chords: (0,14) span 2, (4,5) span 5, (10,15) span 2, (6,19) span 2, (18,23) span 2. Not induced.
- Vertices off the recorded C16: {2,3,9,16,17,20,21,22}. Induced edges among them: (2,3),(2,17),(3,16),(3,9),(9,16),(17,22),(17,21),(20,21),(21,22). That induced subgraph is the two missed triangles plus a path/pending vertices 2 and 20.

Among all 207 C16s: 4 are chordless/induced; chord-count histogram (0,4), (1,28), (2,120), (3,16), (4,17), (5,22). Every vertex lies on at least one C16 (incidence per vertex from 123 to 158).

C5: (2,3,9,11,7), (1,4,15,8,20).
C6: (0,5,4,1,7,11), (1,4,15,10,8,20), (1,7,2,17,21,20), (2,3,16,9,11,7).
C7: (1,7,2,17,22,21,20), (0,11,7,1,4,5,14).

## G_c8 = samples 07–08
Recorded cycle_detect hit (verified as a simple cycle):
C8: (0, 19, 3, 2, 1, 12, 20, 5), chords (2,19) span 2 and (1,20) span 2. Not induced.

Edges (36):
(0,5), (0,19), (0,22), (1,2), (1,12), (1,20), (2,3), (2,19), (3,4), (3,19), (4,5), (4,11), (5,20), (6,10), (6,18), (6,23), (7,8), (7,10), (7,16), (8,14), (8,16), (9,13), (9,15), (9,18), (10,15), (11,22), (11,23), (12,20), (12,22), (13,17), (13,21), (14,15), (14,17), (16,21), (17,21), (18,23)

Independent exhaustive simple-cycle counts (this graph only):
C3=5, C4=0, C5=7, C6=12, C7=13, C8=17, C9=22, C10=21, C11=14, C12=7, C13=2, and NO cycle of length >= 14. In particular C16=0 ON THIS GRAPH (exhaustive). Still not a CE, because it has C8.

Connectivity: connected, exactly one bridge (11,23). Cut-vertices {11,23}. kappa = lambda = 1. Not 2-connected. Not bipartite. Girth 3.

G_c8 − (11,23) has sides:
- A = {0,1,2,3,4,5,11,12,19,20,22}, n=11, m=16. Degrees in A: 11 has deg 2, all others deg 3. 2-connected, no bridge inside A. C3: (1,12,20), (2,3,19). C4=0. C8=7. C16=0 (and |A|=11 < 16).
- B = {6,7,8,9,10,13,14,15,16,17,18,21,23}, n=13, m=19. Degrees in B: 23 has deg 2, all others deg 3. 2-connected, no bridge inside B. C3: (7,8,16), (6,18,23), (13,17,21). C4=0. C8=10. C16=0 (and |B|=13 < 16).

All 17 C8s of G_c8 lie entirely in A (7) or entirely in B (10). None uses the bridge. Recorded C8 lies in A.

The 17 C8s with chords:
A:
(0,5,4,3,2,1,12,22) chords none
(0,5,20,12,1,2,3,19) chords (1,20,2), (2,19,2)
(0,19,3,2,1,20,12,22) chords (2,19,2), (1,12,2)
(0,19,3,4,5,20,12,22) chords (0,5,4)
(1,2,3,4,11,22,12,20) chords (1,12,2)
(1,2,19,3,4,5,20,12) chords (1,20,2), (2,3,2)
(1,2,19,3,4,11,22,12) chords (2,3,2)
B:
(6,10,7,8,14,15,9,18) chords (10,15,4)
(6,10,7,16,21,13,9,18) chords none
(6,10,15,14,17,13,9,18) chords (9,15,4)
(7,8,14,15,9,13,21,16) chords (8,16,2)
(7,8,14,17,13,9,15,10) chords (14,15,4)
(7,8,16,21,13,9,15,10) chords (7,16,2)
(7,8,16,21,17,14,15,10) chords (7,16,2), (8,14,4)
(7,10,15,9,13,17,21,16) chords (13,21,2)
(7,10,15,14,17,13,21,16) chords (17,21,2)
(8,14,15,9,13,17,21,16) chords (14,17,4), (13,21,2)

Trivial, not a candidate lemma: a simple cycle cannot use a bridge, so every cycle of G_c8 lives in A or in B, and no cycle longer than 13 exists in G_c8. This does NOT say that every cubic n=24 graph with a bridge lacks C16: side sizes of a cubic graph with a bridge are odd, so 11+13 is only one of 3+21, 5+19, 7+17, 9+15, 11+13. A 21-vertex side could in principle contain a C16. Do not upgrade the G_c8 observation.

## What to write
1. S1..Sk: what is actually seen, with quantifiers restricted to G_pref and G_c8.
2. Explicit warning that 01–06 are one graph and 07–08 are one graph.
3. Girth, how recorded C16 sits, whether C8 in G_c8 looks forced by the 1-edge-cut or merely present in both 2-connected sides (and that G_pref shows C8 can be absent even with many C3s, on this one graph).
4. Either one precise CANDIDATE statement with its exact quantifiers and why these two graphs do not prove it, OR a clear "none is justified".
5. Do not encode. Do not call anything VERIFIED_LEMMA.
