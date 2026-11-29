#!/usr/bin/env python3
"""T-042 boundary self-tests for candidate lemma L42. Not a proof.

These graphs are not claimed to be CEs. They check the degree arithmetic
of a bridge cut, the failure of cubic closure, and a disconnected
bridgeless graph. NetworkX 3.7.
"""
import networkx as nx

assert nx.__version__.startswith("3."), nx.__version__


def once_subdivided_k4(prefix):
    g = nx.complete_graph(4)
    g = nx.relabel_nodes(g, {i: f"{prefix}{i}" for i in g})
    s = f"{prefix}s"
    g.add_node(s)
    u, v = f"{prefix}0", f"{prefix}1"
    g.remove_edge(u, v)
    g.add_edges_from([(u, s), (s, v)])
    return g, s


def components_after_bridge(g, e):
    h = g.copy()
    h.remove_edge(*e)
    assert not nx.is_connected(h)
    return [h.subgraph(c).copy() for c in nx.connected_components(h)]


def test_s6_mixed_bridge():
    """K4 joined by a bridge to the subdivision vertex of a once-subdivided K4.
    Endpoints have degrees 4 and 3. Only the deg-4 side keeps delta 3.
    """
    left = nx.relabel_nodes(nx.complete_graph(4), {i: f"L{i}" for i in range(4)})
    right, s = once_subdivided_k4("R")
    g = nx.union(left, right)
    e = ("L0", s)
    g.add_edge(*e)
    assert list(nx.bridges(g)) == [e] or set(map(tuple, map(sorted, nx.bridges(g)))) == {tuple(sorted(e))}
    assert g.degree("L0") == 4 and g.degree(s) == 3
    sides = components_after_bridge(g, e)
    deltas = sorted(min(d for _, d in side.degree()) for side in sides)
    assert deltas == [2, 3], deltas
    # K4 side is not a CE (has C3 and C4)
    k4_side = next(side for side in sides if min(d for _, d in side.degree()) == 3)
    assert any(len(c) in (3, 4, 8, 16) for c in nx.simple_cycles(k4_side) if len(c) <= 16)


def test_two_k4_both_ends_deg4():
    g = nx.union(
        nx.relabel_nodes(nx.complete_graph(4), {i: f"A{i}" for i in range(4)}),
        nx.relabel_nodes(nx.complete_graph(4), {i: f"B{i}" for i in range(4)}),
    )
    e = ("A0", "B0")
    g.add_edge(*e)
    assert g.degree("A0") == 4 and g.degree("B0") == 4
    assert set(map(tuple, map(sorted, nx.bridges(g)))) == {tuple(sorted(e))}
    sides = components_after_bridge(g, e)
    assert all(min(d for _, d in side.degree()) == 3 for side in sides)
    assert all(nx.is_isomorphic(side, nx.complete_graph(4)) for side in sides)


def test_bipartite_mixed_k34_bridge():
    """Two copies of K_{3,4}, bridge between degree-4 vertices.
    Bipartite, mixed degree, both sides keep delta 3, endpoints degree 5.
    """
    h = nx.complete_bipartite_graph(3, 4)
    assert set(d for _, d in h.degree()) == {3, 4}
    g = nx.union(h, h, rename=("P", "Q"))
    e = ("P0", "Q0")
    g.add_edge(*e)
    assert nx.bipartite.is_bipartite(g)
    assert g.degree("P0") == 5 and g.degree("Q0") == 5
    assert set(map(tuple, map(sorted, nx.bridges(g)))) == {tuple(sorted(e))}
    sides = components_after_bridge(g, e)
    assert all(min(d for _, d in side.degree()) == 3 for side in sides)
    assert all(nx.bipartite.is_bipartite(side) for side in sides)
    # sides have C4, so not CEs; L2.1's odd-cycle conclusion cannot hold here
    assert all(any(len(c) == 4 for c in nx.simple_cycles(side)) for side in sides)
    assert nx.bipartite.is_bipartite(g) and not any(len(c) % 2 == 1 for c in nx.simple_cycles(g))


def test_cubic_closure_fails():
    """Bridge between subdivision vertices of two once-subdivided K4s.
    Cubic, both ends degree 3, each side has delta 2, so G[A] is not cubic.
    """
    u, us = once_subdivided_k4("U")
    v, vs = once_subdivided_k4("V")
    g = nx.union(u, v)
    e = (us, vs)
    g.add_edge(*e)
    assert set(d for _, d in g.degree()) == {3}
    assert set(map(tuple, map(sorted, nx.bridges(g)))) == {tuple(sorted(e))}
    sides = components_after_bridge(g, e)
    assert all(min(d for _, d in side.degree()) == 2 for side in sides)
    assert all(set(d for _, d in side.degree()) == {2, 3} for side in sides)


def test_disconnected_bridgeless_not_forced_by_weak_closure():
    """K4 disjoint union K5 is disconnected and bridgeless.
    Weak bridge-component closure is vacuous on this graph.
    """
    g = nx.disjoint_union(nx.complete_graph(4), nx.complete_graph(5))
    assert not nx.is_connected(g)
    assert list(nx.bridges(g)) == []
    comps = [g.subgraph(c).copy() for c in nx.connected_components(g)]
    assert sorted(len(c) for c in comps) == [4, 5]
    assert all(min(d for _, d in c.degree()) >= 3 for c in comps)


def test_l21_bipartite_odd_cycle_impossible():
    """Any bipartite graph has no odd cycle, hence no cycle of length 2^k+1."""
    for n, m in [(3, 3), (3, 4), (4, 5)]:
        g = nx.complete_bipartite_graph(n, m)
        assert nx.bipartite.is_bipartite(g)
        assert all(len(c) % 2 == 0 for c in nx.simple_cycles(g))
        assert min(d for _, d in g.degree()) >= 3


def test_cubic_contraction_degree():
    """Contracting a non-triangle edge of a cubic triangle-free graph yields deg(v_e)=4."""
    g = nx.complete_bipartite_graph(3, 3)
    assert set(d for _, d in g.degree()) == {3}
    assert nx.triangles(g) == {v: 0 for v in g}
    e = (0, 3)
    h = nx.contracted_edge(g, e, self_loops=False)
    # contracted_edge may leave a MultiGraph; convert
    if isinstance(h, nx.MultiGraph):
        h = nx.Graph(h)
    ve = 0  # contracted_edge keeps the first endpoint as the contracted vertex by default? check
    # safer: identify the unique degree-4 vertex among images
    degs = sorted(d for _, d in h.degree())
    assert 4 in degs, degs
    assert min(degs) >= 3
    assert not set(d for _, d in h.degree()) == {3}


if __name__ == "__main__":
    test_s6_mixed_bridge()
    test_two_k4_both_ends_deg4()
    test_bipartite_mixed_k34_bridge()
    test_cubic_closure_fails()
    test_disconnected_bridgeless_not_forced_by_weak_closure()
    test_l21_bipartite_odd_cycle_impossible()
    test_cubic_contraction_degree()
    print("ALL_ASSERTIONS_PASSED")
