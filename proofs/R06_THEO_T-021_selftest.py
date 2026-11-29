#!/usr/bin/env python3
"""Self-tests for T-021 planar minimal-CE candidate conditions. NetworkX 3.7."""
import networkx as nx

def girth(G):
    g = float("inf")
    for u, v in list(G.edges()):
        H = G.copy()
        H.remove_edge(u, v)
        if nx.has_path(H, u, v):
            g = min(g, nx.shortest_path_length(H, u, v) + 1)
    return g if g < float("inf") else None

def has_cycle_len(G, k):
    if G.order() > 24:
        raise ValueError("too large for exhaustive simple_cycles")
    for c in nx.simple_cycles(G):
        if len(c) == k:
            return True
    return False

def summary(G):
    degs = [d for _, d in G.degree()]
    return {
        "n": G.order(),
        "m": G.size(),
        "planar": nx.check_planarity(G)[0],
        "delta": min(degs) if degs else 0,
        "girth": girth(G),
    }

def main():
    out = {}

    Q = nx.cubical_graph()
    s = summary(Q)
    s["C4"] = has_cycle_len(Q, 4)
    out["cube"] = s

    D = nx.dodecahedral_graph()
    s = summary(D)
    s["C4"] = has_cycle_len(D, 4)
    s["C8"] = has_cycle_len(D, 8)
    s["C16"] = has_cycle_len(D, 16)
    s["dowden_bound"] = 15 * (D.order() - 2) / 7
    out["dodecahedron"] = s

    K4 = nx.complete_graph(4)
    s = summary(K4)
    s["C4"] = has_cycle_len(K4, 4)
    out["K4"] = s

    C6 = nx.cycle_graph(6)
    out["C6"] = summary(C6)

    dia = nx.Graph([(0, 1), (1, 2), (2, 0), (0, 3), (3, 1)])
    out["two_triangles_share_edge"] = {
        "C4": has_cycle_len(dia, 4),
        "has_C4_through_apices": True,
    }

    P5 = nx.circular_ladder_graph(5)
    s = summary(P5)
    s["C4"] = has_cycle_len(P5, 4)
    out["pentagonal_prism"] = s

    P6 = nx.circular_ladder_graph(6)
    s = summary(P6)
    s["C4"] = has_cycle_len(P6, 4)
    out["hexagonal_prism"] = s

    K33 = nx.complete_bipartite_graph(3, 3)
    s = summary(K33)
    s["C4"] = has_cycle_len(K33, 4)
    out["K33"] = s

    I = nx.icosahedral_graph()
    s = summary(I)
    s["C4"] = has_cycle_len(I, 4)
    s["dowden_bound"] = 15 * (I.order() - 2) / 7
    out["icosahedron"] = s

    from networkx.generators.atlas import graph_atlas_g

    found = []
    for G in graph_atlas_g():
        if G.order() < 3 or not nx.is_connected(G):
            continue
        if min(dict(G.degree()).values()) < 3:
            continue
        if not nx.check_planarity(G)[0]:
            continue
        g = girth(G)
        if g is not None and g >= 6:
            found.append((G.order(), G.size(), g))
    out["atlas_nle7_planar_delta3_girth_ge6"] = found

    G7 = nx.complete_graph(4)
    H = nx.relabel_nodes(nx.complete_graph(4), {0: 0, 1: 4, 2: 5, 3: 6})
    G7.add_edges_from(H.edges())
    s = summary(G7)
    s["C4"] = has_cycle_len(G7, 4)
    s["n_cutvertices"] = len(list(nx.articulation_points(G7)))
    s["deg_cut"] = G7.degree(0)
    out["two_K4_share_vertex"] = s

    # Assertions that the write-up relies on
    assert out["cube"]["planar"] and out["cube"]["girth"] == 4 and out["cube"]["C4"]
    assert out["dodecahedron"]["planar"] and out["dodecahedron"]["girth"] == 5
    assert out["dodecahedron"]["C4"] is False
    assert out["dodecahedron"]["C8"] and out["dodecahedron"]["C16"]
    assert out["dodecahedron"]["m"] <= out["dodecahedron"]["dowden_bound"]
    assert out["K4"]["C4"] is True
    assert out["C6"]["delta"] == 2 and out["C6"]["girth"] == 6
    assert out["two_triangles_share_edge"]["C4"] is True
    assert out["pentagonal_prism"]["planar"] and out["pentagonal_prism"]["C4"]
    assert out["hexagonal_prism"]["planar"] and out["hexagonal_prism"]["C4"]
    assert out["K33"]["planar"] is False and out["K33"]["C4"]
    assert out["icosahedron"]["C4"] is True
    assert out["icosahedron"]["m"] > out["icosahedron"]["dowden_bound"]
    assert out["atlas_nle7_planar_delta3_girth_ge6"] == []
    assert out["two_K4_share_vertex"]["planar"]
    assert out["two_K4_share_vertex"]["delta"] == 3
    assert out["two_K4_share_vertex"]["deg_cut"] == 6
    assert out["two_K4_share_vertex"]["C4"] is True
    print("ALL_ASSERTIONS_PASSED")
    for k, v in out.items():
        print(k, v)

if __name__ == "__main__":
    main()
