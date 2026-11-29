#!/usr/bin/env python3
"""Self-tests for T-027 repair of T-021 planar minimal-CE candidate conditions. NetworkX 3.7.
Extends the T-021 script; original script left in place.
"""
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

    # T-027: three K4s sharing u, plus a fourth K4 attached to u by a bridge.
    # Counterexample to the withdrawn T-021 path-and-cycle step, not to Euler.
    G = nx.Graph()
    u = 0
    # three K4s on {u, a_i, a_i+1, a_i+2} with disjoint triads
    blocks = []
    vid = 1
    for _ in range(3):
        triad = [vid, vid + 1, vid + 2]
        vid += 3
        blocks.append(triad)
        for a, b in ((u, triad[0]), (u, triad[1]), (u, triad[2]),
                     (triad[0], triad[1]), (triad[1], triad[2]), (triad[0], triad[2])):
            G.add_edge(a, b)
    w = vid
    vid += 1
    far = [vid, vid + 1, vid + 2]
    for a, b in ((w, far[0]), (w, far[1]), (w, far[2]),
                 (far[0], far[1]), (far[1], far[2]), (far[0], far[2])):
        G.add_edge(a, b)
    G.add_edge(u, w)  # the unique bridge
    s = summary(G)
    s["C4"] = has_cycle_len(G, 4)
    bridges = {(min(x, y), max(x, y)) for x, y in nx.bridges(G)}
    s["is_bridge_uw"] = (min(u, w), max(u, w)) in bridges
    s["n_bridges"] = len(bridges)
    # residual neighbours of u in the first two blocks have no u-avoiding path
    a, b = blocks[0][0], blocks[1][0]
    H = G.copy()
    H.remove_node(u)
    s["no_path_a_b_in_G_minus_u"] = not nx.has_path(H, a, b)
    s["u_is_cut"] = u in set(nx.articulation_points(G))
    out["three_K4_share_u_plus_bridge_K4"] = s

    # T-027: simple contraction of a triangular edge need not keep delta>=3,
    # even in a C4-free graph. Explicit n=10 plane graph (see the T-027 note).
    H = nx.Graph()
    H.add_edges_from([
        (0, 1), (0, 2), (0, 7), (0, 8), (1, 2), (1, 6),
        (2, 3), (3, 5), (3, 9), (4, 5), (4, 6), (4, 8),
        (5, 6), (5, 9), (7, 8), (7, 9),
    ])
    sH = summary(H)
    sH["C4"] = has_cycle_len(H, 4)
    sH["common_nbrs_01"] = sorted(set(H.neighbors(0)) & set(H.neighbors(1)))
    sH["deg2"] = H.degree(2)
    C = H.copy()
    for nbr in list(C.neighbors(1)):
        if nbr != 0:
            C.add_edge(0, nbr)
    C.remove_node(1)
    sH["after_contract_01_delta"] = min(d for _, d in C.degree())
    sH["after_contract_01_deg2"] = C.degree(2)
    out["c4free_triangle_contract"] = sH

    K4 = nx.complete_graph(4)
    Ck = K4.copy()
    for nbr in list(Ck.neighbors(1)):
        if nbr != 0:
            Ck.add_edge(0, nbr)
    Ck.remove_node(1)
    out["K4_edge_contract_delta"] = min(d for _, d in Ck.degree())

    # T-027: cubic comparison 3n/2 < 15(n-2)/7 iff n>=8
    def cubic_strict(n):
        return (3 * n) / 2 < 15 * (n - 2) / 7
    out["cubic_comparison"] = {n: cubic_strict(n) for n in range(4, 21, 2)}

    assert out["three_K4_share_u_plus_bridge_K4"]["planar"]
    assert out["three_K4_share_u_plus_bridge_K4"]["delta"] == 3
    assert out["three_K4_share_u_plus_bridge_K4"]["n_bridges"] == 1
    assert out["three_K4_share_u_plus_bridge_K4"]["is_bridge_uw"]
    assert out["three_K4_share_u_plus_bridge_K4"]["no_path_a_b_in_G_minus_u"]
    assert out["three_K4_share_u_plus_bridge_K4"]["u_is_cut"]
    assert out["three_K4_share_u_plus_bridge_K4"]["girth"] == 3
    assert out["c4free_triangle_contract"]["planar"]
    assert out["c4free_triangle_contract"]["delta"] == 3
    assert out["c4free_triangle_contract"]["C4"] is False
    assert out["c4free_triangle_contract"]["girth"] == 3
    assert out["c4free_triangle_contract"]["common_nbrs_01"] == [2]
    assert out["c4free_triangle_contract"]["deg2"] == 3
    assert out["c4free_triangle_contract"]["after_contract_01_deg2"] == 2
    assert out["c4free_triangle_contract"]["after_contract_01_delta"] == 2
    assert out["K4_edge_contract_delta"] == 2
    assert out["cubic_comparison"][4] is False
    assert out["cubic_comparison"][6] is False
    assert all(out["cubic_comparison"][n] for n in range(8, 21, 2))
    print("ALL_ASSERTIONS_PASSED")
    for k, v in out.items():
        print(k, v)

if __name__ == "__main__":
    main()
