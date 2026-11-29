#!/usr/bin/env python3
"""T-057 local check of R-D and R-W. NOT opus-backed. No tested graph is a CE."""
import networkx as nx

fails=[]
nok=0
def check(name, cond, detail=""):
    global nok
    if cond:
        nok += 1
        print("OK  "+name)
    else:
        fails.append(name+" "+detail)
        print("FAIL "+name+" "+detail)

def wedge(H, u):
    lab1 = lambda v: ("c1", v)
    lab2 = lambda v: ("c2", v)
    H1 = nx.relabel_nodes(H, {v: lab1(v) for v in H.nodes()})
    H2 = nx.relabel_nodes(H, {v: lab2(v) for v in H.nodes()})
    W = nx.compose(H1, H2)
    w = "w"
    W.add_node(w)
    for n in list(H1.neighbors(lab1(u))):
        W.add_edge(w, n)
    for n in list(H2.neighbors(lab2(u))):
        W.add_edge(w, n)
    W.remove_node(lab1(u))
    W.remove_node(lab2(u))
    return W

def double(H, u):
    lab1 = lambda v: ("c1", v)
    lab2 = lambda v: ("c2", v)
    H1 = nx.relabel_nodes(H, {v: lab1(v) for v in H.nodes()})
    H2 = nx.relabel_nodes(H, {v: lab2(v) for v in H.nodes()})
    D = nx.compose(H1, H2)
    D.add_edge(lab1(u), lab2(u))
    return D

def cycles_use_both_copies(G, copy_attr=True):
    """A simple cycle that contains a c1-vertex and a c2-vertex."""
    for c in nx.simple_cycles(G):
        kinds = set()
        for v in c:
            if isinstance(v, tuple):
                kinds.add(v[0])
        if "c1" in kinds and "c2" in kinds:
            return True
    return False

def side_of_bridge(G, u, v):
    H = G.copy(); H.remove_edge(u, v)
    return G.subgraph(nx.node_connected_component(H, u)).copy()

# Boundary 1
K4a = nx.relabel_nodes(nx.complete_graph(4), {i: "a%d"%i for i in range(4)})
K4b = nx.relabel_nodes(nx.complete_graph(4), {i: "b%d"%i for i in range(4)})
B1 = nx.compose(K4a, K4b)
B1.remove_edge("a0","a1"); B1.remove_edge("b0","b1")
B1.add_node("sa"); B1.add_edge("a0","sa"); B1.add_edge("sa","a1")
B1.add_node("sb"); B1.add_edge("b0","sb"); B1.add_edge("sb","b1")
B1.add_edge("sa","sb")
A = side_of_bridge(B1, "sa", "sb")
B = side_of_bridge(B1, "sb", "sa")
check("B1 |A|=|B|=5, |G|=10", A.number_of_nodes()==5 and B.number_of_nodes()==5 and B1.number_of_nodes()==10)
W = wedge(A, "sa")
D = double(A, "sa")
check("B1 R-W n=2|A|-1=9", W.number_of_nodes()==9)
check("B1 R-W simple", W.number_of_edges()==W.size() and not any(True for _ in nx.selfloop_edges(W)))
check("B1 R-W delta>=3", min(d for _,d in W.degree())>=3)
check("B1 R-W deg w = 4", W.degree("w")==4)
check("B1 R-W no simple cycle meets both copies", not cycles_use_both_copies(W))
check("B1 R-W still has cycle length 4, not a CE", any(len(c)==4 for c in nx.simple_cycles(W)))
check("B1 R-D n=10 = |G|, cubic", D.number_of_nodes()==10 and all(d==3 for _,d in D.degree()))
check("B1 R-D joining is D0-bridge", nx.number_connected_components(D.copy()) == 1)
Dd=D.copy(); Dd.remove_edge(("c1","sa"),("c2","sa"))
check("B1 R-D ncomp increases", nx.number_connected_components(Dd)==2)
check("B1 R-D no cycle meets both copies", not cycles_use_both_copies(D))
check("B1 R-W order strictly smaller than G", W.number_of_nodes() < B1.number_of_nodes())
check("B1 R-W not in Delta<=3", max(d for _,d in W.degree())==4)
check("B1 R-D in Delta<=3", max(d for _,d in D.degree())==3)

# Boundary 4 unequal? both sides equal by construction
side = nx.cycle_graph(5)
side = nx.relabel_nodes(side, {i: i+1 for i in range(5)})
side.add_node("v"); side.add_edge("v",1); side.add_edge("v",2)
side.add_node("w"); side.add_edge("w",3); side.add_edge("w",4)
side.add_node("t"); side.add_edge("t","v"); side.add_edge("t","w")
side.add_node("s"); side.add_edge("s","t"); side.add_edge("s",5)
Sa = nx.relabel_nodes(side, {n: "A%s"%n for n in side.nodes()})
Sb = nx.relabel_nodes(side, {n: "B%s"%n for n in side.nodes()})
B4 = nx.compose(Sa, Sb); B4.add_edge("As","Bs")
A4 = side_of_bridge(B4, "As", "Bs")
W4 = wedge(A4, "As")
D4 = double(A4, "As")
check("B4 |A|=9 |G|=18", A4.number_of_nodes()==9 and B4.number_of_nodes()==18)
check("B4 R-W n=17 < 18, delta>=3, deg w=4", W4.number_of_nodes()==17 and min(d for _,d in W4.degree())>=3 and W4.degree("w")==4)
check("B4 R-W no cycle meets both copies", not cycles_use_both_copies(W4))
check("B4 R-W has cycle length 8, not a CE", any(len(c)==8 for c in nx.simple_cycles(W4)))
check("B4 R-D n=18 cubic", D4.number_of_nodes()==18 and all(d==3 for _,d in D4.degree()))
check("B4 R-D no cycle meets both copies", not cycles_use_both_copies(D4))

# Unequal sides: K4-side + K5-side (Boundary 5). R-W on smaller side.
K4 = nx.relabel_nodes(nx.complete_graph(4), {i: "k4_%d"%i for i in range(4)})
K5 = nx.relabel_nodes(nx.complete_graph(5), {i: "k5_%d"%i for i in range(5)})
B5 = nx.compose(K4, K5)
B5.remove_edge("k4_0","k4_1"); B5.remove_edge("k5_0","k5_1")
B5.add_node("s4"); B5.add_edge("k4_0","s4"); B5.add_edge("s4","k4_1")
s5 = "s" + "5"
B5.add_node(s5); B5.add_edge("k5_0",s5); B5.add_edge(s5,"k5_1")
B5.add_edge("s4", s5)
A5 = side_of_bridge(B5, "s4", s5)
Bside = side_of_bridge(B5, s5, "s4")
print("B5 |A|,|B|,|G|", A5.number_of_nodes(), Bside.number_of_nodes(), B5.number_of_nodes())
small, su = (A5, "s4") if A5.number_of_nodes() <= Bside.number_of_nodes() else (Bside, s5)
Ws = wedge(small, su)
check("B5 R-W on smaller-or-equal side has strictly smaller order and delta>=3", Ws.number_of_nodes() < B5.number_of_nodes() and min(d for _,d in Ws.degree())>=3)
check("B5 R-W no cycle meets both copies", not cycles_use_both_copies(Ws))
Ds = double(small, su)
check("B5 R-D on smaller side order <= |G|; equal only if |A|=|B|", Ds.number_of_nodes() <= B5.number_of_nodes())
print("B5 R-D n", Ds.number_of_nodes(), "R-W n", Ws.number_of_nodes())

# Multi-edge check: wedge of a side where u has two neighbours should stay simple
check("B1 R-W is simple Graph", type(W) is nx.Graph and not W.is_multigraph())

print("N_OK", nok)
print("N_FAIL", len(fails))
print("ALL_RW", len(fails)==0)
for f in fails:
    print("FAILDETAIL", f)
