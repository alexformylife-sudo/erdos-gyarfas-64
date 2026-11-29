#!/usr/bin/env python3
"""T-050 boundary addendum. Not a proof of S10 or of L42.

Checks only:
- T047-G1 witness that delta(H)=delta(G) is false, while delta(H)>=3 holds
  on every component of a graph with delta>=3;
- the bridge definition (deletion strictly increases the number of components)
  on a disconnected graph, and that a far component of G remains a component
  of G-e;
- the REFEREE weak-holds / strong-fails labelled class;
- cubic weak-closure failure, and that the L42.2 degree conclusion is
  tautological (every degree already 3) rather than the hypothesis being
  impossible.

No tested graph is a CE. V-minimality is never exercised.
Do not encode. Do not lock.

Run (cores 6-7 only):
  taskset -c 6-7 /workspace/erdos64_workspace/venv/bin/python \
    /workspace/erdos64_workspace/proofs/W2_THEO_T-050_selftest.py
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import networkx as nx

ROOT = Path("/workspace/erdos64_workspace")
T042 = ROOT / "proofs/W2_THEO_T-042_lemma_attempt.md"
T042_SHA = "55051f23e94c41afa37ba3a31661372e28a8c56e7ceff40a7b6a9c59552a2eb9"
T042_ST = ROOT / "proofs/W2_THEO_T-042_selftest.py"
T042_ST_SHA = "e0a3d6f22c08f819cfc331252d88c9d912790b174d4027db3174c0041900db90"


def n_comp(g):
    return nx.number_connected_components(g)


def is_bridge(g, e):
    u, v = e
    if not g.has_edge(u, v):
        return False
    h = g.copy()
    h.remove_edge(u, v)
    return n_comp(h) > n_comp(g)


def delta(g):
    return min(dict(g.degree()).values())


def comp_deltas(g):
    return sorted(delta(g.subgraph(c)) for c in nx.connected_components(g))


def main():
    assert hashlib.sha256(T042.read_bytes()).hexdigest() == T042_SHA
    assert hashlib.sha256(T042_ST.read_bytes()).hexdigest() == T042_ST_SHA

    # G1. K4 sqcup K5.
    g = nx.disjoint_union(nx.complete_graph(4), nx.complete_graph(5))
    assert n_comp(g) == 2
    assert delta(g) == 3
    assert comp_deltas(g) == [3, 4]
    assert delta(g) != 4
    for c in nx.connected_components(g):
        h = g.subgraph(c)
        assert delta(h) >= 3
        for x in c:
            assert set(g.neighbors(x)) <= set(c)
            assert h.degree(x) == g.degree(x)
    assert list(nx.bridges(g)) == []
    for e in g.edges():
        assert not is_bridge(g, e)
    # components contain C4, so not CEs
    assert any(len(c) == 4 for c in nx.simple_cycles(g))

    # G2. H = K4 sqcup (K4 --bridge-- K4), labels 0..3, 4..7, 8..11, bridge (4,8).
    A = nx.complete_graph(4)
    B = nx.relabel_nodes(nx.complete_graph(4), {i: i + 4 for i in range(4)})
    C = nx.relabel_nodes(nx.complete_graph(4), {i: i + 8 for i in range(4)})
    H = nx.compose_all([A, B, C])
    H.add_edge(4, 8)
    assert n_comp(H) == 2
    assert is_bridge(H, (4, 8))
    assert {tuple(sorted(e)) for e in nx.bridges(H)} == {(4, 8)}
    H2 = H.copy()
    H2.remove_edge(4, 8)
    assert n_comp(H2) == 3 > n_comp(H)
    comps2 = {frozenset(c) for c in nx.connected_components(H2)}
    far = frozenset(range(4))
    assert far in comps2
    assert far in {frozenset(c) for c in nx.connected_components(H)}
    # u=4, v=8 in the same component of H; far does not contain u
    comp_u = next(c for c in nx.connected_components(H) if 4 in c)
    assert 8 in comp_u and 4 in comp_u
    assert 4 not in far and 8 not in far
    assert delta(H.subgraph(far)) >= 3
    # S1: A, B well-defined distinct components of H-e
    assert 4 not in next(c for c in nx.connected_components(H2) if 8 in c)

    # Better G1/S4 inequality witness: K5 sqcup (K4 --bridge-- K4).
    # Far component has delta 4 > delta(G)=3, so S4 must use >=3, not equality.
    K5 = nx.relabel_nodes(nx.complete_graph(5), {i: i + 12 for i in range(5)})
    M = nx.compose(H, K5)  # still has the K4 on 0..3 AND a K5; remove the far K4
    M.remove_nodes_from(range(4))
    assert n_comp(M) == 2
    assert delta(M) == 3
    assert comp_deltas(M) == [3, 4]
    assert is_bridge(M, (4, 8))
    M2 = M.copy()
    M2.remove_edge(4, 8)
    far5 = frozenset(range(12, 17))
    assert far5 in {frozenset(c) for c in nx.connected_components(M2)}
    assert delta(M.subgraph(far5)) == 4 >= 3
    assert delta(M.subgraph(far5)) != delta(M)

    # Weak holds, strong fails, on the labelled class {K4, K5, K5 sqcup (K4--bridge--K4)}.
    # Uses the same vertex labels as M. Not a CE class.
    F_graphs = [
        nx.complete_graph(4),
        nx.relabel_nodes(nx.complete_graph(5), {i: i + 12 for i in range(5)}),
        M.copy(),
    ]

    def in_F(g):
        # F is a class of abstract graphs, closed up to isomorphism, as in the
        # T-047 witness. Labelled equality would make the two K4 sides of M-e
        # fail membership for an irrelevant labelling reason.
        return any(nx.is_isomorphic(g, f) for f in F_graphs)

    def weak_holds(g):
        if not in_F(g):
            return True
        for e in list(nx.bridges(g)):
            h = g.copy()
            h.remove_edge(*e)
            for c in nx.connected_components(h):
                if not in_F(nx.Graph(g.subgraph(c))):
                    return False
        return True

    def strong_holds(g):
        if not in_F(g):
            return True
        for c in nx.connected_components(g):
            if not in_F(nx.Graph(g.subgraph(c))):
                return False
        return True

    for f in F_graphs:
        assert weak_holds(f)
    assert strong_holds(F_graphs[0]) and strong_holds(F_graphs[1])
    assert not strong_holds(M)
    joined = next(M.subgraph(c).copy() for c in nx.connected_components(M) if 4 in c)
    assert not in_F(joined)
    assert is_bridge(M, (4, 8))

    # G3. Cubic: two once-subdivided K4s joined at subdivision vertices.
    def subd_k4(start):
        g = nx.complete_graph(4)
        g = nx.relabel_nodes(g, {i: i + start for i in range(4)})
        g.remove_edge(start, start + 1)
        s = start + 4
        g.add_edge(start, s)
        g.add_edge(start + 1, s)
        return g, s

    g1, s1 = subd_k4(0)
    g2, s2 = subd_k4(5)
    K = nx.compose(g1, g2)
    K.add_edge(s1, s2)
    assert set(dict(K.degree()).values()) == {3}
    assert is_bridge(K, (s1, s2))
    K2 = K.copy()
    K2.remove_edge(s1, s2)
    sides = [K.subgraph(c).copy() for c in nx.connected_components(K2)]
    assert len(sides) == 2
    for sg in sides:
        assert 2 in dict(sg.degree()).values()
        assert set(dict(sg.degree()).values()) <= {2, 3}
        assert not all(d == 3 for _, d in sg.degree())
    # Degree conclusion of L42.2 is already true of every vertex, hence tautological
    # on this cubic graph; the bridge hypothesis holds.
    assert all(d == 3 for _, d in K.degree())

    print("ALL_ASSERTIONS_PASSED")
    print("T-042 note and selftest sha256 unchanged")
    print("boundary only; no tested graph is a CE; not a proof of L42 or S10")
    return 0


if __name__ == "__main__":
    sys.exit(main())
