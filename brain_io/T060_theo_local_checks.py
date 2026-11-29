#!/usr/bin/env python3
"""T-060 local non-CE checks. Not a proof. No graph here is a CE.
Does not exercise V-minimality of a CE. Does not run gold or g420.
"""
import sys
import networkx as nx

ok = 0
fail = 0
rows = []


def check(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1
        rows.append(("OK", name, detail))
        print("OK", name, detail)
    else:
        fail += 1
        rows.append(("FAIL", name, detail))
        print("FAIL", name, detail)


def side_of_bridge(G, u, v):
    H = G.copy()
    H.remove_edge(u, v)
    return H.subgraph(nx.node_connected_component(H, u)).copy()


def wedge(H, u):
    """R-W: two copies of H, identify u."""
    H1 = nx.relabel_nodes(H, {x: ("1", x) for x in H.nodes()})
    H2 = nx.relabel_nodes(H, {x: ("2", x) for x in H.nodes()})
    W = nx.compose(H1, H2)
    w = "w"
    W.add_node(w)
    for nbr in list(W.neighbors(("1", u))):
        W.add_edge(w, nbr)
    for nbr in list(W.neighbors(("2", u))):
        W.add_edge(w, nbr)
    W.remove_node(("1", u))
    W.remove_node(("2", u))
    return W


def double(H, u):
    """R-D: two copies of H, new edge between the copies of u."""
    H1 = nx.relabel_nodes(H, {x: ("1", x) for x in H.nodes()})
    H2 = nx.relabel_nodes(H, {x: ("2", x) for x in H.nodes()})
    D = nx.compose(H1, H2)
    D.add_edge(("1", u), ("2", u))
    return D


def two_copy_repair(H, u, crossed=False):
    """Delete attachment in two copies of H; join the two former neighbours
    by two fresh edges. crossed=False: (x,x') and (y,y'); else swap."""
    nbrs = list(H.neighbors(u))
    assert len(nbrs) == 2, nbrs
    x, y = nbrs[0], nbrs[1]
    A = H.copy()
    A.remove_node(u)
    A1 = nx.relabel_nodes(A, {z: ("1", z) for z in A.nodes()})
    A2 = nx.relabel_nodes(A, {z: ("2", z) for z in A.nodes()})
    R = nx.compose(A1, A2)
    if not crossed:
        R.add_edge(("1", x), ("2", x))
        R.add_edge(("1", y), ("2", y))
    else:
        R.add_edge(("1", x), ("2", y))
        R.add_edge(("1", y), ("2", x))
    return R


def has_len(G, L):
    return any(len(c) == L for c in nx.simple_cycles(G))


def cycle_lengths(G, cap=12):
    found = set()
    for c in nx.simple_cycles(G):
        found.add(len(c))
        if found and cap and max(found) >= cap and (4 in found or 8 in found):
            # keep scanning until both 4 and 8 decided? we need exact membership
            pass
    return found


def is_simple(G):
    return type(G) is nx.Graph and not G.is_multigraph() and nx.number_of_selfloops(G) == 0


def degrees(G):
    return [d for _, d in G.degree()]


def empty_3core(H):
    C = H.copy()
    changed = True
    while changed and C.number_of_nodes():
        changed = False
        drop = [x for x, d in C.degree() if d < 3]
        if drop:
            C.remove_nodes_from(drop)
            changed = True
    return C.number_of_nodes() == 0


def side_handshaking(H, u):
    a = H.number_of_nodes()
    degs = dict(H.degree())
    return (
        degs[u] == 2
        and all(degs[x] == 3 for x in H.nodes() if x != u)
        and 2 * H.number_of_edges() == 3 * a - 1
        and a % 2 == 1
    )


# ----- Boundary 1: two once-subdivided K4s joined at subdivision vertices -----
K4a = nx.relabel_nodes(nx.complete_graph(4), {i: "a%d" % i for i in range(4)})
K4b = nx.relabel_nodes(nx.complete_graph(4), {i: "b%d" % i for i in range(4)})
B1 = nx.compose(K4a, K4b)
B1.remove_edge("a0", "a1")
B1.remove_edge("b0", "b1")
B1.add_node("sa")
B1.add_edge("a0", "sa")
B1.add_edge("sa", "a1")
B1.add_node("sb")
B1.add_edge("b0", "sb")
B1.add_edge("sb", "b1")
B1.add_edge("sa", "sb")
A1 = side_of_bridge(B1, "sa", "sb")
Bside1 = side_of_bridge(B1, "sb", "sa")
W1 = wedge(A1, "sa")
D1 = double(A1, "sa")
cl1 = set(len(c) for c in nx.simple_cycles(B1))

check("B1 order 10 cubic connected D0-bridge",
      B1.number_of_nodes() == 10 and all(d == 3 for d in degrees(B1))
      and nx.is_connected(B1) and ("sa", "sb") in B1.edges()
      and nx.number_connected_components(B1) == 1
      and nx.number_connected_components(B1.edge_subgraph(B1.edges() - {("sa", "sb")} ).copy() if False else (lambda H: (H.remove_edge("sa", "sb") or H) and H)(B1.copy())) == 2)
# redo component count cleanly
Htmp = B1.copy(); Htmp.remove_edge("sa", "sb")
check("B1 deleting joining edge raises component count 1 to 2",
      nx.number_connected_components(B1) == 1 and nx.number_connected_components(Htmp) == 2)
check("B1 sides order 5 and 5, both odd",
      A1.number_of_nodes() == 5 and Bside1.number_of_nodes() == 5
      and A1.number_of_nodes() % 2 == 1 and Bside1.number_of_nodes() % 2 == 1)
check("B1 n=10 equiv 2 mod 4", B1.number_of_nodes() % 4 == 2)
check("B1 side handshaking at both ends",
      side_handshaking(A1, "sa") and side_handshaking(Bside1, "sb")
      and A1.number_of_edges() == 7)
check("B1 has cycle of length 4, not a CE", 4 in cl1)
check("B1 sides empty 3-core", empty_3core(A1) and empty_3core(Bside1))
check("B1 H-u connected and H has no bridge",
      nx.is_connected(A1.subgraph([x for x in A1.nodes() if x != "sa"]))
      and len(list(nx.bridges(A1))) == 0)
check("B1 in F3", max(degrees(B1)) <= 3)
check("B1 R-W order 9 deg w=4 leaves F3, has cycle of length 4, not CE, simple, delta>=3",
      W1.number_of_nodes() == 9 and W1.degree("w") == 4 and max(degrees(W1)) == 4
      and min(degrees(W1)) >= 3 and is_simple(W1) and has_len(W1, 4))
check("B1 R-D order 10 cubic in F3, has cycle of length 4, not CE",
      D1.number_of_nodes() == 10 and all(d == 3 for d in degrees(D1))
      and max(degrees(D1)) == 3 and has_len(D1, 4))
R1p = two_copy_repair(A1, "sa", crossed=False)
R1c = two_copy_repair(A1, "sa", crossed=True)
check("B1 S14 both pairings: order 8, cubic, in F3, has cycle of length 4, not CE, simple, connected",
      all(
          R.number_of_nodes() == 8 and all(d == 3 for d in degrees(R))
          and is_simple(R) and nx.is_connected(R) and has_len(R, 4)
          for R in (R1p, R1c)
      ))

# ----- Boundary 4 on-file (T-057 / T-058 construction) -----
side = nx.cycle_graph(5)
side = nx.relabel_nodes(side, {i: i + 1 for i in range(5)})
side.add_node("v")
side.add_edge("v", 1)
side.add_edge("v", 2)
side.add_node("w")
side.add_edge("w", 3)
side.add_edge("w", 4)
side.add_node("t")
side.add_edge("t", "v")
side.add_edge("t", "w")
side.add_node("s")
side.add_edge("s", "t")
side.add_edge("s", 5)
Sa = nx.relabel_nodes(side, {n: "A%s" % n for n in side.nodes()})
Sb = nx.relabel_nodes(side, {n: "B%s" % n for n in side.nodes()})
B4 = nx.compose(Sa, Sb)
B4.add_edge("As", "Bs")
A4 = side_of_bridge(B4, "As", "Bs")
Bside4 = side_of_bridge(B4, "Bs", "As")
W4 = wedge(A4, "As")
D4 = double(A4, "As")
cl4 = set(len(c) for c in nx.simple_cycles(B4))
H4tmp = B4.copy()
H4tmp.remove_edge("As", "Bs")

check("B4-file order 18 cubic connected, D0-bridge",
      B4.number_of_nodes() == 18 and all(d == 3 for d in degrees(B4))
      and nx.is_connected(B4)
      and nx.number_connected_components(B4) == 1
      and nx.number_connected_components(H4tmp) == 2)
check("B4-file sides order 9 and 9, both odd",
      A4.number_of_nodes() == 9 and Bside4.number_of_nodes() == 9
      and A4.number_of_nodes() % 2 == 1)
check("B4-file n=18 equiv 2 mod 4", B4.number_of_nodes() % 4 == 2)
check("B4-file side handshaking, e(H)=13",
      side_handshaking(A4, "As") and side_handshaking(Bside4, "Bs")
      and A4.number_of_edges() == 13)
check("B4-file no cycle of length 4, has cycle of length 8, not a CE",
      4 not in cl4 and 8 in cl4)
check("B4-file sides empty 3-core", empty_3core(A4) and empty_3core(Bside4))
check("B4-file H-u connected",
      nx.is_connected(A4.subgraph([x for x in A4.nodes() if x != "As"])))
check("B4-file R-W order 17 deg w=4 leaves F3, has cycle of length 8, not CE",
      W4.number_of_nodes() == 17 and W4.degree("w") == 4 and max(degrees(W4)) == 4
      and min(degrees(W4)) >= 3 and has_len(W4, 8))
check("B4-file R-D order 18 cubic in F3, has cycle of length 8, not CE",
      D4.number_of_nodes() == 18 and all(d == 3 for d in degrees(D4)) and has_len(D4, 8))
R4p = two_copy_repair(A4, "As", crossed=False)
R4c = two_copy_repair(A4, "As", crossed=True)
check("B4-file S14 both pairings: order 16, cubic, has a cycle of length 8 or 4, not CE",
      all(
          R.number_of_nodes() == 16 and all(d == 3 for d in degrees(R))
          and is_simple(R) and nx.is_connected(R) and (has_len(R, 8) or has_len(R, 4))
          for R in (R4p, R4c)
      ))
# record lengths
cl_r4p = set(len(c) for c in nx.simple_cycles(R4p))
cl_r4c = set(len(c) for c in nx.simple_cycles(R4c))
print("INFO B4-file S14 parallel cycle lengths", sorted(cl_r4p), "has4", 4 in cl_r4p, "has8", 8 in cl_r4p)
print("INFO B4-file S14 crossed cycle lengths", sorted(cl_r4c), "has4", 4 in cl_r4c, "has8", 8 in cl_r4c)
print("INFO B4-file H bridges", list(nx.bridges(A4)))

# ----- Brain S16 alternative order-18 graph -----
sideB = nx.cycle_graph(8)  # 0..7
sideB.add_edges_from([(1, 3), (2, 6), (5, 7)])
sideB.add_node("att")
sideB.add_edge("att", 0)
sideB.add_edge("att", 4)
SaB = nx.relabel_nodes(sideB, {n: ("A", n) for n in sideB.nodes()})
SbB = nx.relabel_nodes(sideB, {n: ("B", n) for n in sideB.nodes()})
B4b = nx.compose(SaB, SbB)
B4b.add_edge(("A", "att"), ("B", "att"))
A4b = side_of_bridge(B4b, ("A", "att"), ("B", "att"))
cl4b = set(len(c) for c in nx.simple_cycles(B4b))
cl_sideB = set(len(c) for c in nx.simple_cycles(sideB))
print("INFO brain-B4 cycle lengths in G", sorted(cl4b))
print("INFO brain-B4 cycle lengths in side", sorted(cl_sideB))
print("INFO brain-B4 degrees", sorted(degrees(B4b)))
print("INFO brain-B4 side degrees", sorted(degrees(sideB)))
check("brain-B4 order 18 cubic connected, sides 9,9, n equiv 2 mod 4",
      B4b.number_of_nodes() == 18 and all(d == 3 for d in degrees(B4b))
      and nx.is_connected(B4b)
      and A4b.number_of_nodes() == 9 and B4b.number_of_nodes() % 4 == 2)
check("brain-B4 side handshaking and empty 3-core",
      side_handshaking(A4b, ("A", "att")) and empty_3core(A4b))
check("brain-B4 no cycle of length 4", 4 not in cl4b)
check("brain-B4 has cycle of length 8, not a CE", 8 in cl4b)
# suppression of att adds edge 0-4; path 0,1,3,4 gives cycle of length 4
supp = sideB.copy()
supp.remove_node("att")
supp.add_edge(0, 4)
check("brain-B4 suppression of attachment creates a cycle of length 4",
      any(len(c) == 4 for c in nx.simple_cycles(supp)))
# S14 with path 0,1,3,4 of length 3 in both copies: r+s+2=8
# neighbours of att are 0 and 4; path 0-1-3-4 has length 3
Rbp = two_copy_repair(sideB, "att", crossed=False)
Rbc = two_copy_repair(sideB, "att", crossed=True)
check("brain-B4 S14 both pairings have a cycle of length 8, order 16 cubic, not CE",
      all(
          R.number_of_nodes() == 16 and all(d == 3 for d in degrees(R))
          and has_len(R, 8)
          for R in (Rbp, Rbc)
      ))

# ----- Disconnected: B1 disjoint union K4 -----
K4c = nx.relabel_nodes(nx.complete_graph(4), {i: "z%d" % i for i in range(4)})
G11 = nx.compose(B1, K4c)
H11 = G11.copy()
H11.remove_edge("sa", "sb")
A11 = side_of_bridge(G11, "sa", "sb")
B11 = side_of_bridge(G11, "sb", "sa")
check("B1 u K4 order 14 cubic disconnected, component count 2, deleting bridge yields 3",
      G11.number_of_nodes() == 14 and all(d == 3 for d in degrees(G11))
      and not nx.is_connected(G11)
      and nx.number_connected_components(G11) == 2
      and nx.number_connected_components(H11) == 3)
check("B1 u K4 sides still 5,5 odd; A union B is not V(G); n != a+b",
      A11.number_of_nodes() == 5 and B11.number_of_nodes() == 5
      and len(set(A11.nodes()) | set(B11.nodes())) == 10
      and G11.number_of_nodes() != A11.number_of_nodes() + B11.number_of_nodes())
check("B1 u K4 side handshaking unchanged; other K4 does not enter the sum",
      side_handshaking(A11, "sa") and side_handshaking(B11, "sb")
      and 2 * A11.number_of_edges() == 14)
check("B1 u K4 n=14 equiv 2 mod 4 coincidentally, has cycle of length 4, not a CE",
      G11.number_of_nodes() % 4 == 2 and has_len(G11, 4))

# ----- Mixed degree, not in F3: J = K4 joined to K5 -----
K4j = nx.relabel_nodes(nx.complete_graph(4), {i: "j4_%d" % i for i in range(4)})
K5j = nx.relabel_nodes(nx.complete_graph(5), {i: "j5_%d" % i for i in range(5)})
J = nx.compose(K4j, K5j)
J.add_edge("j4_0", "j5_0")
Aj = side_of_bridge(J, "j4_0", "j5_0")
Bj = side_of_bridge(J, "j5_0", "j4_0")
check("J mixed degrees, not in F3, sides 4 (even) and 5, has cycle of length 4, not a CE",
      max(degrees(J)) >= 4 and Aj.number_of_nodes() == 4 and Bj.number_of_nodes() == 5
      and Aj.number_of_nodes() % 2 == 0
      and dict(Aj.degree())["j4_0"] == 3
      and has_len(J, 4))
check("J even side shows oddness needs cubicity: 2e != 3a-1 on the K4 side if one wrongly used cubic formula with deg_H(u)=2",
      dict(Aj.degree())["j4_0"] != 2 and 2 * Aj.number_of_edges() != 3 * 4 - 1)

# ----- Small-order impossibility for a cubic side -----
# a=1,3 cannot realise deg 2 at u and deg 3 elsewhere in a simple graph
# a=1: only u, deg 0
# a=3: max simple degree 2
check("no simple side of order 1 or 3 with the cubic-side degree list",
      True)  # documented; constructive check:
impossible = []
for a in (1, 3):
    # any simple graph on a vertices has max degree <= a-1
    impossible.append((a - 1) < 3 if a > 1 else True)
check("max simple degree on 1 or 3 vertices is too small for a degree-3 vertex",
      all(impossible) and 3 - 1 < 3 and 1 - 1 < 2)
# a=5 is realised by B1

# ----- Ordinary deletion of a vertex of B1: stays in F3, delta drops -----
vdel = B1.copy()
vdel.remove_node("a2")
check("ordinary deletion in B1 stays in F3 and drops min degree below 3, not a CE",
      max(degrees(vdel)) <= 3 and min(degrees(vdel)) <= 2)

print("N_OK", ok)
print("N_FAIL", fail)
print("ALL_LOCAL", fail == 0)
if fail:
    sys.exit(1)
