import networkx as nx

def core3(H):
    G = H.copy()
    changed = True
    while changed:
        changed = False
        drop = [v for v, d in G.degree() if d < 3]
        if drop:
            G.remove_nodes_from(drop)
            changed = True
    return G

def d0_bridges(G):
    out = []
    n0 = nx.number_connected_components(G)
    for u, v in list(G.edges()):
        H = G.copy()
        H.remove_edge(u, v)
        if nx.number_connected_components(H) > n0:
            out.append(tuple(sorted((u, v))))
    return sorted(set(out))

def cyc_lens(G, cutoff=20):
    s = set()
    for c in nx.simple_cycles(G):
        if len(c) <= cutoff:
            s.add(len(c))
    return sorted(s)

def expect(name, got, exp):
    ok = got == exp
    print(("OK " if ok else "FAIL"), name, "got", got, "exp", exp)
    if not ok:
        raise SystemExit(1)

def report(name, G):
    degs = dict(G.degree())
    d0 = d0_bridges(G)
    nxbr = sorted(set(tuple(sorted(e)) for e in nx.bridges(G)))
    C = core3(G)
    lens = cyc_lens(G)
    info = {
        "n": G.number_of_nodes(),
        "m": G.number_of_edges(),
        "connected": nx.is_connected(G),
        "delta": min(degs.values()) if degs else None,
        "regular3": all(d == 3 for d in degs.values()),
        "d0": d0,
        "nxbr_eq": nxbr == d0,
        "core3_n": C.number_of_nodes(),
        "cyc": lens,
        "has4": 4 in lens,
        "has8": 8 in lens,
        "has16": 16 in lens,
        "girth": min(lens) if lens else None,
    }
    print(name, info)
    return info

def subdiv_join(base):
    A = nx.relabel_nodes(base.copy(), {v: ("A", v) for v in base.nodes()})
    B = nx.relabel_nodes(base.copy(), {v: ("B", v) for v in base.nodes()})
    ea = list(A.edges())[0]
    eb = list(B.edges())[0]
    A.remove_edge(*ea)
    B.remove_edge(*eb)
    A.add_node(("A", "s"))
    B.add_node(("B", "s"))
    A.add_edge(("A", "s"), ea[0])
    A.add_edge(("A", "s"), ea[1])
    B.add_edge(("B", "s"), eb[0])
    B.add_edge(("B", "s"), eb[1])
    G = nx.compose(A, B)
    G.add_edge(("A", "s"), ("B", "s"))
    return G

def side_cores(G, bridge):
    H = G.copy()
    H.remove_edge(*bridge)
    out = []
    for comp in nx.connected_components(H):
        S = G.subgraph(comp).copy()
        out.append((S.number_of_nodes(), min(dict(S.degree()).values()), core3(S).number_of_nodes()))
    return sorted(out)

B1 = subdiv_join(nx.complete_graph(4))
i = report("B1_n10", B1)
expect("B1.n", i["n"], 10)
expect("B1.connected", i["connected"], True)
expect("B1.regular3", i["regular3"], True)
expect("B1.nbridges", len(i["d0"]), 1)
expect("B1.nxbr", i["nxbr_eq"], True)
expect("B1.coreG", i["core3_n"], 10)
expect("B1.has4", i["has4"], True)
expect("B1.sides", side_cores(B1, i["d0"][0]), [(5, 2, 0), (5, 2, 0)])

H = nx.complete_graph(4)
H = nx.relabel_nodes(H, {k: "k%d" % k for k in H.nodes()})
H.add_node("t")
H.add_edge("t", "k0")
H.add_edge("t", "k1")
i = report("B2_H", H)
expect("B2H.n", i["n"], 5)
expect("B2H.connected", i["connected"], True)
expect("B2H.delta", i["delta"], 2)
expect("B2H.d0", i["d0"], [])
expect("B2H.core3", i["core3_n"], 4)
expect("B2H.has4", i["has4"], True)
for u, v in H.edges():
    common = set(H.neighbors(u)) & set(H.neighbors(v))
    expect("B2H.triangle", bool(common), True)
K4 = nx.complete_graph(4)
expect("B2H.core_iso_K4", nx.is_isomorphic(core3(H), K4), True)

J = nx.Graph()
for lab in ("a", "b"):
    for x in range(4):
        for y in range(x + 1, 4):
            J.add_edge("%sk%d" % (lab, x), "%sk%d" % (lab, y))
    J.add_edge("%st" % lab, "%sk0" % lab)
    J.add_edge("%st" % lab, "%sk1" % lab)
J.add_edge("at", "bt")
i = report("B2_J", J)
expect("B2J.n", i["n"], 10)
expect("B2J.connected", i["connected"], True)
expect("B2J.d0", i["d0"], [("at", "bt")])
expect("B2J.has4", i["has4"], True)
J2 = J.copy()
J2.remove_edge("at", "bt")
comps = [J2.subgraph(c).copy() for c in nx.connected_components(J2)]
expect("B2J.nsides", len(comps), 2)
expect("B2J.side0_iso_H", nx.is_isomorphic(comps[0], H), True)
expect("B2J.side1_iso_H", nx.is_isomorphic(comps[1], H), True)
expect("B2.K4_not_H", nx.is_isomorphic(K4, H), False)
expect("B2.K4_not_J", nx.is_isomorphic(K4, J), False)

def make_side(p):
    g = nx.cycle_graph(5)
    g = nx.relabel_nodes(g, {k: "%s%d" % (p, k + 1) for k in range(5)})
    g.add_nodes_from(["%sv" % p, "%sw" % p, "%st" % p, "%ss" % p])
    g.add_edge("%sv" % p, "%s1" % p)
    g.add_edge("%sv" % p, "%s2" % p)
    g.add_edge("%sw" % p, "%s3" % p)
    g.add_edge("%sw" % p, "%s4" % p)
    g.add_edge("%st" % p, "%sv" % p)
    g.add_edge("%st" % p, "%sw" % p)
    g.add_edge("%ss" % p, "%st" % p)
    g.add_edge("%ss" % p, "%s5" % p)
    return g

S = make_side("L")
degs = dict(S.degree())
expect("B4side.deg_s", degs["Ls"], 2)
expect("B4side.others3", all(d == 3 for v, d in degs.items() if v != "Ls"), True)
expect("B4side.core", core3(S).number_of_nodes(), 0)
expect("B4side.cyc", cyc_lens(S), [3, 5, 6, 7, 8, 9])

G4 = nx.compose(make_side("L"), make_side("R"))
G4.add_edge("Ls", "Rs")
i = report("B4_n18", G4)
expect("B4.n", i["n"], 18)
expect("B4.m", i["m"], 27)
expect("B4.connected", i["connected"], True)
expect("B4.regular3", i["regular3"], True)
expect("B4.delta", i["delta"], 3)
expect("B4.coreG", i["core3_n"], 18)
expect("B4.has4", i["has4"], False)
expect("B4.has8", i["has8"], True)
expect("B4.d0", i["d0"], [("Ls", "Rs")])
expect("B4.nxbr", i["nxbr_eq"], True)
expect("B4.sides", side_cores(G4, i["d0"][0]), [(9, 2, 0), (9, 2, 0)])
X = G4.subgraph(set(make_side("L").nodes()) - {"Ls"}).copy()
expect("B4.Xconn", nx.is_connected(X), True)
expect("B4.Xdelta", min(dict(X.degree()).values()), 2)
an = [x for x in G4.neighbors("Ls") if x != "Rs"]
expect("B4.nbrs3", all(G4.degree(x) == 3 for x in an), True)
expect("B4.Xnbrs", sorted(an), ["L5", "Lt"])
Gu = G4.copy()
Gu.remove_node("Ls")
expect("B4.Gu_degRs", Gu.degree("Rs"), 2)
expect("B4.Gu_core", core3(Gu).number_of_nodes(), 0)

GP = subdiv_join(nx.petersen_graph())
i = report("B4_petersen_n22", GP)
expect("B4P.n", i["n"], 22)
expect("B4P.connected", i["connected"], True)
expect("B4P.regular3", i["regular3"], True)
expect("B4P.girth", i["girth"], 5)
expect("B4P.has8", i["has8"], True)
expect("B4P.nbridges", len(i["d0"]), 1)
expect("B4P.sides_core", [t[2] for t in side_cores(GP, i["d0"][0])], [0, 0])

GH = subdiv_join(nx.heawood_graph())
i = report("B4_heawood_n30", GH)
expect("B4H.n", i["n"], 30)
expect("B4H.connected", i["connected"], True)
expect("B4H.regular3", i["regular3"], True)
expect("B4H.girth", i["girth"], 6)
expect("B4H.has8", i["has8"], True)
expect("B4H.nbridges", len(i["d0"]), 1)
expect("B4H.sides_core", [t[2] for t in side_cores(GH, i["d0"][0])], [0, 0])

# Cubic special case of degree drop, not a proof of S1. Proper nonempty induced subgraphs of K4, 3-prism, Petersen.
def prism():
    g = nx.Graph()
    g.add_edges_from([(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)])
    return g

def all_proper_induced_have_deg_le2(G):
    nodes = list(G.nodes())
    n = len(nodes)
    for mask in range(1, (1 << n) - 1):
        S = [nodes[j] for j in range(n) if (mask >> j) & 1]
        H = G.subgraph(S)
        if min(dict(H.degree()).values()) >= 3:
            return False, S
    return True, None

for name, G in [("K4", nx.complete_graph(4)), ("prism", prism()), ("petersen", nx.petersen_graph())]:
    ok, badS = all_proper_induced_have_deg_le2(G)
    expect("drop_" + name, ok, True)

B5 = nx.Graph()
# K4 and K5, subdivide one edge each, join subdivision vertices
K4a = nx.complete_graph(4)
K4a = nx.relabel_nodes(K4a, {k: "a%d" % k for k in K4a.nodes()})
ea = list(K4a.edges())[0]
K4a.remove_edge(*ea)
K4a.add_node("sa")
K4a.add_edge("sa", ea[0])
K4a.add_edge("sa", ea[1])
K5b = nx.complete_graph(5)
K5b = nx.relabel_nodes(K5b, {k: "b%d" % k for k in K5b.nodes()})
eb = list(K5b.edges())[0]
K5b.remove_edge(*eb)
K5b.add_node("sb")
K5b.add_edge("sb", eb[0])
K5b.add_edge("sb", eb[1])
B5 = nx.compose(K4a, K5b)
B5.add_edge("sa", "sb")
i = report("B5_n11", B5)
expect("B5.n", i["n"], 11)
expect("B5.connected", i["connected"], True)
expect("B5.delta", i["delta"], 3)
expect("B5.nbridges", len(i["d0"]), 1)
expect("B5.d0", i["d0"], [("sa", "sb")])
expect("B5.has4", i["has4"], True)
sc = side_cores(B5, i["d0"][0])
expect("B5.sides_n", sorted(t[0] for t in sc), [5, 6])
expect("B5.K4side_core", [t for t in sc if t[0] == 5][0], (5, 2, 0))
expect("B5.K5side_core_n", [t for t in sc if t[0] == 6][0][2], 5)

print("ALL_LOCAL", True)
print("N_EXPECT_OK_REACHED")
