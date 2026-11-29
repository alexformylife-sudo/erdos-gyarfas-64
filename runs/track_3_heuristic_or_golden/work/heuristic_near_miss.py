#!/usr/bin/env python3
"""T-040 Track 3 heuristic near-miss miner. EMPIRICAL_OBSERVATION only.

Starts only after the g420 gold process has ended (enforced by supervisor).
Uses degree-preserving 2-switch + simulated annealing to reduce 2^k-cycle
hits found by code/cycle_detect.py (infrastructure, NOT the acceptance oracle).
A graph on which cycle_detect finds no 2^k cycle is still not a CE: it is
passed to gold_accept. CERTIFIED_CANDIDATE => P0 freeze and stop.
Gold TIMEOUT/ERROR => INCONCLUSIVE near-miss, not a CE, not a bound.
Heuristic non-discovery is not absence of a counterexample.
Does not encode unlocked lemmas. Does not open g450. Does not write T-012.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path("/workspace/erdos64_workspace")
sys.path.insert(0, str(ROOT / "code"))

from cycle_detect import DetectionResult, adjacency_bitsets, adjacency_lists, find_c4, find_even_cycle_mitm, normalize_edges
from gold_accept import CERTIFIED_CANDIDATE, accept_graph_subprocess

CST = timezone(timedelta(hours=8))
POW2 = (4, 8, 16, 32, 64)


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def cycle_profile(n: int, edges: list[tuple[int, int]], deadline_perf: float) -> dict:
    adj_b = adjacency_bitsets(n, edges)
    adj_l = adjacency_lists(n, edges)
    hits = []
    timed_out = []
    for L in POW2:
        if L > n:
            continue
        remain = deadline_perf - time.perf_counter()
        if remain <= 0.05:
            timed_out.append(L)
            continue
        try:
            if L == 4:
                h = find_c4(adj_b, deadline=time.perf_counter() + min(2.0, remain))
            else:
                h = find_even_cycle_mitm(adj_l, L, deadline=time.perf_counter() + min(5.0, remain))
        except Exception:
            timed_out.append(L)
            continue
        if h is not None:
            hits.append({"length": h.length, "vertices": list(h.vertices)})
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    return {
        "hits": hits,
        "timed_out_lengths": timed_out,
        "min_degree": min(deg) if deg else 0,
        "n_edges": len(edges),
        "score": sum({4: 16, 8: 8, 16: 4, 32: 2, 64: 1}.get(h["length"], 1) for h in hits) + 50 * len(timed_out),
    }


def two_switch(n, edges, rng):
    E = list(edges)
    s = set(E)
    if len(E) < 2:
        return None
    for _ in range(200):
        i, j = rng.randrange(len(E)), rng.randrange(len(E))
        if i == j:
            continue
        a, b = E[i]
        c, d = E[j]
        if len({a, b, c, d}) != 4:
            continue
        if rng.random() < 0.5:
            p, q = (a, c), (b, d)
        else:
            p, q = (a, d), (b, c)
        p = tuple(sorted(p))
        q = tuple(sorted(q))
        if p[0] == p[1] or q[0] == q[1]:
            continue
        if p in s or q in s:
            continue
        new = list(E)
        new[i], new[j] = p, q
        return new
    return None


def random_cubic(n, rng):
    if n % 2 or n < 4:
        raise ValueError(n)
    # configuration model, retry until simple
    for _ in range(10000):
        stubs = [v for v in range(n) for _ in range(3)]
        rng.shuffle(stubs)
        edges = set()
        ok = True
        for i in range(0, len(stubs), 2):
            a, b = stubs[i], stubs[i + 1]
            if a == b:
                ok = False
                break
            e = (a, b) if a < b else (b, a)
            if e in edges:
                ok = False
                break
            edges.add(e)
        if ok:
            return sorted(edges)
    raise RuntimeError("could not sample a simple cubic graph")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", type=Path, required=True)
    ap.add_argument("--timeout-sec", type=float, required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n", type=int, default=24)
    args = ap.parse_args()
    workdir = args.workdir.resolve()
    allowed = (ROOT / "runs/track_3_heuristic_or_golden").resolve()
    if allowed not in workdir.parents and workdir != allowed:
        print("REFUSE workdir outside track_3", flush=True)
        return 3
    if args.n in (60, 62) or args.n >= 450:
        print("REFUSE n=60/62 or g450-scale as heuristic start", flush=True)
        return 3
    near = workdir / "near_misses"
    near.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    t0 = time.perf_counter()
    deadline = t0 + args.timeout_sec
    n = args.n
    edges = random_cubic(n, rng)
    prof = cycle_profile(n, edges, min(deadline, time.perf_counter() + 8))
    best = (prof["score"], edges, prof)
    T = 2.0
    steps = 0
    dumps = 0
    notes = ["heuristic 2-switch SA on simple cubic graphs; cycle_detect is not the gold oracle"]
    status = "RUNNING"
    try:
        while time.perf_counter() < deadline:
            steps += 1
            cand = two_switch(n, edges, rng)
            if cand is None:
                continue
            remain = deadline - time.perf_counter()
            if remain < 1:
                status = "TIMEOUT"
                notes.append("wall budget exhausted; TIMEOUT/INCONCLUSIVE, not absence of a CE")
                break
            p2 = cycle_profile(n, cand, min(deadline, time.perf_counter() + 8))
            dscore = p2["score"] - prof["score"]
            if dscore <= 0 or rng.random() < math.exp(-dscore / max(T, 1e-6)):
                edges, prof = cand, p2
                if prof["score"] < best[0]:
                    best = (prof["score"], list(edges), prof)
            T *= 0.9995
            if T < 0.05:
                T = 2.0
                edges = list(best[1])
                prof = best[2]
            if steps % 200 == 0 or (best[2]["hits"] == [] and best[2]["timed_out_lengths"] == []):
                dumps += 1
                payload = {
                    "claim_level": "EMPIRICAL_OBSERVATION",
                    "label": "near_miss_not_a_counterexample",
                    "task_id": "T-040",
                    "track": "track_3_heuristic_or_golden",
                    "written_cst": now_cst(),
                    "n": n,
                    "regular": 3,
                    "min_degree": best[2]["min_degree"],
                    "edges": [list(e) for e in best[1]],
                    "cycle_profile_cycle_detect_not_gold": best[2],
                    "sa_steps": steps,
                    "seed": args.seed,
                    "note": "Heuristic near-miss. Not a CE. Not a bound. Gold not implied.",
                }
                path = near / f"near_miss_n{n}_seed{args.seed}_{dumps:05d}.json"
                path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                if best[2]["hits"] == [] and best[2]["timed_out_lengths"] == [] and best[2]["min_degree"] >= 3:
                    graph = {"vertices": list(range(n)), "edges": [list(e) for e in best[1]], "n": n}
                    gold = accept_graph_subprocess(graph, workdir=workdir, sat_time_limit_sec=120)
                    payload["gold_accept_verdict"] = gold["verdict"]
                    payload["gold_is_certified_candidate"] = gold["is_certified_candidate"]
                    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")
                    if gold["verdict"] == CERTIFIED_CANDIDATE or gold.get("is_certified_candidate"):
                        candp = ROOT / "candidates" / f"candidate_counterexample_heuristic_n{n}_T-040_track3.json"
                        candp.write_text(json.dumps({"claim_level": "CANDIDATE_COUNTEREXAMPLE", "priority": "P0", "task_id": "T-040", "track": "track_3", "n": n, "edges": [list(e) for e in best[1]], "gold_accept": gold, "note": "Frozen candidate. Not a declared refutation."}, ensure_ascii=False, indent=2, default=str) + "\n")
                        status = "SAT_CERTIFIED_CANDIDATE"
                        notes.append(f"P0 freeze {candp}")
                        break
                    # rejected or inconclusive: keep mining; do not call it a CE
                    notes.append(f"gold on apparent cycle-detect-clean graph: {gold['verdict']}")
                    # perturb so we don't gold-loop the same graph
                    edges = random_cubic(n, rng)
                    prof = cycle_profile(n, edges, min(deadline, time.perf_counter() + 8))
        else:
            status = "TIMEOUT"
            notes.append("wall budget exhausted; heuristic TIMEOUT is INCONCLUSIVE, not absence of a CE")
    except Exception as e:
        status = "ERROR"
        notes.append(f"{type(e).__name__}: {e}; never UNSAT")
    result = {
        "task_id": "T-040",
        "track": "track_3_heuristic_or_golden",
        "phase": "heuristic_near_miss",
        "solver_status": status,
        "claim_level": "EMPIRICAL_OBSERVATION",
        "treated_timeout_as_unsat": False,
        "heuristic_non_discovery_is_not_absence_of_CE": True,
        "n": n,
        "seed": args.seed,
        "sa_steps": steps,
        "near_miss_dumps": dumps,
        "best_score_cycle_detect": best[0],
        "best_profile": best[2],
        "notes": notes,
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "g450_opened": False,
    }
    (workdir / "heuristic_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str) + "\n")
    print(json.dumps({k: result[k] for k in ("solver_status", "sa_steps", "best_score_cycle_detect")}, ensure_ascii=False), flush=True)
    return 10 if status == "SAT_CERTIFIED_CANDIDATE" else 0


if __name__ == "__main__":
    raise SystemExit(main())
