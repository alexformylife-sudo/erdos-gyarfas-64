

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


def compare_length(n, edges, L, tag, report, use_mitm=True, mitm_max_paths=200000, use_enum=True, timeout_sec=60.0):
    e, adj, bits = adj_of(n, edges)
    ora = oracle_cycle(n, adj, bits, e, L, use_enum=use_enum, use_nx=(n <= 12))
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
