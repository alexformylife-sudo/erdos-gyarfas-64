#!/usr/bin/env python3
"""T-049 addendum: small-n agreement with pinned find_cycle_dfs (no SAT).
Not the SB existence oracle. Loads T-049_audit copy of lowmem_exact and the
pinned verifier via sys.modules so dataclasses work. Does not edit either file.
Does not open g420. Does not pass --allow-g420. Does not write status/*.json.
"""
from __future__ import annotations
import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path("/workspace/erdos64_workspace")
COPY = ROOT / "runs/g420_lowmem_exact/T-049_audit/lowmem_exact.py"
PINNED = ROOT / "verifiers/independent_eg_verifier.py"
AUDIT = ROOT / "runs/g420_lowmem_exact/T-049_audit"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


LM = load(COPY, "lowmem_exact_t049_agree")
PV = load(PINNED, "pinned_eg_t049_agree")

sys.path.insert(0, str(Path(__file__).resolve().parent))
# reuse graph constructors from the auditor module without running main
import importlib.util as iu
spec = iu.spec_from_file_location("t049_audit_mod", Path(__file__).resolve().parent / "independent_t049_lowmem_audit.py")
# Do not exec the auditor (it would rerun main-less import which loads LM and would run nothing harmful except load).
# Importing the auditor runs load_lm at import and defines graphs. Avoid rerunning 189s: import is OK, main is not.
am = iu.module_from_spec(spec)
sys.modules["t049_audit_mod"] = am
spec.loader.exec_module(am)


def pinned_status(n, edges, L):
    e, adj, bits = am.adj_of(n, edges)
    adjmap = {i: list(adj[i]) for i in range(n)}
    out = PV.find_cycle_dfs(list(range(n)), adjmap, L)
    return out.status, (list(out.witness) if out.witness else None)


def main():
    t0 = time.perf_counter()
    rows = []
    fails = []
    graphs = list(am.STRUCT)
    # a few extra cubic / delta>=3
    extra = []
    rng_edges = []
    import random
    rng = random.Random(49)
    for n in (8, 10, 12, 14, 16):
        for i in range(4):
            edges = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < 0.35]
            extra.append(("rand_n%d_i%d" % (n, i), n, edges))
    for name, fn in graphs:
        n, edges = fn()
        for L in (4, 8, 16):
            if L > n:
                continue
            st_p, wit_p = pinned_status(n, edges, L)
            row, full = am.search_one(n, edges, L, use_mitm=True, timeout_sec=30.0)
            rowd, _ = am.search_one(n, edges, L, use_mitm=False, timeout_sec=30.0)
            agree = None
            if st_p in ("SAT", "UNSAT"):
                agree = (row["status"] == st_p) and (rowd["status"] == st_p)
                if row["status"] == "SAT":
                    e, adj, bits = am.adj_of(n, edges)
                    if not am.is_simple_cycle_ind(n, bits, row["witness"], L):
                        agree = False
                        fails.append({"graph": name, "L": L, "why": "lm wit invalid", "wit": row["witness"]})
                if wit_p is not None:
                    e, adj, bits = am.adj_of(n, edges)
                    if not am.is_simple_cycle_ind(n, bits, wit_p, L):
                        fails.append({"graph": name, "L": L, "why": "pinned wit invalid", "wit": wit_p})
            else:
                agree = row["status"] != "UNSAT"
            if agree is False:
                fails.append({"graph": name, "L": L, "pinned": st_p, "lm_mitm": row["status"], "lm_dfs": rowd["status"]})
            rows.append({"graph": name, "n": n, "L": L, "pinned": st_p, "lm_mitm": row["status"],
                         "lm_dfs": rowd["status"], "lm_algo": row["algorithm"], "agree": agree})
    for name, n, edges in extra:
        for L in (4, 8, 16):
            if L > n:
                continue
            st_p, wit_p = pinned_status(n, edges, L)
            row, _ = am.search_one(n, edges, L, use_mitm=True, timeout_sec=30.0)
            rowd, _ = am.search_one(n, edges, L, use_mitm=False, timeout_sec=30.0)
            if st_p in ("SAT", "UNSAT"):
                agree = row["status"] == st_p == rowd["status"]
            else:
                agree = row["status"] != "UNSAT"
            if not agree:
                fails.append({"graph": name, "L": L, "pinned": st_p, "lm_mitm": row["status"], "lm_dfs": rowd["status"]})
            rows.append({"graph": name, "n": n, "L": L, "pinned": st_p, "lm_mitm": row["status"],
                         "lm_dfs": rowd["status"], "agree": agree})
    out = {
        "task_id": "T-049",
        "kind": "pinned_find_cycle_dfs_agreement_addendum",
        "note": "Pinned DFS uses the same min-vertex+orientation SB. Agreement is extra, not the existence oracle. Independent no-SB oracle is in independent_t049_lowmem_audit.json. Not a g420 result.",
        "copy_sha256": am.sha256(COPY),
        "pinned_sha256": am.sha256(PINNED),
        "n_rows": len(rows),
        "n_fail": len(fails),
        "fails": fails,
        "rows": rows,
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "ran_exoo_g420": False,
        "passed_allow_g420": False,
    }
    p = AUDIT / "independent_t049_pinned_agree.json"
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("PINNED_AGREE", "PASS" if not fails else "FAIL", "nrows", len(rows), "nfail", len(fails))
    if fails:
        print(json.dumps(fails[:10], indent=2))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
