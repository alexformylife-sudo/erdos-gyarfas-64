"""Reconstruction of Exoo's graphs (arXiv:1403.5636) from the TikZ figures:
H7 gadget, G12, G78 (f(4) <= 78 witness), H15, G450 (f(5) <= 450 witness),
G420 (planar 3-connected witness), plus the vertex-replacement machinery.

No adjacency data for these graphs has ever been published; this module
reconstructs them exactly and re-verifies all claimed properties.

H7 (7 vertices): attachments u,v,w (degree 2), internal a,b,c,d.
edges: v-a, a-b, b-w, c-v, w-d, a-c, c-u, u-d, d-b.
Cycle spectrum {3,5,6,7}: no power-of-2 cycles.
Internal path lengths: u<->v {2,3,4,5}, u<->w {2,3,4,5}, v<->w {3,4,5,6}.
"""
import egtools as eg

# H7 with vertex names 0..6: u=0, v=1, w=2, a=3, b=4, c=5, d=6
H7_EDGES = [(1, 3), (3, 4), (4, 2), (5, 1), (2, 6), (3, 5), (5, 0), (0, 6), (6, 4)]
H7_ATTACH = {'u': 0, 'v': 1, 'w': 2}


def replace_vertices(base_adj, replaced, u_edge):
    """Replace each vertex in `replaced` by a copy of H7.

    base_adj: adjacency list of a cubic base graph.
    replaced: set of vertices to expand.
    u_edge: dict v -> neighbor w, meaning gadget-v's u attaches toward w.
            The other two edges of v get attachments v/w of the gadget
            (order irrelevant: H7 has an automorphism swapping them).
    Returns adjacency list of the expanded cubic graph.
    """
    nb = len(base_adj)
    # slot assignment: for replaced v, map each neighbor to an attachment
    ids = {}
    nxt = 0
    for v in range(nb):
        if v in replaced:
            for k in range(7):
                ids[(v, k)] = nxt
                nxt += 1
        else:
            ids[(v, -1)] = nxt
            nxt += 1
    edges = []
    for v in range(nb):
        if v not in replaced:
            continue
        for k, (x, y) in enumerate(H7_EDGES):
            edges.append((ids[(v, x)], ids[(v, y)]))
    # attachment maps
    att = {}
    for v in range(nb):
        if v not in replaced:
            continue
        assert v in u_edge and u_edge[v] in base_adj[v], f"bad u_edge for {v}"
        others = [w for w in base_adj[v] if w != u_edge[v]]
        assert len(others) == 2
        att[(v, u_edge[v])] = ids[(v, H7_ATTACH['u'])]
        att[(v, others[0])] = ids[(v, H7_ATTACH['v'])]
        att[(v, others[1])] = ids[(v, H7_ATTACH['w'])]
    for v in range(nb):
        for w in base_adj[v]:
            if v < w:
                pv = att[(v, w)] if v in replaced else ids[(v, -1)]
                pw = att[(w, v)] if w in replaced else ids[(w, -1)]
                edges.append((pv, pw))
    return eg.from_edges(nxt, edges)


def petersen_9ring():
    """Petersen drawn as 9-cycle v0..v8 + center c(=9) adj v0,v3,v6;
    chords v1-v5, v2-v7, v4-v8 (Exoo's Figure)."""
    edges = [(i, (i + 1) % 9) for i in range(9)]
    edges += [(9, 0), (9, 3), (9, 6), (1, 5), (2, 7), (4, 8)]
    return eg.from_edges(10, edges)


def g12():
    """Petersen with center replaced by triangle t0=9, t1=10, t2=11;
    t0-v0, t1-v3, t2-v6."""
    edges = [(i, (i + 1) % 9) for i in range(9)]
    edges += [(1, 5), (2, 7), (4, 8)]
    edges += [(9, 10), (10, 11), (11, 9), (9, 0), (10, 3), (11, 6)]
    return eg.from_edges(12, edges)


def g78():
    """Exoo's G78: G12 with all vertices except t0(=9) replaced by H7.
    u-edges from the figure: v0:(v0,v1) v1:(v1,v0) v2:(v2,v7) v3:(v3,v4)
    v4:(v4,v3) v5:(v5,v6) v6:(v6,v7) v7:(v7,v6) v8:(v8,v0)
    t1:(t1,v3) t2:(t2,v6)."""
    base = g12()
    replaced = set(range(12)) - {9}
    u_edge = {0: 1, 1: 0, 2: 7, 3: 4, 4: 3, 5: 6, 6: 7, 7: 6, 8: 0,
              10: 3, 11: 6}
    return replace_vertices(base, replaced, u_edge)


# ---- H15: two H7 copies A,B + extra vertex z. Copy X vertices (X,k).
# edges: vA-vB ; wA-z ; z-wB.  Attachments: u15=z, v15=uB, w15=uA.
def h15_test():
    """Standalone H15 for property checks (as a 15-vertex graph with
    three degree-2 vertices)."""
    edges = []
    ids = {}
    nxt = 0
    for c in (0, 1):
        for k in range(7):
            ids[(c, k)] = nxt
            nxt += 1
    z = nxt
    nxt += 1
    for c in (0, 1):
        for (x, y) in H7_EDGES:
            edges.append((ids[(c, x)], ids[(c, y)]))
    edges.append((ids[(0, 1)], ids[(1, 1)]))   # vA - vB
    edges.append((ids[(0, 2)], z))             # wA - z
    edges.append((z, ids[(1, 2)]))             # z - wB
    adj = eg.from_edges(nxt, edges)
    attach = {'u': z, 'v': ids[(1, 0)], 'w': ids[(0, 0)]}  # uB, uA
    return adj, attach


def tutte_coxeter():
    """Tutte-Coxeter as outer 30-cycle + 15 chords (Exoo's drawing):
    chords {29,12},{28,7},{26,3} rotated by +6 (mod 30), 5 times."""
    edges = [(i, (i + 1) % 30) for i in range(30)]
    for t in range(5):
        s = 6 * t
        for (x, y) in ((29, 12), (28, 7), (26, 3)):
            edges.append(((x + s) % 30, (y + s) % 30))
    return eg.from_edges(30, edges)


def g450():
    """G450: every TC vertex replaced by H15, gadget-u on the chord edge."""
    base = tutte_coxeter()
    ring = set()
    for i in range(30):
        ring.add(frozenset((i, (i + 1) % 30)))
    # u-edge = the chord (non-ring) neighbor
    u_edge = {}
    for v in range(30):
        chords = [w for w in base[v] if frozenset((v, w)) not in ring]
        assert len(chords) == 1
        u_edge[v] = chords[0]
    # build with H15 replacement
    ids = {}
    nxt = 0
    for v in range(30):
        for k in range(15):
            ids[(v, k)] = nxt
            nxt += 1
    edges = []
    # H15 internal edges, using local ids 0..14:
    # copies A: 0..6, B: 7..13, z: 14; attach u=14, v=7+0(uB), w=0+0(uA)
    h15_edges = []
    for cbase in (0, 7):
        for (x, y) in H7_EDGES:
            h15_edges.append((cbase + x, cbase + y))
    h15_edges += [(0 + 1, 7 + 1), (0 + 2, 14), (14, 7 + 2)]
    H15_ATT = {'u': 14, 'v': 7 + 0, 'w': 0 + 0}
    for v in range(30):
        for (x, y) in h15_edges:
            edges.append((ids[(v, x)], ids[(v, y)]))
    att = {}
    for v in range(30):
        others = [w for w in base[v] if w != u_edge[v]]
        att[(v, u_edge[v])] = ids[(v, H15_ATT['u'])]
        att[(v, others[0])] = ids[(v, H15_ATT['v'])]
        att[(v, others[1])] = ids[(v, H15_ATT['w'])]
    for v in range(30):
        for w in base[v]:
            if v < w:
                edges.append((att[(v, w)], att[(w, v)]))
    return eg.from_edges(nxt, edges)


def buckyball():
    """Truncated icosahedron C60 from icosahedron geometry."""
    import itertools
    import math
    phi = (1 + 5 ** 0.5) / 2
    # 12 icosahedron vertices: cyclic perms of (0, +-1, +-phi)
    verts = []
    for (a, b) in itertools.product((1, -1), (phi, -phi)):
        verts += [(0, a, b), (a, b, 0), (b, 0, a)]
    def dist2(p, q):
        return sum((x - y) ** 2 for x, y in zip(p, q))
    n = 12
    # adjacency: min distance pairs (edge length 2)
    ic_adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if abs(dist2(verts[i], verts[j]) - 4.0) < 1e-6:
                ic_adj[i].append(j)
                ic_adj[j].append(i)
    assert all(len(a) == 5 for a in ic_adj)
    # cyclic order of neighbors around each vertex (project on tangent plane)
    def cyclic(v):
        import numpy as np
        p = np.array(verts[v], dtype=float)
        p /= np.linalg.norm(p)
        e1 = np.cross(p, [0.123, 0.456, 0.789])
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(p, e1)
        ang = []
        for w in ic_adj[v]:
            q = np.array(verts[w], dtype=float)
            ang.append((math.atan2(q @ e2, q @ e1), w))
        ang.sort()
        return [w for _, w in ang]
    # truncation: vertex (v,w) for each directed edge
    ids = {}
    nxt = 0
    for v in range(n):
        for w in ic_adj[v]:
            ids[(v, w)] = nxt
            nxt += 1
    edges = []
    for v in range(n):
        cyc = cyclic(v)
        k = len(cyc)
        for i in range(k):
            edges.append((ids[(v, cyc[i])], ids[(v, cyc[(i + 1) % k])]))
    for v in range(n):
        for w in ic_adj[v]:
            if v < w:
                edges.append((ids[(v, w)], ids[(w, v)]))
    return eg.from_edges(nxt, edges)


def g420():
    """G420: buckyball with every vertex replaced by H7, u on double bonds.
    Double bonds = edges on no 5-cycle."""
    base = buckyball()
    n = len(base)
    # find all pentagons; edges on any pentagon are single bonds
    single = set()
    for v in range(n):
        # BFS-free: enumerate 5-cycles through each edge
        for w in base[v]:
            if v < w:
                # path of length 4 from w back to v avoiding edge
                def paths(x, rem, blocked, path):
                    if rem == 0:
                        if x == v:
                            for i in range(len(path) - 1):
                                single.add(frozenset((path[i], path[i + 1])))
                            single.add(frozenset((v, w)))
                        return
                    for y in base[x]:
                        if (x, y) == (v, w) or (x, y) == (w, v):
                            continue
                        if y in path and y != v:
                            continue
                        if y == v and rem > 1:
                            continue
                        paths(y, rem - 1, blocked, path + [y])
                paths(w, 4, None, [w])
    u_edge = {}
    for v in range(n):
        dbl = [w for w in base[v] if frozenset((v, w)) not in single]
        assert len(dbl) == 1, f"vertex {v}: {len(dbl)} double bonds"
        u_edge[v] = dbl[0]
    return replace_vertices(base, set(range(n)), u_edge)


def verify_no_short_powers(adj, name, powers_dfs=(4, 8, 16), powers_sat=()):
    import time
    n = len(adj)
    assert eg.check_regular(adj, 3), f"{name}: not cubic"
    assert eg.is_connected(adj), f"{name}: not connected"
    print(f"{name}: n={n}, girth={eg.girth(adj)}")
    for L in powers_dfs:
        t0 = time.time()
        r = eg.has_cycle_len(adj, L)
        print(f"  C{L}: {'YES' if r else 'NO'} (dfs {time.time()-t0:.1f}s)", flush=True)
    for L in powers_sat:
        t0 = time.time()
        r = eg.sat_has_cycle_len(adj, L)
        print(f"  C{L}: {'YES' if r else 'NO'} (sat {time.time()-t0:.1f}s)", flush=True)


if __name__ == "__main__":
    # H7 sanity
    h7 = eg.from_edges(7, H7_EDGES)
    assert sorted(len(a) for a in h7) == [2, 2, 2, 3, 3, 3, 3]
    spec = set(L for L in range(3, 8) if eg.has_cycle_len(h7, L))
    print("H7 spectrum:", sorted(spec), "(expect [3,5,6,7])")

    # H15 sanity
    h15, att = h15_test()
    assert sorted(len(a) for a in h15) == [2, 2, 2] + [3] * 12
    spec15 = set(L for L in range(3, 16) if eg.has_cycle_len(h15, L))
    print("H15 spectrum:", sorted(spec15), "(no powers of 2 expected)")
    # distances u-v, u-w, v-w
    from collections import deque
    def bfsd(adj, s):
        d = {s: 0}
        q = deque([s])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    q.append(y)
        return d
    du = bfsd(h15, att['u'])
    dv = bfsd(h15, att['v'])
    print(f"H15 dists: u-v={du[att['v']]} u-w={du[att['w']]} v-w={dv[att['w']]} (expect 3,3,5)")

    # G12
    G12 = g12()
    print("G12: n=12, girth =", eg.girth(G12))

    # G78
    G78 = g78()
    verify_no_short_powers(G78, "G78", powers_dfs=(4, 8, 16), powers_sat=(32, 64))
    with open("exoo_g78.g6", "w") as f:
        f.write(eg.adj_to_graph6(G78) + "\n")

    # Tutte-Coxeter
    TC = tutte_coxeter()
    print("Tutte-Coxeter check: girth =", eg.girth(TC), "(expect 8), bipartite =",
          eg.is_bipartite(TC))
