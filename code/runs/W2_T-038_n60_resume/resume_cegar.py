#!/usr/bin/env python3
"""CEGAR resume loop for cubic bipartite n=60.

Does not modify the hash-pinned encoder code/cubic_bipartite_cegar.py.
Imports CubicBipartiteEncoding, _solve_with_wall_limit, and
export_unsat_proof from that module, then bootstraps Cadical with the
base encoding plus reconstructed blocking clauses and continues the
same CEGAR loop.

TIMEOUT / ERROR / disagreement / unverified DRAT is never rewritten as
UNSAT. No C2 refinements, C4 equality, Ducoffe strict >2/3, or other
unpassed lemmas are added as hard constraints.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path("/workspace/erdos64_workspace")
sys.path.insert(0, str(ROOT / "code"))

from pysat.solvers import Cadical195

from cubic_bipartite_cegar import (
    CubicBipartiteEncoding,
    _solve_with_wall_limit,
    export_unsat_proof,
)
from gold_accept import (
    CERTIFIED_CANDIDATE,
    accept_graph_subprocess,
)


def run_cegar_resume(
    n: int = 60,
    *,
    forbid_c4: bool = True,
    sb_pin_n0: bool = True,
    timeout_sec: float,
    per_solve_timeout_sec: float | None = None,
    gold_sat_time_limit_sec: float | None = None,
    max_models: int = 10**9,
    seed: int = 0,
    python: Path = ROOT / "venv" / "bin" / "python",
    workdir: Path,
    allow_large_n: bool = True,
    export_proof: bool = True,
    check_proof: bool = True,
    proof_stem: str = "cegar_n60_forbidc4_sbpin_acc_w2_t038",
    initial_blocked_cycles: list[list[int]] | None = None,
    reconstruction_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if n >= 60 and not allow_large_n:
        raise ValueError(f"refusing to start n={n} without allow_large_n")
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    deadline = t0 + timeout_sec if timeout_sec and timeout_sec > 0 else None
    enc = CubicBipartiteEncoding(n, forbid_c4=forbid_c4, sb_pin_n0=sb_pin_n0)
    clauses = [list(c) for c in enc.cnf.clauses]
    preloaded = 0
    preload_notes: list[str] = []
    for verts in initial_blocked_cycles or []:
        clause = enc.cycle_blocking_clause(list(verts))
        clauses.append(list(clause))
        preloaded += 1
    preload_notes.append(
        f"preloaded {preloaded} existence-sound blocking clauses from the W2 T-038 reconstruct path (T-011 gold + T-020 gold)"
    )
    solver = Cadical195(bootstrap_with=clauses)

    iterations = 0
    blocking_clauses = preloaded
    models: list[dict[str, Any]] = []
    status = "UNKNOWN"
    notes: list[str] = list(preload_notes)
    certified = None

    try:
        while True:
            iterations += 1
            now = time.perf_counter()
            if deadline is not None and now >= deadline:
                status = "TIMEOUT"
                notes.append("global wall-clock budget exhausted before a definitive SAT/UNSAT")
                break
            remaining = None if deadline is None else max(0.01, deadline - now)
            if per_solve_timeout_sec is not None:
                remaining = (
                    per_solve_timeout_sec if remaining is None else min(remaining, per_solve_timeout_sec)
                )
            raw = _solve_with_wall_limit(solver, remaining)
            if raw is None:
                status = "TIMEOUT"
                notes.append(
                    f"solver.solve returned None at iteration {iterations}; classified TIMEOUT, not UNSAT"
                )
                break
            if raw is False:
                status = "UNSAT"
                notes.append(
                    "solver returned False (complete UNSAT) for the current clause set, "
                    "including base encoding, preloaded blocking clauses, and CEGAR clauses added in this resume"
                )
                break
            edges = enc.model_to_edges(solver.get_model())
            graph = {"vertices": list(range(n)), "edges": edges, "n": n}
            gold = accept_graph_subprocess(
                graph,
                python=python,
                sat_time_limit_sec=gold_sat_time_limit_sec,
                workdir=workdir,
            )
            rec = {
                "iteration": iterations,
                "m": len(edges),
                "verdict": gold["verdict"],
                "validated_cycles": gold.get("validated_cycles") or [],
                "is_certified_candidate": gold.get("is_certified_candidate"),
                "gold_wall_time_sec": gold.get("wall_time_sec"),
            }
            models.append(rec)
            if gold["verdict"] == CERTIFIED_CANDIDATE:
                status = "SAT_CERTIFIED_CANDIDATE"
                certified = graph
                notes.append(
                    "P0 freeze path: gold verifier accepted a cubic bipartite graph with no "
                    "certified 2^k cycle. Search stopped. This is a CANDIDATE, not a declared refutation."
                )
                freeze = workdir / f"candidate_counterexample_cubic_bipartite_n{n}_W2_T-038_iter{iterations}.json"
                freeze.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
                rec["frozen_path"] = str(freeze)
                break
            if gold["verdict"].startswith("INCONCLUSIVE"):
                status = gold["verdict"]
                notes.append(
                    f"gold oracle was {gold['verdict']} at iteration {iterations}; "
                    "stopping. This is not UNSAT."
                )
                break
            cycles = gold.get("validated_cycles") or []
            if not cycles:
                status = "INCONCLUSIVE_OTHER"
                notes.append(
                    f"gold rejected without a validated 2^k witness (verdict={gold['verdict']}); "
                    "refusing to block or to declare UNSAT"
                )
                break
            clause = enc.cycle_blocking_clause(list(cycles[0]["vertices"]))
            clauses.append(list(clause))
            solver.delete()
            solver = Cadical195(bootstrap_with=clauses)
            blocking_clauses += 1
            rec["blocked_cycle"] = cycles[0]
            if iterations >= max_models:
                status = "BUDGET_EXHAUSTED_INCONCLUSIVE"
                notes.append(
                    f"hit max_models={max_models} without exhaustion or a certified candidate; "
                    "INCONCLUSIVE, not UNSAT"
                )
                break
    finally:
        solver.delete()

    wall = time.perf_counter() - t0
    if status == "UNSAT":
        solver_status = "UNSAT"
    elif status == "SAT_CERTIFIED_CANDIDATE":
        solver_status = "SAT"
    elif status in {"TIMEOUT", "BUDGET_EXHAUSTED_INCONCLUSIVE"} or str(status).startswith("INCONCLUSIVE"):
        solver_status = "TIMEOUT" if status == "TIMEOUT" else "INCONCLUSIVE"
    else:
        solver_status = status

    proof_export: dict[str, Any] | None = None
    if export_proof and status == "UNSAT":
        n_vars = max(enc.cnf.nv, enc.vpool.top)
        blocking_path = workdir / f"{proof_stem}_blocking_clauses.jsonl"
        with blocking_path.open("w", encoding="utf-8") as fh:
            for rec in models:
                if rec.get("blocked_cycle"):
                    fh.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
        proof_export = export_unsat_proof(
            clauses=clauses,
            n_vars=n_vars,
            workdir=workdir,
            stem=proof_stem,
            check=check_proof,
        )
        proof_export["blocking_clause_checkpoint"] = str(blocking_path)
        proof_export["blocking_clauses_in_formula"] = blocking_clauses
        proof_export["preloaded_blocking_clauses"] = preloaded
        proof_export["base_clauses"] = len(enc.cnf.clauses)
        proof_export["accumulated_clauses"] = len(clauses)
        if proof_export.get("inconsistent_with_cegar_unsat"):
            status = "INCONCLUSIVE_PROOF_INCONSISTENCY"
            solver_status = "INCONCLUSIVE"
            notes.append(
                "CEGAR loop returned complete UNSAT, but a fresh with_proof re-solve of the "
                "accumulated CNF returned SAT. Not reporting UNSAT; no certificate is claimed."
            )
        elif not proof_export.get("verified"):
            notes.append(
                "CEGAR loop returned complete UNSAT; proof export did not produce a verified "
                f"certificate ({proof_export.get('note')}). UNSAT is retained as an empirical "
                "observation only, not as a certified bound."
            )
        else:
            notes.append(
                "accumulated CNF + DRAT exported and drat-trim reported VERIFIED "
                f"(blocking_clauses_added={blocking_clauses}, preloaded={preloaded})"
            )

    return {
        "graph_class": "cubic_bipartite",
        "n": n,
        "forbid_c4": forbid_c4,
        "sb_pin_n0": sb_pin_n0,
        "seed": seed,
        "timeout_sec": timeout_sec,
        "status": status,
        "solver_status": solver_status,
        "treated_timeout_as_unsat": False,
        "resume": True,
        "preloaded_blocking_clauses": preloaded,
        "iterations": iterations,
        "blocking_clauses_added": blocking_clauses,
        "models_seen": models,
        "certified_candidate": certified,
        "wall_time_sec": round(wall, 6),
        "base_clauses": len(enc.cnf.clauses),
        "accumulated_clauses": len(clauses),
        "gold_sat_time_limit_sec": gold_sat_time_limit_sec,
        "proof_export": proof_export,
        "reconstruction_meta": reconstruction_meta,
        "notes": notes,
    }
