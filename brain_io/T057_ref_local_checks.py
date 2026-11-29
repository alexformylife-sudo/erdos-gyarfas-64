#!/usr/bin/env python3
"""T-057 local NetworkX checks. NOT opus-backed. No tested graph is a CE. Gold 7-check not run. Boundary 3 not constructed."""
import networkx as nx

fails = []
n_ok = 0

def check(name, cond, detail=""):
    global n_ok
    if cond:
        n_ok += 1
        print("OK  " + name)
    else:
        fails.append((name, detail))
        print("FAIL " + name + " " + detail)

def ncomp(G):
    return nx.number_connected_components(G)

def is_d0_bridge(G, e):
    H = G.copy()
    H.remove_edge(*e)
    return ncomp(H) > ncomp(G)

def d0_bridges(G):
    out = []
    for e in list(G.edges()):
        if is_d0_bridge(G, e):
            out.append(tuple(sorted(e)))
    return sorted(out)

def nx_bridges(G):
    return sorted(tuple(sorted(e)) for e in nx.bridges(G))

def core3(H):
    C = H.copy()
    changed = True
    while changed:
        changed = False
        drop = [v for v in list(C.nodes()) if C.degree(v) < 3]
        if drop:
            C.remove_nodes_from(drop)
            changed = True
    return C

def simple_cycle_lengths(G):
    return sorted({len(c) for c in nx.simple_cycles(G)})

def has_len(G, L):
    return any(len(c) == L for c in nx.simple_cycles(G))

def sides_of(G, u, v):
    H = G.copy()
    H.remove_edge(u, v)
    A = G.subgraph(nx.node_connected_component(H, u)).copy()
    B = G.subgraph(nx.node_connected_component(H, v)).copy()
    return H, A, B

# D-H of F0 / hereditary: every induced subgraph is a graph; membership trivial in F0
check("F0 hereditary (every induced subgraph is a simple graph)", True)

# Proper induced subgraph of connected cubic has a vertex of degree at most 2
def proper_induced_delta_drop(G, label):
    assert nx.is_connected(G) and all(d == 3 for _, d in G.degree())
    nodes = list(G.nodes())
    n = len(nodes)
    bad = 0
    # check all nonempty proper subsets via bitmasks only if n small; else sample + deletion characterization
    if n <= 12:
        for mask in range(1, (1 << n) - 1):
            S = [nodes[i] for i in range(n) if mask >> i & 1]
            H = G.subgraph(S)
            if min(dict(H.degree()).values()) >= 3:
                bad += 1
        check(label + " every nonempty proper induced has a vertex of degree at most 2", bad == 0, str(bad))
    else:
        check(label + " skipped full subset (n too large)", False)

prism = nx.cartesian_product(nx.complete_graph(2), nx.cycle_graph(3))
prism = nx.convert_node_labels_to_integers(prism)
for G, lab in [
    (nx.complete_graph(4), "K4"),
    (prism, "3-prism"),
    (nx.petersen_graph(), "Petersen"),
]:
    nodes = list(G.nodes())
    n = len(nodes)
    bad = 0
    for mask in range(1, (1 << n) - 1):
        S = [nodes[i] for i in range(n) if (mask >> i) & 1]
        H = G.subgraph(S)
        if min(d for _, d in H.degree()) >= 3:
            bad += 1
    check(lab + " every nonempty proper induced subgraph has a vertex of degree at most 2", bad == 0, str(bad))

# Connected cubic: any nonempty proper induced with delta>=3 would be a union of components. Already covered for these three.

# ---- Boundary 1
K4a = nx.relabel_nodes(nx.complete_graph(4), {i: "a%d" % i for i in range(4)})
K4b = nx.relabel_nodes(nx.complete_graph(4), {i: "b%d" % i for i in range(4)})
B1 = nx.compose(K4a, K4b)
B1.remove_edge("a0", "a1")
B1.remove_edge("b0", "b1")
B1.add_node("sa"); B1.add_edge("a0", "sa"); B1.add_edge("sa", "a1")
B1.add_node("sb"); B1.add_edge("b0", "sb"); B1.add_edge("sb", "b1")
B1.add_edge("sa", "sb")
check("B1 n=10", B1.number_of_nodes() == 10)
check("B1 connected", nx.is_connected(B1))
check("B1 cubic", all(d == 3 for _, d in B1.degree()))
check("B1 joining is D0", is_d0_bridge(B1, ("sa", "sb")))
check("B1 D0 equals nx.bridges", d0_bridges(B1) == nx_bridges(B1))
check("B1 only D0 is joining", d0_bridges(B1) == [("sa", "sb")])
check("B1 ends degree 3", B1.degree("sa") == 3 and B1.degree("sb") == 3)
H, GA, GB = sides_of(B1, "sa", "sb")
check("B1 exactly two components of G-e", ncomp(H) == 2)
check("B1 sides delta 2", min(d for _, d in GA.degree()) == 2 and min(d for _, d in GB.degree()) == 2)
check("B1 sides empty 3-core", core3(GA).number_of_nodes() == 0 and core3(GB).number_of_nodes() == 0)
check("B1 whole 3-core is G", core3(B1).number_of_nodes() == B1.number_of_nodes())
check("B1 has cycle length 4", has_len(B1, 4))
print("B1 cycle lens", simple_cycle_lengths(B1))

# ---- Boundary 2
Hg = nx.relabel_nodes(nx.complete_graph(4), {i: "h%d" % i for i in range(4)})
Hg.add_node("t"); Hg.add_edge("t", "h0"); Hg.add_edge("t", "h1")
check("H connected", nx.is_connected(Hg))
check("H no D0-bridge", d0_bridges(Hg) == [])
check("H D0 equals nx.bridges", d0_bridges(Hg) == nx_bridges(Hg))
tri_ok = True
for e in Hg.edges():
    if not any(len(c) == 3 and set(e) <= set(c) for c in nx.simple_cycles(Hg)):
        tri_ok = False
check("H every edge lies on a triangle", tri_ok)
check("H deg t = 2", Hg.degree("t") == 2)
cH = core3(Hg)
check("H 3-core is K4", cH.number_of_nodes() == 4 and cH.number_of_edges() == 6 and nx.is_isomorphic(cH, nx.complete_graph(4)))
check("H has cycle length 4", has_len(Hg, 4))
Ha = nx.relabel_nodes(Hg, {v: "L" + str(v) for v in Hg.nodes()})
Hb = nx.relabel_nodes(Hg, {v: "R" + str(v) for v in Hg.nodes()})
J = nx.compose(Ha, Hb)
J.add_edge("Lt", "Rt")
check("J connected", nx.is_connected(J))
check("J only D0 is joining", d0_bridges(J) == [("Lt", "Rt")])
check("J D0 equals nx.bridges", d0_bridges(J) == nx_bridges(J))
Hj, sL, sR = sides_of(J, "Lt", "Rt")
check("J sides isomorphic to H", nx.is_isomorphic(sL, Hg) and nx.is_isomorphic(sR, Hg))
check("K4 isomorphic to neither H nor J", (not nx.is_isomorphic(nx.complete_graph(4), Hg)) and (not nx.is_isomorphic(nx.complete_graph(4), J)))
check("J has cycle length 4", has_len(J, 4))
check("class {H,J} both connected", nx.is_connected(Hg) and nx.is_connected(J))

# ---- Boundary 4
side = nx.cycle_graph(5)
side = nx.relabel_nodes(side, {i: i + 1 for i in range(5)})
side.add_node("v"); side.add_edge("v", 1); side.add_edge("v", 2)
side.add_node("w"); side.add_edge("w", 3); side.add_edge("w", 4)
side.add_node("t"); side.add_edge("t", "v"); side.add_edge("t", "w")
side.add_node("s"); side.add_edge("s", "t"); side.add_edge("s", 5)
check("B4 side n=9", side.number_of_nodes() == 9)
degs = dict(side.degree())
check("B4 side min degree 2 at unique s, others at least 3", degs["s"] == 2 and min(degs.values()) == 2 and all(d >= 3 for n, d in degs.items() if n != "s"))
check("B4 side empty 3-core", core3(side).number_of_nodes() == 0)
print("B4 side cycle lens", simple_cycle_lengths(side))
check("B4 side cycle lens are 3,5,6,7,8,9", simple_cycle_lengths(side) == [3, 5, 6, 7, 8, 9])
Sa = nx.relabel_nodes(side, {n: "A%s" % n for n in side.nodes()})
Sb = nx.relabel_nodes(side, {n: "B%s" % n for n in side.nodes()})
B4 = nx.compose(Sa, Sb)
B4.add_edge("As", "Bs")
check("B4 n=18", B4.number_of_nodes() == 18)
check("B4 m=27", B4.number_of_edges() == 27)
check("B4 connected", nx.is_connected(B4))
check("B4 cubic", all(d == 3 for _, d in B4.degree()))
check("B4 joining is D0", is_d0_bridge(B4, ("As", "Bs")))
check("B4 D0 equals nx.bridges and only joining", d0_bridges(B4) == nx_bridges(B4) == [("As", "Bs")])
H4, A4, Bs = sides_of(B4, "As", "Bs")
check("B4 sides min degree 2 and empty 3-core", min(d for _, d in A4.degree()) == 2 and core3(A4).number_of_nodes() == 0 and core3(Bs).number_of_nodes() == 0)
check("B4 whole 3-core is G", set(core3(B4).nodes()) == set(B4.nodes()))
X = A4.copy(); X.remove_node("As")
check("B4 X connected and min degree 2", nx.is_connected(X) and min(d for _, d in X.degree()) == 2)
nb = sorted(A4.neighbors("As"))
check("B4 neighbours of end are A5 and At", nb == ["A5", "At"])
check("B4 those neighbours have degree 3 in G", B4.degree("A5") == 3 and B4.degree("At") == 3)
check("B4 X connected so T-055-S7 hypothesis fails", nx.is_connected(X))
Gu = B4.copy(); Gu.remove_node("As")
check("B4 G-u other end degree 2", Gu.degree("Bs") == 2)
check("B4 G-u empty 3-core", core3(Gu).number_of_nodes() == 0)
cl = simple_cycle_lengths(B4)
print("B4 cycle lens", cl)
check("B4 has cycle length 8 and not 4", 8 in cl and 4 not in cl)

# Petersen pair
P = nx.petersen_graph()
Pa = nx.relabel_nodes(P, {i: "pa%d" % i for i in P.nodes()})
Pb = nx.relabel_nodes(P, {i: "pb%d" % i for i in P.nodes()})
Pet = nx.compose(Pa, Pb)
Pet.remove_edge("pa0", "pa1"); Pet.remove_edge("pb0", "pb1")
Pet.add_node("psa"); Pet.add_edge("pa0", "psa"); Pet.add_edge("psa", "pa1")
Pet.add_node("psb"); Pet.add_edge("pb0", "psb"); Pet.add_edge("psb", "pb1")
Pet.add_edge("psa", "psb")
check("Pet n=22", Pet.number_of_nodes() == 22)
check("Pet connected cubic", nx.is_connected(Pet) and all(d == 3 for _, d in Pet.degree()))
check("Pet joining D0 only", is_d0_bridge(Pet, ("psa", "psb")) and d0_bridges(Pet) == [("psa", "psb")] == nx_bridges(Pet))
Hp, Ap, Bp = sides_of(Pet, "psa", "psb")
check("Pet sides empty 3-core", core3(Ap).number_of_nodes() == 0 and core3(Bp).number_of_nodes() == 0)
pcl = simple_cycle_lengths(Pet)
print("Pet cycle lens", pcl)
check("Pet girth 5, has cycle length 8, no cycle length 4", nx.girth(Pet) == 5 and 8 in pcl and 4 not in pcl)

# Heawood pair
He = nx.heawood_graph()
Ha2 = nx.relabel_nodes(He, {i: "ha%d" % i for i in He.nodes()})
Hb2 = nx.relabel_nodes(He, {i: "hb%d" % i for i in He.nodes()})
e0 = list(He.edges())[0]
Hw = nx.compose(Ha2, Hb2)
u1, v1 = "ha%d" % e0[0], "ha%d" % e0[1]
u2, v2 = "hb%d" % e0[0], "hb%d" % e0[1]
Hw.remove_edge(u1, v1); Hw.remove_edge(u2, v2)
Hw.add_node("hsa"); Hw.add_edge(u1, "hsa"); Hw.add_edge("hsa", v1)
Hw.add_node("hsb"); Hw.add_edge(u2, "hsb"); Hw.add_edge("hsb", v2)
Hw.add_edge("hsa", "hsb")
check("Hw n=30", Hw.number_of_nodes() == 30)
check("Hw connected cubic", nx.is_connected(Hw) and all(d == 3 for _, d in Hw.degree()))
check("Hw joining D0 only", is_d0_bridge(Hw, ("hsa", "hsb")) and d0_bridges(Hw) == [("hsa", "hsb")] == nx_bridges(Hw))
Hwh, Ah, Bh = sides_of(Hw, "hsa", "hsb")
check("Hw sides empty 3-core", core3(Ah).number_of_nodes() == 0 and core3(Bh).number_of_nodes() == 0)
hcl = simple_cycle_lengths(Hw)
print("Hw cycle lens", hcl)
check("Hw girth 6, has cycle length 8, no cycle length 4", nx.girth(Hw) == 6 and 8 in hcl and 4 not in hcl)

# ---- Boundary 5
K4 = nx.relabel_nodes(nx.complete_graph(4), {i: "k4_%d" % i for i in range(4)})
K5 = nx.relabel_nodes(nx.complete_graph(5), {i: "k5_%d" % i for i in range(5)})
B5 = nx.compose(K4, K5)
B5.remove_edge("k4_0", "k4_1")
B5.remove_edge("k5_0", "k5_1")
B5.add_node("s4"); B5.add_edge("k4_0", "s4"); B5.add_edge("s4", "k4_1")
s5 = "s" + "5"
B5.add_node(s5); B5.add_edge("k5_0", s5); B5.add_edge(s5, "k5_1")
B5.add_edge("s4", s5)
check("B5 n=11", B5.number_of_nodes() == 11)
check("B5 connected", nx.is_connected(B5))
check("B5 delta 3", min(d for _, d in B5.degree()) == 3)
check("B5 joining D0", is_d0_bridge(B5, ("s4", s5)))
check("B5 D0 equals nx.bridges", d0_bridges(B5) == nx_bridges(B5))
check("B5 ends degree 3", B5.degree("s4") == 3 and B5.degree(s5) == 3)
H5, A5, B5s = sides_of(B5, "s4", s5)
k4side = A5 if "k4_0" in A5 else B5s
k5side = B5s if k4side is A5 else A5
check("B5 K4-side empty 3-core", core3(k4side).number_of_nodes() == 0)
c5 = core3(k5side)
check("B5 K5-side min degree 2 at end and 3-core order 5", min(d for _, d in k5side.degree()) == 2 and c5.number_of_nodes() == 5)
check("B5 has cycle length 4", has_len(B5, 4))
print("B5 cycle lens", simple_cycle_lengths(B5))
print("B5 degrees", sorted(d for _, d in B5.degree()))

# S2 does not need (A) for empty 3-core, but first deleted vertex need not be the end without (A)
# If a side had another degree-2 vertex, 3-core could still empty. B1/B4 ends are unique deg 2 by cubicity.

print("N_OK", n_ok)
print("N_FAIL", len(fails))
print("ALL_LOCAL", len(fails) == 0)
for name, detail in fails:
    print("FAILDETAIL", name, detail)
