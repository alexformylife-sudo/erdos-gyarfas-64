"""Enumerate ALL small cubic-completion gadgets and their exact
attachment-path-length sets, then run exact-set design searches.

Vertex gadget on m vertices: attachments {0,1,2} of degree 2, rest degree 3,
connected, internal cycle spectrum avoiding powers of 2 (i.e. no C4, C8
for m <= 15). A base vertex replaced by such a gadget contributes, to any
base cycle through it entering via neighbor-pair (x,y), an additive length
from the exact set S_{ij} (simple path lengths between the corresponding
attachments). Sums of sets = Minkowski sums (bitmask ints).

The expansion contains cycle length T iff some base cycle C has
T - len(C) in the Minkowski sum of its visit sets. Exact both ways.
"""
import sys
import time
from itertools import combinations
import networkx as nx
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
import egtools as eg


def all_simple_path_lengths(adj, s, t):
    """Set of lengths of simple s-t paths (in edges)."""
    out = set()
    n = len(adj)
    onp = [False] * n
    onp[s] = True

    def dfs(u, d):
        for v in adj[u]:
            if v == t:
                out.add(d + 1)
                continue
            if not onp[v]:
                onp[v] = True
                dfs(v, d + 1)
                onp[v] = False

    dfs(s, 0)
    return out


def enum_vertex_gadgets(m, verbose=False):
    """All gadgets on m vertices up to attachment-respecting isomorphism."""
    assert m % 2 == 1
    pool = IDPool()

    def E(u, v):
        a, b = min(u, v), max(u, v)
        return pool.id(('e', a, b))

    cnf = []
    for v in range(m):
        lits = [E(v, u) for u in range(m) if u != v]
        bound = 2 if v < 3 else 3
        eq = CardEnc.equals(lits=lits, bound=bound, vpool=pool,
                            encoding=EncType.seqcounter)
        cnf.extend(eq.clauses)
    # no C4
    for quad in combinations(range(m), 4):
        a, b, c, d = quad
        for (p, q, r, s) in ((a, b, c, d), (a, c, b, d), (a, b, d, c)):
            cnf.append([-E(p, q), -E(q, r), -E(r, s), -E(s, p)])
    # no C8 (only possible when m >= 8)
    if m >= 8:
        from itertools import permutations
        for octet in combinations(range(m), 8):
            a0 = octet[0]
            rest = octet[1:]
            seen = set()
            for perm in permutations(rest):
                if perm[0] > perm[-1]:
                    continue  # direction dedupe
                cyc = (a0,) + perm
                cnf.append([-E(cyc[i], cyc[(i + 1) % 8]) for i in range(8)])
    evars = [E(u, v) for u in range(m) for v in range(u + 1, m)]
    found = []
    with Cadical195(bootstrap_with=cnf) as s:
        while s.solve():
            model = set(l for l in s.get_model() if l > 0)
            adj = [[] for _ in range(m)]
            for u in range(m):
                for v in range(u + 1, m):
                    if E(u, v) in model:
                        adj[u].append(v)
                        adj[v].append(u)
            s.add_clause([(-x if x in model else x) for x in evars])
            if not eg.is_connected(adj):
                continue
            G = nx.Graph()
            for u in range(m):
                G.add_node(u, att=(u < 3))
                for v in adj[u]:
                    if u < v:
                        G.add_edge(u, v)
            nm = nx.algorithms.isomorphism.categorical_node_match('att', False)
            if any(nx.is_isomorphic(G, H, node_match=nm) for H in found):
                continue
            found.append(G)
    out = []
    for G in found:
        adj = [sorted(G.neighbors(v)) for v in range(m)]
        sets = {}
        ok = True
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            sets[(i, j)] = frozenset(all_simple_path_lengths(adj, i, j))
        # internal spectrum check (against powers of 2)
        for L in (4, 8):
            if L <= m and eg.has_cycle_len(adj, L):
                ok = False
        if ok:
            out.append((adj, sets))
            if verbose:
                print(f"  gadget m={m}: pair sets "
                      f"{sorted(sets[(0,1)])} {sorted(sets[(0,2)])} {sorted(sets[(1,2)])}",
                      flush=True)
    return out


def mask(S):
    x = 0
    for v in S:
        x |= 1 << v
    return x


def minkowski(a, b, cap=64):
    out = 0
    bb = b
    x = a
    v = 0
    while x:
        if x & 1:
            out |= bb
        bb <<= 1
        x >>= 1
        v += 1
    return out & ((1 << cap) - 1)


if __name__ == "__main__":
    for m in (5, 7, 9):
        t0 = time.time()
        gads = enum_vertex_gadgets(m, verbose=True)
        print(f"m={m}: {len(gads)} gadgets ({time.time()-t0:.0f}s)", flush=True)
        import pickle
        with open(f"gadgets_{m}.pkl", "wb") as f:
            pickle.dump([(adj, {k: set(v) for k, v in sets.items()})
                         for adj, sets in gads], f)
