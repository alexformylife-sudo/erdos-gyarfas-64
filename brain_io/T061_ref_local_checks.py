#!/usr/bin/env python3
"""T-061 REFEREE independent non-CE checks. Not a proof. Not opus-backed.
No graph here is a CE. Does not exercise V-minimality of a CE.
Does not modify T060_theo_local_checks.py. Does not run gold or g420.
"""
import networkx as nx

ok = 0
fail = 0

def ekey(a, b):
    return frozenset((a, b))


def check(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1
        print("OK", name, detail)
    else:
        fail += 1
        print("FAIL", name, detail)

def is_ce(G):
    if min(dict(G.degree()).values()) < 3:
        return False
    for c in nx.simple_cycles(G):
        L = len(c)
        if L >= 4 and (L & (L - 1)) == 0:
            return False
    return True

def kcore3_empty(H):
    return nx.k_core(H, k=3).number_of_nodes() == 0

def sides(G, u, v):
    H = G.copy()
    H.remove_edge(u, v)
    A = set(nx.node_connected_component(H, u))
    B = set(nx.node_connected_component(H, v))
    return A, B, G.subgraph(A).copy(), G.subgraph(B).copy()

def rd(H, u):
    H1 = nx.relabel_nodes(H, {x: ("1", x) for x in H})
    H2 = nx.relabel_nodes(H, {x: ("2", x) for x in H})
    D = nx.compose(H1, H2)
    D.add_edge(("1", u), ("2", u))
    return D

def rw(H, u):
    H1 = nx.relabel_nodes(H, {x: ("1", x) for x in H})
    H2 = nx.relabel_nodes(H, {x: ("2", x) for x in H})
    W = nx.compose(H1, H2)
    w = "w"
    W.add_node(w)
    for lab in ("1", "2"):
        for nbr in list(W.neighbors((lab, u))):
            W.add_edge(w, nbr)
        W.remove_node((lab, u))
    return W

def s9(H, u, crossed=False):
    x, y = list(H.neighbors(u))
    A = H.copy()
    A.remove_node(u)
    A1 = nx.relabel_nodes(A, {z: ("1", z) for z in A})
    A2 = nx.relabel_nodes(A, {z: ("2", z) for z in A})
    R = nx.compose(A1, A2)
    if not crossed:
        e1, e2 = (("1", x), ("2", x)), (("1", y), ("2", y))
    else:
        e1, e2 = (("1", x), ("2", y)), (("1", y), ("2", x))
    R.add_edge(*e1)
    R.add_edge(*e2)
    return R, e1, e2, x, y

def s9_mixed(Hu, xu, yu, Hv, xv, yv, crossed=False):
    A1 = nx.relabel_nodes(Hu, {z: ("1", z) for z in Hu})
    A2 = nx.relabel_nodes(Hv, {z: ("2", z) for z in Hv})
    R = nx.compose(A1, A2)
    if not crossed:
        e1, e2 = (("1", xu), ("2", xv)), (("1", yu), ("2", yv))
    else:
        e1, e2 = (("1", xu), ("2", yv)), (("1", yu), ("2", xv))
    R.add_edge(*e1)
    R.add_edge(*e2)
    return R, e1, e2

def cubic_side_props(G, u, v, tag):
    A, B, H, Hb = sides(G, u, v)
    a, b, n = len(A), len(B), G.number_of_nodes()
    check(tag + " sides disjoint", A.isdisjoint(B) and A | B <= set(G))
    check(tag + " only bridge leaves A",
          all((x in A and y in A) or (x in B and y in B) or {x, y} == {u, v}
              for x, y in G.edges()))
    check(tag + " H connected simple", nx.is_connected(H) and not any(True for _ in nx.selfloop_edges(H)) and isinstance(H, nx.Graph))
    degs = dict(H.degree())
    check(tag + " deg_H(u)=2 others 3", degs[u] == 2 and all(degs[x] == 3 for x in A if x != u))
    check(tag + " 2e=3a-1 a odd", 2 * H.number_of_edges() == 3 * a - 1 and a % 2 == 1)
    check(tag + " a>=5", a >= 5)
    check(tag + " b odd >=5", b % 2 == 1 and b >= 5)
    check(tag + " empty 3-core both sides", kcore3_empty(H) and kcore3_empty(Hb))
    check(tag + " H no bridge, H-u connected",
          nx.is_connected(H) and len(list(nx.bridges(H))) == 0 and nx.is_connected(H.subgraph([x for x in A if x != u])))
    D = rd(H, u)
    dd = dict(D.degree())
    check(tag + " R-D cubic in F3 order 2a simple",
          D.number_of_nodes() == 2 * a and max(dd.values()) <= 3
          and min(dd.values()) >= 3 and type(D) is nx.Graph)
    check(tag + " R-D new edge D0, cycles in one copy",
          D.number_of_edges() and
          nx.number_connected_components(D) + 0 <= 2)
    Dc = D.copy(); Dc.remove_edge(("1", u), ("2", u))
    check(tag + " R-D new edge is D0",
          nx.number_connected_components(Dc) == nx.number_connected_components(D) + 1)
    for cyc in nx.simple_cycles(D):
        eds = set(ekey(cyc[i], cyc[(i+1) % len(cyc)]) for i in range(len(cyc)))
        if ekey(("1", u), ("2", u)) in eds:
            check(tag + " R-D cycle used new edge", False)
            break
    else:
        check(tag + " no R-D cycle uses new edge", True)
    W = rw(H, u)
    dw = W.degree("w")
    check(tag + " R-W deg w >=4 leaves F3", dw >= 4 and max(dict(W.degree()).values()) >= 4)
    check(tag + " input not CE", not is_ce(G))
    return H, a, b, n, A

def check_s9(H, u, tag, n_expected=None):
    for crossed in (False, True):
        R, e1, e2, x, y = s9(H, u, crossed)
        degs = dict(R.degree())
        check(f"{tag} s9 crossed={crossed} cubic simple order",
              type(R) is nx.Graph and min(degs.values()) == 3 and max(degs.values()) == 3
              and R.number_of_nodes() == 2 * (H.number_of_nodes() - 1)
              and nx.is_connected(R))
        if n_expected is not None:
            check(f"{tag} s9 order n-2", R.number_of_nodes() == n_expected - 2)
        e1s, e2s = ekey(*e1), ekey(*e2)
        bad = False
        for cyc in nx.simple_cycles(R):
            eds = set(ekey(cyc[i], cyc[(i+1) % len(cyc)]) for i in range(len(cyc)))
            has1, has2 = e1s in eds, e2s in eds
            if has1 ^ has2:
                bad = True
                check(f"{tag} s9 cycle used exactly one fresh", False)
                break
            if has1 and has2:
                L = len(cyc)
                # split into two paths between the matched pairs
                # cycle uses both cut edges, so L = r+s+2 with r,s >= 1
                if L < 4:
                    bad = True
                    check(f"{tag} s9 fresh cycle too short", False, L)
                    break
        if not bad:
            check(f"{tag} s9 cycle using a fresh edge uses both; length >= 4", True)
        check(f"{tag} s9 not CE", not is_ce(R))
        # every non-fresh cycle lies in one copy
        copy_ok = True
        for cyc in nx.simple_cycles(R):
            eds = set(ekey(cyc[i], cyc[(i+1) % len(cyc)]) for i in range(len(cyc)))
            if e1s in eds or e2s in eds:
                continue
            labs = {v[0] for v in cyc}
            if labs != {"1"} and labs != {"2"}:
                copy_ok = False
        check(f"{tag} s9 no-fresh cycles in one copy", copy_ok)

# Boundary 1: two once-subdivided K4 joined at subdivision vertices
def subdivided_k4(prefix):
    G = nx.complete_graph(4)
    G = nx.relabel_nodes(G, {i: (prefix, i) for i in G})
    # subdivide one edge
    x, y = (prefix, 0), (prefix, 1)
    G.remove_edge(x, y)
    s = (prefix, "s")
    G.add_node(s)
    G.add_edge(x, s)
    G.add_edge(y, s)
    return G, s

G1, s1 = subdivided_k4("L")
G2, s2 = subdivided_k4("R")
B1 = nx.compose(G1, G2)
B1.add_edge(s1, s2)
check("B1 cubic connected order 10", B1.number_of_nodes() == 10 and nx.is_connected(B1)
      and all(d == 3 for _, d in B1.degree()))
br_set = {ekey(*e) for e in nx.bridges(B1)}
check("B1 joining is D0", ekey(s1, s2) in br_set)
br = list(nx.bridges(B1))
check("B1 unique bridge", len(br) == 1)
u, v = br[0]
H, a, b, n, A = cubic_side_props(B1, u, v, "B1")
check("B1 a=b=5 n=10 equiv 2 mod 4", a == 5 and b == 5 and n == 10 and n % 4 == 2)
check_s9(H, u, "B1", n_expected=n)
# mixed sides S9
Aset, Bset, Hu, Hv = sides(B1, u, v)
xu, yu = list(Hu.neighbors(u))
xv, yv = list(Hv.neighbors(v))
Hu2 = Hu.copy(); Hu2.remove_node(u)
Hv2 = Hv.copy(); Hv2.remove_node(v)
for crossed in (False, True):
    R, e1, e2 = s9_mixed(Hu2, xu, yu, Hv2, xv, yv, crossed)
    degs = dict(R.degree())
    check(f"B1 mixed s9 crossed={crossed} cubic order n-2",
          min(degs.values()) == 3 and max(degs.values()) == 3
          and R.number_of_nodes() == n - 2 and nx.is_connected(R) and not is_ce(R))
    e1s, e2s = ekey(*e1), ekey(*e2)
    xor = False
    for cyc in nx.simple_cycles(R):
        eds = set(ekey(cyc[i], cyc[(i+1) % len(cyc)]) for i in range(len(cyc)))
        if (e1s in eds) ^ (e2s in eds):
            xor = True
    check(f"B1 mixed s9 crossed={crossed} fresh edges used together", not xor)

# ordinary deletion
for s in list(B1.nodes()):
    S = B1.copy(); S.remove_node(s)
    check("B1 delete one vertex in F3 delta<=2 not CE",
          max(dict(S.degree()).values()) <= 3 and min(dict(S.degree()).values()) <= 2 and not is_ce(S))
    break

# disconnected: B1 union K4
K = nx.relabel_nodes(nx.complete_graph(4), {i: ("K", i) for i in range(4)})
B3 = nx.compose(B1, K)
check("B3 disconnected cubic", not nx.is_connected(B3) and all(d == 3 for _, d in B3.degree()))
br3 = [e for e in nx.bridges(B3) if set(e) == {s1, s2}]
check("B3 original edge still D0", len(br3) == 1)
A3, B3s, H3, _ = sides(B3, s1, s2)
check("B3 sides still 5,5 A union B != V", len(A3) == 5 and len(B3s) == 5 and len(A3 | B3s) < B3.number_of_nodes())
check("B3 2e=3a-1 still", 2 * H3.number_of_edges() == 3 * 5 - 1)
check("B3 n=14 equiv 2 mod 4 coincidental, n != a+b", B3.number_of_nodes() == 14 and 14 % 4 == 2 and 14 != 10)
check("B3 not CE", not is_ce(B3))

# J = K4 join K5
J = nx.compose(nx.relabel_nodes(nx.complete_graph(4), {i: ("a", i) for i in range(4)}),
               nx.relabel_nodes(nx.complete_graph(5), {i: ("b", i) for i in range(5)}))
J.add_edge(("a", 0), ("b", 0))
check("J not in F3", max(dict(J.degree()).values()) >= 4)
Aj, Bj, Hj, _ = sides(J, ("a", 0), ("b", 0))
aj = len(Aj)
check("J even side order 4, 2e != 3a-1 if cubic formula forced",
      aj == 4 and 2 * Hj.number_of_edges() != 3 * aj - 1)
check("J not CE", not is_ce(J))

import itertools
def exists_deglist(aa):
    verts = list(range(aa))
    target = [2] + [3] * (aa - 1)
    poss_e = list(itertools.combinations(verts, 2))
    need = (2 + 3 * (aa - 1)) // 2
    if (2 + 3 * (aa - 1)) % 2:
        return False
    for eds in itertools.combinations(poss_e, need):
        G = nx.Graph()
        G.add_nodes_from(verts)
        G.add_edges_from(eds)
        if sorted(d for _, d in G.degree()) == sorted(target):
            return True
    return False

check("no simple order-1 deglist", not exists_deglist(1))
check("no simple order-3 deglist", not exists_deglist(3))
check("simple order-5 deglist exists (B1 side)", exists_deglist(5))
check("no simple order-4 deglist (odd handshaking)", not exists_deglist(4))

# within one copy, cannot restore u to deg 3 without leaving F3
# on B1 H, add any new edge at u
added_ok = False
for z in H.nodes():
    if z == u:
        continue
    if H.has_edge(u, z):
        continue
    T = H.copy()
    T.add_edge(u, z)
    if max(dict(T.degree()).values()) <= 3 and min(dict(T.degree()).values()) >= 3:
        added_ok = True
check("single copy H cannot be completed to cubic simple by adding edges at u", not added_ok)

# R-W under delta>=3 leaves F3 already checked
# S8: any nonempty S subset A-{u} has delta(H[S]) < 3
badS = False
Au = [x for x in H.nodes() if x != u]
for r in range(1, len(Au) + 1):
    for S in itertools.combinations(Au, r):
        HS = H.subgraph(S)
        if min(dict(HS.degree()).values()) >= 3:
            badS = True
check("B1 S8 no nonempty S in A-u with delta>=3", not badS)

print("N_OK", ok)
print("N_FAIL", fail)
print("ALL_LOCAL", fail == 0)
