#!/usr/bin/env python3
"""Acceptance oracle wrapper around the VERIFIER-owned gold checker.

This module does not reimplement cycle detection. Every candidate graph is
handed to verifiers/independent_eg_verifier.py (subprocess or in-process
load of that exact file). EXPERIMENTER cycle_detect.py is never used as an
acceptance oracle: it remains unverified candidate infrastructure.

Hard rule: TIMEOUT / ERROR / interrupted / dual-algorithm disagreement is
never classified as UNSAT, and never as a certified counterexample. A graph
is CERTIFIED_CANDIDATE only when the gold verifier sets
is_candidate_counterexample=True (all seven checks pass with definitive
SAT/UNSAT agreement). A concrete, independently checked 2^k simple-cycle
witness may reject a candidate even if the second algorithm timed out;
that is a rejection for possessing a cycle, not a claim that some length
is absent.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

WORKSPACE = Path("/workspace/erdos64_workspace")
DEFAULT_PYTHON = WORKSPACE / "venv" / "bin" / "python"
GOLD_VERIFIER = WORKSPACE / "verifiers" / "independent_eg_verifier.py"
# T-004 pin was a65769686c744e41c0d680de796a5f2184597f27e3b8381db680251b0f41a165.
# T-007 (VERIFIER-owned) patched --sat-time-limit to a process-level wall clock
# so this Cadical195 build no longer receives solve(time_limit=...). EXPERIMENTER
# did not edit independent_eg_verifier.py; this pin tracks the post-patch file.
EXPECTED_GOLD_SHA256 = "3a0da8d366fc10b0b62acc3ec471b68e4f8f528f6475759bd3b2968e6d142aef"

CERTIFIED_CANDIDATE = "CERTIFIED_CANDIDATE"
REJECTED_STRUCTURAL = "REJECTED_STRUCTURAL"
REJECTED_DELTA_LT_3 = "REJECTED_DELTA_LT_3"
REJECTED_HAS_POWER_OF_TWO_CYCLE = "REJECTED_HAS_POWER_OF_TWO_CYCLE"
INCONCLUSIVE_TIMEOUT = "INCONCLUSIVE_TIMEOUT"
INCONCLUSIVE_ERROR = "INCONCLUSIVE_ERROR"
INCONCLUSIVE_DISAGREEMENT = "INCONCLUSIVE_DISAGREEMENT"
INCONCLUSIVE_OTHER = "INCONCLUSIVE_OTHER"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def gold_sha256() -> str:
    return sha256_file(GOLD_VERIFIER)


def assert_gold_sha256(expected: str = EXPECTED_GOLD_SHA256) -> str:
    got = gold_sha256()
    if got != expected:
        raise RuntimeError(
            f"gold verifier sha256 mismatch: got {got}, expected {expected}. "
            "Refusing to accept graphs against an unexpected oracle binary."
        )
    return got


def normalize_graph_payload(data: Mapping[str, Any]) -> dict[str, Any]:
    """Accept gold format (vertices/edges/adj) or a compact {n, edges} file."""
    if "vertices" in data or "adj" in data or "edges" in data:
        out = dict(data)
        if "vertices" not in out and "n" in out:
            out["vertices"] = list(range(int(out["n"])))
        return out
    raise ValueError("graph JSON must contain vertices/edges/adj or n+edges")


def _edge_set(edges: Iterable[Sequence[Any]]) -> set[tuple[Any, Any]]:
    s: set[tuple[Any, Any]] = set()
    for e in edges:
        u, v = e[0], e[1]
        s.add((u, v) if u <= v else (v, u))
    return s


def is_simple_cycle_on_edges(vertices: Sequence[Any], edges: Iterable[Sequence[Any]]) -> bool:
    if len(vertices) < 3 or len(set(vertices)) != len(vertices):
        return False
    eset = _edge_set(edges)
    for i, u in enumerate(vertices):
        v = vertices[(i + 1) % len(vertices)]
        a, b = (u, v) if u <= v else (v, u)
        if (a, b) not in eset:
            return False
    return True


def _is_power_of_two(x: int) -> bool:
    return x >= 4 and (x & (x - 1)) == 0


def validated_power_of_two_cycles(gold: Mapping[str, Any]) -> list[dict[str, Any]]:
    edges = gold.get("edges") or []
    hits = []
    for w in gold.get("cycles_found") or []:
        verts = w.get("vertices") or []
        length = int(w.get("length"))
        if length != len(verts):
            continue
        if not _is_power_of_two(length):
            continue
        if is_simple_cycle_on_edges(verts, edges):
            hits.append(w)
    return hits


def classify_gold_result(gold: Mapping[str, Any]) -> str:
    """Three-way (plus reason) classification. Never maps TIMEOUT to UNSAT."""
    if gold.get("is_candidate_counterexample") is True:
        return CERTIFIED_CANDIDATE

    valid = validated_power_of_two_cycles(gold)
    if valid:
        return REJECTED_HAS_POWER_OF_TWO_CYCLE

    # Degree and structural failures are definitive without the cycle SAT
    # oracle. Classify them before TIMEOUT/ERROR so a known δ<3 graph is
    # still rejected when the gold SAT path hits an API error.
    if gold.get("structural_ok") is False:
        return REJECTED_STRUCTURAL

    min_degree = gold.get("min_degree")
    if min_degree is not None and min_degree < 3:
        return REJECTED_DELTA_LT_3

    outcomes = gold.get("algo_outcomes") or []
    statuses = [o.get("status") for o in outcomes]
    if "TIMEOUT" in statuses:
        return INCONCLUSIVE_TIMEOUT
    if "ERROR" in statuses:
        return INCONCLUSIVE_ERROR
    if gold.get("disagreements"):
        return INCONCLUSIVE_DISAGREEMENT

    return INCONCLUSIVE_OTHER


def extract_json_object(stdout: str) -> dict[str, Any]:
    start = stdout.find("\n{")
    if start == -1:
        start = stdout.find("{")
    else:
        start += 1
    if start == -1:
        raise ValueError("gold verifier stdout contained no JSON object")
    return json.loads(stdout[start:])


def accept_graph_subprocess(
    graph: Mapping[str, Any] | Path,
    *,
    python: Path = DEFAULT_PYTHON,
    sat_time_limit_sec: float | None = None,
    workdir: Path | None = None,
) -> dict[str, Any]:
    """Run the official CLI and classify the result."""
    t0 = time.perf_counter()
    sha = assert_gold_sha256()
    workdir = workdir or (WORKSPACE / "code" / "runs")
    workdir.mkdir(parents=True, exist_ok=True)

    if isinstance(graph, Path):
        graph_path = graph
        payload = normalize_graph_payload(json.loads(graph_path.read_text(encoding="utf-8")))
        # Rewrite a gold-compatible copy next to the run if the source used n+edges only.
        if "vertices" not in json.loads(graph_path.read_text(encoding="utf-8")):
            tmp = workdir / f"_gold_graph_{int(t0 * 1e6)}.json"
            tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            graph_path = tmp
    else:
        payload = normalize_graph_payload(graph)
        graph_path = workdir / f"_gold_graph_{int(t0 * 1e6)}.json"
        graph_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    cmd = [str(python), str(GOLD_VERIFIER), "--graph", str(graph_path)]
    if sat_time_limit_sec is not None:
        cmd.extend(["--sat-time-limit", str(sat_time_limit_sec)])

    proc = subprocess.run(cmd, capture_output=True, text=True)
    wall = time.perf_counter() - t0
    if proc.returncode not in (0, 2):
        return {
            "verdict": INCONCLUSIVE_ERROR,
            "is_certified_candidate": False,
            "treated_timeout_as_unsat": False,
            "gold_sha256": sha,
            "gold_exit_code": proc.returncode,
            "reproducibility_cmd": " ".join(cmd),
            "wall_time_sec": round(wall, 6),
            "stderr": proc.stderr,
            "stdout_head": proc.stdout[:2000],
            "gold": None,
            "validated_cycles": [],
            "notes": ["gold verifier process failed; this is INCONCLUSIVE, not UNSAT"],
        }

    gold = extract_json_object(proc.stdout)
    verdict = classify_gold_result(gold)
    if verdict == CERTIFIED_CANDIDATE and proc.returncode != 0:
        verdict = INCONCLUSIVE_OTHER
    if verdict != CERTIFIED_CANDIDATE and proc.returncode == 0:
        # Official CLI returns 0 only for is_candidate_counterexample True.
        verdict = INCONCLUSIVE_OTHER

    return {
        "verdict": verdict,
        "is_certified_candidate": verdict == CERTIFIED_CANDIDATE,
        "treated_timeout_as_unsat": False,
        "gold_sha256": sha,
        "gold_exit_code": proc.returncode,
        "reproducibility_cmd": " ".join(cmd),
        "wall_time_sec": round(wall, 6),
        "gold": gold,
        "validated_cycles": validated_power_of_two_cycles(gold),
        "notes": [],
    }


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Gold-verifier acceptance wrapper for EG candidates")
    p.add_argument("--graph", required=True, help="JSON graph (vertices/edges/adj or n+edges)")
    p.add_argument("--sat-time-limit", type=float, default=None)
    p.add_argument("--python", default=str(DEFAULT_PYTHON))
    p.add_argument("--json-out", default=None)
    p.add_argument("--workdir", default=str(WORKSPACE / "code" / "runs"))
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    result = accept_graph_subprocess(
        Path(args.graph),
        python=Path(args.python),
        sat_time_limit_sec=args.sat_time_limit,
        workdir=Path(args.workdir),
    )
    text = json.dumps(result, ensure_ascii=False, indent=2, default=str)
    print(text)
    if args.json_out:
        Path(args.json_out).write_text(text + "\n", encoding="utf-8")
    if result["verdict"] == CERTIFIED_CANDIDATE:
        return 0
    if result["verdict"].startswith("REJECTED_"):
        return 2
    return 3  # inconclusive


if __name__ == "__main__":
    sys.exit(main())
