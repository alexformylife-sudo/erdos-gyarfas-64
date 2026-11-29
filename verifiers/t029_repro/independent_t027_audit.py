#!/usr/bin/env python3
"""Independent consistency audit of the three T-027 self-test claims.

Does not import proofs/ or code/. This is not a lemma gate.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import networkx as nx

OUT = Path(__file__).resolve().parent / "independent_t027_audit.json"


def girth(G: nx.Graph):
    g = float("inf")
    for u, v in list(G.edges()):
        H = G.copy()
        H.remove_edge(u, v)
        if nx.has_path(H, u, v):
            g = min(g, nx.shortest_path_length(H, u, v) + 1)
    return None if g == float("inf") else int(g)


def has_simple_cycle_len(G: nx.Graph, k: int) -> bool:
    for c in nx.simple_cycles(G):
        if len(c) == k:
            return True
    return False


def build_three_k4_plus_bridge():
    """Three K4s sharing u, plus a fourth K4 joined to u by a unique bridge."""
    G = nx.Graph()
    u = 0
    blocks = []
    vid = 1
    for _ in range(3):
        triad = [vid, vid + 1, vid + 2]
        vid += 3
        blocks.append(triad)
        verts = [u] + triad
        for i in range(4):
            for j in range(i + 1, 4):
                G.add_edge(verts[i], verts[j])
    w = vid
    vid += 1
    far = [vid, vid + 1, vid + 2]
    for a, b in (
        (w, far[0]),
        (w, far[1]),
        (w, far[2]),
        (far[0], far[1]),
        (far[1], far[2]),
        (far[0], far[2]),
    ):
        G.add_edge(a, b)
    G.add_edge(u, w)
    return G, u, w, blocks


def build_c4free_n10():
    """Explicit C4-free planar n=10, m=16 triangle graph from the T-027 note/self-test."""
    H = nx.Graph()
    H.add_edges_from(
        [
            (0, 1),
            (0, 2),
            (0, 7),
            (0, 8),
            (1, 2),
            (1, 6),
            (2, 3),
            (3, 5),
            (3, 9),
            (4, 5),
            (4, 6),
            (4, 8),
            (5, 6),
            (5, 9),
            (7, 8),
            (7, 9),
        ]
    )
    return H


def simple_contract(G: nx.Graph, keep: int, drop: int) -> nx.Graph:
    C = G.copy()
    for nbr in list(C.neighbors(drop)):
        if nbr != keep:
            C.add_edge(keep, nbr)
    C.remove_node(drop)
    return C


def cubic_strict(n: int) -> bool:
    return (3 * n) / 2 < 15 * (n - 2) / 7


def main() -> int:
    report = {
        "purpose": "Independent consistency check of three T-027 claimed tests. Not a lemma PASS.",
        "networkx_version": nx.__version__,
        "claims": {},
        "all_independent_checks_passed": False,
    }

    G, u, w, blocks = build_three_k4_plus_bridge()
    bridges = {(min(x, y), max(x, y)) for x, y in nx.bridges(G)}
    a, b = blocks[0][0], blocks[1][0]
    Hminus = G.copy()
    Hminus.remove_node(u)
    # residual neighbours in all pairs of distinct blocks have no u-avoiding path
    no_cross_block_paths = True
    for i in range(len(blocks)):
        for j in range(i + 1, len(blocks)):
            for x in blocks[i]:
                for y in blocks[j]:
                    if nx.has_path(Hminus, x, y):
                        no_cross_block_paths = False
    claim1 = {
        "n": G.order(),
        "m": G.size(),
        "planar": bool(nx.check_planarity(G)[0]),
        "delta": min(d for _, d in G.degree()),
        "n_bridges": len(bridges),
        "unique_bridge_is_uw": bridges == {(min(u, w), max(u, w))},
        "no_u_avoiding_path_between_residual_nbrs_in_different_blocks": (
            (not nx.has_path(Hminus, a, b)) and no_cross_block_paths
        ),
        "u_is_cutvertex": u in set(nx.articulation_points(G)),
        "girth": girth(G),
    }
    claim1_ok = (
        claim1["planar"] is True
        and claim1["delta"] == 3
        and claim1["n_bridges"] == 1
        and claim1["unique_bridge_is_uw"] is True
        and claim1["no_u_avoiding_path_between_residual_nbrs_in_different_blocks"] is True
    )
    report["claims"]["three_K4s_share_u_plus_bridge_K4"] = {
        "ok": claim1_ok,
        "measured": claim1,
    }

    H = build_c4free_n10()
    common = sorted(set(H.neighbors(0)) & set(H.neighbors(1)))
    C = simple_contract(H, 0, 1)
    claim2 = {
        "n": H.order(),
        "m": H.size(),
        "planar": bool(nx.check_planarity(H)[0]),
        "delta": min(d for _, d in H.degree()),
        "C4": has_simple_cycle_len(H, 4),
        "girth": girth(H),
        "common_nbrs_01": common,
        "deg_common_nbr_before": H.degree(2) if 2 in H else None,
        "after_contract_01_delta": min(d for _, d in C.degree()),
        "after_contract_01_deg_of_former_common_nbr": C.degree(2) if 2 in C else None,
    }
    claim2_ok = (
        claim2["n"] == 10
        and claim2["m"] == 16
        and claim2["planar"] is True
        and claim2["delta"] == 3
        and claim2["C4"] is False
        and claim2["common_nbrs_01"] == [2]
        and claim2["deg_common_nbr_before"] == 3
        and claim2["after_contract_01_deg_of_former_common_nbr"] == 2
        and claim2["after_contract_01_delta"] == 2
    )
    report["claims"]["c4free_planar_n10_m16_triangle_contract"] = {
        "ok": claim2_ok,
        "measured": claim2,
    }

    # Algebra: 3n/2 < 15(n-2)/7 iff 21n < 30n - 60 iff 9n > 60 iff n > 20/3.
    # For even n: false at 4,6; true for all even n >= 8.
    values = {n: cubic_strict(n) for n in range(4, 41, 2)}
    algebra_threshold = 20 / 3
    claim3_ok = (
        values[4] is False
        and values[6] is False
        and all(values[n] for n in range(8, 41, 2))
        and all((n > algebra_threshold) is values[n] for n in range(4, 41, 2))
    )
    report["claims"]["cubic_dowden_comparison"] = {
        "ok": claim3_ok,
        "algebra": "3n/2 < 15(n-2)/7 iff n > 20/3",
        "fails_even_n": [n for n in range(4, 41, 2) if not values[n]],
        "holds_even_n_sample": [n for n in range(4, 41, 2) if values[n]],
        "values_even_n_4_to_40": values,
    }

    report["all_independent_checks_passed"] = all(
        c["ok"] for c in report["claims"].values()
    )
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("INDEPENDENT_AUDIT", "PASSED" if report["all_independent_checks_passed"] else "FAILED")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["all_independent_checks_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
