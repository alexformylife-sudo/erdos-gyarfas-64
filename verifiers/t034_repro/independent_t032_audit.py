#!/usr/bin/env python3
"""Independent T-032 boundary audit.

Rebuilds the claimed non-CE constructions from the mathematical description
in proofs/R06_THEO_T-032_dd_residuals.md A.4 / B.5. Does not import proofs/
or code/. Consistency only; not a lemma PASS.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone, timedelta
from itertools import combinations
from pathlib import Path

import networkx as nx

SHANGHAI = timezone(timedelta(hours=8))
OUT_JSON = Path(__file__).resolve().parent / "independent_t032_audit.json"


def now_cst() -> str:
    return datetime.now(SHANGHAI).strftime("%Y-%m-%d %H:%M:%S CST")


def two_k4_apex(d1: int, d2: int):
    """Two disjoint K4s plus apex c, attached to the first d1 / d2 vertices."""
    G = nx.Graph()
    left = [0, 1, 2, 3]
    right = [4, 5, 6, 7]
    c = 8
    G.add_nodes_from(left + right + [c])
    G.add_edges_from(combinations(left, 2))
    G.add_edges_from(combinations(right, 2))
    for v in left[:d1]:
        G.add_edge(c, v)
    for v in right[:d2]:
        G.add_edge(c, v)
    return G, c, set(left), set(right)


def has_c4(G: nx.Graph) -> bool:
    # Independent of the official helper: enumerate 4-cycles via simple_cycles.
    for cyc in nx.simple_cycles(G):
        if len(cyc) == 4:
            return True
    return False


def edge_key(u, v):
    return (min(u, v), max(u, v))


def bridges_set(G: nx.Graph):
    return {edge_key(u, v) for u, v in nx.bridges(G)}


def components_of_g_minus_c(G, c):
    return list(nx.connected_components(G.subgraph(set(G) - {c})))


results = {
    "script": str(Path(__file__).resolve()),
    "imports_proofs_or_code": False,
    "networkx_version": nx.__version__,
    "started_cst": now_cst(),
    "lemma_verdict": "NONE",
    "checks": {},
}

ok = True


def record(name, passed, detail):
    global ok
    results["checks"][name] = {"passed": bool(passed), "detail": detail}
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name}: {detail}")
    if not passed:
        ok = False


# --- (1) attachments (1,2) ---
G12, c, L, R = two_k4_apex(1, 2)
n12, m12 = G12.number_of_nodes(), G12.number_of_edges()
deg12 = dict(G12.degree())
delta12 = min(deg12.values())
comps12 = components_of_g_minus_c(G12, c)
attach_counts = sorted(len(set(G12[c]) & S) for S in comps12)
bridges12 = bridges_set(G12)
singleton_side = next(S for S in comps12 if len(set(G12[c]) & S) == 1)
x = next(iter(set(G12[c]) & singleton_side))
unique_attach_edge = edge_key(c, x)
# degree-drop after deleting either side
deg_after = []
for S in comps12:
    H = G12.subgraph(set(G12) - S).copy()
    deg_after.append(H.degree(c))

record(
    "A_attachments_1_2_structure",
    n12 == 9 and delta12 == 3 and len(comps12) == 2 and attach_counts == [1, 2] and deg12[c] == 3,
    {
        "n": n12,
        "m": m12,
        "delta": delta12,
        "deg_c": deg12[c],
        "q": len(comps12),
        "attachment_counts": attach_counts,
        "degrees": {str(k): v for k, v in sorted(deg12.items())},
    },
)
record(
    "A_attachments_1_2_unique_attachment_is_bridge",
    unique_attach_edge in bridges12 and len(bridges12) == 1 and bridges12 == {unique_attach_edge},
    {
        "unique_attachment_edge": list(unique_attach_edge),
        "bridges": [list(e) for e in sorted(bridges12)],
        "unique_attachment_is_bridge": unique_attach_edge in bridges12,
        "is_the_unique_bridge_in_G": bridges12 == {unique_attach_edge},
    },
)
record(
    "A_attachments_1_2_degree_drop",
    all(d <= 2 for d in deg_after) and sorted(deg_after) == [1, 2],
    {"deg_c_after_deleting_each_side": deg_after, "all_leq_2": all(d <= 2 for d in deg_after)},
)
record(
    "A_attachments_1_2_is_non_CE_has_C4",
    has_c4(G12),
    {"has_C4": has_c4(G12), "note": "K4 blocks contain C4; consistency only, not a CE"},
)

# --- (2) attachments (2,2) ---
G22, c, L, R = two_k4_apex(2, 2)
n22 = G22.number_of_nodes()
deg22 = dict(G22.degree())
delta22 = min(deg22.values())
comps22 = components_of_g_minus_c(G22, c)
attach22 = [len(set(G22[c]) & S) for S in comps22]
bridges22 = bridges_set(G22)
incident_c = {edge_key(c, v) for v in G22[c]}
no_bridge_at_c = incident_c.isdisjoint(bridges22)
# each c-edge lies in a triangle through the other neighbour on its side
triangles_ok = True
triangle_notes = []
for S in comps22:
    neigh = list(set(G22[c]) & S)
    has_base = G22.has_edge(*neigh) if len(neigh) == 2 else False
    triangle_notes.append({"side_neighbours": neigh, "base_edge_present": has_base})
    if not (len(neigh) == 2 and has_base):
        triangles_ok = False
k_edge_2 = nx.is_k_edge_connected(G22, 2)
deg_after_22 = [G22.subgraph(set(G22) - S).copy().degree(c) for S in comps22]

record(
    "B_attachments_2_2_structure",
    n22 == 9 and deg22[c] == 4 and delta22 == 3 and len(comps22) == 2 and attach22 == [2, 2],
    {
        "n": n22,
        "delta": delta22,
        "deg_c": deg22[c],
        "q": len(comps22),
        "attachment_counts": attach22,
        "deg_c_after_deleting_each_side": deg_after_22,
    },
)
record(
    "B_attachments_2_2_no_bridges_at_c_and_2_edge_connected",
    no_bridge_at_c and len(bridges22) == 0 and k_edge_2 and triangles_ok,
    {
        "bridges": [list(e) for e in sorted(bridges22)],
        "incident_edges_at_c": [list(e) for e in sorted(incident_c)],
        "no_bridge_incident_to_c": no_bridge_at_c,
        "is_2_edge_connected": k_edge_2,
        "each_c_edge_in_triangle_on_its_side": triangles_ok,
        "triangle_notes": triangle_notes,
    },
)
record(
    "B_attachments_2_2_is_non_CE_has_C4",
    has_c4(G22),
    {"has_C4": has_c4(G22), "note": "K4 blocks contain C4; consistency only, not a CE"},
)

# --- (3) attachments (1,1) ---
G11, c, L, R = two_k4_apex(1, 1)
deg11 = dict(G11.degree())
record(
    "C_attachments_1_1_deg_c_equals_2_outside_delta_ge_3",
    G11.degree(c) == 2 and min(deg11.values()) == 2,
    {
        "n": G11.number_of_nodes(),
        "deg_c": G11.degree(c),
        "delta": min(deg11.values()),
        "already_outside_delta_ge_3": True,
    },
)

# --- (4) Model C handshaking ---
odd_ok = True
even_impossible = True
equal_size = True
odd_rows = []
for nA in range(1, 21, 2):
    rhs = 3 * nA - 1
    if rhs % 2 != 0:
        odd_ok = False
    eA = rhs // 2
    eB = (3 * nA - 1) // 2
    if eA != eB:
        equal_size = False
    odd_rows.append({"nA": nA, "rhs": rhs, "eA": eA, "equal_order_equal_size": eA == eB})
for nA in range(2, 22, 2):
    if (3 * nA - 1) % 2 != 1:
        even_impossible = False

record(
    "D_model_C_handshaking",
    odd_ok and even_impossible and equal_size,
    {
        "equation": "2|E(A)|=3|A|-1",
        "rhs_even_only_for_odd_|A|_checked_1_to_19": odd_ok,
        "even_|A|_impossible_integer_size_checked_2_to_20": even_impossible,
        "equal_order_implies_equal_size": equal_size,
        "sample_odd_rows": odd_rows[:5],
    },
)

# --- (5) two-bridge middle block arithmetic ---
def forces_empty_middle(L, M, R):
    return (L == M + R) and (R == L + M)


positive_M_counterexample = None
for M in range(1, 30):
    for L in range(0, 40):
        for R in range(0, 40):
            if forces_empty_middle(L, M, R):
                positive_M_counterexample = {"L": L, "M": M, "R": R}
                break
        if positive_M_counterexample:
            break
    if positive_M_counterexample:
        break

# Algebra: L = M+R and R = L+M => L-R = M and R-L = M => 0 = 2M => M=0,
# then L=R. Check M=0, L=R works; M=0, L!=R fails.
m0_equal_works = all(forces_empty_middle(k, 0, k) for k in range(0, 20))
m0_unequal_fails = not any(forces_empty_middle(L, 0, R) for L in range(0, 20) for R in range(0, 20) if L != R)

record(
    "E_two_bridge_middle_block_forces_M_empty",
    positive_M_counterexample is None and m0_equal_works and m0_unequal_fails,
    {
        "system": "|L|=|M|+|R| and |R|=|L|+|M|",
        "positive_M_solution_found": positive_M_counterexample,
        "M_eq_0_and_L_eq_R_satisfies": m0_equal_works,
        "M_eq_0_and_L_neq_R_fails": m0_unequal_fails,
        "algebra": "adding the two equations gives 0=2|M|, so |M|=0 and then |L|=|R|",
    },
)

results["ended_cst"] = now_cst()
results["all_independent_checks_passed"] = ok
results["ALL_ASSERTIONS_PASSED"] = ok

out_path = OUT_JSON
out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("ALL_INDEPENDENT_CHECKS_PASSED" if ok else "INDEPENDENT_CHECKS_FAILED")
print("networkx", nx.__version__)
print("wrote", out_path)
sys.exit(0 if ok else 1)
