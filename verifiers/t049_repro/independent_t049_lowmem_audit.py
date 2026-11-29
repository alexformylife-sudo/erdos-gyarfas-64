#!/usr/bin/env python3
"""T-049 independent code audit of lowmem_exact.py.

Loads ONLY the T-049_audit copy. Does not import code/ as an implementation.
Independent cycle oracles do NOT use min-vertex + orientation SB.
Pinned find_cycle_dfs uses that same SB, so it is only an extra agreement
check, never the existence oracle.

Never opens a real Exoo g420 file. Never passes --allow-g420.
Does not write status/unit_test_result.json. Does not signal any PID.
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import itertools
import json
import random
import subprocess
import sys
import tempfile
import time
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
AUDIT = ROOT / "runs/g420_lowmem_exact/T-049_audit"
LIVE = ROOT / "runs/g420_lowmem_exact/lowmem_exact.py"
COPY = AUDIT / "lowmem_exact.py"
EXPECTED_SHA = "3f2127cfbce6e18e4b2cd0ad7c5474ae6ba99e5c0a72800fad7cfc271287b910"
STATUS_UNIT = ROOT / "runs/g420_lowmem_exact/status/unit_test_result.json"
STATUS_ORCH = ROOT / "runs/g420_lowmem_exact/status/orch_unit_test_rerun.json"
PINNED = ROOT / "verifiers/independent_eg_verifier.py"
PYBIN = str(ROOT / "venv/bin/python")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def now_cst() -> str:
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")


def load_lm():
    spec = importlib.util.spec_from_file_location("lowmem_exact_t049", COPY)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["lowmem_exact_t049"] = mod
    spec.loader.exec_module(mod)
    if Path(mod.__file__).resolve() != COPY.resolve():
        raise RuntimeError("loaded lowmem_exact from %s, not the T-049_audit copy" % mod.__file__)
    return mod


LM = load_lm()


def adj_of(n, edges):
    e = LM.normalize_edges(n, edges)
    adj = [[] for _ in range(n)]
    bits = [0] * n
    for u, v in e:
        adj[u].append(v)
        adj[v].append(u)
        bits[u] |= 1 << v
        bits[v] |= 1 << u
    for row in adj:
        row.sort()
    return e, adj, bits


def is_simple_cycle_ind(n, bits, path, L):
    if path is None or len(path) != L:
        return False
    if len(set(path)) != L:
        return False
    if any(not (0 <= int(v) < n) for v in path):
        return False
    for i, u in enumerate(path):
        v = path[(i + 1) % L]
        if not ((bits[int(u)] >> int(v)) & 1):
            return False
    return True


def c4_bruteforce(n, bits):
    for a, b, c, d in itertools.combinations(range(n), 4):
        def ed(u, v):
            return (bits[u] >> v) & 1
        if ed(a, b) and ed(b, c) and ed(c, d) and ed(d, a):
            return [a, b, c, d]
        if ed(a, b) and ed(b, d) and ed(d, c) and ed(c, a):
            return [a, b, d, c]
        if ed(a, c) and ed(c, b) and ed(b, d) and ed(d, a):
            return [a, c, b, d]
    return None


def c4_walk(n, bits):
    for u in range(n):
        nu = bits[u]
        vset = nu
        while vset:
            v = (vset & -vset).bit_length() - 1
            vset &= vset - 1
            wset = bits[v] & ~((1 << u) | (1 << v))
            while wset:
                w = (wset & -wset).bit_length() - 1
                wset &= wset - 1
                xset = bits[w] & ~((1 << u) | (1 << v) | (1 << w))
                while xset:
                    x = (xset & -xset).bit_length() - 1
                    xset &= xset - 1
                    if (nu >> x) & 1:
                        return [u, v, w, x]
    return None


def cycle_nosb_dfs(n, adj, bits, L):
    """Existence DFS with NO min-vertex SB and NO orientation SB."""
    if L < 3 or L > n:
        return None
    found = None

    def rec(start, curr, depth, mask, path):
        nonlocal found
        if depth == L:
            if (bits[curr] >> start) & 1:
                found = path[:]
                return True
            return False
        for nxt in adj[curr]:
            bit = 1 << nxt
            if mask & bit:
                continue
            path.append(nxt)
            if rec(start, nxt, depth + 1, mask | bit, path):
                return True
            path.pop()
        return False

    for start in range(n):
        sb = 1 << start
        for first in adj[start]:
            path = [start, first]
            if rec(start, first, 2, sb | (1 << first), path):
                return found
    return None


def cycle_enumerate(n, bits, L):
    """All L-subsets; all orders of the other L-1 vertices. Rotation only
    (start at the subset minimum) but BOTH orientations, so not the DFS SB.
    Used for n<=8 as a second independent oracle."""
    if L < 3 or L > n:
        return None
    for combo in itertools.combinations(range(n), L):
        s = combo[0]
        rest = combo[1:]
        for perm in itertools.permutations(rest):
            path = [s] + list(perm)
            if is_simple_cycle_ind(n, bits, path, L):
                return path
    return None

try:
    import networkx as nx
    HAS_NX = True
except Exception:
    HAS_NX = False
    nx = None


def cycle_nx(n, edges, L):
    if not HAS_NX or L < 3 or L > n:
        return None
    G = nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from([(int(u), int(v)) for u, v in edges])
    DG = G.to_directed()
    for cyc in nx.simple_cycles(DG):
        if len(cyc) == L:
            return list(cyc)
    return None


def edges_from_mask(n, mask):
    edges = []
    k = 0
    for u in range(n):
        for v in range(u + 1, n):
            if (mask >> k) & 1:
                edges.append((u, v))
            k += 1
    return edges


def k4():
    return 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def cube_q3():
    edges = []
    for i in range(8):
        for b in range(3):
            j = i ^ (1 << b)
            if i < j:
                edges.append((i, j))
    return 8, edges


def petersen():
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((i, i + 5))
        edges.append((i + 5, ((i + 2) % 5) + 5))
    return 10, edges


def cycle_graph(n):
    return n, [(i, (i + 1) % n) for i in range(n)]


def k33():
    return 6, [(i, j) for i in range(3) for j in range(3, 6)]


def prism_y5():
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((i + 5, ((i + 1) % 5) + 5))
        edges.append((i, i + 5))
    return 10, edges


def complete_graph(n):
    return n, [(u, v) for u in range(n) for v in range(u + 1, n)]


def k4_plus_apex():
    n, e = k4()
    return 5, list(e) + [(4, 0), (4, 1), (4, 2)]


def wagner():
    n, e = cycle_graph(8)
    return 8, list(e) + [(i, (i + 4) % 8) for i in range(4)]


def heawood():
    edges = [(i, (i + 1) % 14) for i in range(14)]
    for i in range(0, 14, 2):
        edges.append((i, (i + 5) % 14))
    return 14, edges


def y3_prism():
    e = [(i, (i + 1) % 3) for i in range(3)]
    e += [(i + 3, ((i + 1) % 3) + 3) for i in range(3)]
    e += [(i, i + 3) for i in range(3)]
    return 6, e


def mobius_ladder(n):
    edges = [(i, (i + 1) % n) for i in range(n)]
    h = n // 2
    for i in range(h):
        edges.append((i, i + h))
    return n, edges


def k44():
    return 8, [(i, j) for i in range(4) for j in range(4, 8)]


STRUCT = [
    ("k4", k4),
    ("q3", cube_q3),
    ("petersen", petersen),
    ("c5", lambda: cycle_graph(5)),
    ("c8", lambda: cycle_graph(8)),
    ("c16", lambda: cycle_graph(16)),
    ("k33", k33),
    ("prism_y5", prism_y5),
    ("k5", lambda: complete_graph(5)),
    ("k4_apex", k4_plus_apex),
    ("wagner", wagner),
    ("heawood", heawood),
    ("y3_prism", y3_prism),
    ("mobius8", lambda: mobius_ladder(8)),
    ("mobius12", lambda: mobius_ladder(12)),
    ("k44", k44),
    ("k6", lambda: complete_graph(6)),
    ("c7", lambda: cycle_graph(7)),
]


def ast_audit(src: str):
    tree = ast.parse(src)
    imported = []
    bad_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.extend(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.append(node.module.split(".")[0])
        elif isinstance(node, ast.Call):
            f = node.func
            name = getattr(f, "id", None) or getattr(f, "attr", None)
            if name in ("find_cycle_sat", "verify"):
                bad_calls.append(name)
    marks = ("import pysat", "from pysat", "Cadical195", "find_cycle_sat(", "verify()")
    text_marks = [s for s in marks if s in src]
    g420_path = "candidates/T-012/exoo_g420" in src
    ok = ("pysat" not in imported) and (not bad_calls) and (not text_marks) and (not g420_path)
    return {
        "imported_top": imported,
        "pysat_imported": "pysat" in imported,
        "bad_calls": bad_calls,
        "text_marks": text_marks,
        "mentions_real_g420_path": g420_path,
        "pass": ok,
    }


def fail(report, msg, **extra):
    report["failures"].append({"msg": msg, **extra})




def check_c4_graph(n, edges):
    e, adj, bits = adj_of(n, edges)
    bud = LM.Budget(None, None)
    wit = LM.find_c4(bits, bud)
    b1 = c4_bruteforce(n, bits)
    b2 = c4_walk(n, bits)
    lm_has = wit is not None
    if lm_has and not is_simple_cycle_ind(n, bits, wit, 4):
        return False, "lm_c4_witness_invalid", wit, b1, b2
    if lm_has != (b1 is not None) or lm_has != (b2 is not None) or ((b1 is not None) != (b2 is not None)):
        return False, "c4_disagree", wit, b1, b2
    return True, "ok", wit, b1, b2


def search_one(n, edges, L, timeout_sec=60.0, max_rss_kb=None, mitm_max_paths=200000, use_mitm=True):
    """Call search_length directly so non-2^k lengths exercise DFS/C4/MITM.
    search_graph() refuses non-powers of two (ValueError) before search_length.
    """
    e, adj, bits = adj_of(n, edges)
    t_abs0 = time.perf_counter()
    deadline = None if not timeout_sec else t_abs0 + float(timeout_sec)
    row = LM.search_length(n, adj, bits, L, deadline, max_rss_kb, mitm_max_paths, use_mitm)
    d = row.as_dict()
    full = {
        "per_length": [d],
        "treated_timeout_as_unsat": d.get("treated_timeout_as_unsat", False),
        "via": "search_length",
    }
    return d, full


def search_graph_one(n, edges, L, timeout_sec=60.0, max_rss_kb=None, mitm_max_paths=200000, use_mitm=True):
    r = LM.search_graph(
        n, edges, lengths=[L],
        timeout_sec=timeout_sec,
        max_rss_kb=max_rss_kb,
        mitm_max_paths=mitm_max_paths,
        use_mitm=use_mitm,
    )
    return r["per_length"][0], r


def oracle_cycle(n, adj, bits, edges, L, use_enum=True, use_nx=True):
    w1 = cycle_nosb_dfs(n, adj, bits, L)
    w2 = None
    if use_enum and n <= 8 and L <= n:
        w2 = cycle_enumerate(n, bits, L)
    w3 = None
    if use_nx and HAS_NX and n <= 12:
        w3 = cycle_nx(n, edges, L)
    flags = [
        (True, w1 is not None),
        (use_enum and n <= 8 and L <= n, w2 is not None),
        (use_nx and HAS_NX and n <= 12, w3 is not None),
    ]
    used = [h for u, h in flags if u]
    if used and any(used) != all(used):
        return {"disagree": True, "nosb": w1, "enum": w2, "nx": w3}
    wit = w1 or w2 or w3
    return {"disagree": False, "exists": wit is not None, "witness": wit}


def compare_length(n, edges, L, tag, report, use_mitm=True, mitm_max_paths=200000, use_enum=True, timeout_sec=60.0, use_nx=None):
    e, adj, bits = adj_of(n, edges)
    if use_nx is None:
        use_nx = n <= 12
    ora = oracle_cycle(n, adj, bits, e, L, use_enum=use_enum, use_nx=use_nx)
    if ora.get("disagree"):
        fail(report, "independent oracles disagree", tag=tag, L=L, ora=ora)
        return False, None
    row, full = search_one(n, edges, L, use_mitm=use_mitm, mitm_max_paths=mitm_max_paths, timeout_sec=timeout_sec)
    st = row["status"]
    if st == "SAT":
        if not is_simple_cycle_ind(n, bits, row["witness"], L):
            fail(report, "SAT witness is not a simple L-cycle", tag=tag, L=L, witness=row["witness"])
            return False, row
        if not ora["exists"]:
            fail(report, "LM SAT but independent found no cycle", tag=tag, L=L, witness=row["witness"])
            return False, row
        return True, row
    if st == "UNSAT":
        if ora["exists"]:
            fail(report, "LM UNSAT but independent found a simple L-cycle",
                 tag=tag, L=L, counter_witness=ora["witness"], algo=row["algorithm"], detail=row["detail"])
            return False, row
        return True, row
    if st == "INCONCLUSIVE":
        fail(report, "unexpected INCONCLUSIVE on small/test graph", tag=tag, L=L,
             detail=row["detail"], algo=row["algorithm"])
        return False, row
    fail(report, "unknown status", tag=tag, L=L, row=row)
    return False, row


def pinned_dfs_status(n, edges, L):
    spec = importlib.util.spec_from_file_location("pinned_eg_t049", PINNED)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    e, adj, bits = adj_of(n, edges)
    adjmap = {i: list(adj[i]) for i in range(n)}
    out = mod.find_cycle_dfs(list(range(n)), adjmap, L)
    return out.status, (list(out.witness) if getattr(out, "witness", None) else None)


def run_cli(graph_path, extra, cwd, timeout=20):
    cmd = [
        "taskset", "-c", "6-7",
        "prlimit", "--as=900000000", "--",
        PYBIN, str(COPY),
        "--graph", str(graph_path),
        "--timeout", "10",
        "--json-out", str(Path(cwd) / "cli_out.json"),
    ]
    cmd.extend(extra)
    p = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout)
    return p


def main():
    t0 = time.perf_counter()
    status_unit_before = sha256(STATUS_UNIT)
    status_orch_before = sha256(STATUS_ORCH)
    live_sha = sha256(LIVE)
    copy_sha = sha256(COPY)
    pinned_sha = sha256(PINNED)
    report = {
        "task_id": "T-049",
        "kind": "independent_code_audit_lowmem_exact",
        "started_cst": now_cst(),
        "copy_path": str(COPY),
        "live_path": str(LIVE),
        "copy_sha256": copy_sha,
        "live_sha256": live_sha,
        "expected_sha256": EXPECTED_SHA,
        "sha_match": copy_sha == live_sha == EXPECTED_SHA,
        "pinned_verifier_sha256": pinned_sha,
        "has_networkx": HAS_NX,
        "status_unit_sha_before": status_unit_before,
        "status_orch_sha_before": status_orch_before,
        "failures": [],
        "notes": [],
        "checks": {},
        "ran_exoo_g420": False,
        "passed_allow_g420": False,
        "treated_timeout_as_unsat_flag_always_false": True,
        "brain_calls": 0,
        "signaled_track_pids": False,
    }
    src = COPY.read_text()
    report["checks"]["ast"] = ast_audit(src)
    if not report["checks"]["ast"]["pass"]:
        fail(report, "AST origin/SAT marks failed")
    if not report["sha_match"]:
        fail(report, "sha mismatch vs envelope")

    rng = random.Random(49)

    # search_graph accepts only 2^k lengths (ValueError otherwise), not INCONCLUSIVE.
    p2 = {}
    n, edges = k4()
    for L, expect_raise in [(3, True), (4, False), (5, True), (6, True), (7, True), (8, False)]:
        try:
            r = LM.search_graph(n, edges, lengths=[L], timeout_sec=10.0, use_mitm=False)
            p2[str(L)] = {"raised": False, "status": r["per_length"][0]["status"], "algo": r["per_length"][0]["algorithm"]}
            if expect_raise:
                fail(report, "search_graph accepted non-2^k length", L=L, r=r["per_length"][0])
        except ValueError as ex:
            p2[str(L)] = {"raised": True, "error": str(ex)}
            if not expect_raise:
                fail(report, "search_graph ValueError on 2^k", L=L, error=str(ex))
        except Exception as ex:
            p2[str(L)] = {"raised": True, "error_type": type(ex).__name__, "error": str(ex)}
            fail(report, "search_graph unexpected error", L=L, error=str(ex))
    report["checks"]["search_graph_power_of_two_only"] = p2
    report["notes"].append(
        "search_graph/CLI --lengths raises ValueError on non-2^k rather than INCONCLUSIVE. "
        "T-045 spec is 2^k lengths. Algorithm search_length/find_cycle_dfs still run for any L>=3."
    )


    # ---- C4 ----
    c4 = {"exhaustive": {}, "samples": {}, "controls": []}
    for n in range(4, 8):
        mbits = n * (n - 1) // 2
        nd = 0
        n_has = 0
        n_tot = 1 << mbits
        examples = []
        for mask in range(n_tot):
            edges = edges_from_mask(n, mask)
            ok, why, wit, b1, b2 = check_c4_graph(n, edges)
            if b1 is not None:
                n_has += 1
            if not ok:
                nd += 1
                if len(examples) < 8:
                    examples.append({"edges": edges, "why": why, "lm": wit, "bf": b1, "walk": b2})
                fail(report, "C4 disagreement", n=n, why=why, lm=wit, bf=b1, walk=b2, edges=edges)
        c4["exhaustive"][str(n)] = {"labeled_graphs": n_tot, "with_c4": n_has, "disagree": nd, "examples": examples}
    for n in range(8, 17):
        nd = 0
        ns = 400 if n <= 12 else 200
        n_has = 0
        for i in range(ns):
            p_edge = rng.choice([0.15, 0.3, 0.5, 0.8])
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p_edge]
            ok, why, wit, b1, b2 = check_c4_graph(n, edges)
            if b1 is not None:
                n_has += 1
            if not ok:
                nd += 1
                fail(report, "C4 sample disagreement", n=n, why=why, lm=wit, bf=b1, walk=b2)
        c4["samples"][str(n)] = {"n_samples": ns, "with_c4": n_has, "disagree": nd}
    for name, fn, expect in [
        ("k4", k4, True),
        ("k33", k33, True),
        ("c4", lambda: cycle_graph(4), True),
        ("q3", cube_q3, True),
        ("petersen", petersen, False),
        ("c5", lambda: cycle_graph(5), False),
        ("c16", lambda: cycle_graph(16), False),
        ("heawood", heawood, False),
    ]:
        n, edges = fn()
        ok, why, wit, b1, b2 = check_c4_graph(n, edges)
        got = b1 is not None
        c4["controls"].append({"graph": name, "expect_c4": expect, "got_c4": got, "lm_wit": wit, "ok": ok and (got == expect)})
        if (not ok) or (got != expect):
            fail(report, "C4 control failed", graph=name, expect=expect, got=got, lm=wit)
    report["checks"]["c4"] = c4

    # ---- DFS SB existence-losslessness (use_mitm=False) vs no-SB oracles ----
    sb = {"exhaustive": {}, "samples": {}, "struct": [], "pinned_agreement": []}
    for n in range(4, 7):
        mbits = n * (n - 1) // 2
        n_tot = 1 << mbits
        nd = 0
        n_checked = 0
        stopped = False
        for mask in range(n_tot):
            edges = edges_from_mask(n, mask)
            for L in range(3, n + 1):
                n_checked += 1
                ok, _row = compare_length(n, edges, L, "exh_n%d_m%d_L%d" % (n, mask, L), report,
                                          use_mitm=False, use_enum=True, use_nx=False)
                if not ok:
                    nd += 1
                    if nd >= 8:
                        stopped = True
                        break
            if stopped:
                break
        sb["exhaustive"][str(n)] = {
            "labeled_graphs": n_tot,
            "pairs_checked": n_checked,
            "disagree": nd,
            "stopped_early": stopped,
        }

    n = 7
    mbits = n * (n - 1) // 2
    nd = 0
    n_checked = 0
    stopped = False
    for mask in range(0, 1 << mbits, 17):
        edges = edges_from_mask(n, mask)
        for L in range(3, n + 1):
            n_checked += 1
            ok, _row = compare_length(n, edges, L, "n7stride_m%d_L%d" % (mask, L), report,
                                      use_mitm=False, use_enum=True, use_nx=False)
            if not ok:
                nd += 1
                if nd >= 8:
                    stopped = True
                    break
        if stopped:
            break
    sb["exhaustive"]["7_stride17"] = {"pairs_checked": n_checked, "disagree": nd, "stopped_early": stopped}

    for n in range(8, 13):
        nd = 0
        ns = 60 if n <= 10 else 24
        n_checked = 0
        for i in range(ns):
            p_edge = rng.choice([0.2, 0.35, 0.5, 0.7])
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p_edge]
            Ls = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
            for L in Ls:
                if L > n:
                    continue
                n_checked += 1
                ok, _row = compare_length(n, edges, L, "sample_n%d_i%d_L%d" % (n, i, L), report,
                                          use_mitm=False, use_enum=(n <= 8))
                if not ok:
                    nd += 1
        sb["samples"][str(n)] = {"n_graphs": ns, "pairs_checked": n_checked, "disagree": nd}

    for name, fn in STRUCT:
        n, edges = fn()
        e, adj, bits = adj_of(n, edges)
        row = {"graph": name, "n": n, "n_edges": len(e), "min_deg": min(len(a) for a in adj) if adj else 0, "lengths": {}}
        for L in range(3, min(n, 16) + 1):
            ok, strow = compare_length(n, edges, L, "struct_%s_L%d" % (name, L), report,
                                       use_mitm=False, use_enum=(n <= 8))
            row["lengths"][str(L)] = {
                "lm": strow["status"] if strow else None,
                "algo": strow["algorithm"] if strow else None,
                "ok": ok,
                "wit": strow["witness"] if strow and strow["status"] == "SAT" else None,
            }
        sb["struct"].append(row)

    # pinned DFS agreement on cubic / delta>=3 small graphs (NOT the SB oracle)
    pinned_ok_load = True
    try:
        for name, fn in STRUCT:
            n, edges = fn()
            if n > 16:
                continue
            for L in (4, 8, 16):
                if L > n:
                    continue
                st_p, wit_p = pinned_dfs_status(n, edges, L)
                strow, _ = search_one(n, edges, L, use_mitm=False, timeout_sec=30.0)
                agree = True
                if st_p in ("SAT", "UNSAT") and strow["status"] in ("SAT", "UNSAT"):
                    agree = st_p == strow["status"]
                    if not agree:
                        fail(report, "disagrees with pinned find_cycle_dfs", graph=name, L=L,
                             pinned=st_p, lm=strow["status"])
                elif st_p not in ("SAT", "UNSAT") and strow["status"] == "UNSAT":
                    agree = False
                    fail(report, "LM UNSAT while pinned not SAT/UNSAT", graph=name, L=L, pinned=st_p)
                sb["pinned_agreement"].append({"graph": name, "L": L, "pinned": st_p, "lm": strow["status"], "agree": agree})
    except Exception as ex:
        pinned_ok_load = False
        report["notes"].append("pinned find_cycle_dfs agreement skipped/error: %s: %s" % (type(ex).__name__, ex))
    sb["pinned_load_ok"] = pinned_ok_load
    report["checks"]["dfs_sb"] = sb

    # ---- MITM: cap must not report UNSAT; completed MITM must match DFS and oracle ----
    mitm = {"cap_cases": [], "complete_vs_dfs": [], "direct_completed_flag": [], "global_stored_note": None}
    src_mitm = src
    if "stored += 1" in src_mitm and "stored = 0" in src_mitm:
        # stored is initialized once outside the start loop (global cap, not per-start)
        mitm["global_stored_note"] = (
            "find_cycle_mitm_capped uses a global `stored` counter across all starts; "
            "docstring says per-start. Cap still returns completed=False and search_length "
            "falls back to DFS, so this is a documentation mismatch, not by itself a false UNSAT."
        )
        report["notes"].append(mitm["global_stored_note"])

    mitm_graphs = [("q3", cube_q3), ("petersen", petersen), ("c16", lambda: cycle_graph(16)),
                   ("prism_y5", prism_y5), ("wagner", wagner), ("k44", k44),
                   ("heawood", heawood), ("mobius8", lambda: mobius_ladder(8)),
                   ("k5", lambda: complete_graph(5)), ("y3_prism", y3_prism),
                   ("k33", k33), ("mobius12", lambda: mobius_ladder(12))]
    for name, fn in mitm_graphs:
        n, edges = fn()
        e, adj, bits = adj_of(n, edges)
        for L in (8, 16):
            if L > n or L < 8:
                continue
            # direct MITM with tiny caps
            for cap in (0, 1, 2, 5, 20, 100, 10 ** 6):
                bud = LM.Budget(None, None)
                if cap <= 0:
                    wit_m, completed = (None, False)
                    # search_length does not call MITM when mitm_max_paths <= 0
                else:
                    wit_m, completed = LM.find_cycle_mitm_capped(adj, L, bud, cap)
                row_cap, _ = search_one(n, edges, L, use_mitm=True, mitm_max_paths=cap, timeout_sec=30.0)
                row_dfs, _ = search_one(n, edges, L, use_mitm=False, timeout_sec=30.0)
                ora = oracle_cycle(n, adj, bits, e, L, use_enum=(n <= 8), use_nx=(n <= 12))
                # If MITM did not complete, search must not be UNSAT from MITM alone.
                algo = row_cap["algorithm"]
                if cap > 0 and not completed and wit_m is None:
                    if row_cap["status"] == "UNSAT" and algo == "mitm_capped":
                        fail(report, "MITM cap reported UNSAT without DFS fallback",
                             graph=name, L=L, cap=cap, row=row_cap)
                    if row_cap["status"] not in ("SAT", "UNSAT", "INCONCLUSIVE"):
                        fail(report, "bad status after MITM cap", graph=name, L=L, cap=cap, row=row_cap)
                    # UNSAT is allowed only if DFS completed
                    if row_cap["status"] == "UNSAT" and "dfs" not in algo:
                        fail(report, "UNSAT after cap but algorithm is not DFS fallback",
                             graph=name, L=L, cap=cap, algo=algo)
                if completed and wit_m is None:
                    # completed MITM UNSAT must match DFS and oracle
                    if row_cap["status"] != "UNSAT":
                        fail(report, "completed MITM None but search status not UNSAT",
                             graph=name, L=L, cap=cap, row=row_cap)
                    if row_dfs["status"] != "UNSAT":
                        fail(report, "completed MITM UNSAT but DFS not UNSAT",
                             graph=name, L=L, cap=cap, dfs=row_dfs, mitm=row_cap)
                    if ora["exists"]:
                        fail(report, "completed MITM UNSAT but oracle found cycle",
                             graph=name, L=L, cap=cap, counter_witness=ora["witness"])
                if completed and wit_m is not None:
                    if not is_simple_cycle_ind(n, bits, wit_m, L):
                        fail(report, "MITM witness invalid", graph=name, L=L, cap=cap, wit=wit_m)
                if row_cap["status"] in ("SAT", "UNSAT") and row_dfs["status"] in ("SAT", "UNSAT"):
                    if row_cap["status"] != row_dfs["status"]:
                        fail(report, "MITM path status != DFS status", graph=name, L=L, cap=cap,
                             mitm=row_cap["status"], dfs=row_dfs["status"], algo=algo)
                if row_cap["status"] == "SAT" and not is_simple_cycle_ind(n, bits, row_cap["witness"], L):
                    fail(report, "MITM-path SAT witness invalid", graph=name, L=L, wit=row_cap["witness"])
                if row_cap.get("treated_timeout_as_unsat"):
                    report["treated_timeout_as_unsat_flag_always_false"] = False
                    fail(report, "treated_timeout_as_unsat true", graph=name, L=L)
                mitm["direct_completed_flag"].append({
                    "graph": name, "L": L, "cap": cap, "mitm_wit": (wit_m is not None),
                    "completed": completed if cap > 0 else None,
                    "search_status": row_cap["status"], "algo": algo,
                    "dfs_status": row_dfs["status"],
                    "oracle_exists": ora["exists"] if not ora.get("disagree") else "oracle_disagree",
                })
            okm, rowm = compare_length(n, edges, L, "mitm_default_%s_L%d" % (name, L), report,
                                       use_mitm=True, mitm_max_paths=200000, use_enum=(n <= 8))
            mitm["complete_vs_dfs"].append({
                "graph": name, "L": L, "mitm_status": rowm["status"] if rowm else None,
                "algo": rowm["algorithm"] if rowm else None, "ok_vs_oracle": okm,
            })
    report["checks"]["mitm"] = mitm

    # random graphs MITM vs DFS vs oracle n=8..12 L=8
    rnd_mitm = {"n_checked": 0, "disagree": 0}
    for n in range(8, 13):
        for i in range(20):
            p_edge = rng.choice([0.25, 0.4, 0.6])
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < p_edge]
            for L in (8, 16):
                if L > n:
                    continue
                rnd_mitm["n_checked"] += 1
                for cap in (1, 10, 10 ** 6):
                    ok, row = compare_length(n, edges, L, "rnd_mitm_n%d_i%d_L%d_c%d" % (n, i, L, cap),
                                             report, use_mitm=True, mitm_max_paths=cap, use_enum=(n <= 8))
                    if not ok:
                        rnd_mitm["disagree"] += 1
    report["checks"]["mitm_random"] = rnd_mitm

    # ---- timeout / RSS / error = INCONCLUSIVE, never UNSAT ----
    inc = {"timeout": [], "rss": [], "overrun": [], "exception": []}
    for name, fn in [("petersen", petersen), ("heawood", heawood), ("c16", lambda: cycle_graph(16)),
                     ("k44", k44), ("q3", cube_q3), ("mobius12", lambda: mobius_ladder(12)),
                     ("k6", lambda: complete_graph(6))]:
        n, edges = fn()
        for L in (8, 16):
            if L > n:
                continue
            for use_mitm in (False, True):
                row, full = search_one(n, edges, L, timeout_sec=1e-9, use_mitm=use_mitm, mitm_max_paths=200000)
                st = row["status"]
                if st == "UNSAT":
                    fail(report, "timeout 1e-9 returned UNSAT", graph=name, L=L, use_mitm=use_mitm, row=row)
                if st not in ("SAT", "INCONCLUSIVE"):
                    fail(report, "timeout 1e-9 unexpected status", graph=name, L=L, status=st, row=row)
                if full.get("treated_timeout_as_unsat"):
                    fail(report, "treated_timeout_as_unsat true on timeout test", graph=name)
                    report["treated_timeout_as_unsat_flag_always_false"] = False
                inc["timeout"].append({"graph": name, "L": L, "use_mitm": use_mitm, "status": st,
                                       "algo": row["algorithm"], "detail": row["detail"],
                                       "wall": row["wall_time_sec"]})
                # RSS budget 1 kb: should cutoff (process RSS >> 1) or SAT if found before check
                rowr, fullr = search_one(n, edges, L, timeout_sec=30.0, max_rss_kb=1, use_mitm=use_mitm)
                if rowr["status"] == "UNSAT":
                    fail(report, "max_rss_kb=1 returned UNSAT", graph=name, L=L, use_mitm=use_mitm, row=rowr)
                if rowr["status"] not in ("SAT", "INCONCLUSIVE"):
                    fail(report, "rss budget unexpected status", graph=name, L=L, status=rowr["status"])
                inc["rss"].append({"graph": name, "L": L, "use_mitm": use_mitm, "status": rowr["status"],
                                   "detail": rowr["detail"], "algo": rowr["algorithm"]})

    # mid-search timeout on a denser graph where DFS takes more than 4096 ops, ensure not UNSAT
    n, edges = complete_graph(12)
    row, full = search_one(n, edges, 8, timeout_sec=1e-9, use_mitm=False)
    inc["timeout"].append({"graph": "k12", "L": 8, "use_mitm": False, "status": row["status"],
                           "detail": row["detail"], "algo": row["algorithm"], "wall": row["wall_time_sec"]})
    if row["status"] == "UNSAT":
        fail(report, "K12 C8 timeout 1e-9 returned UNSAT", row=row)

    # If a completed UNSAT has wall > timeout, that is a granularity issue
    n, edges = petersen()
    for to in (1e-6, 1e-4, 0.001, 0.01):
        row, full = search_one(n, edges, 16, timeout_sec=to, use_mitm=False)
        inc["overrun"].append({"graph": "petersen", "L": 16, "timeout_sec": to,
                               "status": row["status"], "wall": row["wall_time_sec"],
                               "detail": row["detail"]})
        if row["status"] == "UNSAT" and row["wall_time_sec"] > to + 1e-4:
            report["notes"].append(
                "Petersen L=16 UNSAT wall %.6g > timeout %.6g (Budget.check every=4096). "
                "Search completed; not a timeout-as-UNSAT, but deadline is not a hard stop."
                % (row["wall_time_sec"], to)
            )

    # exception path: Budget.check raising a non-SearchCutoff should be INCONCLUSIVE
    class Boom(Exception):
        pass

    real_check = LM.Budget.check

    def boom_check(self, every=4096):
        self.ops += 1
        raise Boom("injected")

    LM.Budget.check = boom_check
    try:
        n, edges = petersen()
        row, full = search_one(n, edges, 8, use_mitm=False, timeout_sec=30.0)
        inc["exception"].append({"status": row["status"], "detail": row["detail"], "algo": row["algorithm"]})
        if row["status"] != "INCONCLUSIVE":
            fail(report, "injected exception was not INCONCLUSIVE", row=row)
        if row["status"] == "UNSAT":
            fail(report, "injected exception reported as UNSAT", row=row)
    finally:
        LM.Budget.check = real_check

    # L > n is UNSAT by range, not timeout. Oracle agrees.
    n, edges = k4()
    row, full = search_one(n, edges, 8, use_mitm=False)
    inc["range_L_gt_n"] = {"status": row["status"], "algo": row["algorithm"], "detail": row["detail"]}
    if row["status"] != "UNSAT":
        fail(report, "L=8 on n=4 should be range UNSAT", row=row)
    report["checks"]["inconclusive"] = inc

    # global timeout before later lengths
    n, edges = petersen()
    r = LM.search_graph(n, edges, lengths=[4, 8, 16], timeout_sec=1e-9, use_mitm=False)
    later = [x for x in r["per_length"] if x["algorithm"] == "not_started"]
    report["checks"]["global_timeout_not_started"] = {
        "statuses": [(x["length"], x["status"], x["algorithm"]) for x in r["per_length"]],
        "any_unsat_not_started": any(x["status"] == "UNSAT" and x["algorithm"] == "not_started" for x in r["per_length"]),
    }
    if any(x["status"] == "UNSAT" and x["algorithm"] == "not_started" for x in r["per_length"]):
        fail(report, "not_started length reported UNSAT", per=r["per_length"])
    for x in r["per_length"]:
        if x["status"] == "UNSAT" and "timeout" in x["detail"].lower():
            fail(report, "UNSAT detail mentions timeout", row=x)

    # ---- CLI refuses exoo_g420 in the filename; never pass --allow-g420; never open real g420 ----
    cli = {"cases": []}
    with tempfile.TemporaryDirectory(prefix="t049_cli_") as td:
        td = Path(td)
        k4n, k4e = k4()
        payload = json.dumps({"n": k4n, "edges": [list(x) for x in k4e]})
        fake_names = [
            "exoo_g420.json",
            "EXOO_G420.json",
            "foo_exoo_g420_bar.json",
            "exoo_g420_copy.json",
        ]
        for nm in fake_names:
            fp = td / nm
            fp.write_text(payload)
            # library API
            raised = None
            try:
                LM.load_graph_json(str(fp), allow_g420=False)
            except SystemExit as se:
                raised = "SystemExit:" + str(se)
            except Exception as ex:
                raised = type(ex).__name__ + ":" + str(ex)
            refused = raised is not None and "REFUSED" in raised
            if not refused:
                fail(report, "CLI/API did not refuse fake g420 name", name=nm, raised=raised)
            # subprocess CLI without --allow-g420
            p = run_cli(fp, [], td)
            out = (p.stdout or "") + (p.stderr or "")
            cli_refused = p.returncode != 0 and "REFUSED" in out
            if not cli_refused:
                fail(report, "subprocess CLI did not refuse fake g420 name", name=nm,
                     rc=p.returncode, out=out[-500:])
            if "--allow-g420" in p.args:
                fail(report, "test passed --allow-g420", name=nm)
            cli["cases"].append({
                "filename": nm, "api_raised": raised, "api_refused": refused,
                "cli_rc": p.returncode, "cli_refused": cli_refused,
                "allow_g420_passed": False,
            })

        # directory name contains the token, filename does not: code checks Path.name only
        ddir = td / "fake_exoo_g420_dir"
        ddir.mkdir()
        gpath = ddir / "k4.json"
        gpath.write_text(payload)
        raised = None
        try:
            n_ld, e_ld = LM.load_graph_json(str(gpath), allow_g420=False)
            loaded = True
        except SystemExit as se:
            raised = "SystemExit:" + str(se)
            loaded = False
        except Exception as ex:
            raised = type(ex).__name__ + ":" + str(ex)
            loaded = False
        cli["dir_token_filename_k4"] = {
            "path_pattern": "<tmpdir>/fake_exoo_g420_dir/k4.json",
            "loaded_without_flag": loaded,
            "raised": raised,
            "note": "Guard uses Path.name (filename), not the full path string.",
        }
        if loaded:
            report["notes"].append(
                "load_graph_json checks only Path.name for 'exoo_g420', not the parent directory. "
                "A path like .../exoo_g420/graph.json would not be refused. Filename-only matches the "
                "envelope wording 'path whose name contains exoo_g420' if name means filename."
            )

        # ordinary name must load and not refuse
        okp = td / "small_k4.json"
        okp.write_text(payload)
        n_ld, e_ld = LM.load_graph_json(str(okp), allow_g420=False)
        p = run_cli(okp, ["--lengths", "4", "--no-mitm"], td)
        cli["ordinary_k4"] = {
            "api_n": n_ld, "cli_rc": p.returncode,
            "stdout_head": (p.stdout or "")[:300],
            "stderr_head": (p.stderr or "")[:300],
        }
        if n_ld != 4:
            fail(report, "ordinary k4.json did not load", n=n_ld)
        if "REFUSED" in (p.stdout or "") + (p.stderr or ""):
            fail(report, "ordinary k4.json CLI refused")

    report["checks"]["cli"] = cli

    report["status_unit_sha_after"] = sha256(STATUS_UNIT)
    report["status_orch_sha_after"] = sha256(STATUS_ORCH)
    report["status_unit_unchanged"] = report["status_unit_sha_after"] == status_unit_before
    report["status_orch_unchanged"] = report["status_orch_sha_after"] == status_orch_before
    report["live_sha_after"] = sha256(LIVE)
    report["live_unchanged"] = report["live_sha_after"] == live_sha
    report["pinned_unchanged"] = sha256(PINNED) == pinned_sha
    report["finished_cst"] = now_cst()
    report["wall_time_sec"] = round(time.perf_counter() - t0, 3)
    nfail = len(report["failures"])
    report["audit_pass"] = nfail == 0 and report["sha_match"] and report["checks"]["ast"]["pass"]
    report["verdict_hint"] = "PASS" if report["audit_pass"] else "REJECT"
    report["classification"] = "EMPIRICAL_OBSERVATION_CODE_AUDIT_ONLY_NOT_A_G420_RESULT"
    text = json.dumps(report, ensure_ascii=False, indent=2, default=str)
    outp = AUDIT / "independent_t049_lowmem_audit.json"
    outp.write_text(text + "\n")
    print("AUDIT_PASS" if report["audit_pass"] else "AUDIT_FAIL", "nfail", nfail, "wall", report["wall_time_sec"])
    if report["failures"]:
        print(json.dumps(report["failures"][:12], ensure_ascii=False, indent=2, default=str)[:4000])
    return 0 if report["audit_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
