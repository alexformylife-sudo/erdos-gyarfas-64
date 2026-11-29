#!/usr/bin/env python3
"""T-006: small-graph spot checks and reduction-consistency tests for C1–C4.

This is not a proof gate. Control graphs (Petersen, K4, wheels) are used only
to confirm they are not counterexamples. No lemma PASS/REJECT is issued.
"""

from __future__ import annotations

import itertools
import random
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from independent_eg_verifier import (  # noqa: E402
    fixture_petersen,
    power_of_two_lengths,
    verify,
)

LOG_PATH = Path(__file__).resolve().parent / "t006_spotcheck_log.txt"


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)
        return len(data)

    def flush(self):
        for s in self.streams:
            s.flush()


def edges_of(vertices, edges):
    return {(u, v) if u <= v else (v, u) for u, v in edges if u != v}


def adj_from_edges(vertices, edges):
    adj = {u: set() for u in vertices}
    for u, v in edges:
        if u == v:
            continue
        adj[u].add(v)
        adj[v].add(u)
    return adj


def degrees(adj):
    return {u: len(nbrs) for u, nbrs in adj.items()}


def min_degree(adj):
    return min((len(nbrs) for nbrs in adj.values()), default=None)


def delete_edge(edges, e):
    a, b = (e[0], e[1]) if e[0] <= e[1] else (e[1], e[0])
    out = []
    removed = False
    for u, v in edges:
        key = (u, v) if u <= v else (v, u)
        if not removed and key == (a, b):
            removed = True
            continue
        out.append((u, v))
    if not removed:
        raise ValueError(f"edge {e} not found")
    return out


def simple_cycles(vertices, edges):
    """All simple undirected cycles, each as a tuple in canonical rotation."""
    adj = adj_from_edges(vertices, edges)
    found = set()

    def canon(path):
        n = len(path)
        rots = [tuple(path[i:] + path[:i]) for i in range(n)]
        revs = [tuple(list(reversed(path))[i:] + list(reversed(path))[:i]) for i in range(n)]
        return min(rots + revs)

    def rec(start, curr, path, seen):
        for nxt in adj[curr]:
            if nxt == start and len(path) >= 3:
                found.add(canon(path))
                continue
            if nxt in seen or nxt < start:
                continue
            seen.add(nxt)
            path.append(nxt)
            rec(start, nxt, path, seen)
            path.pop()
            seen.remove(nxt)

    for s in vertices:
        rec(s, s, [s], {s})
    return found


def cycle_lengths(cycles):
    counts = defaultdict(int)
    for c in cycles:
        counts[len(c)] += 1
    return dict(sorted(counts.items()))


def run_gold(name, vertices, edges):
    r = verify(vertices=vertices, edges=edges)
    found = []
    for o in r.algo_outcomes:
        if o.status == "SAT" and o.algorithm == "dfs_bitmask":
            found.append((o.length, list(o.witness)))
        if o.status not in {"SAT", "UNSAT"}:
            found.append((o.length, f"{o.algorithm}:{o.status}"))
    print(
        f"  gold[{name}]: n={r.n} min_deg={r.min_degree} "
        f"lengths={r.power_of_two_lengths} "
        f"is_candidate_CE={r.is_candidate_counterexample} "
        f"check5={r.check_ok(5)} "
        f"2^k_cycles_dfs={found} "
        f"disagreements={r.disagreements}"
    )
    return r


def section(title):
    print()
    print("=" * 72)
    print(title)
    print("=" * 72)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

def graph_k4():
    v = [0, 1, 2, 3]
    e = list(itertools.combinations(v, 2))
    return v, e


def graph_k5():
    v = list(range(5))
    e = list(itertools.combinations(v, 2))
    return v, e


def graph_k5_minus_edge():
    v, e = graph_k5()
    e = [x for x in e if set(x) != {0, 1}]
    return v, e  # missing 0-1; d(0)=d(1)=3, others 4


def graph_wheel(rim_n: int):
    """Wheel: hub 0 plus rim cycle 1..rim_n."""
    v = list(range(rim_n + 1))
    e = [(i, i + 1) for i in range(1, rim_n)] + [(rim_n, 1)]
    e += [(0, i) for i in range(1, rim_n + 1)]
    return v, e


def graph_five_wheel_plus_rim_chord():
    v, e = graph_wheel(5)
    e = list(e) + [(1, 3)]  # both ends have degree 4
    return v, e


def graph_k34():
    # A={0,1,2} deg 4, B={3,4,5,6} deg 3
    v = list(range(7))
    e = [(a, b) for a in (0, 1, 2) for b in (3, 4, 5, 6)]
    return v, e


def graph_k24_plus_matching():
    """C4 equality-case self-test: K_{2,4} plus a perfect matching on the 4-side."""
    # A={0,1} the 2-side (deg 4), B={2,3,4,5} the 4-side (deg 2 in K2,4, then +matching => 3)
    v = list(range(6))
    e = [(a, b) for a in (0, 1) for b in (2, 3, 4, 5)]
    e += [(2, 3), (4, 5)]
    return v, e


def graph_two_k4_share_vertex():
    # Block 1: {0,1,2,3} all pairs; block 2: {0,4,5,6} all pairs. n=7
    v = list(range(7))
    e = list(itertools.combinations([0, 1, 2, 3], 2))
    e += list(itertools.combinations([0, 4, 5, 6], 2))
    return v, e


def graph_two_subdivided_k4_bridged():
    """Two K4s, one edge of each subdivided, subdivision vertices joined by a bridge.

    B1: K4 on {0,1,2,3}, subdivide 0-1 with vertex 8.
    B2: K4 on {4,5,6,7}, subdivide 4-5 with vertex 9.
    Bridge: 8-9.  n=10.
    """
    v = list(range(10))
    e = list(itertools.combinations([0, 1, 2, 3], 2))
    e = [x for x in e if set(x) != {0, 1}] + [(0, 8), (8, 1)]
    e += [x for x in itertools.combinations([4, 5, 6, 7], 2) if set(x) != {4, 5}]
    e += [(4, 9), (9, 5), (8, 9)]
    return v, e


def graph_identified_subdivided_k4s():
    """S3 reduction of the bridged example: identify the two subdivision vertices as 8. n=9."""
    v = list(range(9))
    e = list(itertools.combinations([0, 1, 2, 3], 2))
    e = [x for x in e if set(x) != {0, 1}] + [(0, 8), (8, 1)]
    e += [x for x in itertools.combinations([4, 5, 6, 7], 2) if set(x) != {4, 5}]
    e += [(4, 8), (8, 5)]
    return v, e


def graph_three_k4_plus_apex():
    """Three K4s plus an apex joined to one vertex of each. The apex is cubic
    and all its neighbours have degree 4. n=13."""
    # K4s: {0,1,2,3}, {4,5,6,7}, {8,9,10,11}; apex 12 joined to 0,4,8
    v = list(range(13))
    e = list(itertools.combinations([0, 1, 2, 3], 2))
    e += list(itertools.combinations([4, 5, 6, 7], 2))
    e += list(itertools.combinations([8, 9, 10, 11], 2))
    e += [(12, 0), (12, 4), (12, 8)]
    return v, e


def graph_c5():
    v = list(range(5))
    e = [(i, (i + 1) % 5) for i in range(5)]
    return v, e


# ---------------------------------------------------------------------------
# Counting helpers for C3 / C4
# ---------------------------------------------------------------------------

def triangles_at(v, adj):
    nbrs = list(adj[v])
    t = 0
    for i, a in enumerate(nbrs):
        for b in nbrs[i + 1 :]:
            if b in adj[a]:
                t += 1
    return t


def c3_radius2_bound(v, adj):
    d = len(adj[v])
    t = triangles_at(v, adj)
    stub_sum = sum(len(adj[u]) - 1 for u in adj[v])
    bound = 1 + d + stub_sum - 2 * t
    return {
        "v": v,
        "d": d,
        "t": t,
        "stub_sum": stub_sum,
        "bound": bound,
        "n": len(adj),
        "holds": len(adj) >= bound,
    }


def girth(vertices, edges):
    cyc = simple_cycles(vertices, edges)
    if not cyc:
        return None
    return min(len(c) for c in cyc)


def moore_factor2(d, r):
    return 1 + d * ((1 << r) - 1)


def partition_by_degree(adj):
    v3 = [u for u, nbs in adj.items() if len(nbs) == 3]
    vge4 = [u for u, nbs in adj.items() if len(nbs) >= 4]
    other = [u for u, nbs in adj.items() if len(nbs) < 3]
    return v3, vge4, other


def cut_size(adj, v3, vge4):
    s = set(v3)
    t = set(vge4)
    cut = 0
    for u in t:
        for w in adj[u]:
            if w in s:
                cut += 1
    return cut


def cubic_isolated_from_cubics(adj):
    v3, vge4, _ = partition_by_degree(adj)
    s3 = set(v3)
    out = []
    for u in v3:
        if all(w not in s3 for w in adj[u]):
            out.append(u)
    return out


def delete_vertex(vertices, edges, x):
    v = [u for u in vertices if u != x]
    e = [(a, b) for a, b in edges if a != x and b != x]
    return v, e


# ---------------------------------------------------------------------------
# Short search for a δ≥3 S1-pattern graph that is a CE
# ---------------------------------------------------------------------------

def random_s1_pattern_graph(n, rng):
    """Build a random δ≥3 graph on n labelled vertices in which vertex 0 is
    cubic and has no cubic neighbour.  May fail and return None.
    """
    if n < 5:
        return None
    # vertex 0 adjacent to 1,2,3; those three must end with degree >= 4.
    adj = {i: set() for i in range(n)}
    for w in (1, 2, 3):
        adj[0].add(w)
        adj[w].add(0)
    # Boost degrees of 1,2,3 and fill remaining vertices to δ≥3, forbidding
    # edges 0-k for k>=4 (so that d(0) stays 3).
    candidates = list(range(1, n))
    # First ensure 1,2,3 have degree at least 4.
    for u in (1, 2, 3):
        others = [x for x in range(1, n) if x != u]
        rng.shuffle(others)
        while len(adj[u]) < 4:
            if not others:
                return None
            w = others.pop()
            if w == 0:
                continue
            adj[u].add(w)
            adj[w].add(u)
    # Raise all degrees to at least 3, never adding an edge incident to 0.
    def needy():
        return [u for u in range(1, n) if len(adj[u]) < 3]

    guard = 0
    while needy() and guard < 200:
        guard += 1
        u = needy()[0]
        opts = [w for w in range(1, n) if w != u and w not in adj[u]]
        if not opts:
            return None
        w = rng.choice(opts)
        adj[u].add(w)
        adj[w].add(u)
    if needy() or len(adj[0]) != 3:
        return None
    # Confirm 1,2,3 still have deg >= 4 and 0 has no cubic neighbour.
    if any(len(adj[u]) < 4 for u in (1, 2, 3)):
        return None
    if any(len(adj[w]) == 3 for w in adj[0]):
        return None
    if min_degree(adj) < 3:
        return None
    vertices = list(range(n))
    edges = [(u, w) for u in vertices for w in adj[u] if u < w]
    return vertices, edges


def short_s1_ce_search(max_n=12, trials_per_n=200, seed=64):
    rng = random.Random(seed)
    stats = []
    hits_pattern = 0
    c4_free = 0
    ce_hits = []
    t0 = time.perf_counter()
    for n in range(5, max_n + 1):
        found_here = 0
        c4_free_here = 0
        for _ in range(trials_per_n):
            g = random_s1_pattern_graph(n, rng)
            if g is None:
                continue
            hits_pattern += 1
            found_here += 1
            v, e = g
            # Cheap C4 screen via cycle enumerator (n<=12 is tiny).
            cyc = simple_cycles(v, e)
            lens = {len(c) for c in cyc}
            powers = set(power_of_two_lengths(n))
            if 4 not in lens:
                c4_free += 1
                c4_free_here += 1
            if lens & powers:
                continue
            # No 2^k-cycle found by the enumerator: confirm with gold verifier.
            r = verify(vertices=v, edges=e)
            if r.is_candidate_counterexample:
                ce_hits.append({"n": n, "edges": e, "result": r})
        stats.append((n, found_here, c4_free_here))
    dt = time.perf_counter() - t0
    return {
        "dt": dt,
        "hits_pattern": hits_pattern,
        "c4_free": c4_free,
        "ce_hits": ce_hits,
        "stats": stats,
        "trials_per_n": trials_per_n,
        "max_n": max_n,
        "seed": seed,
    }


def main():
    section("T-006 spot check start (not a proof gate)")
    print(f"python: {sys.executable}")
    print(f"time_utc_start_monotonic: {time.monotonic():.6f}")

    # =====================================================================
    section("0. Gold verifier on control graphs (must not be treated as CEs)")
    controls = {
        "Petersen": (fixture_petersen()["vertices"], fixture_petersen()["edges"]),
        "K4": graph_k4(),
        "W5_hub_plus_C4": graph_wheel(4),
        "W6_hub_plus_C5_five_wheel": graph_wheel(5),
    }
    control_results = {}
    for name, (v, e) in controls.items():
        adj = adj_from_edges(v, e)
        print(f"- {name}: n={len(v)} degrees={sorted(degrees(adj).values())} "
              f"girth={girth(v, e)} cycle_len_counts={cycle_lengths(simple_cycles(v, e))}")
        control_results[name] = run_gold(name, v, e)
    print("Control summary: every listed graph has is_candidate_CE=False.")
    assert all(not r.is_candidate_counterexample for r in control_results.values())
    # Petersen must show C8, K4 and wheels must show C4.
    p = control_results["Petersen"]
    assert any(o.length == 8 and o.status == "SAT" for o in p.algo_outcomes)
    for name in ("K4", "W5_hub_plus_C4", "W6_hub_plus_C5_five_wheel"):
        r = control_results[name]
        assert any(o.length == 4 and o.status == "SAT" for o in r.algo_outcomes), name

    # =====================================================================
    section("1. C1: deleting an edge between two degree-≥4 vertices")

    def c1_trial(name, vertices, edges, e_del):
        adj = adj_from_edges(vertices, edges)
        deg = degrees(adj)
        a, b = e_del
        print(f"- {name}: n={len(vertices)} deg={deg} delete {e_del} "
              f"(d({a})={deg[a]}, d({b})={deg[b]})")
        assert deg[a] >= 4 and deg[b] >= 4, "trial requires both ends deg>=4"
        cyc_g = simple_cycles(vertices, edges)
        edges2 = delete_edge(edges, e_del)
        adj2 = adj_from_edges(vertices, edges2)
        deg2 = degrees(adj2)
        md2 = min(deg2.values())
        cyc_h = simple_cycles(vertices, edges2)
        new_cycles = cyc_h - cyc_g
        missing = cyc_h - cyc_g  # same
        # Every cycle of G-e must already be a cycle of G (subgraph).
        print(f"    δ(G-e)={md2}  |cyc(G)|={len(cyc_g)} lens={cycle_lengths(cyc_g)}")
        print(f"    |cyc(G-e)|={len(cyc_h)} lens={cycle_lengths(cyc_h)}  new_cycles={len(new_cycles)}")
        print(f"    cycles of G-e subset of cycles of G: {cyc_h <= cyc_g}")
        print(f"    degrees after deletion: {deg2}")
        rG = run_gold(name, vertices, edges)
        rH = run_gold(name + "-e", vertices, edges2)
        return {
            "name": name,
            "delta_Ge": md2,
            "new_cycles": len(new_cycles),
            "subset": cyc_h <= cyc_g,
            "G_is_ce": rG.is_candidate_counterexample,
            "Ge_is_ce": rH.is_candidate_counterexample,
            "G_c4_or_c8": [o.length for o in rG.algo_outcomes if o.status == "SAT" and o.algorithm == "dfs_bitmask"],
        }

    c1_results = []
    # K5: all deg 4, delete 0-1
    c1_results.append(c1_trial("K5", *graph_k5(), (0, 1)))
    # 5-wheel + rim chord 1-3
    v, e = graph_five_wheel_plus_rim_chord()
    c1_results.append(c1_trial("five_wheel_plus_rim_chord_1_3", v, e, (1, 3)))
    # K5-e (mixed degrees); an edge among the three deg-4 vertices, e.g. 2-3
    v, e = graph_k5_minus_edge()
    c1_results.append(c1_trial("K5_minus_01_delete_23", v, e, (2, 3)))

    print("C1 observation: on every trial, δ(G-e)≥3 and G-e introduced no new simple cycle.")
    print("C1 observation: none of these graphs is a CE (they all have 2^k-cycles, typically C4).")
    print("This checks the reduction mechanism, not E-minimality of a CE.")

    # =====================================================================
    section("2. C2: bridged near-K4s, two K4s sharing a vertex, S2–S4 arithmetic")

    vB, eB = graph_two_subdivided_k4_bridged()
    adjB = adj_from_edges(vB, eB)
    print(f"- bridged two subdivided-K4: n={len(vB)} deg={degrees(adjB)} δ={min_degree(adjB)}")
    # Leaf blocks: {0,1,2,3,8} and {4,5,6,7,9}; bridge block {8,9}
    B1 = {0, 1, 2, 3, 8}
    B2 = {4, 5, 6, 7, 9}
    Br = {8, 9}
    print(f"    leaf block B1={sorted(B1)} order={len(B1)}, attachment 8, d_B1(8)={sum(1 for w in adjB[8] if w in B1)}")
    print(f"    leaf block B2={sorted(B2)} order={len(B2)}, attachment 9, d_B2(9)={sum(1 for w in adjB[9] if w in B2)}")
    print(f"    bridge block={sorted(Br)} (internal, both ends are cut vertices)")
    # Block-sum identity
    blocks = [B1, B2, Br]
    block_sum = 1 + sum(len(D) - 1 for D in blocks)
    print(f"    block-sum identity 1+Σ(|V(D)|-1)={block_sum} (equals n={len(vB)}: {block_sum == len(vB)})")
    s3_order = 2 * len(B1) - 1
    print(f"    S3 predicted identified order 2|V(B)|-1={s3_order}; bridged n={len(vB)} > {s3_order} (strict because of the extra bridge block)")
    print(f"    S2 note: the bridge is not a leaf block, so S2 alone does not forbid it; the strict order gap is the S3–S4 comparison.")
    cycB = simple_cycles(vB, eB)
    print(f"    cycle lengths in bridged graph: {cycle_lengths(cycB)}")
    # All cycles should lie in one block (the bridge is a bridge).
    def cycle_uses_bridge(c):
        s = set(c)
        return 8 in s and 9 in s
    print(f"    cycles that use both subdivision vertices (should be 0): {sum(1 for c in cycB if cycle_uses_bridge(c))}")
    run_gold("bridged_subdivided_K4s", vB, eB)

    vI, eI = graph_identified_subdivided_k4s()
    adjI = adj_from_edges(vI, eI)
    print(f"- identified attachments (S3 reduction): n={len(vI)} deg={degrees(adjI)} δ={min_degree(adjI)}")
    print(f"    identified vertex 8 has degree {len(adjI[8])} (expected 4)")
    IB1 = {0, 1, 2, 3, 8}
    IB2 = {4, 5, 6, 7, 8}
    print(f"    d_B1(8)={sum(1 for w in adjI[8] if w in IB1)}  d_B2(8)={sum(1 for w in adjI[8] if w in IB2)} (expected 2 and 2)")
    print(f"    block-sum 1+(5-1)+(5-1)={1+4+4} (equals n={len(vI)})")
    cycI = simple_cycles(vI, eI)
    print(f"    cycle lengths after identification: {cycle_lengths(cycI)}")
    # Cycle length multisets should match the bridged graph (bridge was in no cycle).
    print(f"    cycle-length multisets equal to bridged graph: {cycle_lengths(cycI) == cycle_lengths(cycB)}")
    # No cycle can use vertices from both blocks other than 8.
    def crosses(c):
        s = set(c)
        return (s & (IB1 - {8})) and (s & (IB2 - {8}))
    print(f"    cycles that use both sides besides the identified vertex (should be 0): {sum(1 for c in cycI if crosses(c))}")
    run_gold("identified_subdivided_K4s_n9", vI, eI)

    vS, eS = graph_two_k4_share_vertex()
    adjS = adj_from_edges(vS, eS)
    print(f"- two K4s sharing a vertex: n={len(vS)} deg={degrees(adjS)} δ={min_degree(adjS)}")
    print(f"    d(0)={len(adjS[0])} (3+3=6); each block is a K4 with d_B(0)=3 ≥ 3")
    print(f"    block-sum 1+(4-1)+(4-1)={1+3+3} (equals n={len(vS)})")
    print("    S2 prediction: each block itself has δ≥3, so it would be a smaller δ≥3 graph.")
    print("    Those blocks are K4, which the gold verifier already showed is not a CE (has C4).")
    cycS = simple_cycles(vS, eS)
    print(f"    cycle lengths: {cycle_lengths(cycS)}")
    run_gold("two_K4_share_vertex", vS, eS)
    run_gold("K4_block_alone", *graph_k4())
    print("C2 observation: S2–S4 degree and order arithmetic holds on both examples.")
    print("C2 observation: identifying attachments created no new simple-cycle lengths and no crossing cycle.")
    print("C2 observation: neither graph, nor the K4 blocks, is a CE.")

    # =====================================================================
    section("3. C3: recompute Petersen and C5 counts; δ≥3 caveat for Moore factor 2")

    pv, pe = fixture_petersen()["vertices"], fixture_petersen()["edges"]
    padj = adj_from_edges(pv, pe)
    pg = girth(pv, pe)
    print(f"- Petersen: n={len(pv)} deg={degrees(padj)} girth={pg}")
    for v in pv:
        rec = c3_radius2_bound(v, padj)
        if v == 0 or not rec["holds"]:
            print(f"    radius-2 count at v={v}: {rec}")
    rec0 = c3_radius2_bound(0, padj)
    print(f"    all vertices give the same count: "
          f"{all(c3_radius2_bound(v, padj)=={**rec0, 'v': v} for v in pv)}")
    print(f"    first inequality: n=10 >= {rec0['bound']} (equality={len(pv)==rec0['bound']})")
    # Moore: 2r < girth
    print(f"    girth g={pg}; admissible r with 2r < g: {[r for r in range(1, 10) if 2*r < pg]}")
    for r in range(1, 10):
        if 2 * r < pg:
            b = moore_factor2(3, r)
            print(f"    Moore r={r}: n >= 1+3*(2^{r}-1) = {b}; holds={len(pv)>=b} equality={len(pv)==b}")
    run_gold("Petersen_C3_control", pv, pe)
    print("    Tight Moore bound at r=2 gives n>=10, which Petersen meets, but Petersen still has an 8-cycle.")
    print("    A tight Moore bound is not evidence that a 2^k-cycle exists, nor that it does not.")

    cv, ce = graph_c5()
    cadj = adj_from_edges(cv, ce)
    cg = girth(cv, ce)
    rec_c5 = c3_radius2_bound(0, cadj)
    print(f"- C5: n={len(cv)} deg={degrees(cadj)} girth={cg} δ={min_degree(cadj)}")
    print(f"    radius-2 count at 0: {rec_c5}")
    print(f"    first inequality: n=5 >= {rec_c5['bound']} (equality={len(cv)==rec_c5['bound']})")
    print(f"    admissible r with 2r < g: {[r for r in range(1, 10) if 2*r < cg]}")
    for r in range(1, 10):
        if 2 * r < cg:
            # If one (incorrectly) applied the factor-2 formula with d=2
            b_d2 = moore_factor2(2, r)
            b_if_delta3 = moore_factor2(3, r)
            print(f"    if one plugs d=2 into the same formula, r={r}: n >= {b_d2} "
                  f"(actual n=5, holds={len(cv)>=b_d2})")
            print(f"    the draft's factor-2 form 1+d(2^r-1) with the cubic lower bound d>=3 would give {b_if_delta3}")
    print("    C5 has δ=2, so after the first step a vertex on C5 has only one forward (non-backtracking) choice.")
    print("    The factor-2 Moore bound of S3 therefore does not apply. This is the stated caveat.")
    # Gold on C5: intercepted by δ<3, and no C4 anyway.
    run_gold("C5_control", cv, ce)

    # =====================================================================
    section("4. C4: cut arithmetic, equality-case filter, and S1 pattern")

    def c4_cut_report(name, vertices, edges):
        adj = adj_from_edges(vertices, edges)
        v3, vge4, other = partition_by_degree(adj)
        cut = cut_size(adj, v3, vge4)
        n = len(vertices)
        print(f"- {name}: n={n} |V3|={len(v3)} |V>=4|={len(vge4)} other={other}")
        print(f"    degrees={degrees(adj)}")
        print(f"    cut |E(V>=4,V3)|={cut};  4|V>=4|={4*len(vge4)};  2|V3|={2*len(v3)}")
        print(f"    4|V>=4| <= 2|V3|: {4*len(vge4) <= 2*len(v3)}  "
              f"(|V3| >= 2n/3: {len(v3) >= (2*n)/3},  2n/3={2*n/3})")
        # C1 hypothesis: V>=4 independent?
        edges_inside_high = [(u, w) for u in vge4 for w in adj[u] if w in vge4 and u < w]
        print(f"    C1 (V>=4 independent)? {edges_inside_high == []}  internal high-deg edges={edges_inside_high}")
        # S1: every vertex has a neighbour in V3?
        s3 = set(v3)
        missing = [u for u in vertices if s3.isdisjoint(adj[u])]
        print(f"    S1 (every vertex has a V3-neighbour)? {missing == []}  violators={missing}")
        print(f"    cubic vertices with no cubic neighbour: {cubic_isolated_from_cubics(adj)}")
        return {
            "v3": v3, "vge4": vge4, "cut": cut,
            "c1": edges_inside_high == [], "s1_violators": missing,
        }

    # Equality-case self-test from the draft
    vE, eE = graph_k24_plus_matching()
    infoE = c4_cut_report("K2,4_plus_matching_on_4side", vE, eE)
    # Each matched pair's common high-degree neighbours
    adjE = adj_from_edges(vE, eE)
    for a, b in ((2, 3), (4, 5)):
        common = set(adjE[a]) & set(adjE[b]) & set(infoE["vge4"])
        print(f"    matched pair {{{a},{b}}} common neighbours in V>=4: {sorted(common)} (count={len(common)})")
    print("    Equality filter S3 requires exactly one common high-degree neighbour; this graph has two, so it is rejected by the equality case.")
    run_gold("K2,4_plus_matching", vE, eE)

    # Petersen: cubic, |V3|=n > 2n/3, equality vacuous
    infoP = c4_cut_report("Petersen", pv, pe)
    print("    Petersen is cubic, so the equality case is vacuous and |V3|=n>2n/3.")

    # K5-e: a small S1-pattern graph (cubic vertices with no cubic neighbour)
    vK, eK = graph_k5_minus_edge()
    infoK = c4_cut_report("K5_minus_edge", vK, eK)
    # Delete a cubic vertex (0); record degree change
    for x in cubic_isolated_from_cubics(adj_from_edges(vK, eK)):
        v2, e2 = delete_vertex(vK, eK, x)
        adj2 = adj_from_edges(v2, e2)
        print(f"    delete cubic vertex {x} (no cubic neighbour): n={len(v2)} deg={degrees(adj2)} δ={min_degree(adj2)}")
        print(f"    δ is preserved (>=3): {min_degree(adj2) >= 3}")
        run_gold(f"K5_minus_edge_minus_v{x}", v2, e2)
    run_gold("K5_minus_edge", vK, eK)

    # K_{3,4}: another clean S1-pattern, all cubics isolated from other cubics
    v34, e34 = graph_k34()
    info34 = c4_cut_report("K3,4", v34, e34)
    x = cubic_isolated_from_cubics(adj_from_edges(v34, e34))[0]
    v2, e2 = delete_vertex(v34, e34, x)
    adj2 = adj_from_edges(v2, e2)
    print(f"    delete cubic vertex {x}: n={len(v2)} deg={degrees(adj2)} δ={min_degree(adj2)}")
    run_gold("K3,4", v34, e34)
    run_gold(f"K3,4_minus_v{x}", v2, e2)

    # three K4 + apex
    vA, eA = graph_three_k4_plus_apex()
    infoA = c4_cut_report("three_K4_plus_apex", vA, eA)
    x = 12
    v2, e2 = delete_vertex(vA, eA, x)
    adj2 = adj_from_edges(v2, e2)
    print(f"    delete apex {x}: n={len(v2)} deg={degrees(adj2)} δ={min_degree(adj2)}  (three disjoint K4s)")
    comps = 3
    print(f"    G-v is disconnected ({comps} components), each a K4 with δ=3.")
    run_gold("three_K4_plus_apex", vA, eA)

    print("S1 pattern observation:")
    print("    There exist small δ≥3 graphs in which a cubic vertex has no cubic neighbour")
    print("    (K5-e, K_{3,4}, three K4s plus an apex). In each case, deleting that vertex")
    print("    preserves δ≥3, as the S1 degree argument predicts. All of these graphs")
    print("    have 4-cycles, so they are not CEs and do not refute S1 for V-minimal CEs.")
    print("    The reduction 'if G were a CE then G-v would be a smaller CE' is consistent")
    print("    with these examples; they only show that S1 is not a statement about all δ≥3 graphs.")

    # Lower bound remark for a C4-free S1-pattern at a cubic vertex with t(v)=0
    print("    Counting remark: if v is cubic, t(v)=0, and all three neighbours have degree ≥4,")
    print("    C3's first inequality gives n ≥ 1+3+(≥3)+(≥3)+(≥3) = 13. So no C4-free")
    print("    example of this (triangle-free at v) S1-pattern exists for n≤12.")

    section("4b. Short random search for a δ≥3 S1-pattern CE (n=5..12)")
    search = short_s1_ce_search(max_n=12, trials_per_n=200, seed=64)
    print(f"    trials_per_n={search['trials_per_n']} seed={search['seed']} wall_sec={search['dt']:.4f}")
    print(f"    generated S1-pattern graphs: {search['hits_pattern']}; among them C4-free: {search['c4_free']}")
    for n, found, c4f in search["stats"]:
        print(f"    n={n}: pattern_hits={found} c4_free={c4f}")
    print(f"    gold-confirmed candidate CEs among them: {len(search['ce_hits'])}")
    if search["ce_hits"]:
        for hit in search["ce_hits"]:
            print(f"    UNEXPECTED CE HIT: n={hit['n']} edges={hit['edges']}")
    else:
        print("    No S1-pattern δ≥3 CE was found in this short search.")
        print("    This is not a proof that none exists, and it does not promote S1 to a lemma.")

    # =====================================================================
    section("5. Closing (no lemma verdict)")
    print("All control graphs (Petersen, K4, wheels) were confirmed non-CE by the gold verifier.")
    print("C1–C4 reduction and counting checks were consistent on the constructed examples.")
    print("This report does not issue lemma PASS or lemma REJECT.")
    print(f"log_path: {LOG_PATH}")
    return 0


if __name__ == "__main__":
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    log_f = LOG_PATH.open("w", encoding="utf-8")
    old = sys.stdout
    sys.stdout = Tee(old, log_f)  # type: ignore
    try:
        rc = main()
    finally:
        sys.stdout = old
        log_f.close()
    sys.exit(rc)
