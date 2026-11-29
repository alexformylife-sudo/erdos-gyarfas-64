#!/usr/bin/env python3
"""T-048 boundary/self-check of the T-046 packet ONLY.

Not a solver. Not an encoder. Not a claim about the 102006-file pool.
cycle_detect is not gold. These asserts certify the eight packet JSON files
and the two distinct edge-sets they contain. Absence of C4/C8 in G_pref is
exhaustive for that one n=24 graph, not an absence proof for Track 3.

Run:
  /workspace/erdos64_workspace/venv/bin/python \
    /workspace/erdos64_workspace/proofs/W2_THEO_T-048_selftest.py
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import networkx as nx

ROOT = Path("/workspace/erdos64_workspace")
PACKET = ROOT / "runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet"

EXPECTED_FILE_SHA = {
    "sample_01_near_miss_n24_seed0_30456.json": "872c5bf8a0ef5fe8ff43539133a24fb693c73853acdf544026931c135679fe59",
    "sample_02_near_miss_n24_seed0_44766.json": "95169163e087d24265c0fb5b007e3be94c22fe49fa1316311d5b12f36827044a",
    "sample_03_near_miss_n24_seed0_59076.json": "0ec3d2a14ac66435a42c9f70419fd02856b58a3509a13aa2bcc578dcf425adde",
    "sample_04_near_miss_n24_seed0_73386.json": "adb56f33268ed10de24713df8428bfe6d950204fe8e5194d55d5dd8e7c5171d3",
    "sample_05_near_miss_n24_seed0_87696.json": "dd159dc190b45a054b6877e1ce7ba197b2edb57fbaa62869ae0622c05a5f5aea",
    "sample_06_near_miss_n24_seed0_102006.json": "3799a8ac019a446daca9c09128e733d41f6b4a0650f1c9b4c4c975c17e6dd348",
    "sample_07_near_miss_n24_seed0_00694.json": "0efd906bf50c059762dbdd8e10c7a991db2969f653301cbdac36c08cdd01d660",
    "sample_08_near_miss_n24_seed0_30455.json": "3c78dc0d79d5021cbc6ff87417bf98d8d3eb102fe99f8b9d2332af74117e5ced",
}

EDGE_SHA_PREF = "883f20eff3f7e17e"  # prefix of sha256(str(sorted undirected edges))
EDGE_SHA_C8 = "cc9612625e3fdfbc"


def edge_key(edges):
    return tuple(sorted(tuple(sorted(e)) for e in edges))


def edge_sha_prefix(edges, n=16):
    return hashlib.sha256(str(edge_key(edges)).encode()).hexdigest()[:n]


def load(path: Path):
    d = json.loads(path.read_text())
    g = nx.Graph()
    g.add_edges_from(map(tuple, d["edges"]))
    return d, g


def canon_cycle(c):
    c = list(c)
    i = c.index(min(c))
    c = c[i:] + c[:i]
    if c[1] > c[-1]:
        c = [c[0]] + list(reversed(c[1:]))
    return tuple(c)


def cycles_len(g, L):
    found = set()

    def bt(path):
        if len(path) == L:
            if g.has_edge(path[-1], path[0]):
                found.add(canon_cycle(path))
            return
        for w in g.neighbors(path[-1]):
            if w > path[0] and w not in path:
                bt(path + [w])

    for s in g.nodes():
        bt([s])
    return found


def is_simple_cycle(g, vs):
    n = len(vs)
    return n >= 3 and len(set(vs)) == n and all(
        g.has_edge(vs[i], vs[(i + 1) % n]) for i in range(n)
    )


def chords(g, cyc):
    n = len(cyc)
    pos = {v: i for i, v in enumerate(cyc)}
    seen = set()
    out = []
    for i, u in enumerate(cyc):
        for v in g.neighbors(u):
            j = pos.get(v)
            if j is None:
                continue
            d = min((j - i) % n, (i - j) % n)
            if d >= 2:
                a = tuple(sorted((u, v)))
                if a not in seen:
                    seen.add(a)
                    out.append((a[0], a[1], d))
    return out


def main():
    files = sorted(PACKET.glob("sample_*.json"))
    assert len(files) == 8, len(files)
    graphs = []
    for p in files:
        raw = p.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == EXPECTED_FILE_SHA[p.name], p.name
        d, g = load(p)
        assert d["label"] == "near_miss_not_a_counterexample"
        assert d["n"] == 24 and g.number_of_nodes() == 24 and g.number_of_edges() == 36
        assert set(dict(g.degree()).values()) == {3}
        assert not nx.is_bipartite(g)
        hits = d["cycle_profile_cycle_detect_not_gold"]["hits"]
        for h in hits:
            assert is_simple_cycle(g, h["vertices"]), (p.name, h)
        graphs.append((p.name, d, g, edge_sha_prefix(d["edges"])))

    prefs = [x for x in graphs if x[0].startswith("sample_0") and x[0][8] in "123456"]
    cons = [x for x in graphs if x[0].startswith("sample_0") and x[0][8] in "78"]
    # sample_01..06 and sample_07..08; names are sample_0X_
    prefs = [x for x in graphs if int(x[0].split("_")[1]) <= 6]
    cons = [x for x in graphs if int(x[0].split("_")[1]) >= 7]
    assert len(prefs) == 6 and len(cons) == 2

    for name, d, g, es in prefs:
        assert es == EDGE_SHA_PREF, (name, es)
        assert edge_key(d["edges"]) == edge_key(prefs[0][1]["edges"])
        assert [h["length"] for h in d["cycle_profile_cycle_detect_not_gold"]["hits"]] == [16]
    for name, d, g, es in cons:
        assert es == EDGE_SHA_C8, (name, es)
        assert edge_key(d["edges"]) == edge_key(cons[0][1]["edges"])
        assert [h["length"] for h in d["cycle_profile_cycle_detect_not_gold"]["hits"]] == [8]

    g_pref = prefs[0][2]
    g_c8 = cons[0][2]
    assert not nx.is_isomorphic(g_pref, g_c8)

    # Exhaustive spectrum of these two graphs, cross-checked two ways.
    nx_pref = Counter(len(c) for c in nx.simple_cycles(g_pref))
    nx_c8 = Counter(len(c) for c in nx.simple_cycles(g_c8))
    for L in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 24):
        assert nx_pref.get(L, 0) == len(cycles_len(g_pref, L)), L
        assert nx_c8.get(L, 0) == len(cycles_len(g_c8, L)), L

    assert nx_pref[3] == 6 and nx_pref.get(4, 0) == 0 and nx_pref.get(8, 0) == 0
    assert nx_pref[5] == 2 and nx_pref[6] == 4 and nx_pref[7] == 2
    assert nx_pref[16] == 207
    assert nx.girth(g_pref) == 3
    assert nx.is_connected(g_pref)
    assert nx.node_connectivity(g_pref) == 3
    assert nx.edge_connectivity(g_pref) == 3
    assert list(nx.bridges(g_pref)) == []
    assert list(nx.articulation_points(g_pref)) == []

    tris = sorted(cycles_len(g_pref, 3))
    assert tris == [
        (0, 5, 14),
        (3, 9, 16),
        (6, 12, 19),
        (8, 10, 15),
        (13, 18, 23),
        (17, 21, 22),
    ]
    assert all(len(set(a) & set(b)) == 0 for i, a in enumerate(tris) for b in tris[i + 1:])
    for t in tris:
        leave = [u for v in t for u in g_pref.neighbors(v) if u not in t]
        assert len(leave) == 3, (t, leave)

    rec = (0, 11, 7, 1, 4, 15, 8, 10, 19, 12, 6, 18, 13, 23, 14, 5)
    assert is_simple_cycle(g_pref, rec)
    ch = sorted(chords(g_pref, rec))
    assert ch == [
        (0, 14, 2),
        (4, 5, 5),
        (6, 19, 2),
        (10, 15, 2),
        (18, 23, 2),
    ]
    on_rec_full_tri = [t for t in tris if set(t) <= set(rec)]
    assert on_rec_full_tri == [(0, 5, 14), (6, 12, 19), (8, 10, 15), (13, 18, 23)]

    # Triangle contraction of G_pref is 12-vertex cubic simple; recorded C16 projects to C8.
    rep = {}
    for t in tris:
        for v in t:
            rep[v] = min(t)
    for v in g_pref:
        rep.setdefault(v, v)
    H = nx.Graph()
    for u, v in g_pref.edges():
        a, b = rep[u], rep[v]
        if a != b:
            H.add_edge(a, b)
    assert H.number_of_nodes() == 12 and H.number_of_edges() == 18
    assert set(dict(H.degree()).values()) == {3}
    proj = []
    for v in rec:
        if not proj or proj[-1] != rep[v]:
            proj.append(rep[v])
    if proj[0] == proj[-1]:
        proj = proj[:-1]
    assert proj == [0, 11, 7, 1, 4, 8, 6, 13]
    assert is_simple_cycle(H, proj)

    # Taking any subset of the four triangle-shortcut chords on the recorded C16
    # yields simple cycles of lengths 12..16, never 8, on that route.
    tri_chords = {(0, 14), (10, 15), (6, 19), (18, 23)}
    import itertools

    lengths = set()
    n = len(rec)
    for r in range(5):
        for use in itertools.combinations(sorted(tri_chords), r):
            use = set(use)
            skip = set()
            for i, v in enumerate(rec):
                prev, nxt = rec[(i - 1) % n], rec[(i + 1) % n]
                if tuple(sorted((prev, nxt))) in use:
                    skip.add(v)
            cyc = [v for v in rec if v not in skip]
            assert is_simple_cycle(g_pref, cyc)
            lengths.add(len(cyc))
    assert lengths == {12, 13, 14, 15, 16}

    c16s = cycles_len(g_pref, 16)
    assert len(c16s) == 207
    hist = Counter(len(chords(g_pref, c)) for c in c16s)
    assert dict(hist) == {0: 4, 1: 28, 2: 120, 3: 16, 4: 17, 5: 22}
    covered = set().union(*[set(c) for c in c16s])
    assert covered == set(g_pref.nodes())

    # G_c8
    assert nx_c8[3] == 5 and nx_c8.get(4, 0) == 0 and nx_c8[8] == 17
    assert nx_c8[6] == 12 and nx_c8[5] == 7 and nx_c8[7] == 13
    assert nx_c8[12] == 7 and nx_c8[13] == 2
    assert all(L < 14 or nx_c8.get(L, 0) == 0 for L in range(3, 25))
    assert nx_c8.get(16, 0) == 0
    assert nx.girth(g_c8) == 3
    assert nx.is_connected(g_c8)
    assert {tuple(sorted(e)) for e in nx.bridges(g_c8)} == {(11, 23)}
    assert set(nx.articulation_points(g_c8)) == {11, 23}
    assert nx.node_connectivity(g_c8) == 1
    assert nx.edge_connectivity(g_c8) == 1

    rec8 = (0, 19, 3, 2, 1, 12, 20, 5)
    assert is_simple_cycle(g_c8, rec8)
    assert sorted(chords(g_c8, rec8)) == [(1, 20, 2), (2, 19, 2)]

    h = g_c8.copy()
    h.remove_edge(11, 23)
    sides = {frozenset(c) for c in nx.connected_components(h)}
    A = frozenset([0, 1, 2, 3, 4, 5, 11, 12, 19, 20, 22])
    B = frozenset([6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 21, 23])
    assert sides == {A, B}
    c8s = cycles_len(g_c8, 8)
    assert len(c8s) == 17
    inA = [c for c in c8s if set(c) <= A]
    inB = [c for c in c8s if set(c) <= B]
    assert len(inA) == 7 and len(inB) == 10
    assert all(not (11 in c and 23 in c) for c in c8s)
    assert set(rec8) <= A
    indA = [c for c in inA if not chords(g_c8, c)]
    indB = [c for c in inB if not chords(g_c8, c)]
    assert indA == [(0, 5, 4, 3, 2, 1, 12, 22)]
    assert indB == [(6, 10, 7, 16, 21, 13, 9, 18)]

    for S, end, nC8, nTri in ((A, 11, 7, 2), (B, 23, 10, 3)):
        sg = nx.Graph(h.subgraph(S))
        assert sg.number_of_nodes() in (11, 13)
        assert min(dict(sg.degree()).values()) == 2
        assert sg.degree(end) == 2
        assert list(nx.bridges(sg)) == []
        assert list(nx.articulation_points(sg)) == []
        assert len(cycles_len(sg, 8)) == nC8
        assert len(cycles_len(sg, 4)) == 0
        assert len(cycles_len(sg, 3)) == nTri
        assert len(cycles_len(sg, 16)) == 0
        assert nx.node_connectivity(sg) == 2

    tris7 = sorted(cycles_len(g_c8, 3))
    assert tris7 == [
        (1, 12, 20),
        (2, 3, 19),
        (6, 18, 23),
        (7, 8, 16),
        (13, 17, 21),
    ]
    assert all(len(set(a) & set(b)) == 0 for i, a in enumerate(tris7) for b in tris7[i + 1:])

    # Boundary: a cubic n=24 graph with a bridge need not have 11+13 sides.
    # Handshaking on a bridge-side: 3(n_i-1)+2 is even, so n_i is odd.
    # Possible side pairs: 3+21, 5+19, 7+17, 9+15, 11+13.
    # A simple cycle cannot use the bridge, so C16 is possible only if some
    # side has at least 16 vertices: 3+21, 5+19, 7+17. Both 9+15 and 11+13
    # forbid C16 in that graph. Do not upgrade G_c8's missing C16 to
    # "cubic + bridge implies no C16".
    pairs = ((3, 21), (5, 19), (7, 17), (9, 15), (11, 13))
    can = []
    cannot = []
    for nA, nB in pairs:
        assert nA % 2 == 1 and nB % 2 == 1 and nA + nB == 24
        if max(nA, nB) >= 16:
            can.append((nA, nB))
        else:
            cannot.append((nA, nB))
    assert can == [(3, 21), (5, 19), (7, 17)]
    assert cannot == [(9, 15), (11, 13)]

    print("ALL_ASSERTIONS_PASSED")
    print("distinct_edge_sets=2 (samples 01-06 = G_pref; samples 07-08 = G_c8)")
    print("label=near_miss_not_a_counterexample on all 8 files")
    print("cycle_detect_not_gold; exhaustive counts certify G_pref and G_c8 only")
    return 0


if __name__ == "__main__":
    sys.exit(main())
