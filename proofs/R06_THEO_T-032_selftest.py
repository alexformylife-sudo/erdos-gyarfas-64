#!/usr/bin/env python3
"""Boundary checks for T-032 residuals. Non-CEs only; not a lemma PASS."""
import networkx as nx

def two_k4_apex(d1, d2):
    G = nx.Graph()
    left = list(range(4))
    right = list(range(4, 8))
    G.add_nodes_from(left + right + [8])
    G.add_edges_from((i, j) for i in left for j in left if i < j)
    G.add_edges_from((i, j) for i in right for j in right if i < j)
    # attach c=8 to the first d1 vertices of left and first d2 of right
    for v in left[:d1]:
        G.add_edge(8, v)
    for v in right[:d2]:
        G.add_edge(8, v)
    return G, 8, set(left), set(right)

def is_c4_free(G):
    return not any(len(c) == 4 for c in nx.simple_cycles(G) if len(c) <= 4)

# --- Part A ---
G12, c, L, R = two_k4_apex(1, 2)
assert G12.number_of_nodes() == 9
assert min(dict(G12.degree()).values()) == 3
comp = list(nx.connected_components(G12.subgraph(set(G12) - {c})))
assert len(comp) == 2
d = sorted(len(set(G12[c]) & S) for S in comp)
assert d == [1, 2]
bridges = {(min(x, y), max(x, y)) for x, y in nx.bridges(G12)}
# unique edge from c to the 1-neighbour side is a bridge
singleton_side = next(S for S in comp if len(set(G12[c]) & S) == 1)
x = next(iter(set(G12[c]) & singleton_side))
assert (min(c, x), max(c, x)) in bridges
# degree-drop: remove either side, deg(c) <= 2
for S in comp:
    H = G12.subgraph(set(G12) - S).copy()
    assert H.degree(c) <= 2
assert not is_c4_free(G12)

G22, c, L, R = two_k4_apex(2, 2)
assert G22.number_of_nodes() == 9
assert G22.degree(c) == 4
assert min(dict(G22.degree()).values()) == 3
comp = list(nx.connected_components(G22.subgraph(set(G22) - {c})))
assert len(comp) == 2
assert all(len(set(G22[c]) & S) == 2 for S in comp)
bridges22 = {(min(x, y), max(x, y)) for x, y in nx.bridges(G22)}
assert all((min(c, v), max(c, v)) not in bridges22 for v in G22[c])
assert nx.is_k_edge_connected(G22, 2)
# each edge at c lies in a triangle through the other neighbour on its side
for S in comp:
    neigh = list(set(G22[c]) & S)
    assert G22.has_edge(*neigh)
assert not is_c4_free(G22)

G11, c, L, R = two_k4_apex(1, 1)
assert G11.degree(c) == 2
assert min(dict(G11.degree()).values()) == 2

# --- Part B ---
# Model C handshaking: 2|E(A)| = 3|A|-1, so |A| odd
for nA in range(1, 21, 2):
    rhs = 3 * nA - 1
    assert rhs % 2 == 0
    eA = rhs // 2
    # equal order implies equal size
    nB = nA
    eB = (3 * nB - 1) // 2
    assert eA == eB
for nA in range(2, 22, 2):
    assert (3 * nA - 1) % 2 == 1  # impossible integer size

# two-bridge middle block arithmetic
# |L| = |M|+|R| and |R| = |L|+|M| imply M empty
def forces_empty_middle(L, M, R):
    return (L == M + R) and (R == L + M)

# no positive M works
for M in range(1, 12):
    # L - R = M and R - L = M => 0 = 2M
    assert not any(forces_empty_middle(L, M, R) for L in range(1, 20) for R in range(1, 20))
# M=0 with L=R works
assert forces_empty_middle(5, 0, 5)

print("ALL_ASSERTIONS_PASSED on NetworkX", nx.__version__)
