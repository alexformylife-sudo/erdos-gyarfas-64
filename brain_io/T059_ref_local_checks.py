#!/usr/bin/env python3
"""T-059 REFEREE independent local checks. NOT opus-backed. No tested graph is a CE.
Does not modify T057_ref_rw_check.py or T058_theo_local_checks.py.
"""
import networkx as nx

ok = []
bad = []

def check(name, cond, detail=""):
    if cond:
        ok.append(name)
        print("OK  " + name)
    else:
        bad.append(name + " " + detail)
        print("FAIL " + name + " " + detail)

def has_len(G, L):
    return any(len(c) == L for c in nx.simple_cycles(G))

def cycle_lens(G):
    return sorted({len(c) for c in nx.simple_cycles(G)})

def is_simple_graph(G):
    return type(G) is nx.Graph and not G.is_multigraph() and nx.number_of_selfloops(G) == 0

def ncomp(G):
    return nx.number_connected_components(G)

def is_d0(G, u, v):
    if not G.has_edge(u, v):
        return False
    H = G.copy()
    H.remove_edge(u, v)
    return ncomp(H) > ncomp(G)

def side_of(G, u, v):
    H = G.copy()
    H.remove_edge(u, v)
    return G.subgraph(nx.node_connected_component(H, u)).copy()

def wedge(H, u):
    lab1 = lambda x: ("c1", x)
    lab2 = lambda x: ("c2", x)
    H1 = nx.relabel_nodes(H, {x: lab1(x) for x in H.nodes()})
    H2 = nx.relabel_nodes(H, {x: lab2(x) for x in H.nodes()})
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
    lab1 = lambda x: ("c1", x)
    lab2 = lambda x: ("c2", x)
    H1 = nx.relabel_nodes(H, {x: lab1(x) for x in H.nodes()})
    H2 = nx.relabel_nodes(H, {x: lab2(x) for x in H.nodes()})
    D = nx.compose(H1, H2)
    D.add_edge(lab1(u), lab2(u))
    return D

def copy_of(x, kind, u):
    if x == "w":
        return u
    if isinstance(x, tuple) and x[0] == kind:
        return x[1]
    return None

def cycles_lift_to_H(W, H, u):
    """Every simple cycle of W is a simple cycle of H of the same length."""
    for c in nx.simple_cycles(W):
        for kind in ("c1", "c2"):
            hc = []
            good = True
            for x in c:
                y = copy_of(x, kind, u)
                if y is None or y not in H:
                    good = False
                    break
                hc.append(y)
            if not good:
                continue
            if len(set(hc)) != len(hc):
                continue
            edges_ok = True
            for i in range(len(hc)):
                if not H.has_edge(hc[i], hc[(i + 1) % len(hc)]):
                    edges_ok = False
                    break
            if edges_ok:
                break
        else:
            return False
    return cycle_lens(W) == cycle_lens(H)

def no_cycle_both_copies(W):
    for c in nx.simple_cycles(W):
        kinds = {x[0] for x in c if isinstance(x, tuple)}
        if "c1" in kinds and "c2" in kinds:
            return False
    return True

def rd_no_cycle_uses_new(D, u):
    u1, u2 = ("c1", u), ("c2", u)
    for c in nx.simple_cycles(D):
        if u1 in c and u2 in c:
            i, j = c.index(u1), c.index(u2)
            d = abs(i - j)
            if d == 1 or d == len(c) - 1:
                return False
    return True

def degrees(G):
    return dict(G.degree())

def analyze(tag, G, u, v):
    check(tag + " simple", is_simple_graph(G))
    br = {tuple(sorted(e)) for e in nx.bridges(G)}
    check(tag + " e is D0 and nx.bridges", is_d0(G, u, v) and tuple(sorted((u, v))) in br)
    A = set(side_of(G, u, v).nodes())
    B = set(side_of(G, v, u).nodes())
    a, b, n = len(A), len(B), G.number_of_nodes()
    check(tag + " A,B distinct nonempty", A.isdisjoint(B) and a > 0 and b > 0)
    check(tag + " a+b <= n", a + b <= n)
    cross = [tuple(sorted(e)) for e in G.edges() if (e[0] in A) != (e[1] in A) and not ((e[0] in B) == (e[1] in B) and False)]
    # edges with one end in A and one outside A
    leaveA = [e for e in G.edges() if (e[0] in A) != (e[1] in A)]
    check(tag + " only e leaves A", {tuple(sorted(e)) for e in leaveA} == {tuple(sorted((u, v)))})
    outside = set(G.nodes()) - A - B
    check(tag + " no A-outside edge", not any((x in A and y in outside) or (y in A and x in outside) for x, y in G.edges()))
    H = G.subgraph(A).copy()
    check(tag + " H connected", nx.is_connected(H))
    check(tag + " deg_H(u) = deg_G(u)-1", H.degree(u) == G.degree(u) - 1)
    check(tag + " other deg_H = deg_G", all(H.degree(x) == G.degree(x) for x in A if x != u))
    if min(degrees(G).values()) >= 3:
        check(tag + " a >= 3 and deg_H(u) >= 2", a >= 3 and H.degree(u) >= 2)
    check(tag + " input not CE", min(degrees(G).values()) < 3 or any(L in (4, 8, 16) for L in cycle_lens(G)))
    W = wedge(H, u)
    check(tag + " R-W simple", is_simple_graph(W))
    check(tag + " R-W order 2a-1", W.number_of_nodes() == 2 * a - 1)
    check(tag + " 2a-1 < a+b whenever a <= b, and a+b <= n", (a > b) or ((2 * a - 1) < a + b <= n))
    check(tag + " R-W 2a-1 < n", (2 * a - 1) < n)
    dw = W.degree("w")
    check(tag + " deg w = 2(deg_G(u)-1)", dw == 2 * (G.degree(u) - 1))
    if min(degrees(G).values()) >= 3:
        check(tag + " delta(W) >= 3 and deg w >= 4", min(degrees(W).values()) >= 3 and dw >= 4)
        check(tag + " R-W leaves F3", max(degrees(W).values()) >= 4)
    check(tag + " R-W cycles lift to H same length", cycles_lift_to_H(W, H, u))
    check(tag + " R-W no simple cycle meets both copies", no_cycle_both_copies(W))
    check(tag + " R-W not CE", min(degrees(W).values()) < 3 or any(L in (4, 8, 16) for L in cycle_lens(W)))
    D = double(H, u)
    check(tag + " R-D simple", is_simple_graph(D))
    check(tag + " R-D order 2a", D.number_of_nodes() == 2 * a)
    check(tag + " R-D new edge D0", is_d0(D, ("c1", u), ("c2", u)))
    check(tag + " R-D no simple cycle uses new edge", rd_no_cycle_uses_new(D, u))
    check(tag + " R-D copy of u has deg_G(u)", D.degree(("c1", u)) == G.degree(u) and D.degree(("c2", u)) == G.degree(u))
    check(tag + " R-D other deg equals G", all(D.degree(("c1", x)) == G.degree(x) and D.degree(("c2", x)) == G.degree(x) for x in A if x != u))
    check(tag + " R-D not CE", min(degrees(D).values()) < 3 or any(L in (4, 8, 16) for L in cycle_lens(D)))
    cubic = all(d == 3 for d in degrees(G).values())
    if cubic:
        check(tag + " R-D stays cubic and in F3", all(d == 3 for d in degrees(D).values()) and max(degrees(D).values()) <= 3)
        check(tag + " side H in F3 not cubic", max(degrees(H).values()) <= 3 and min(degrees(H).values()) == 2)
    return dict(a=a, b=b, n=n, dw=dw, W=W, D=D, H=H)

# Boundary 1
K4a = nx.relabel_nodes(nx.complete_graph(4), {i: "a%d" % i for i in range(4)})
K4b = nx.relabel_nodes(nx.complete_graph(4), {i: "b%d" % i for i in range(4)})
B1 = nx.compose(K4a, K4b)
B1.remove_edge("a0", "a1")
B1.remove_edge("b0", "b1")
B1.add_node("sa"); B1.add_edge("a0", "sa"); B1.add_edge("sa", "a1")
B1.add_node("sb"); B1.add_edge("b0", "sb"); B1.add_edge("sb", "b1")
B1.add_edge("sa", "sb")
r = analyze("B1", B1, "sa", "sb")
check("B1 cubic n=10 a=b=5", r["n"] == 10 and r["a"] == 5 and r["b"] == 5 and all(d == 3 for d in degrees(B1).values()))
check("B1 R-D order equals n equals a+b equals 2a", r["D"].number_of_nodes() == r["n"] == r["a"] + r["b"] == 2 * r["a"])
check("B1 R-W deg w", r["dw"] == 4)
check("B1 F3 weakly closed on this bridge: side in F3", max(degrees(r["H"]).values()) <= 3)

# B1 disjoint union K4 (T-058 B1 / S11)
K4c = nx.relabel_nodes(nx.complete_graph(4), {i: "z%d" % i for i in range(4)})
G11 = nx.compose(B1, K4c)
r11 = analyze("B1uK4", G11, "sa", "sb")
check("B1uK4 n=14 disconnected a=b=5 a+b < n", r11["n"] == 14 and not nx.is_connected(G11) and r11["a"] == 5 and r11["b"] == 5 and r11["a"] + r11["b"] < r11["n"])
check("B1uK4 R-W 9 < 10 <= 14", r11["W"].number_of_nodes() == 9)

# Boundary 5: subdivided K4 joined to subdivided K5
K4 = nx.relabel_nodes(nx.complete_graph(4), {i: "k4_%d" % i for i in range(4)})
K5 = nx.relabel_nodes(nx.complete_graph(5), {i: "k5_%d" % i for i in range(5)})
B5 = nx.compose(K4, K5)
B5.remove_edge("k4_0", "k4_1")
B5.remove_edge("k5_0", "k5_1")
B5.add_node("s4"); B5.add_edge("k4_0", "s4"); B5.add_edge("s4", "k4_1")
s_five = "s" + str(5)
B5.add_node(s_five); B5.add_edge("k5_0", s_five); B5.add_edge(s_five, "k5_1")
B5.add_edge("s4", s_five)
r5 = analyze("B5", B5, "s4", s_five)
check("B5 n=11 sides 5 and 6 delta=3", r5["n"] == 11 and sorted([r5["a"], r5["b"]]) == [5, 6] and min(degrees(B5).values()) == 3)
small = r5["H"] if r5["a"] <= r5["b"] else side_of(B5, s_five, "s4")
su = "s4" if r5["a"] <= r5["b"] else s_five
s_bin = sum(d * (d - 1) // 2 for _, d in small.degree())
check("B5 smaller side order 5, sum binom(deg,2) >= 13 > 10", small.number_of_nodes() == 5 and s_bin >= 13 and s_bin > 10)

# J = K4 join K5
J = nx.compose(
    nx.relabel_nodes(nx.complete_graph(4), {i: "ja%d" % i for i in range(4)}),
    nx.relabel_nodes(nx.complete_graph(5), {i: "jb%d" % i for i in range(5)}),
)
J.add_edge("ja0", "jb0")
rj = analyze("J", J, "ja0", "jb0")
check("J n=9 ends deg 4 and 5 sides 4 and 5", rj["n"] == 9 and J.degree("ja0") == 4 and J.degree("jb0") == 5 and sorted([rj["a"], rj["b"]]) == [4, 5])
check("J R-W deg w = 6 order 7", rj["dw"] == 6 and rj["W"].number_of_nodes() == 7)
check("J R-W and R-D not iso to K4, K5, or J", not any(nx.is_isomorphic(rj["W"], X) or nx.is_isomorphic(rj["D"], X) for X in [nx.complete_graph(4), nx.complete_graph(5), J]))

# two K4 joined, max degree at most 4 class
K4k = nx.compose(
    nx.relabel_nodes(nx.complete_graph(4), {i: "p%d" % i for i in range(4)}),
    nx.relabel_nodes(nx.complete_graph(4), {i: "q%d" % i for i in range(4)}),
)
K4k.add_edge("p0", "q0")
rk = analyze("K4join", K4k, "p0", "q0")
check("K4join maxdeg=4 ends deg 4", max(degrees(K4k).values()) == 4 and K4k.degree("p0") == 4)
check("K4join R-W deg w=6 leaves maxdeg<=4", rk["dw"] == 6 and max(degrees(rk["W"]).values()) == 6)

# If the end had degree 3, R-W has deg w = 4 and stays in maxdeg <= 4. B1 is that case; also attach a deg-3 end inside a maxdeg-4 graph.
check("B1 end deg 3, R-W deg w = 4 stays in maxdeg <= 4", B1.degree("sa") == 3 and r["dw"] == 4 and max(degrees(r["W"]).values()) == 4)

# K33 join opposite colour classes
def k33(pref):
    G = nx.complete_bipartite_graph(3, 3)
    return nx.relabel_nodes(G, {i: pref + str(i) for i in G.nodes()})

Ka, Kb = k33("a"), k33("b")
G15 = nx.compose(Ka, Kb)
G15.add_edge("a0", "b3")
r15 = analyze("K33join", G15, "a0", "b3")
check("K33join n=12 bipartite not cubic ends deg 4", r15["n"] == 12 and nx.is_bipartite(G15) and G15.degree("a0") == 4 and not all(d == 3 for d in degrees(G15).values()))
check("K33join R-W bipartite order 11 deg w=6", nx.is_bipartite(r15["W"]) and r15["W"].number_of_nodes() == 11 and r15["dw"] == 6)
check("K33join R-D bipartite, copies of end deg 4, maxdeg=4, leaves F3", nx.is_bipartite(r15["D"]) and r15["D"].degree(("c1", "a0")) == 4 and r15["D"].degree(("c2", "a0")) == 4 and max(degrees(r15["D"]).values()) == 4)
check("K33join side is K33, deg_H(u)=3", r15["H"].number_of_nodes() == 6 and r15["H"].degree("a0") == 3)

# Boundary 4 from T-056: side 9 vertices, two copies joined
side = nx.Graph()
side.add_edges_from([(1,2),(2,3),(3,4),(4,5),(5,1),(1,"v"),(2,"v"),(3,"w"),(4,"w"),("v","t"),("w","t"),("t","s"),(5,"s")])
check("B4side n=9 unique deg2 at s", side.number_of_nodes() == 9 and [x for x,d in side.degree() if d < 3] == ["s"] and side.degree("s") == 2)
Sa = nx.relabel_nodes(side, {x: ("A", x) for x in side.nodes()})
Sb = nx.relabel_nodes(side, {x: ("B", x) for x in side.nodes()})
B4 = nx.compose(Sa, Sb)
B4.add_edge(("A", "s"), ("B", "s"))
r4 = analyze("B4", B4, ("A", "s"), ("B", "s"))
check("B4 n=18 cubic no C_len4 has C_len8", r4["n"] == 18 and all(d == 3 for d in degrees(B4).values()) and not has_len(B4, 4) and has_len(B4, 8))
check("B4 R-W order 17 deg w=4", r4["W"].number_of_nodes() == 17 and r4["dw"] == 4)
check("B4 R-D cubic order 18", r4["D"].number_of_nodes() == 18 and all(d == 3 for d in degrees(r4["D"]).values()))

# F3 hereditary on these: induced subgraphs do not increase max degree
for tag, G in [("B1", B1), ("B4", B4), ("K33join", G15), ("J", J)]:
    md = max(degrees(G).values())
    # sample all induced of order n-1
    inc = False
    for x in list(G.nodes()):
        H = G.subgraph([y for y in G.nodes() if y != x])
        if H.number_of_nodes() and max(degrees(H).values()) > md:
            inc = True
    check(tag + " deleting a vertex does not raise maxdeg", not inc)

print("N_OK", len(ok))
print("N_FAIL", len(bad))
print("ALL_LOCAL", len(bad) == 0)
for f in bad:
    print("FAILDETAIL", f)
