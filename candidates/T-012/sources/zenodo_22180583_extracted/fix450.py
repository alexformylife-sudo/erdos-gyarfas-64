"""Repair Exoo's G450: his u-on-chord rule fails because Tutte-Coxeter
contains ring/chord-ALTERNATING 8-cycles (his consecutive-outer-edges lemma
is false). Fix: choose u-edges so that NO 8-cycle of TC is 'all-u'
(every vertex's u-edge lying on the cycle).

With exact H15 path sets, visits have min 3 (u-pairs) / 5 (v-w), so an
8-cycle with >= 1 v-w visit expands to >= 8 + 7*3 + 5 = 34 > 32, and
longer TC cycles expand to >= 12 + 12*3 = 48 > 32. C16: >= 8+24 = 32 > 16.
So the fixed G450 has no 4/8/16/32-cycles: f(5) <= 450 restored.
"""
import egtools as eg
from exoo_graphs import tutte_coxeter, h15_test, H7_EDGES
from gadget_design import enum_cycles_upto
from gadget_lib import all_simple_path_lengths

# exact H15 pair sets
h15, att = h15_test()
S_uv = all_simple_path_lengths(h15, att['u'], att['v'])
S_uw = all_simple_path_lengths(h15, att['u'], att['w'])
S_vw = all_simple_path_lengths(h15, att['v'], att['w'])
print("H15 exact sets: u-v", sorted(S_uv), " u-w", sorted(S_uw),
      " v-w", sorted(S_vw), flush=True)

TC = tutte_coxeter()
cyc8 = [c for c in enum_cycles_upto(TC, 8) if len(c[0]) == 8]
print(f"TC 8-cycles: {len(cyc8)}", flush=True)

# SAT: pick u_edge[v] (one of 3 neighbors) s.t. every 8-cycle has a vertex
# with u-edge off the cycle.
from pysat.formula import IDPool
from pysat.solvers import Cadical195
pool = IDPool()

def U(v, w):
    return pool.id(('u', v, w))

cnf = []
for v in range(30):
    lits = [U(v, w) for w in TC[v]]
    cnf.append(lits)
    for i in range(3):
        for j in range(i + 1, 3):
            cnf.append([-lits[i], -lits[j]])
for verts, edges in cyc8:
    cl = []
    for idx, x in enumerate(verts):
        prv = verts[(idx - 1) % 8]
        nxt = verts[(idx + 1) % 8]
        off = [w for w in TC[x] if w != prv and w != nxt]
        assert len(off) == 1
        cl.append(U(x, off[0]))
    cnf.append(cl)

with Cadical195(bootstrap_with=cnf) as s:
    ok = s.solve()
    print("orientation exists:", ok, flush=True)
    assert ok
    model = set(l for l in s.get_model() if l > 0)
    u_edge = {}
    for v in range(30):
        for w in TC[v]:
            if U(v, w) in model:
                u_edge[v] = w
print("u_edge:", u_edge, flush=True)

# count: how many chords vs ring u-edges
ring = set(frozenset((i, (i + 1) % 30)) for i in range(30))
nch = sum(1 for v, w in u_edge.items() if frozenset((v, w)) not in ring)
print(f"u on chord: {nch}/30", flush=True)

# build fixed G450
ids = {}
nxt = 0
for v in range(30):
    for k in range(15):
        ids[(v, k)] = nxt
        nxt += 1
edges = []
h15_edges = []
for cbase in (0, 7):
    for (x, y) in H7_EDGES:
        h15_edges.append((cbase + x, cbase + y))
h15_edges += [(0 + 1, 7 + 1), (0 + 2, 14), (14, 7 + 2)]
H15_ATT = {'u': 14, 'v': 7 + 0, 'w': 0 + 0}
for v in range(30):
    for (x, y) in h15_edges:
        edges.append((ids[(v, x)], ids[(v, y)]))
attm = {}
for v in range(30):
    others = [w for w in TC[v] if w != u_edge[v]]
    attm[(v, u_edge[v])] = ids[(v, H15_ATT['u'])]
    attm[(v, others[0])] = ids[(v, H15_ATT['v'])]
    attm[(v, others[1])] = ids[(v, H15_ATT['w'])]
for v in range(30):
    for w in TC[v]:
        if v < w:
            edges.append((attm[(v, w)], attm[(w, v)]))
G = eg.from_edges(nxt, edges)
print(f"fixed G450: n={len(G)} cubic={eg.check_regular(G,3)} "
      f"connected={eg.is_connected(G)}", flush=True)
with open("g450_fixed.g6", "w") as f:
    f.write(eg.adj_to_graph6(G) + "\n")

import time
for L in (4, 8, 16):
    t0 = time.time()
    r = eg.has_cycle_len(G, L)
    print(f"fixed G450 C{L}: {'YES *** BROKEN' if r else 'NO'} (dfs {time.time()-t0:.0f}s)",
          flush=True)
t0 = time.time()
r = eg.sat_has_cycle_len(G, 32)
print(f"fixed G450 C32: {'YES *** BROKEN' if r else 'NO'} (sat {time.time()-t0:.0f}s)",
      flush=True)
for L in (64, 128, 256):
    t0 = time.time()
    r = eg.sat_has_cycle_len(G, L)
    print(f"fixed G450 C{L}: {'YES' if r else 'NO — f({0}) candidate!'} "
          f"(sat {time.time()-t0:.0f}s)", flush=True)
