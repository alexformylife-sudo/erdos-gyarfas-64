#!/usr/bin/env python3
"""T-044 independent code test of Track 2 C4 cut + sb_pin_maxdeg_n0.

Does NOT import code/, gold_accept, cubic_bipartite_cegar, or the live script
as a module. Loads ONLY class GeneralDelta3Encoding from a SHA-256-verified
copy under T-044_audit. Independent oracles: 4-vertex C4 walk, degree counts,
graph6 parse, Cadical195 on isolated CardEnc clauses.

Incomplete n is INCONCLUSIVE. Nothing here is a bound or an n=16 proof.
Never signals PID 241098. Never writes live work/_gold files.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical195

ROOT = Path("/workspace/erdos64_workspace")
LIVE = ROOT / "runs/track_2_targeted_search/work/general_n16_cegar.py"
SCRATCH = ROOT / "runs/track_2_targeted_search/work/T-044_audit"
COPY = SCRATCH / "general_n16_cegar.py"
GENG = SCRATCH / "nauty27r4" / "geng"
ENVELOPE_SHA = "37140090028b830a173c65d68b6a6967a4a897b517bc264674733f82b1cf3e94"
LIVE_PID = 241098
PY = ROOT / "venv" / "bin" / "python"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_encoding_class(path: Path):
    text = path.read_text(encoding="utf-8")
    if "sys.path.insert" in text[text.index("class GeneralDelta3Encoding") : text.index("\ndef run_cegar(")]:
        raise RuntimeError("class body touches sys.path; refusing")
    start = text.index("class GeneralDelta3Encoding:")
    end = text.index("\ndef run_cegar(")
    ns: dict = {}
    exec(
        "from pysat.card import CardEnc, EncType\n"
        "from pysat.formula import CNF, IDPool\n" + text[start:end],
        ns,
        ns,
    )
    return ns["GeneralDelta3Encoding"]


def parse_graph6(s: str) -> list[set[int]]:
    s = s.strip()
    if s.startswith(">>graph6<<"):
        s = s[10:]
    data = [ord(c) - 63 for c in s]
    if data[0] <= 62:
        n, i0 = data[0], 1
    else:
        raise NotImplementedError("n>62 graph6")
    adj = [set() for _ in range(n)]
    bits = []
    for d in data[i0:]:
        for k in range(5, -1, -1):
            bits.append((d >> k) & 1)
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                adj[i].add(j)
                adj[j].add(i)
            idx += 1
    return adj


def degrees(adj):
    return [len(adj[v]) for v in range(len(adj))]


def has_c4_independent(adj) -> bool:
    """Independent simple-C4 oracle: among every 4 vertices, any cyclic order
    whose four consecutive pairs are edges. Not the encoder's common-neighbor loop.
    """
    n = len(adj)
    am = [[False] * n for _ in range(n)]
    for u in range(n):
        for v in adj[u]:
            am[u][v] = True
    for a, b, c, d in itertools.combinations(range(n), 4):
        for p in ((a, b, c, d), (a, b, d, c), (a, c, b, d)):
            if am[p[0]][p[1]] and am[p[1]][p[2]] and am[p[2]][p[3]] and am[p[3]][p[0]]:
                return True
    return False


def has_c4_walk(adj) -> bool:
    n = len(adj)
    for a in range(n):
        for b in adj[a]:
            for c in adj[b]:
                if c == a:
                    continue
                for d in adj[c]:
                    if d == a or d == b:
                        continue
                    if a in adj[d]:
                        return True
    return False


def edges_of(adj):
    n = len(adj)
    return {(i, j) for i in range(n) for j in adj[i] if i < j}


def edge_assignment(enc, adj):
    """Map edge var -> True/False according to adj. Returns dict lit->bool for |lit|."""
    n = enc.n
    val = {}
    for i, j in enc._pairs:
        lit = enc.ev(i, j)
        val[lit] = j in adj[i]
    return val


def clauses_violated(clauses, val_pos) -> bool:
    """True if some clause on edge lits only is falsified. Aux ignored / must not appear."""
    for cl in clauses:
        sat = False
        for lit in cl:
            a = abs(lit)
            if a not in val_pos:
                sat = True  # aux or unknown: treat as possibly true (not a pure edge clause)
                break
            bit = val_pos[a]
            if (lit > 0 and bit) or (lit < 0 and not bit):
                sat = True
                break
        if not sat:
            return True
    return False


def sat_with_edge_units(clauses, val_pos, timeout_note=""):
    """SAT of clauses with edge lits fixed. Aux free. Returns True/False/None."""
    cnf = [list(c) for c in clauses]
    for lit, bit in val_pos.items():
        cnf.append([lit if bit else -lit])
    with Cadical195(bootstrap_with=cnf) as s:
        r = s.solve()
    return r


def indep_c4_clause_set(n, ev):
    out = set()
    for a, b, c, d in itertools.permutations(range(n), 4):
        if a < c and b < d:
            # cycle a-b-c-d-a  AND the "two common neighbors" form a-b,a-d,c-b,c-d
            pass
    # Every simple C4 = 4-cycle on distinct verts; forbid those four edges.
    for quad in itertools.permutations(range(n), 4):
        a, b, c, d = quad
        lits = tuple(sorted((-ev(a, b), -ev(b, c), -ev(c, d), -ev(d, a))))
        out.add(lits)
    return out


def encoder_c4_clauses(GDE, n):
    base = GDE(n, forbid_c4=False, sb_pin_maxdeg_n0=False)
    c4 = GDE(n, forbid_c4=True, sb_pin_maxdeg_n0=False)
    # Edge var ids must match.
    if any(base.ev(i, j) != c4.ev(i, j) for i, j in base._pairs):
        raise RuntimeError("edge id mismatch base vs c4")
    bset = set(tuple(c) for c in base.cnf.clauses)
    extra = [c for c in c4.cnf.clauses if tuple(c) not in bset]
    return c4, extra, base


def encoder_sb_parts(GDE, n):
    base = GDE(n, forbid_c4=False, sb_pin_maxdeg_n0=False)
    sb = GDE(n, forbid_c4=False, sb_pin_maxdeg_n0=True)
    if any(base.ev(i, j) != sb.ev(i, j) for i, j in base._pairs):
        raise RuntimeError("edge id mismatch base vs sb")
    bset = set(tuple(c) for c in base.cnf.clauses)
    extra = [c for c in sb.cnf.clauses if tuple(c) not in bset]
    forced = []
    impl = []
    card = []
    edge_ids = {sb.ev(i, j) for i, j in sb._pairs}
    for c in extra:
        abses = [abs(x) for x in c]
        if all(a in edge_ids for a in abses):
            if len(c) == 1:
                forced.append(c)
            elif len(c) == 2:
                impl.append(c)
            else:
                card.append(c)  # unexpected pure-edge
        else:
            card.append(c)
    return sb, base, extra, forced, impl, card


def adj_from_mask(n, mask, pairs):
    adj = [set() for _ in range(n)]
    for k, (i, j) in enumerate(pairs):
        if (mask >> k) & 1:
            adj[i].add(j)
            adj[j].add(i)
    return adj


def sb_holds_combinatorial(adj) -> bool:
    n = len(adj)
    if not ({1, 2, 3} <= adj[0]):
        return False
    # x0,i -> x0,i-1 for i=4..n-1  <=> N(0) is an initial segment of {1..n-1}
    nb = [i in adj[0] for i in range(1, n)]
    seen_false = False
    for b in nb:
        if not b:
            seen_false = True
        elif seen_false:
            return False
    d0 = len(adj[0])
    return all(len(adj[v]) <= d0 for v in range(1, n))


def find_sb_labeling(adj):
    """Search for a permutation of vertices that makes combinatorial SB hold.
    Constructive first: each max-degree vertex as 0, neighbors as 1..d.
    If that fails, try all permutations (feasible for n<=10).
    """
    n = len(adj)
    degs = degrees(adj)
    delta = min(degs)
    if delta < 3:
        return None, "not_delta3"
    dmax = max(degs)
    maxverts = [v for v in range(n) if degs[v] == dmax]

    def relabel(perm):
        inv = [0] * n
        for i, v in enumerate(perm):
            inv[v] = i
        nadj = [set() for _ in range(n)]
        for v in range(n):
            for u in adj[v]:
                nadj[inv[v]].add(inv[u])
        return nadj

    for z in maxverts:
        nbrs = sorted(adj[z])
        rest = [v for v in range(n) if v != z and v not in adj[z]]
        for nbr_perm in itertools.permutations(nbrs):
            # N(0) must be 1..d; any order of neighbors in 1..d, rest in d+1..
            if dmax < 3:
                break
            for rest_perm in itertools.permutations(rest):
                perm = (z,) + nbr_perm + rest_perm
                nadj = relabel(perm)
                if sb_holds_combinatorial(nadj):
                    return perm, nadj
                # only need rest order for... actually rest order does not affect SB
                # combinatorial SB only cares about N(0) being 1..d and deg. One rest order enough.
                break
            # one neighbor order is enough combinatorially too if any works;
            # still try all neighbor orders in case of something weird
        # constructive specific: neighbors in increasing original label order already tried as sorted
    # full permutation search
    for perm in itertools.permutations(range(n)):
        nadj = relabel(perm)
        if sb_holds_combinatorial(nadj):
            return perm, nadj
    return None, None


def run_geng(args, out_path: Path | None = None):
    cmd = [str(GENG), "-q", *args]
    if out_path is not None:
        with out_path.open("w", encoding="utf-8") as f:
            r = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, text=True, check=True)
        return out_path, r.stderr
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    return r.stdout.splitlines(), r.stderr


def pid_info(pid: int):
    p = Path(f"/proc/{pid}")
    if not p.exists():
        return {"alive": False, "pid": pid}
    cmd = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
    cmd = [c.decode() for c in cmd if c]
    return {
        "alive": True,
        "pid": pid,
        "cmdline": cmd,
        "points_at_live": any(str(LIVE) == c for c in cmd),
        "status_state": next(
            (ln.split(":")[1].strip() for ln in Path(f"/proc/{pid}/status").read_text().splitlines() if ln.startswith("State:")),
            None,
        ),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-json", type=Path, required=True)
    ap.add_argument("--max-labeled-n", type=int, default=7)
    ap.add_argument("--max-card-labeled-n", type=int, default=6)
    ap.add_argument("--sample-per-n", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=20261129)
    args = ap.parse_args()
    t0 = time.perf_counter()
    rng = random.Random(args.seed)
    report: dict = {
        "task": "T-044",
        "started_cst": time.strftime("%Y-%m-%d %H:%M:%S"),
        "live_script": str(LIVE),
        "copy_script": str(COPY),
        "checks": {},
        "gaps": [],
        "notes": [],
        "signals_sent": False,
        "live_modified": False,
        "imported_code_dir": False,
        "n16_cegar_started": False,
        "cores_claimed": "taskset 6-7, prlimit AS 900MB (invoker)",
    }

    live_sha = sha256(LIVE)
    copy_sha = sha256(COPY)
    report["live_sha256"] = live_sha
    report["copy_sha256"] = copy_sha
    report["envelope_sha256"] = ENVELOPE_SHA
    report["live_sha_match_envelope"] = live_sha == ENVELOPE_SHA
    report["copy_sha_match_live"] = copy_sha == live_sha
    report["pid_241098"] = pid_info(LIVE_PID)
    if live_sha != ENVELOPE_SHA or copy_sha != live_sha:
        report["gaps"].append("LIVE_OR_COPY_SHA_MISMATCH")
        report["verdict"] = "REJECT"
        args.out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
        print("SHA mismatch; stopping")
        return 2

    GDE = load_encoding_class(COPY)
    pairs = lambda n: [(i, j) for i in range(n) for j in range(i + 1, n)]

    # ----- (1) C4 cut iff simple C4 -----
    c4_results = {}
    for n in range(4, 17):
        enc, extra, base = encoder_c4_clauses(GDE, n)
        ev = enc.ev
        extra_set = set(tuple(sorted(c)) for c in extra)
        indep_set = indep_c4_clause_set(n, ev)
        # Encoder may emit each C4 twice (two opposite pairs). Compare as sets.
        set_eq = extra_set == indep_set
        all_len4 = all(len(c) == 4 and all(x < 0 for x in c) for c in extra)
        edge_only = True
        eids = {ev(i, j) for i, j in enc._pairs}
        for c in extra:
            if any(abs(x) not in eids for x in c):
                edge_only = False
        rec = {
            "n": n,
            "n_c4_clauses_raw": len(extra),
            "n_c4_clauses_set": len(extra_set),
            "n_independent_c4_edge_quads": len(indep_set),
            "clause_set_equals_all_simple_c4_edge_quads": set_eq,
            "all_clauses_4_negative_edge_lits": all_len4 and edge_only,
        }
        # Exhaustive labeled evaluation where feasible
        n_pairs = n * (n - 1) // 2
        exhaustive = n <= args.max_labeled_n and n_pairs <= 21  # 2^21 = 2M
        n_graphs = 0
        n_c4 = 0
        n_disagree = 0
        n_oracle_disagree = 0
        examples = []
        if exhaustive:
            ps = pairs(n)
            for mask in range(1 << n_pairs):
                adj = adj_from_mask(n, mask, ps)
                n_graphs += 1
                ind = has_c4_independent(adj)
                walk = has_c4_walk(adj)
                if ind != walk:
                    n_oracle_disagree += 1
                val = edge_assignment(enc, adj)
                viol = clauses_violated(extra, val)
                if ind:
                    n_c4 += 1
                if viol != ind:
                    n_disagree += 1
                    if len(examples) < 5:
                        examples.append({"mask": mask, "edges": sorted(edges_of(adj)), "has_c4": ind, "cut_violated": viol})
        else:
            ps = pairs(n)
            n_rand = args.sample_per_n
            # Force some known C4 and C4-free positives
            forced_adjs = []
            # C4 on 0-1-2-3-0 plus optional extra edges
            a = [set() for _ in range(n)]
            for u, v in ((0, 1), (1, 2), (2, 3), (3, 0)):
                a[u].add(v); a[v].add(u)
            forced_adjs.append(a)
            # empty, star-like, complete
            forced_adjs.append([set() for _ in range(n)])
            k4 = [set() for _ in range(n)]
            for i, j in pairs(min(n, 4)):
                k4[i].add(j); k4[j].add(i)
            forced_adjs.append(k4)
            for adj in forced_adjs:
                n_graphs += 1
                ind = has_c4_independent(adj)
                walk = has_c4_walk(adj)
                if ind != walk:
                    n_oracle_disagree += 1
                val = edge_assignment(enc, adj)
                viol = clauses_violated(extra, val)
                if ind:
                    n_c4 += 1
                if viol != ind:
                    n_disagree += 1
                    examples.append({"edges": sorted(map(list, edges_of(adj))), "has_c4": ind, "cut_violated": viol})
            for _ in range(n_rand):
                mask = rng.getrandbits(n_pairs)
                adj = adj_from_mask(n, mask, ps)
                n_graphs += 1
                ind = has_c4_independent(adj)
                walk = has_c4_walk(adj)
                if ind != walk:
                    n_oracle_disagree += 1
                val = edge_assignment(enc, adj)
                viol = clauses_violated(extra, val)
                if ind:
                    n_c4 += 1
                if viol != ind:
                    n_disagree += 1
                    if len(examples) < 5:
                        examples.append({"mask": mask, "has_c4": ind, "cut_violated": viol})
        rec["evaluation"] = {
            "mode": "EXHAUSTIVE_LABELED" if exhaustive else "SAMPLE_PLUS_STRUCTURE",
            "n_graphs": n_graphs,
            "n_has_c4": n_c4,
            "n_cut_vs_c4_disagree": n_disagree,
            "n_two_oracles_disagree": n_oracle_disagree,
            "examples_disagree": examples,
        }
        rec["pass"] = bool(set_eq and all_len4 and edge_only and n_disagree == 0 and n_oracle_disagree == 0)
        if not exhaustive:
            rec["pass_scope"] = "clause-set identity for this n is complete; labeled evaluation is sampled, not exhaustive"
        c4_results[str(n)] = rec

    report["checks"]["c4_cut_iff"] = c4_results

    # ----- (2) CardEnc deg(0) >= deg(v) -----
    card_results = {}
    for n in range(4, 17):
        sb, base, extra, forced, impl, card = encoder_sb_parts(GDE, n)
        ev = sb.ev
        expect_forced = [{ev(0, j)} if isinstance(ev(0, j), int) else None for j in (1, 2, 3)]
        forced_ok = [c == [sb.ev(0, j)] for j, c in zip((1, 2, 3), sorted(forced, key=lambda c: abs(c[0])))] if len(forced) == 3 else False
        # Reconstruct forced exactly
        forced_set = set(tuple(c) for c in forced)
        expect_f = {(sb.ev(0, j),) for j in (1, 2, 3)}
        # actually unit clauses are lists of one positive lit
        expect_f = {tuple([sb.ev(0, j)]) for j in (1, 2, 3)}
        sset = set(tuple(c) for c in sb.cnf.clauses)
        bset = set(tuple(c) for c in base.cnf.clauses)
        forced_in_sb = all(tuple([sb.ev(0, j)]) in sset for j in (1, 2, 3))
        forced_in_base = all(tuple([sb.ev(0, j)]) in bset for j in (1, 2, 3))
        forced_match = forced_in_sb  # n=4: units already in δ≥3 base (K4), so they are not "extra"
        expect_impl = {tuple([-sb.ev(0, i), sb.ev(0, i - 1)]) for i in range(4, n)}
        impl_match = set(tuple(c) for c in impl) == expect_impl

        d0 = [sb.ev(0, u) for u in range(1, n)]
        # Independent CardEnc rebuild per v, and algebraic identity
        algebra_ok = True
        indep_card_clauses_match = True
        card_notes = []
        # The script uses ONE CardEnc.atleast(d0 + ~deg(v), n-1) per v=1..n-1 on shared vpool
        for v in range(1, n):
            dv = [sb.ev(v, u) for u in range(n) if u != v]
            lits = d0 + [-lit for lit in dv]
            # Complementary pair e(0,v) and ~e(0,v) both present
            if sb.ev(0, v) not in d0 or -sb.ev(0, v) not in [-lit for lit in dv]:
                algebra_ok = False
                card_notes.append(f"missing complementary pair for v={v}")
            # sum = deg(0) + (n-1-deg(v)) ; >= n-1 iff deg(0)>=deg(v)
            # always contributes 1 from the complementary pair

        rec = {
            "n": n,
            "n_forced_unit_clauses": len(forced),
            "forced_0_1_0_2_0_3_match": forced_match,
            "forced_units_in_sb_cnf": forced_in_sb,
            "forced_units_already_in_delta3_base": forced_in_base,
            "n_implication_clauses": len(impl),
            "implication_chain_match": impl_match,
            "n_card_or_aux_clauses": len(card),
            "complementary_pair_present": algebra_ok,
            "forced_clauses": forced,
            "impl_clauses_ok": impl_match,
        }

        # Isolated CardEnc: rebuild independently AND use encoder card clauses
        # Test: edge assignment satisfies encoder card (aux SAT) iff deg(0)>=deg(v) all v
        # For SB pin, forced edges also required for "sb_pin" as a whole; test CardEnc separately
        # and the full SB combinatorially.
        n_pairs = n * (n - 1) // 2
        exhaustive = n <= args.max_card_labeled_n and n_pairs <= 15
        n_graphs = 0
        n_disagree_card = 0
        n_disagree_indep_cardenc = 0
        n_sat_both = 0
        n_unsat_both = 0
        examples = []
        # Independent CardEnc on a FRESH vpool, same lit pattern, compared via SAT
        def indep_card_cnf(enc_like):
            vp = IDPool()
            # Remap: we just use the same integer ids as enc by starting pool above max
            # Safer: build on named vars then we SAT with assumptions on edge names.
            pass

        ps = pairs(n)
        edge_ids = {sb.ev(i, j): (i, j) for i, j in ps}

        def test_one(adj):
            nonlocal n_graphs, n_disagree_card, n_disagree_indep_cardenc, n_sat_both, n_unsat_both
            n_graphs += 1
            degs = degrees(adj)
            want = all(degs[0] >= degs[v] for v in range(1, n))
            val = edge_assignment(sb, adj)
            got = sat_with_edge_units(card, val)
            if got is None:
                report.setdefault("card_timeouts", []).append({"n": n, "edges": sorted(map(list, edges_of(adj)))})
                return
            if got and want:
                n_sat_both += 1
            elif (not got) and (not want):
                n_unsat_both += 1
            else:
                n_disagree_card += 1
                if len(examples) < 8:
                    examples.append({"edges": sorted(map(list, edges_of(adj))), "degs": degs, "want_deg0_ge": want, "cardenc_sat": got})
            # Independent CardEnc.atleast on FRESH pool, mapped lits
            vp = IDPool()
            cnf_i = []
            def ml(i, j):
                if i > j:
                    i, j = j, i
                return vp.id(("e", i, j))
            d0i = [ml(0, u) for u in range(1, n)]
            for v in range(1, n):
                dvi = [ml(v, u) for u in range(n) if u != v]
                cnf_i.extend(CardEnc.atleast(d0i + [-x for x in dvi], bound=n - 1, vpool=vp, encoding=EncType.kmtotalizer).clauses)
            val_i = {ml(i, j): (j in adj[i]) for i, j in ps}
            got_i = sat_with_edge_units(cnf_i, val_i)
            if got_i is not None and got_i != want:
                n_disagree_indep_cardenc += 1

        if exhaustive:
            for mask in range(1 << n_pairs):
                test_one(adj_from_mask(n, mask, ps))
        else:
            # structured controls
            def make():
                return [set() for _ in range(n)]
            # deg(0) small, deg(1) large: should fail
            a = make()
            for u in range(2, n):
                a[1].add(u); a[u].add(1)
            test_one(a)
            # maxdeg at 0, N(0)={1,2,3}, others deg 3 via a cycle plus spokes? may or may not
            a = make()
            for j in range(1, n):
                a[0].add(j); a[j].add(0)
            test_one(a)
            # regular of degree 3 if n even or cubic exists
            a = make()
            for i in range(n):
                for off in (1, 2, 3):
                    j = (i + off) % n
                    if i != j:
                        a[i].add(j); a[j].add(i)
            test_one(a)
            for _ in range(args.sample_per_n):
                test_one(adj_from_mask(n, rng.getrandbits(n_pairs), ps))

        rec["evaluation"] = {
            "mode": "EXHAUSTIVE_LABELED" if exhaustive else "SAMPLE_PLUS_STRUCTURE",
            "n_graphs": n_graphs,
            "n_cardenc_sat_and_deg_ok": n_sat_both,
            "n_cardenc_unsat_and_deg_fail": n_unsat_both,
            "n_encoder_card_vs_deg_disagree": n_disagree_card,
            "n_fresh_cardenc_vs_deg_disagree": n_disagree_indep_cardenc,
            "examples_disagree": examples,
        }
        rec["pass"] = bool(
            forced_match and impl_match and algebra_ok and n_disagree_card == 0 and n_disagree_indep_cardenc == 0 and n_graphs > 0
        )
        if not exhaustive:
            rec["pass_scope"] = "forced/impl clause identity complete; CardEnc SAT vs deg sampled, not exhaustive labeled"
        card_results[str(n)] = rec

    report["checks"]["cardenc_deg_equiv"] = card_results

    # Complementary-lit kmtotalizer micro-test
    micro = []
    for n in range(4, 12):
        vp = IDPool()
        xs = [vp.id(("x", i)) for i in range(n - 1)]  # deg(0) lits
        ys = [vp.id(("y", i)) for i in range(n - 1)]  # deg(v) lits, ys[0] same as xs[0] conceptually
        # Use actual complementary: xs[0] and -xs[0]
        lits = xs + [-xs[0]] + [-y for y in ys[1:]]
        clauses = CardEnc.atleast(lits, bound=n - 1, vpool=vp, encoding=EncType.kmtotalizer).clauses
        n_ok = 0
        n_bad = 0
        # brute 2^{2n-3} roughly 2^{n-1 + n-2} = 2^{2n-3}
        if n <= 7:
            n0bits = n - 1
            nvbits = n - 1
            for mask0 in range(1 << n0bits):
                for maskv in range(1 << nvbits):
                    # force xs[0] consistent with ys[0] if we identify them
                    b0 = (mask0 >> 0) & 1
                    bv0 = (maskv >> 0) & 1
                    if b0 != bv0:
                        continue  # they are the same edge
                    d0 = bin(mask0).count("1")
                    dv = bin(maskv).count("1")
                    val = {}
                    for i, lit in enumerate(xs):
                        val[lit] = bool((mask0 >> i) & 1)
                    for i, lit in enumerate(ys):
                        val[lit] = bool((maskv >> i) & 1)
                    got = sat_with_edge_units(clauses, val)
                    want = d0 >= dv
                    if got == want:
                        n_ok += 1
                    else:
                        n_bad += 1
            micro.append({"n": n, "mode": "EXHAUSTIVE_IDENTIFIED_EDGE", "n_ok": n_ok, "n_bad": n_bad, "pass": n_bad == 0})
        else:
            n_ok = n_bad = 0
            for _ in range(4000):
                mask0 = rng.getrandbits(n - 1)
                maskv = rng.getrandbits(n - 1)
                # identify bit 0
                if ((maskv ^ mask0) & 1) != 0:
                    maskv ^= 1
                d0 = bin(mask0).count("1")
                dv = bin(maskv).count("1")
                val = {xs[i]: bool((mask0 >> i) & 1) for i in range(n - 1)}
                val.update({ys[i]: bool((maskv >> i) & 1) for i in range(n - 1)})
                # rebuild lits using xs[0] and -xs[0] and -ys[1:]
                got = sat_with_edge_units(clauses, val)
                want = d0 >= dv
                if got == want:
                    n_ok += 1
                else:
                    n_bad += 1
            micro.append({"n": n, "mode": "SAMPLE", "n_ok": n_ok, "n_bad": n_bad, "pass": n_bad == 0})
    report["checks"]["kmtotalizer_complementary_micro"] = micro


    # ----- (3) SB+C4 existence-losslessness on unlabeled C4-free δ≥3 -----
    A000088 = {4: 11, 5: 34, 6: 156, 7: 1044, 8: 12346, 9: 274668, 10: 12005168}

    def bits_of(adj):
        n = len(adj)
        b = [0] * n
        for u in range(n):
            for v in adj[u]:
                b[u] |= 1 << v
        return b

    def has_c4_comb(bits, n) -> bool:
        for a, b, c, d in itertools.combinations(range(n), 4):
            ab = (bits[a] >> b) & 1
            ac = (bits[a] >> c) & 1
            ad = (bits[a] >> d) & 1
            bc = (bits[b] >> c) & 1
            bd = (bits[b] >> d) & 1
            cd = (bits[c] >> d) & 1
            if ab and bc and cd and ad:
                return True
            if ab and bd and cd and ac:
                return True
            if ac and bc and bd and ad:
                return True
        return False

    sb_exist = {}
    for n in (6, 7, 8, 9, 10):
        t1 = time.perf_counter()
        rec = {"n": n}
        all_path = SCRATCH / f"geng_all_n{n}.g6"
        d3_path = SCRATCH / f"geng_d3_n{n}.g6"
        d3f_path = SCRATCH / f"geng_d3f_n{n}.g6"
        keep_path = SCRATCH / f"indep_d3_c4free_n{n}.g6"
        run_geng([str(n)], all_path)
        run_geng(["-d3", str(n)], d3_path)
        run_geng(["-d3", "-f", str(n)], d3f_path)
        n_all = 0
        n_d3_from_all = 0
        with all_path.open() as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                n_all += 1
                adj = parse_graph6(line)
                if len(adj) != n:
                    raise RuntimeError("graph6 n mismatch")
                if min(degrees(adj)) >= 3:
                    n_d3_from_all += 1
        geng_d3_lines = [ln.strip() for ln in d3_path.read_text().splitlines() if ln.strip()]
        geng_f_lines = [ln.strip() for ln in d3f_path.read_text().splitlines() if ln.strip()]
        rec["geng_all_count"] = n_all
        rec["a000088_match"] = n_all == A000088[n]
        rec["indep_delta3_from_geng_all"] = n_d3_from_all
        rec["geng_d3_count"] = len(geng_d3_lines)
        rec["geng_d3_equals_indep_delta3_filter"] = n_d3_from_all == len(geng_d3_lines)
        rec["geng_d3f_count"] = len(geng_f_lines)

        n_d3 = n_c4 = n_keep = 0
        oracles_bad = 0
        kept = []
        kept_adjs = []
        for line in geng_d3_lines:
            adj = parse_graph6(line)
            degs = degrees(adj)
            if min(degs) < 3:
                continue
            n_d3 += 1
            bits = bits_of(adj)
            c_comb = has_c4_comb(bits, n)
            c_walk = has_c4_walk(adj)
            c_ind = has_c4_independent(adj)
            if not (c_comb == c_walk == c_ind):
                oracles_bad += 1
            if c_comb or c_walk or c_ind:
                n_c4 += 1
                continue
            n_keep += 1
            kept.append(line)
            kept_adjs.append(adj)
        keep_path.write_text("\n".join(kept) + ("\n" if kept else ""), encoding="utf-8")
        rec["indep_delta3_in_geng_d3"] = n_d3
        rec["indep_d3_with_c4"] = n_c4
        rec["indep_d3_c4free"] = n_keep
        rec["geng_d3f_equals_indep_c4free_set"] = set(geng_f_lines) == set(kept)
        rec["c4_oracles_disagree"] = oracles_bad

        if n <= 7:
            ps = pairs(n)
            n_lab = 1 << len(ps)
            n_lab_d3 = 0
            n_lab_keep = 0
            for mask in range(n_lab):
                adj = adj_from_mask(n, mask, ps)
                if min(degrees(adj)) < 3:
                    continue
                n_lab_d3 += 1
                if has_c4_independent(adj) or has_c4_walk(adj) or has_c4_comb(bits_of(adj), n):
                    continue
                n_lab_keep += 1
            rec["exhaustive_labeled"] = {
                "n_labeled": n_lab,
                "n_labeled_delta3": n_lab_d3,
                "n_labeled_d3_c4free": n_lab_keep,
                "agrees_unlabeled_empty_or_nonempty": (n_lab_keep == 0) == (n_keep == 0),
            }
        else:
            rec["exhaustive_labeled"] = None
            rec["exhaustive_labeled_note"] = "INCOMPLETE labeled space; unlabeled via geng (A000088 count match) + independent δ and C4 filter"

        graphs_out = []
        n_ok = 0
        n_gap = 0
        for line, adj in zip(kept, kept_adjs):
            perm, nadj = find_sb_labeling(adj)
            ginfo = {"graph6": line, "degs": degrees(adj)}
            if perm is None or nadj is None:
                n_gap += 1
                ginfo["GAP"] = True
                ginfo["sb_labeling"] = None
                report["gaps"].append({"n": n, "graph6": line, "kind": "NO_SB_COMBINATORIAL_LABELING"})
            else:
                enc = GDE(n, forbid_c4=True, sb_pin_maxdeg_n0=True)
                val = edge_assignment(enc, nadj)
                c4e, extra_c4, _ = encoder_c4_clauses(GDE, n)
                viol = clauses_violated(extra_c4, edge_assignment(c4e, nadj))
                sat_full = sat_with_edge_units(list(enc.cnf.clauses), val)
                comb = sb_holds_combinatorial(nadj)
                ok = (not viol) and comb and (sat_full is True) and (not has_c4_independent(nadj))
                ginfo.update({
                    "sb_labeling_perm": list(perm),
                    "combinatorial_sb": comb,
                    "c4_cut_violated_on_labeling": viol,
                    "full_encoder_sat_on_labeling": sat_full,
                    "still_c4_free": not has_c4_independent(nadj),
                    "still_delta3": min(degrees(nadj)) >= 3,
                    "ok": ok,
                })
                if ok:
                    n_ok += 1
                else:
                    n_gap += 1
                    ginfo["GAP"] = True
                    report["gaps"].append({"n": n, "graph6": line, "kind": "LABELING_OR_ENCODER_FAIL", "detail": ginfo})
            graphs_out.append(ginfo)

        rec["graphs"] = graphs_out
        rec["n_ok_labelings"] = n_ok
        rec["n_gap"] = n_gap
        if oracles_bad or not rec["a000088_match"] or not rec["geng_d3_equals_indep_delta3_filter"] or not rec["geng_d3f_equals_indep_c4free_set"]:
            rec["status"] = "INCONCLUSIVE"
            rec["reason"] = "generator/oracle/count mismatch; not treated as proof"
        elif n_gap:
            rec["status"] = "FAIL"
            rec["reason"] = "unlabeled C4-free δ≥3 graph with no SB+C4 labeling"
        elif n_keep == 0:
            rec["status"] = "PASS"
            rec["vacuous"] = True
            rec["reason"] = "independently found ZERO C4-free simple δ≥3 graphs on this n; claim holds vacuously"
        else:
            rec["status"] = "PASS"
            rec["vacuous"] = False
            rec["reason"] = "every independently filtered C4-free δ≥3 unlabeled graph has an SB+C4 labeling on which the copied encoder is SAT"
        if n >= 8 and rec.get("exhaustive_labeled") is None:
            rec["labeled_space"] = "INCOMPLETE"
            rec["notes_scope"] = "unlabeled enumeration relies on geng completeness checked against A000088 and independent δ/C4 filters; not a labeled 2^{C(n,2)} sweep"
        rec["wall_sec"] = round(time.perf_counter() - t1, 3)
        sb_exist[str(n)] = rec

    report["checks"]["sb_c4_existence_lossless"] = sb_exist

    # Positive controls (must not be silent)
    pc = {}
    # K_{3,3} has many C4s; C4 cut must fire under every labeling
    def complete_bipartite(a, b):
        n = a + b
        adj = [set() for _ in range(n)]
        for i in range(a):
            for j in range(a, n):
                adj[i].add(j); adj[j].add(i)
        return adj

    k33 = complete_bipartite(3, 3)
    enc6, extra6, _ = encoder_c4_clauses(GDE, 6)
    n_lab_c4_miss = 0
    n_lab = 0
    for perm in itertools.permutations(range(6)):
        inv = [0] * 6
        for i, v in enumerate(perm):
            inv[v] = i
        nadj = [set() for _ in range(6)]
        for v in range(6):
            for u in k33[v]:
                nadj[inv[v]].add(inv[u])
        n_lab += 1
        val = edge_assignment(enc6, nadj)
        if not clauses_violated(extra6, val):
            n_lab_c4_miss += 1
    pc["K33_all_labelings_c4_cut_violated"] = {
        "n_labelings": n_lab,
        "n_cut_not_violated": n_lab_c4_miss,
        "has_c4_indep": has_c4_independent(k33),
        "pass": n_lab_c4_miss == 0 and has_c4_independent(k33),
    }

    # C4 itself n=4
    c4g = [set(), set(), set(), set()]
    for u, v in ((0, 1), (1, 2), (2, 3), (3, 0)):
        c4g[u].add(v); c4g[v].add(u)
    enc4, extra4, _ = encoder_c4_clauses(GDE, 4)
    pc["C4_n4_cut_violated"] = clauses_violated(extra4, edge_assignment(enc4, c4g)) and has_c4_independent(c4g)

    # Tree / C4-free must NOT violate
    path5 = [set() for _ in range(5)]
    for i in range(4):
        path5[i].add(i + 1); path5[i + 1].add(i)
    enc5, extra5, _ = encoder_c4_clauses(GDE, 5)
    pc["P5_c4_free_cut_not_violated"] = (not clauses_violated(extra5, edge_assignment(enc5, path5))) and (not has_c4_independent(path5))

    # deg CardEnc: vertex 0 not maxdeg should be UNSAT; 0 is unique maxdeg should be SAT
    n = 6
    sb, base, extra, forced, impl, card = encoder_sb_parts(GDE, n)
    low0 = [set() for _ in range(n)]
    for u in range(2, n):
        low0[1].add(u); low0[u].add(1)
    high0 = [set() for _ in range(n)]
    for j in range(1, n):
        high0[0].add(j); high0[j].add(0)
    pc["cardenc_unsat_when_deg0_lt_deg1"] = sat_with_edge_units(card, edge_assignment(sb, low0)) is False
    pc["cardenc_sat_when_deg0_is_n-1"] = sat_with_edge_units(card, edge_assignment(sb, high0)) is True
    report["checks"]["positive_controls"] = pc

    # ----- Aggregate verdicts (not a bound, not n=16 proof, not search PASS) -----
    c4_ns = report["checks"]["c4_cut_iff"]
    c4_exh = {k: v for k, v in c4_ns.items() if v["evaluation"]["mode"] == "EXHAUSTIVE_LABELED"}
    c4_seteq_all = all(v["clause_set_equals_all_simple_c4_edge_quads"] and v["all_clauses_4_negative_edge_lits"] for v in c4_ns.values())
    c4_exh_ok = all(v["pass"] for v in c4_exh.values())
    c4_all_ok = all(v["pass"] for v in c4_ns.values())
    report["verdict_c4_cut_iff"] = "PASS" if c4_all_ok and c4_seteq_all else "FAIL"

    card_ns = report["checks"]["cardenc_deg_equiv"]
    micro_ok = all(m["pass"] for m in report["checks"]["kmtotalizer_complementary_micro"])
    card_all_ok = all(v["pass"] for v in card_ns.values()) and micro_ok
    report["verdict_cardenc_deg_equiv"] = "PASS" if card_all_ok else "FAIL"
    report["cardenc_exhaustive_n"] = sorted(int(k) for k, v in card_ns.items() if v["evaluation"]["mode"] == "EXHAUSTIVE_LABELED")
    report["c4_exhaustive_labeled_n"] = sorted(int(k) for k, v in c4_exh.items())

    sb_status = {k: v["status"] for k, v in sb_exist.items()}
    report["verdict_sb_c4_existence_by_n"] = sb_status
    if any(s == "FAIL" for s in sb_status.values()):
        report["verdict_sb_c4_existence"] = "FAIL"
    elif any(s == "INCONCLUSIVE" for s in sb_status.values()):
        report["verdict_sb_c4_existence"] = "INCONCLUSIVE"
    else:
        report["verdict_sb_c4_existence"] = "PASS"
    report["n16_losslessness_proof"] = False
    report["notes"].append("PASS on n=6..10 does not prove existence-losslessness at n=16. Not a bound. Not a search PASS.")

    pc_ok = (
        pc["K33_all_labelings_c4_cut_violated"]["pass"]
        and pc["C4_n4_cut_violated"]
        and pc["P5_c4_free_cut_not_violated"]
        and pc["cardenc_unsat_when_deg0_lt_deg1"]
        and pc["cardenc_sat_when_deg0_is_n-1"]
    )
    report["positive_controls_pass"] = pc_ok
    if not pc_ok:
        report["gaps"].append({"kind": "POSITIVE_CONTROL_FAIL", "pc": pc})

    if report["gaps"] and any(g.get("kind") != "POSITIVE_CONTROL_FAIL" and "GAP" for g in report["gaps"] if isinstance(g, dict) and g.get("kind") in ("NO_SB_COMBINATORIAL_LABELING", "LABELING_OR_ENCODER_FAIL")):
        overall = "REJECT"
    elif not pc_ok or report["verdict_c4_cut_iff"] != "PASS" or report["verdict_cardenc_deg_equiv"] != "PASS":
        overall = "REJECT"
    elif report["verdict_sb_c4_existence"] == "INCONCLUSIVE":
        overall = "INCONCLUSIVE"
    elif report["verdict_sb_c4_existence"] == "FAIL":
        overall = "REJECT"
    else:
        overall = "PASS"
    report["verdict"] = overall
    report["lemma_verdict"] = "NONE"
    report["submitted_bound"] = False
    report["search_pass"] = False
    report["pid_241098_after"] = pid_info(LIVE_PID)
    report["live_sha256_after"] = sha256(LIVE)
    report["live_unchanged"] = report["live_sha256_after"] == ENVELOPE_SHA
    if not report["live_unchanged"]:
        report["live_modified"] = True
        report["verdict"] = "REJECT"
        report["gaps"].append({"kind": "LIVE_SCRIPT_CHANGED_DURING_TEST"})
    report["wall_sec"] = round(time.perf_counter() - t0, 3)
    report["finished_cst"] = time.strftime("%Y-%m-%d %H:%M:%S")
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False, default=str) + "\n")
    print(json.dumps({
        "verdict": report["verdict"],
        "c4": report["verdict_c4_cut_iff"],
        "cardenc": report["verdict_cardenc_deg_equiv"],
        "sb_by_n": sb_status,
        "pc": pc_ok,
        "gaps": len(report["gaps"]),
        "wall_sec": report["wall_sec"],
        "live_unchanged": report["live_unchanged"],
        "pid_alive": report["pid_241098_after"].get("alive"),
    }, ensure_ascii=False, indent=2))
    return 0 if report["verdict"] != "REJECT" else 1


if __name__ == "__main__":
    raise SystemExit(main())
