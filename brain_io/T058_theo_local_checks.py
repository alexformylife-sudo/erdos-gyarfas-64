#!/usr/bin/env python3
"""T-058 local non-CE checks of R-W and R-D. NOT gpt-backed. No tested graph is a CE.
Run only under taskset -c 6-7 and prlimit AS 900MB. Does not modify T057_ref_rw_check.py.
"""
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

def cycles_use_both_copies(G):
    for c in nx.simple_cycles(G):
        kinds=set()
        for v in c:
            if isinstance(v, tuple):
                kinds.add(v[0])
        if "c1" in kinds and "c2" in kinds:
            return True
    return False

def side_of_bridge(G, u, v):
    H=G.copy(); H.remove_edge(u,v)
    return G.subgraph(nx.node_connected_component(H, u)).copy()

def has_len(G, L):
    return any(len(c)==L for c in nx.simple_cycles(G))

def is_simple_graph(G):
    return type(G) is nx.Graph and not G.is_multigraph() and nx.number_of_selfloops(G)==0

# Boundary 1 as in T057_ref_rw_check
K4a = nx.relabel_nodes(nx.complete_graph(4), {i: "a%d"%i for i in range(4)})
K4b = nx.relabel_nodes(nx.complete_graph(4), {i: "b%d"%i for i in range(4)})
B1 = nx.compose(K4a, K4b)
B1.remove_edge("a0","a1"); B1.remove_edge("b0","b1")
B1.add_node("sa"); B1.add_edge("a0","sa"); B1.add_edge("sa","a1")
B1.add_node("sb"); B1.add_edge("b0","sb"); B1.add_edge("sb","b1")
B1.add_edge("sa","sb")
A1 = side_of_bridge(B1, "sa", "sb")
W1 = wedge(A1, "sa")
D1 = double(A1, "sa")
check("B1 not CE, has cycle of length 4", has_len(B1,4))
check("B1 in F3 / cubic", max(d for _,d in B1.degree())<=3 and all(d==3 for _,d in B1.degree()))
check("B1 R-W not in F3, deg w=4, delta>=3, order 9", W1.degree("w")==4 and min(d for _,d in W1.degree())>=3 and W1.number_of_nodes()==9 and max(d for _,d in W1.degree())==4)
check("B1 R-W simple, no cycle meets both copies, has cycle of length 4, not CE", is_simple_graph(W1) and not cycles_use_both_copies(W1) and has_len(W1,4))
check("B1 R-D in F3 cubic order 10, not CE", D1.number_of_nodes()==10 and all(d==3 for _,d in D1.degree()) and has_len(D1,4))

# S11: B1 disjoint union K4. Not a CE. Order comparison without connectedness.
G11 = nx.disjoint_union(B1, nx.complete_graph(4))
# find the bridge of the B1 copy: nodes of first 10
# disjoint_union relabels to integers 0..
# rebuild labeled
K4c = nx.relabel_nodes(nx.complete_graph(4), {i: "z%d"%i for i in range(4)})
G11 = nx.compose(B1, K4c)
check("S11 G order 14, connected? False, has cycle of length 4, not CE", G11.number_of_nodes()==14 and not nx.is_connected(G11) and has_len(G11,4))
A11 = side_of_bridge(G11, "sa", "sb")
B11 = side_of_bridge(G11, "sb", "sa")
check("S11 sides order 5,5; A union B is not V(G)", A11.number_of_nodes()==5 and B11.number_of_nodes()==5 and len(set(A11.nodes())|set(B11.nodes()))==10)
W11 = wedge(A11, "sa")
D11 = double(A11, "sa")
check("S11 R-W order 9 < 14, R-D order 10 < 14, both have cycle of length 4, not CE", W11.number_of_nodes()==9 and D11.number_of_nodes()==10 and has_len(W11,4) and has_len(D11,4))
check("S11 2a-1 < a+b <= n", 9 < 5+5 <= 14)

# Boundary 5
K4 = nx.relabel_nodes(nx.complete_graph(4), {i: "k4_%d"%i for i in range(4)})
K5 = nx.relabel_nodes(nx.complete_graph(5), {i: "k5_%d"%i for i in range(5)})
B5 = nx.compose(K4, K5)
B5.remove_edge("k4_0","k4_1"); B5.remove_edge("k5_0","k5_1")
B5.add_node("s4"); B5.add_edge("k4_0","s4"); B5.add_edge("s4","k4_1")
s5 = "s" + "5"
B5.add_node(s5); B5.add_edge("k5_0",s5); B5.add_edge(s5,"k5_1")
B5.add_edge("s4", s5)
A5 = side_of_bridge(B5, "s4", s5)
Bs = side_of_bridge(B5, s5, "s4")
small, su = (A5,"s4") if A5.number_of_nodes()<=Bs.number_of_nodes() else (Bs,s5)
check("B5 smaller side order 5, has cycle of length 4", small.number_of_nodes()==5 and has_len(small,4))
# binomial witness
s_bin = sum(d*(d-1)//2 for _,d in small.degree())
check("B5 smaller side sum binom(deg,2) >= 13 > 10", s_bin >= 13 and s_bin > 10)
Ws = wedge(small, su)
Ds = double(small, su)
check("B5 R-W order 9 delta>=3 deg w=4, R-D order 10, both have cycle of length 4, not CE", Ws.number_of_nodes()==9 and min(d for _,d in Ws.degree())>=3 and Ws.degree("w")==4 and Ds.number_of_nodes()==10 and has_len(Ws,4) and has_len(Ds,4))

# S13 J = K4 joined to K5 by one edge (B-T054-2 shape, unmodified)
J = nx.compose(
    nx.relabel_nodes(nx.complete_graph(4), {i:"a%d"%i for i in range(4)}),
    nx.relabel_nodes(nx.complete_graph(5), {i:"b%d"%i for i in range(5)}),
)
J.add_edge("a0","b0")
check("J order 9, ends deg 4 and 5, has cycle of length 4, not CE", J.number_of_nodes()==9 and J.degree("a0")==4 and J.degree("b0")==5 and has_len(J,4))
Aj = side_of_bridge(J,"a0","b0")
Bj = side_of_bridge(J,"b0","a0")
check("J sides K4 order 4 and K5 order 5", Aj.number_of_nodes()==4 and Bj.number_of_nodes()==5)
Wj = wedge(Aj,"a0")
Dj = double(Aj,"a0")
check("J R-W order 7 deg w=6 delta>=3; R-D order 8; both have cycle of length 4, not CE", Wj.number_of_nodes()==7 and Wj.degree("w")==6 and min(d for _,d in Wj.degree())>=3 and Dj.number_of_nodes()==8 and has_len(Wj,4) and has_len(Dj,4))
check("J R-W and R-D not iso to K4, K5, or J", not any(nx.is_isomorphic(Wj,X) or nx.is_isomorphic(Dj,X) for X in [nx.complete_graph(4), nx.complete_graph(5), J]))

# Delta at most 4 class: two K4 joined by one edge
K4k = nx.compose(
    nx.relabel_nodes(nx.complete_graph(4), {i:"p%d"%i for i in range(4)}),
    nx.relabel_nodes(nx.complete_graph(4), {i:"q%d"%i for i in range(4)}),
)
K4k.add_edge("p0","q0")
check("two K4 joined: Delta=4, ends deg 4, has cycle of length 4, not CE", max(d for _,d in K4k.degree())==4 and K4k.degree("p0")==4 and has_len(K4k,4))
Ak = side_of_bridge(K4k,"p0","q0")
Wk = wedge(Ak,"p0")
check("R-W deg w=6 leaves Delta<=4, has cycle of length 4, not CE", Wk.degree("w")==6 and max(d for _,d in Wk.degree())==6 and has_len(Wk,4))
# If end had deg 3, R-W would have deg w=4 and would stay in Delta<=4. Show on B1 already deg w=4.

# S15 two K_{3,3} joined so the joining edge is between color classes
def k33(pref):
    G=nx.complete_bipartite_graph(3,3)
    return nx.relabel_nodes(G, {i: pref+str(i) for i in G.nodes()})
Ka=k33("a"); Kb=k33("b")
# Ka parts: a0,a1,a2 vs a3,a4,a5. Join a0 to b3 (b's other part) so edge is between colors if we keep default parts.
G15=nx.compose(Ka,Kb)
G15.add_edge("a0","b3")
check("K33 join order 12 bipartite, has cycle of length 4, not CE", G15.number_of_nodes()==12 and nx.is_bipartite(G15) and has_len(G15,4))
A15=side_of_bridge(G15,"a0","b3")
W15=wedge(A15,"a0")
D15=double(A15,"a0")
check("R-W order 11 deg w=6 bipartite has cycle of length 4, not CE", W15.number_of_nodes()==11 and W15.degree("w")==6 and nx.is_bipartite(W15) and has_len(W15,4) and not cycles_use_both_copies(W15))
check("R-D order 12 bipartite, ends restored to deg 4, Delta=4, leaves F3, has cycle of length 4, not CE", D15.number_of_nodes()==12 and nx.is_bipartite(D15) and D15.degree(("c1","a0"))==4 and max(d for _,d in D15.degree())==4 and has_len(D15,4))

# R-D equal sides and connectedness identity on B1 (a=b=5, n=10=2a)
check("B1 R-D order equals n equals a+b equals 2a", D1.number_of_nodes()==10==A1.number_of_nodes()+side_of_bridge(B1,"sb","sa").number_of_nodes())

# F3 weak closure on B1: side has Delta <= 3
check("B1 side in F3 (Delta<=3) but not cubic", max(d for _,d in A1.degree())<=3 and min(d for _,d in A1.degree())==2)

print("N_OK", nok)
print("N_FAIL", len(fails))
print("ALL_LOCAL", len(fails)==0)
for f in fails:
    print("FAILDETAIL", f)
