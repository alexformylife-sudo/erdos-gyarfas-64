#!/usr/bin/env python3
"""T-059 extra local check of S7 'not an induced subgraph of G'. NOT opus-backed. Not a CE."""
import networkx as nx

def wedge(H, u):
    H1 = nx.relabel_nodes(H, {v: ("c1", v) for v in H})
    H2 = nx.relabel_nodes(H, {v: ("c2", v) for v in H})
    W = nx.compose(H1, H2)
    W.add_node("w")
    for n in list(H1.neighbors(("c1", u))):
        W.add_edge("w", n)
    for n in list(H2.neighbors(("c2", u))):
        W.add_edge("w", n)
    W.remove_node(("c1", u))
    W.remove_node(("c2", u))
    return W

def is_d0(G, u, v):
    H = G.copy()
    H.remove_edge(u, v)
    return nx.number_connected_components(H) > nx.number_connected_components(G)

H = nx.complete_graph(4)
u = 0
W0 = wedge(H, u)
Hp = nx.relabel_nodes(H, {v: ("h", v) for v in H})
Wp = nx.relabel_nodes(W0, {v: ("Wside", v) for v in W0})
G = nx.compose(Hp, Wp)
root_h = ("h", u)
w_in_G = ("Wside", "w")
G.add_edge(root_h, w_in_G)

print("nG", G.number_of_nodes(), "delta", min(d for _, d in G.degree()), "d0", is_d0(G, root_h, w_in_G))
print("has len4", any(len(c) == 4 for c in nx.simple_cycles(G)), "not CE")
Hc = G.subgraph(nx.node_connected_component(G.copy().remove_edge(root_h, w_in_G) or G, root_h) if False else None)

Gc = G.copy(); Gc.remove_edge(root_h, w_in_G)
A = nx.node_connected_component(Gc, root_h)
B = nx.node_connected_component(Gc, w_in_G)
print("a,b,n", len(A), len(B), G.number_of_nodes())
Hside = G.subgraph(A).copy()
W = wedge(Hside, root_h)
print("R-W order", W.number_of_nodes(), "deg w", W.degree("w"), "delta", min(d for _, d in W.degree()))
indB = G.subgraph(B).copy()
print("induced B order", indB.number_of_nodes())
print("R-W iso to G[B]", nx.is_isomorphic(W, indB))
print("R-W iso to some induced subgraph of G?", any(nx.is_isomorphic(W, G.subgraph(s)) for s in [B]))
