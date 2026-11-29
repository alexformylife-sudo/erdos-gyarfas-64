# Audit target

File: `runs/track_2_targeted_search/work/general_n16_cegar.py`
sha256: `37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94`
Live command (read-only observation): n=16, forbid_c4=True, sb_pin_maxdeg_n0=True, seed=0, Cadical195 rebuilt from accumulated CNF after each block.
Do not assume the running job has finished. Observed live state at prompt write:

```json
{
  "read_cst": "2026-11-29 15:52:17 CST",
  "pid_241098_ps": "241098    01:06:37 S    /workspace/erdos64_workspace/venv/bin/python /workspace/erdos64_workspace/runs/track_2_targeted_search/work/general_n16_cegar.py --n 16 --timeout-sec 69732 --seed 0 --workdir /workspace/erdos64_workspace/runs/track_2_targeted_search/work --json-out /workspace/erdos64_workspace/runs/track_2_targeted_search/work/n16_cegar_result.json",
  "n16_cegar_result.json_exists": false,
  "partial_status": "RUNNING",
  "partial_iterations": 26700,
  "partial_blocking_clauses_added": 26700,
  "partial_blocked_cycle_len_histogram": {
    "8": 26700
  },
  "partial_certified_candidate": false,
  "partial_wall_time_sec": 3996.016,
  "partial_base_clause_count": 17196
}
```

The search is RUNNING. Iterations so far are reported as C8 blocks only. There is no `n16_cegar_result.json`. This is not UNSAT and not a bound.

# Launch-status sentence to check against the code (may be inaccurate)

```
CardEnc.atleast(3) per vertex; complete C4 cut (pair of vertices at most one common neighbor). C4 is itself a 2^k-cycle, so forbidding C4 is existence-lossless for a CE search, not an enumeration of all n=16 graphs. sb_pin_maxdeg_n0 forces N(0) contains {1,2,3}, nested N(0) edges, and deg(0) >= deg(v). Documented as existence-lossless; pending REFEREE/VERIFIER review; not a bound. First SB used the wrong CardEnc direction and was fixed before launch; live PID is the fixed script.
```

# Claims under attack

C1. Complete C4 cut, as implemented at the `if self.forbid_c4` block. For all a < c and all distinct b, d in V \ {a,c}, the encoding adds the clause (¬x_ab ∨ ¬x_ad ∨ ¬x_cb ∨ ¬x_cd). Claim: a simple undirected loopless graph has a simple 4-cycle if and only if this cut is violated.

C2. Forbidding C4 is existence-lossless for a counterexample search for the Erdős–Gyárfás conjecture, because C4 is itself a simple cycle of length 2^k (k=2). This encoding is not an enumeration of all n=16 graphs.

C3. `sb_pin_maxdeg_n0` as implemented at the indicated lines: unit clauses forcing edges {0,1}, {0,2}, {0,3}; clauses (¬x_{0,i} ∨ x_{0,i-1}) for i=4..n-1; and for each v ≥ 1, CardEnc.atleast(d0 + ¬deg(v), bound=n-1) with kmtotalizer, documented as equivalent to deg(0) ≥ deg(v). The module docstring claims every unlabeled finite graph has a labeling satisfying this. The launch note says the SB forces "nested N(0) edges". Determine exactly what the code forces. In particular, does it force any edges inside N(0)?

C4. Joint existence-losslessness of δ ≥ 3 (CardEnc.atleast degree 3 at every vertex) + the C4 cut + this SB, on n=16, and whether the argument is n-general. If any C4-free simple graph with δ ≥ 3 cannot be represented, give a concrete edge list. Also state whether the SB-alone docstring ("every unlabeled finite graph") is true without δ ≥ 3.

C5. What a future solver `False` (complete UNSAT of the accumulated CNF) of this CEGAR would and would not mean. Address at least: C4 graphs omitted; non-SB labelings omitted; each blocking clause is the edge-negation of one validated labeled 2^k-cycle of one SAT model; gold uses `validated_cycles[0]` only; solver is rebuilt from the accumulated clause list; TIMEOUT / UNKNOWN / ERROR / INCONCLUSIVE / still-running must not be read as UNSAT; mid-run `_gold_graph_*.json` are rejected models, not counterexamples. Current job is RUNNING.

# Full source of the live script (do not assume any line was reviewed elsewhere)

```python
#!/usr/bin/env python3
"""T-040 Track 2 Direction A: general simple undirected n=16, δ(G)≥3, SAT CEGAR.

Losslessness arguments (must be reviewed by REFEREE/VERIFIER; not a bound):
1. C4-forbidding initial encoding is existence-lossless for an Erdős–Gyárfás
   counterexample search: C4 is a simple 2^k-cycle (k=2), so any graph that
   contains a C4 is not a counterexample. This is NOT an enumeration of all
   n=16 graphs. Graphs with a C4 are omitted because they cannot be CEs.
2. Symmetry breaking sb_pin_maxdeg_n0 is existence-lossless on unlabeled
   graphs: every finite graph has at least one maximum-degree vertex; label
   it 0. Relabel its neighbors to {1, 2, ..., d} where d=deg(0) ≥ 3.
   Constrain deg(v) ≤ deg(0) for every v, force edges {0,1},{0,2},{0,3},
   and force x_{0,i} → x_{0,i-1} for i=4..n-1 so N(0) is an initial
   segment of {1..n-1}. No unlabeled graph is removed.
3. CEGAR blocking clauses are the edge-negation of one validated 2^k cycle
   on a SAT model (existence-lossless for that labeled cycle). Rebuilding a
   fresh Cadical195 from the accumulated CNF after each block is required
   because this venv's Cadical195 rejects incr=True and has no solve_limited.

Hard rules:
- TIMEOUT / UNKNOWN / ERROR / kill / incomplete enumeration is never UNSAT
  and never a bound.
- Mid-run _gold_graph_*.json are rejected SAT models, not CEs.
- SAT_CERTIFIED_CANDIDATE (gold is_candidate_counterexample True) stops the
  search, freezes P0, and does not continue excluding.
- No C2 refinements, C4 equality, Ducoffe strict >2/3, Lemma 2.1, Cor 2.2,
  Theorem 2.3, Theorem 2.5, DD (C2)/(C3), PC1–PC4, unpassed T-003/T-005
  lemmas, or Zenodo/arXiv 2026 PREPRINT_CLAIM bounds are encoded.
- Not n=60 and not n=62. Writes only under track_2_targeted_search.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path("/workspace/erdos64_workspace")
sys.path.insert(0, str(ROOT / "code"))

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical195

from cubic_bipartite_cegar import _solve_with_wall_limit
from gold_accept import CERTIFIED_CANDIDATE, accept_graph_subprocess

FORBIDDEN_CONSTRAINTS = [
    "C2 refinements",
    "C4 equality",
    "Ducoffe strict >2/3",
    "Lemma 2.1",
    "Cor 2.2",
    "Theorem 2.3",
    "Theorem 2.5",
    "DD (C2)/(C3)",
    "PC1-PC4",
    "unpassed T-003/T-005 lemmas",
    "Zenodo/arXiv 2026 PREPRINT_CLAIM bounds",
]


class GeneralDelta3Encoding:
    def __init__(self, n: int, *, forbid_c4: bool = True, sb_pin_maxdeg_n0: bool = True):
        if n < 4:
            raise ValueError(n)
        self.n = n
        self.forbid_c4 = forbid_c4
        self.sb_pin_maxdeg_n0 = sb_pin_maxdeg_n0
        self.vpool = IDPool()
        self.cnf = CNF()
        self._pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        self._build()

    def ev(self, i: int, j: int) -> int:
        if i == j:
            raise ValueError("loop")
        if i > j:
            i, j = j, i
        return self.vpool.id(("e", i, j))

    def _deg_lits(self, v: int) -> list[int]:
        return [self.ev(v, u) for u in range(self.n) if u != v]

    def _build(self) -> None:
        for v in range(self.n):
            self.cnf.extend(
                CardEnc.atleast(
                    self._deg_lits(v), bound=3, vpool=self.vpool, encoding=EncType.kmtotalizer
                ).clauses
            )
        if self.forbid_c4:
            # Complete C4 cut: a C4 a-b-c-d-a exists iff some pair {a,c} has
            # two distinct common neighbors {b,d}.
            for a in range(self.n):
                for c in range(a + 1, self.n):
                    others = [x for x in range(self.n) if x != a and x != c]
                    for i, b in enumerate(others):
                        for d in others[i + 1 :]:
                            self.cnf.append(
                                [-self.ev(a, b), -self.ev(a, d), -self.ev(c, b), -self.ev(c, d)]
                            )
        if self.sb_pin_maxdeg_n0:
            for j in (1, 2, 3):
                self.cnf.append([self.ev(0, j)])
            for i in range(4, self.n):
                self.cnf.append([-self.ev(0, i), self.ev(0, i - 1)])
            # deg(0) >= deg(v) iff sum(x_{0,*}) + sum(~x_{v,*}) >= n-1.
            d0 = self._deg_lits(0)
            for v in range(1, self.n):
                self.cnf.extend(
                    CardEnc.atleast(
                        d0 + [-lit for lit in self._deg_lits(v)],
                        bound=self.n - 1,
                        vpool=self.vpool,
                        encoding=EncType.kmtotalizer,
                    ).clauses
                )

    def model_to_edges(self, model: list[int]) -> list[list[int]]:
        assigned = {lit for lit in model if lit > 0}
        return [[i, j] for i, j in self._pairs if self.ev(i, j) in assigned]

    def cycle_blocking_clause(self, vertices: list[int]) -> list[int]:
        lits = []
        for k, u in enumerate(vertices):
            v = vertices[(k + 1) % len(vertices)]
            lits.append(-self.ev(int(u), int(v)))
        if len(lits) != len(vertices):
            raise ValueError("blocking clause length mismatch")
        return lits


def run_cegar(
    n: int,
    *,
    timeout_sec: float,
    seed: int,
    workdir: Path,
    forbid_c4: bool = True,
    sb_pin_maxdeg_n0: bool = True,
    gold_sat_time_limit_sec: float | None = None,
    max_models: int = 10**9,
    python: Path = ROOT / "venv" / "bin" / "python",
) -> dict[str, Any]:
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    deadline = t0 + timeout_sec if timeout_sec and timeout_sec > 0 else None
    enc = GeneralDelta3Encoding(n, forbid_c4=forbid_c4, sb_pin_maxdeg_n0=sb_pin_maxdeg_n0)
    clauses = [list(c) for c in enc.cnf.clauses]
    notes = [
        "Track 2 Direction A: general simple δ≥3 n=16 SAT CEGAR. "
        "C4-forbidding and sb_pin_maxdeg_n0 are existence-lossless as documented in the module docstring. "
        "Not an enumeration of all n=16 graphs. Not a bound unless a later complete verified UNSAT is audited.",
        f"base_clauses={len(clauses)} n_edge_pairs={len(enc._pairs)} seed={seed}",
        "forbidden_constraints_not_encoded=" + ",".join(FORBIDDEN_CONSTRAINTS),
    ]
    solver = Cadical195(bootstrap_with=clauses)
    iterations = 0
    blocking = 0
    models: list[dict[str, Any]] = []
    status = "UNKNOWN"
    certified = None
    freeze_path = None
    try:
        while iterations < max_models:
            iterations += 1
            now = time.perf_counter()
            if deadline is not None and now >= deadline:
                status = "TIMEOUT"
                notes.append("global wall-clock budget exhausted before a definitive SAT/UNSAT")
                break
            remaining = None if deadline is None else max(0.01, deadline - now)
            raw = _solve_with_wall_limit(solver, remaining)
            if raw is None:
                status = "TIMEOUT"
                notes.append(f"solver.solve returned None at iteration {iterations}; TIMEOUT, not UNSAT")
                break
            if raw is False:
                status = "UNSAT"
                notes.append(
                    "solver returned False (complete UNSAT) for the current clause set; "
                    "not a submitted bound until VERIFIER audits any DRAT; this run does not self-certify"
                )
                break
            edges = enc.model_to_edges(solver.get_model())
            graph = {"vertices": list(range(n)), "edges": edges, "n": n}
            gold = accept_graph_subprocess(
                graph, python=python, sat_time_limit_sec=gold_sat_time_limit_sec, workdir=workdir
            )
            rec = {
                "iteration": iterations,
                "n_edges": len(edges),
                "verdict": gold["verdict"],
                "is_certified_candidate": gold["is_certified_candidate"],
                "blocked_cycle_len": None,
            }
            if gold["verdict"] == CERTIFIED_CANDIDATE or gold.get("is_certified_candidate"):
                status = "SAT_CERTIFIED_CANDIDATE"
                certified = gold
                cand_dir = ROOT / "candidates"
                cand_dir.mkdir(parents=True, exist_ok=True)
                freeze_path = cand_dir / f"candidate_counterexample_general_delta3_n{n}_T-040_track2.json"
                freeze_path.write_text(
                    json.dumps(
                        {
                            "claim_level": "CANDIDATE_COUNTEREXAMPLE",
                            "priority": "P0",
                            "task_id": "T-040",
                            "track": "track_2_targeted_search",
                            "n": n,
                            "vertices": list(range(n)),
                            "edges": edges,
                            "gold_accept": gold,
                            "note": "Frozen candidate. Not a declared refutation. Awaiting VERIFIER.",
                        },
                        ensure_ascii=False,
                        indent=2,
                        default=str,
                    )
                    + "\n",
                    encoding="utf-8",
                )
                notes.append(f"P0 freeze {freeze_path}; stopping; not continuing to exclude")
                models.append(rec)
                break
            valid = gold.get("validated_cycles") or []
            if gold["verdict"] == "REJECTED_HAS_POWER_OF_TWO_CYCLE" and valid:
                cyc = valid[0]["vertices"]
                clause = enc.cycle_blocking_clause(cyc)
                clauses.append(list(clause))
                blocking += 1
                rec["blocked_cycle_len"] = valid[0]["length"]
                solver.delete()
                solver = Cadical195(bootstrap_with=clauses)
            else:
                status = "INCONCLUSIVE"
                notes.append(
                    f"iteration {iterations} gold verdict {gold['verdict']} is not a validated 2^k "
                    "block and not a certified candidate; stopping as INCONCLUSIVE, not UNSAT"
                )
                models.append(rec)
                break
            models.append(rec)
            # keep models_seen bounded on disk via periodic write
            if iterations % 20 == 0:
                _dump_partial(workdir, status="RUNNING", **_common(n, t0, iterations, blocking, models, notes, certified, freeze_path, enc, seed))
        else:
            status = "INCONCLUSIVE"
            notes.append(f"max_models={max_models} reached without complete UNSAT; not UNSAT, not a bound")
    except Exception as e:  # noqa: BLE001 — must record, never invent UNSAT
        status = "ERROR"
        notes.append(f"{type(e).__name__}: {e}; ERROR is never UNSAT")
    finally:
        try:
            solver.delete()
        except Exception:
            pass
    if status == "UNSAT":
        notes.append("UNSAT here means the solver returned False on this encoding. Not a bound until independent audit. TIMEOUT was not rewritten as UNSAT.")
    out = _common(n, t0, iterations, blocking, models, notes, certified, freeze_path, enc, seed)
    out["solver_status"] = status
    out["treated_timeout_as_unsat"] = False
    out["mid_run_gold_graphs_are_not_counterexamples"] = True
    return out


def _common(n, t0, iterations, blocking, models, notes, certified, freeze_path, enc, seed):
    hist: dict[str, int] = {}
    for m in models:
        k = str(m.get("blocked_cycle_len"))
        hist[k] = hist.get(k, 0) + 1
    return {
        "task_id": "T-040",
        "track": "track_2_targeted_search",
        "direction": "A_general_delta3_n16",
        "graph_class": "general_simple_delta_ge_3",
        "n": n,
        "forbid_c4": enc.forbid_c4,
        "sb_pin_maxdeg_n0": enc.sb_pin_maxdeg_n0,
        "seed": seed,
        "iterations": iterations,
        "blocking_clauses_added": blocking,
        "models_seen_count": len(models),
        "blocked_cycle_len_histogram": hist,
        "models_seen_tail": models[-50:],
        "certified_candidate": bool(certified),
        "freeze_path": str(freeze_path) if freeze_path else None,
        "notes": notes,
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "base_clause_count": len(enc.cnf.clauses),
    }


def _dump_partial(workdir: Path, **payload):
    p = workdir / "n16_cegar_partial.json"
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--timeout-sec", type=float, required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workdir", type=Path, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    ap.add_argument("--gold-sat-time-limit", type=float, default=None)
    args = ap.parse_args()
    if args.n in (60, 62):
        print("REFUSE n=60/n=62 on Track 2", flush=True)
        return 3
    workdir = args.workdir.resolve()
    allowed = (ROOT / "runs/track_2_targeted_search").resolve()
    if allowed not in workdir.parents and workdir != allowed:
        print(f"REFUSE workdir outside track_2: {workdir}", flush=True)
        return 3
    rec = run_cegar(
        args.n,
        timeout_sec=args.timeout_sec,
        seed=args.seed,
        workdir=workdir,
        gold_sat_time_limit_sec=args.gold_sat_time_limit,
    )
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")
    print(json.dumps({k: rec[k] for k in ("solver_status", "iterations", "blocking_clauses_added", "certified_candidate", "wall_time_sec")}, ensure_ascii=False), flush=True)
    if rec["solver_status"] == "SAT_CERTIFIED_CANDIDATE":
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

# Required output format

For each of C1–C5: verdict SOUND / GAP / FATAL, then a precise critique. If GAP or FATAL, give a concrete counterexample (n, edge list, degrees) or the exact lost class. Then:

- Does the code force edges among N(0)? Yes/no, with line numbers.
- Is the CardEnc constraint equivalent to deg(0) ≥ deg(v) even though x_{0,v} appears both in d0 and in deg(v)? Prove or refute, including the overlapping literal.
- Joint δ ≥ 3 + C4 + SB: SOUND / GAP / FATAL, n-general or not.
- Standalone SB docstring "every unlabeled finite graph": SOUND / GAP / FATAL.
- Launch phrase "nested N(0) edges": accurate / inaccurate.
- What complete UNSAT would mean, and what it would not mean.
- Explicit statement that the current RUNNING job is not UNSAT and not a bound.
