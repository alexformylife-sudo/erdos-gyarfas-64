#!/usr/bin/env python3
"""SAT + CEGAR search for cubic bipartite graphs with no 2^k cycle.

Base encoding (existence-complete for labeled equal bipartitions):
  - n even, n >= 6; Left = {0,...,a-1}, Right = {a,...,n-1}, a = n/2.
  - Every cubic bipartite graph has equal part sizes, so mapping the two
    parts onto these labels is lossless for existence (not for unlabeled counts).
  - Edge variables only between Left and Right; each vertex has degree exactly 3.
  - Optional explicit C4-forbidding clauses (common 4-cycles). This is
    lossless: every C4 in a bipartite graph is exactly one 2x2 biclique.

Optional symmetry breaking (--sb-pin-n0), also existence-lossless:
  Force N(0) = {a, a+1, a+2} by relabeling the Right part so that the three
  neighbours of a fixed Left vertex become the three smallest Right labels.
  Further lex-leader breaking is NOT used here and must be reviewed before
  any UNSAT result is submitted as a bound.

CEGAR: each SAT model is handed to gold_accept.py (the VERIFIER gold
oracle). A validated 2^k cycle produces a blocking clause (at least one of
that cycle's edges is absent). TIMEOUT / ERROR / disagreement stops the
loop as INCONCLUSIVE; it is never reported as UNSAT. A complete UNSAT also
dumps the accumulated CNF and a Cadical195(with_proof=True) DRAT, then
optionally replays it with tools/checkers/drat-trim. An unverified proof
is not claimed as a certificate; TIMEOUT is never rewritten as UNSAT.

This file does not launch n=60 or n=62 searches by default. Those sizes
need an explicit --i-understand-this-may-be-long flag plus ORCH
authorization, and any job expected to exceed 10 minutes must be nohup'd
with PID and logs under code/runs/.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical195

from gold_accept import (
    CERTIFIED_CANDIDATE,
    INCONCLUSIVE_TIMEOUT,
    WORKSPACE,
    accept_graph_subprocess,
)

DEFAULT_PYTHON = WORKSPACE / "venv" / "bin" / "python"
DRAT_TRIM = WORKSPACE / "tools" / "checkers" / "drat-trim"


def write_dimacs(path: Path, clauses: list[list[int]], n_vars: int) -> None:
    path.write_text(
        f"p cnf {n_vars} {len(clauses)}\n"
        + "".join(" ".join(str(x) for x in cl) + " 0\n" for cl in clauses),
        encoding="ascii",
    )


def write_drat(path: Path, proof_lines: list[str]) -> None:
    path.write_text("".join(line.rstrip() + "\n" for line in proof_lines), encoding="ascii")


def export_unsat_proof(
    *,
    clauses: list[list[int]],
    n_vars: int,
    workdir: Path,
    stem: str,
    check: bool = True,
    drat_timeout_sec: int = 30,
) -> dict[str, Any]:
    """Re-solve the accumulated formula with with_proof=True and optionally run drat-trim.

    The certificate is for this exact clause set (base encoding plus CEGAR
    blocking clauses). A TIMEOUT or SAT on the proof solver, or a failed
    checker run, is reported honestly; nothing is rewritten as UNSAT.
    Cadical195.solve() is called without a time_limit keyword.
    """
    workdir.mkdir(parents=True, exist_ok=True)
    cnf_path = workdir / f"{stem}.cnf"
    proof_path = workdir / f"{stem}.drat"
    write_dimacs(cnf_path, clauses, n_vars)
    rec: dict[str, Any] = {
        "cnf_path": str(cnf_path),
        "proof_path": str(proof_path),
        "n_vars": n_vars,
        "n_clauses": len(clauses),
        "proof_solver_status": None,
        "treated_timeout_as_unsat": False,
        "proof_n_lines": 0,
        "proof_wall_time_sec": None,
        "verified": False,
        "checker_attempted": False,
        "note": "",
    }
    t0 = time.perf_counter()
    solver = Cadical195(bootstrap_with=clauses, with_proof=True)
    try:
        raw = solver.solve()  # no time_limit keyword on this build
        wall = time.perf_counter() - t0
        rec["proof_wall_time_sec"] = round(wall, 6)
        if raw is True:
            rec["proof_solver_status"] = "SAT"
            rec["note"] = (
                "proof solver returned SAT on a formula the CEGAR loop had reported UNSAT; "
                "no certificate is claimed; treat this as INCONCLUSIVE inconsistency, not UNSAT"
            )
            rec["inconsistent_with_cegar_unsat"] = True
            return rec
        if raw is False:
            rec["proof_solver_status"] = "UNSAT"
        else:
            rec["proof_solver_status"] = "TIMEOUT"
            rec["note"] = (
                f"proof solver returned {raw!r}; classified TIMEOUT, not UNSAT; no certificate claimed"
            )
            return rec
        proof_lines = list(solver.get_proof() or [])
    except Exception as exc:
        rec["proof_solver_status"] = "ERROR"
        rec["note"] = f"{type(exc).__name__}: {exc}"
        rec["proof_wall_time_sec"] = round(time.perf_counter() - t0, 6)
        return rec
    finally:
        solver.delete()

    write_drat(proof_path, proof_lines)
    rec["proof_n_lines"] = len(proof_lines)
    rec["proof_head"] = proof_lines[:8]
    rec["proof_tail"] = proof_lines[-4:]
    if not check:
        rec["note"] = "proof written; checker not requested"
        return rec
    if not DRAT_TRIM.is_file():
        rec["note"] = f"drat-trim binary not present at {DRAT_TRIM}; proof saved but not checked"
        return rec

    rec["checker_attempted"] = True
    cmd = [str(DRAT_TRIM), str(cnf_path), str(proof_path), "-I", "-t", str(int(drat_timeout_sec))]
    rec["checker_cmd"] = " ".join(cmd)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    combined = (proc.stdout or "") + (("\n" + proc.stderr) if proc.stderr else "")
    rec["checker_exit_code"] = proc.returncode
    rec["checker_output_tail"] = combined[-2000:]
    verified = proc.returncode == 0 and ("s VERIFIED" in combined or "VERIFIED" in combined.upper())
    if verified:
        rec["verified"] = True
        rec["note"] = "drat-trim reported VERIFIED"
        return rec

    # Some DRUP deletion lines can confuse backward mode; retry ignoring deletions.
    cmd2 = [str(DRAT_TRIM), str(cnf_path), str(proof_path), "-I", "-p", "-t", str(int(drat_timeout_sec))]
    proc2 = subprocess.run(cmd2, capture_output=True, text=True)
    combined2 = (proc2.stdout or "") + (("\n" + proc2.stderr) if proc2.stderr else "")
    rec["checker_retry_plain_cmd"] = " ".join(cmd2)
    rec["checker_retry_plain_exit_code"] = proc2.returncode
    rec["checker_retry_plain_output_tail"] = combined2[-2000:]
    verified2 = proc2.returncode == 0 and ("s VERIFIED" in combined2 or "VERIFIED" in combined2.upper())
    if verified2:
        rec["verified"] = True
        rec["note"] = "first check failed; verified with drat-trim -I -p (ignore deletions)"
        return rec
    rec["verified"] = False
    rec["note"] = "drat-trim did not verify this proof; no certificate is claimed"
    return rec



def _require_even_n(n: int) -> int:
    if n < 6 or n % 2 != 0:
        raise ValueError(f"cubic bipartite order must be even and >= 6, got {n}")
    return n


class CubicBipartiteEncoding:
    """See module docstring for the losslessness argument."""

    def __init__(self, n: int, forbid_c4: bool = True, sb_pin_n0: bool = False):
        self.n = _require_even_n(n)
        self.a = n // 2
        self.L = list(range(self.a))
        self.R = list(range(self.a, n))
        self.forbid_c4 = forbid_c4
        self.sb_pin_n0 = sb_pin_n0
        self.vpool = IDPool()
        self.cnf = CNF()
        self._build()

    def ev(self, i: int, j: int) -> int:
        if i >= self.a or j < self.a:
            raise ValueError(f"edge ({i},{j}) is not a Left-Right edge")
        return self.vpool.id(("e", i, j))

    def _build(self) -> None:
        for i in self.L:
            lits = [self.ev(i, j) for j in self.R]
            self.cnf.extend(
                CardEnc.equals(lits, bound=3, vpool=self.vpool, encoding=EncType.kmtotalizer).clauses
            )
        for j in self.R:
            lits = [self.ev(i, j) for i in self.L]
            self.cnf.extend(
                CardEnc.equals(lits, bound=3, vpool=self.vpool, encoding=EncType.kmtotalizer).clauses
            )
        if self.forbid_c4:
            # Lossless C4 cut: every bipartite C4 is a 2x2 biclique.
            for i in range(self.a):
                for i2 in range(i + 1, self.a):
                    for jj, j in enumerate(self.R):
                        for j2 in self.R[jj + 1 :]:
                            self.cnf.append(
                                [-self.ev(i, j), -self.ev(i, j2), -self.ev(i2, j), -self.ev(i2, j2)]
                            )
        if self.sb_pin_n0:
            # Lossless: permute Right so N(0) = {a, a+1, a+2}.
            pinned = self.R[:3]
            for j in pinned:
                self.cnf.append([self.ev(0, j)])
            for j in self.R[3:]:
                self.cnf.append([-self.ev(0, j)])

    def model_to_edges(self, model: list[int]) -> list[list[int]]:
        assigned = set(lit for lit in model if lit > 0)
        edges = []
        for i in self.L:
            for j in self.R:
                if self.ev(i, j) in assigned:
                    edges.append([i, j])
        return edges

    def cycle_blocking_clause(self, vertices: list[int]) -> list[int]:
        lits = []
        for k, u in enumerate(vertices):
            v = vertices[(k + 1) % len(vertices)]
            i, j = (u, v) if u < v else (v, u)
            if not (i < self.a <= j):
                # After a possible non-canonical vertex order, swap into L-R.
                if j < self.a <= i:
                    i, j = j, i
                else:
                    raise ValueError(f"cycle edge ({u},{v}) is not a Left-Right edge")
            lits.append(-self.ev(i, j))
        if len(lits) != len(vertices):
            raise ValueError("blocking clause length mismatch")
        return lits


def _solve_with_wall_limit(solver: Cadical195, seconds: float | None) -> bool | None:
    """Return True/False/None. None means timeout or interrupt, never UNSAT.

    This venv's Cadical195 build does not support solve_limited / use_timer
    incremental interrupts. We therefore call solve() only when the remaining
    budget is still positive, and rely on a process-level timeout (nohup +
    kill, reported as TIMEOUT) for long jobs. A None or non-bool return is
    never coerced to False.
    """
    if seconds is not None and seconds <= 0:
        return None
    result = solver.solve()
    if result is True or result is False:
        return result
    return None


def run_cegar(
    n: int,
    *,
    forbid_c4: bool = True,
    sb_pin_n0: bool = False,
    timeout_sec: float = 30.0,
    per_solve_timeout_sec: float | None = None,
    gold_sat_time_limit_sec: float | None = None,
    max_models: int = 50,
    seed: int = 0,
    python: Path = DEFAULT_PYTHON,
    workdir: Path | None = None,
    allow_large_n: bool = False,
    export_proof: bool = True,
    check_proof: bool = True,
    proof_stem: str | None = None,
) -> dict[str, Any]:
    if n >= 60 and not allow_large_n:
        raise ValueError(
            f"refusing to start n={n} without allow_large_n; n=60/62 is not authorized in T-004"
        )
    workdir = workdir or (WORKSPACE / "code" / "runs" / "T-004")
    workdir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    deadline = t0 + timeout_sec if timeout_sec and timeout_sec > 0 else None
    enc = CubicBipartiteEncoding(n, forbid_c4=forbid_c4, sb_pin_n0=sb_pin_n0)
    # This venv's Cadical195 build rejects incr=True. Rebuild a fresh
    # solver from the accumulated clause set after each blocking clause.
    clauses = [list(c) for c in enc.cnf.clauses]
    solver = Cadical195(bootstrap_with=clauses)

    iterations = 0
    blocking_clauses = 0
    models: list[dict[str, Any]] = []
    status = "UNKNOWN"
    notes: list[str] = []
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
                remaining = per_solve_timeout_sec if remaining is None else min(remaining, per_solve_timeout_sec)
            raw = _solve_with_wall_limit(solver, remaining)
            if raw is None:
                status = "TIMEOUT"
                notes.append(f"solver.solve returned None at iteration {iterations}; classified TIMEOUT, not UNSAT")
                break
            if raw is False:
                status = "UNSAT"
                notes.append(
                    "solver returned False (complete UNSAT) for the current clause set, "
                    "including base encoding and all CEGAR blocking clauses so far"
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
                freeze = workdir / f"candidate_counterexample_cubic_bipartite_n{n}_iter{iterations}.json"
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
            # Block the first validated cycle (one clause per iteration).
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
        if proof_stem is None:
            tag = "forbidc4" if forbid_c4 else "allowc4"
            pin = "_sbpin" if sb_pin_n0 else ""
            proof_stem = f"cegar_n{n}_{tag}{pin}_acc"
        blocking_path = workdir / f"{proof_stem}_blocking_clauses.jsonl"
        # Rewrite the checkpoint from models_seen so a complete UNSAT run is self-contained.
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
                f"(blocking_clauses_added={blocking_clauses})"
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
        "iterations": iterations,
        "blocking_clauses_added": blocking_clauses,
        "models_seen": models,
        "certified_candidate": certified,
        "wall_time_sec": round(wall, 6),
        "base_clauses": len(enc.cnf.clauses),
        "accumulated_clauses": len(clauses),
        "gold_sat_time_limit_sec": gold_sat_time_limit_sec,
        "proof_export": proof_export,
        "notes": notes,
    }


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Cubic bipartite SAT+CEGAR (gold-oracle acceptance)")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--forbid-c4", action="store_true", default=True)
    p.add_argument("--allow-c4", action="store_true", help="do not add explicit C4-forbidding clauses")
    p.add_argument("--sb-pin-n0", action="store_true")
    p.add_argument("--timeout", type=float, default=30.0)
    p.add_argument("--per-solve-timeout", type=float, default=None)
    p.add_argument(
        "--gold-sat-time-limit",
        type=float,
        default=0.0,
        help=(
            "Seconds passed to gold --sat-time-limit. 0 or negative disables the flag "
            "(required on this Cadical195 build, which rejects solve(time_limit=...))."
        ),
    )
    p.add_argument("--max-models", type=int, default=50)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--json-out", default=None)
    p.add_argument("--workdir", default=str(WORKSPACE / "code" / "runs" / "T-004"))
    p.add_argument(
        "--export-proof",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="on complete UNSAT, dump accumulated CNF + DRAT and run drat-trim",
    )
    p.add_argument(
        "--check-proof",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="replay an exported DRAT with tools/checkers/drat-trim",
    )
    p.add_argument(
        "--i-understand-this-may-be-long",
        action="store_true",
        help="required to run n>=60; T-004 must not set this",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    result = run_cegar(
        args.n,
        forbid_c4=not args.allow_c4,
        sb_pin_n0=args.sb_pin_n0,
        timeout_sec=args.timeout,
        per_solve_timeout_sec=args.per_solve_timeout,
        gold_sat_time_limit_sec=(
            args.gold_sat_time_limit
            if args.gold_sat_time_limit and args.gold_sat_time_limit > 0
            else None
        ),
        max_models=args.max_models,
        seed=args.seed,
        workdir=Path(args.workdir),
        allow_large_n=args.i_understand_this_may_be_long,
        export_proof=args.export_proof,
        check_proof=args.check_proof,
    )
    text = json.dumps(result, ensure_ascii=False, indent=2, default=str)
    print(text)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n", encoding="utf-8")
    if result["solver_status"] == "UNSAT":
        return 0
    if result["status"] == "SAT_CERTIFIED_CANDIDATE":
        return 10
    if result["solver_status"] in {"TIMEOUT", "INCONCLUSIVE"}:
        return 2
    return 1


if __name__ == "__main__":
    sys.exit(main())
