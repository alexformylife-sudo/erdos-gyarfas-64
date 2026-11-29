"""Enumerate 2-attachment edge gadgets: m vertices (m even), attachments
{0,1} of degree 2, rest degree 3, connected.
For each: exact set S of simple 0-1 path lengths, and internal cycle
spectrum. A gadget spliced into every edge of a cubic base G expands each
base cycle of length l to exactly {sum of l values from S}; internal cycles
appear unchanged.

Target: gadget with S = {3,5} (or {3}, {5}, {3,7}...) and internal spectrum
avoiding powers of 2. With S={3,5}: odd base cycles -> all-odd expansions
(never a power of 2); even l safe iff no 2^k in [3l, 5l].
"""
import sys
import time
from itertools import combinations
import networkx as nx
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical195
import egtools as eg
from gadget_lib import all_simple_path_lengths


def enum_edge_gadgets(m, verbose=True):
    pool = IDPool()

    def E(u, v):
        a, b = min(u, v), max(u, v)
        return pool.id(('e', a, b))

    cnf = []
    for v in range(m):
        lits = [E(v, u) for u in range(m) if u != v]
        bound = 2 if v < 2 else 3
        eq = CardEnc.equals(lits=lits, bound=bound, vpool=pool,
                            encoding=EncType.seqcounter)
        cnf.extend(eq.clauses)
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
            # property filter FIRST (cheap), iso-dedupe only survivors
            spec = set(L for L in range(3, m + 1) if eg.has_cycle_len(adj, L))
            if any(L in spec for L in (4, 8, 16)):
                continue
            S = all_simple_path_lengths(adj, 0, 1)
            G = nx.Graph()
            for u in range(m):
                G.add_node(u, att=(u < 2))
                for v in adj[u]:
                    if u < v:
                        G.add_edge(u, v)
            nm = nx.algorithms.isomorphism.categorical_node_match('att', False)
            if any(nx.is_isomorphic(G, H, node_match=nm) for H, _, _ in found):
                continue
            found.append((G, S, spec))
            if verbose:
                narrow = max(S) < 2 * min(S)
                print(f"  m={m}: S={sorted(S)} spectrum={sorted(spec)} POWER-FREE"
                      f"{' *** NARROW ***' if narrow else ''}", flush=True)
    out = []
    for G, S, spec in found:
        adj = [sorted(G.neighbors(v)) for v in range(m)]
        out.append((adj, S, spec, True))
    return out


if __name__ == "__main__":
    ms = [int(x) for x in sys.argv[1:]] or [10]
    for m in ms:
        t0 = time.time()
        gads = enum_edge_gadgets(m)
        print(f"m={m}: {len(gads)} power-free gadgets ({time.time()-t0:.0f}s)",
              flush=True)
        import pickle
        with open(f"edge_gadgets_{m}.pkl", "wb") as f:
            pickle.dump([(adj, set(S), set(spec)) for adj, S, spec, _ in gads], f)
