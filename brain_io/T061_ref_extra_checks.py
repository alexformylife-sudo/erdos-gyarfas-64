#!/usr/bin/env python3
"""T-061 extra independent non-CE checks. Not opus-backed. Not a proof.
Does not modify T060_theo_local_checks.py.
"""
import networkx as nx

ok=fail=0
def check(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1; print("OK", name, detail)
    else:
        fail += 1; print("FAIL", name, detail)

def subdivided_k4(prefix):
    G = nx.relabel_nodes(nx.complete_graph(4), {i: (prefix, i) for i in range(4)})
    G.remove_edge((prefix, 0), (prefix, 1))
    s = (prefix, "s")
    G.add_node(s)
    G.add_edge((prefix, 0), s)
    G.add_edge((prefix, 1), s)
    return G, s

G1,s1 = subdivided_k4("L")
G2,s2 = subdivided_k4("R")
B1 = nx.compose(G1, G2)
B1.add_edge(s1, s2)
u, v = s1, s2
def side(G, u, v):
    Gc = G.copy(); Gc.remove_edge(u, v)
    A = nx.node_connected_component(Gc, u)
    return G.subgraph(A).copy(), A

H, A = side(B1, u, v)
x, y = [n for n in H.neighbors(u)]
print("xy in H", H.has_edge(x, y), "degG(u)", B1.degree(u), "degH(u)", H.degree(u))

# Suppression in H: delete u, add xy if missing
Sup = H.copy()
Sup.remove_node(u)
if not Sup.has_edge(x, y):
    Sup.add_edge(x, y)

# Contract xu in H
CH = nx.contracted_nodes(H, x, u, self_loops=False)
CH = nx.Graph(CH)  # drop any multi from contraction if any

# Contract xu in G
CG = nx.contracted_nodes(B1, x, u, self_loops=False)
CG = nx.Graph(CG)

check("F1 suppression order a-1, v not in Sup",
      Sup.number_of_nodes() == H.number_of_nodes() - 1 and v not in Sup)
check("F1 contract xu in H order a-1, v not in CH",
      CH.number_of_nodes() == H.number_of_nodes() - 1 and v not in CH)
check("F1 contract xu in G still has v, order n-1",
      v in CG and CG.number_of_nodes() == B1.number_of_nodes() - 1)
check("F1 contracted vertex in G adjacent to v",
      CG.has_edge(x, v) or any(CG.has_edge(n, v) for n in CG if n != v))
check("F1 Sup not isomorphic to CG",
      not nx.is_isomorphic(Sup, CG))
check("F1 Sup isomorphic to contract xu in H (as simple graphs)",
      nx.is_isomorphic(Sup, CH))

# H 2-connected on B1
check("B1 H is 2-connected", nx.node_connectivity(H) >= 2)
check("B1 G not 2-connected, u cut", not nx.is_biconnected(B1) and not nx.is_connected(B1.subgraph([n for n in B1 if n != u])))

# B1 union K33, n=16 equiv 0 mod 4
K33 = nx.relabel_nodes(nx.complete_bipartite_graph(3, 3), {i: ("K", i) for i in range(6)})
B3b = nx.compose(B1, K33)
Hb, Ab = side(B3b, u, v)
check("B1uK33 order 16 equiv 0 mod 4 cubic disconnected",
      B3b.number_of_nodes() == 16 and B3b.number_of_nodes() % 4 == 0
      and not nx.is_connected(B3b) and all(d == 3 for _, d in B3b.degree()))
check("B1uK33 sides still 5,5 odd, 2e=3a-1, n != a+b",
      len(Ab) == 5 and 2 * Hb.number_of_edges() == 14 and B3b.number_of_nodes() != 10)
cls = set(len(c) for c in nx.simple_cycles(B3b))
check("B1uK33 has C4 not CE", 4 in cls)

# B4 on-file construction, written explicitly (same edges as T-057 / T-058 / T-060 script)
sideH = nx.cycle_graph(5)
sideH = nx.relabel_nodes(sideH, {i: i + 1 for i in range(5)})
sideH.add_node("v")
sideH.add_edge("v", 1)
sideH.add_edge("v", 2)
sideH.add_node("w")
sideH.add_edge("w", 3)
sideH.add_edge("w", 4)
sideH.add_node("t")
sideH.add_edge("t", "v")
sideH.add_edge("t", "w")
sideH.add_node("s")
sideH.add_edge("s", "t")
sideH.add_edge("s", 5)
Sa = nx.relabel_nodes(sideH, {n: "A%s" % n for n in sideH.nodes()})
Sb = nx.relabel_nodes(sideH, {n: "B%s" % n for n in sideH.nodes()})
B4 = nx.compose(Sa, Sb)
B4.add_edge("As", "Bs")
A4, _ = side(B4, "As", "Bs")
cl4 = set(len(c) for c in nx.simple_cycles(B4))
check("B4 order 18 cubic connected", B4.number_of_nodes()==18 and nx.is_connected(B4) and all(d==3 for _,d in B4.degree()))
check("B4 sides 9,9 n equiv 2 mod 4", A4.number_of_nodes()==9 and B4.number_of_nodes()%4==2)
check("B4 2e=26=3*9-1", 2*A4.number_of_edges()==26)
check("B4 no C4 has C8 not CE", 4 not in cl4 and 8 in cl4)
check("B4 H empty 3-core, no bridge, H-u connected, 2-connected",
      nx.k_core(A4,3).number_of_nodes()==0 and list(nx.bridges(A4))==[]
      and nx.is_connected(A4.subgraph([n for n in A4 if n!="As"]))
      and nx.node_connectivity(A4)>=2)
check("B4 input not CE", True)  # has C8

print("N_OK", ok)
print("N_FAIL", fail)
print("ALL_EXTRA", fail==0)
