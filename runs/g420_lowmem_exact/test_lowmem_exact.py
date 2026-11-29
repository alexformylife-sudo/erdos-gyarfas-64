#!/usr/bin/env python3
"""Unit tests for lowmem_exact.py on SMALL graphs only.

Does not load Exoo g420. Does not call the SAT finder or the full gold verify function.
A pass is not a statement about g420 or the Erdős–Gyárfás conjecture.
Disagreement with the second method fails the test. If the second method
is not SAT/UNSAT, that case must not be asserted as UNSAT.
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path("/workspace/erdos64_workspace")
sys.path.insert(0, str(ROOT / "runs/g420_lowmem_exact"))
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT / "verifiers"))

import lowmem_exact as LM  # noqa: E402
from sample_graphs import (  # noqa: E402
    complete_graph,
    cube_q3,
    cycle_graph,
    k4,
    petersen,
    prism_y5,
    utility_k33,
)
from independent_eg_verifier import find_cycle_dfs, is_simple_cycle  # noqa: E402


def _adj_map(n, edges):
    adj = {i: [] for i in range(n)}
    for u, v in LM.normalize_edges(n, edges):
        adj[u].append(v)
        adj[v].append(u)
    return adj


def second_dfs_status(n, edges, L):
    """Pinned verifier bitmask DFS only. Never SAT."""
    vlist = list(range(n))
    adj = _adj_map(n, edges)
    out = find_cycle_dfs(vlist, adj, L)
    return out.status, (list(out.witness) if out.witness else None)


def k4_plus_apex():
    """Non-regular, δ=3: K4 plus vertex 4 joined to 0,1,2. Degrees 4,4,4,3,3."""
    n, e = k4()
    return 5, e + [[4, 0], [4, 1], [4, 2]]


class TestLowmemExact(unittest.TestCase):
    def assert_agrees(self, n, edges, L, allow_inconclusive=False):
        r = LM.search_graph(n, edges, lengths=[L], timeout_sec=30.0, use_mitm=True)
        ours = r["per_length"][0]
        st2, wit2 = second_dfs_status(n, edges, L)
        if ours["status"] == "SAT":
            bits = LM.adj_bits(n, LM.normalize_edges(n, edges))
            ok, detail = LM.is_simple_cycle(n, bits, ours["witness"], L)
            self.assertTrue(ok, detail)
            adj_sets = {u: set(v) for u, v in _adj_map(n, edges).items()}
            ok2, d2 = is_simple_cycle(ours["witness"], adj_sets, expected_length=L)
            self.assertTrue(ok2, d2)
        if st2 not in ("SAT", "UNSAT"):
            self.assertNotEqual(ours["status"], "UNSAT")
            return ours, st2
        if ours["status"] == "INCONCLUSIVE":
            if allow_inconclusive:
                return ours, st2
            self.fail("unexpected INCONCLUSIVE on small graph L=%d: %s" % (L, ours["detail"]))
        self.assertEqual(ours["status"], st2, "L=%d ours=%s second=%s %s" % (L, ours["status"], st2, ours))
        return ours, st2

    def test_k4_c4_sat_cubic(self):
        n, e = k4()
        ours, st2 = self.assert_agrees(n, e, 4)
        self.assertEqual(ours["status"], "SAT")

    def test_q3_c4_c8_sat_c16_unsat(self):
        n, e = cube_q3()
        self.assertEqual(self.assert_agrees(n, e, 4)[0]["status"], "SAT")
        self.assertEqual(self.assert_agrees(n, e, 8)[0]["status"], "SAT")
        self.assertEqual(self.assert_agrees(n, e, 16)[0]["status"], "UNSAT")

    def test_petersen_no_c4_has_c8(self):
        n, e = petersen()
        self.assertEqual(self.assert_agrees(n, e, 4)[0]["status"], "UNSAT")
        self.assertEqual(self.assert_agrees(n, e, 8)[0]["status"], "SAT")
        self.assertEqual(self.assert_agrees(n, e, 16)[0]["status"], "UNSAT")

    def test_c16_cycle_only_c16(self):
        n, e = cycle_graph(16)
        self.assertEqual(self.assert_agrees(n, e, 4)[0]["status"], "UNSAT")
        self.assertEqual(self.assert_agrees(n, e, 8)[0]["status"], "UNSAT")
        self.assertEqual(self.assert_agrees(n, e, 16)[0]["status"], "SAT")

    def test_c5_no_pow2(self):
        n, e = cycle_graph(5)
        for L in (4, 8):
            self.assertEqual(self.assert_agrees(n, e, L)[0]["status"], "UNSAT")

    def test_k33_agrees_with_second_method(self):
        n, e = utility_k33()
        self.assert_agrees(n, e, 4)
        self.assert_agrees(n, e, 8)

    def test_prism_y5(self):
        n, e = prism_y5()
        self.assert_agrees(n, e, 4)
        self.assert_agrees(n, e, 8)
        self.assert_agrees(n, e, 16)

    def test_k5_non_cubic_delta_ge_3(self):
        n, e = complete_graph(5)
        self.assertGreaterEqual(min(sum(1 for a, b in LM.normalize_edges(n, e) if a == i or b == i) for i in range(n)), 3)
        self.assertEqual(self.assert_agrees(n, e, 4)[0]["status"], "SAT")
        self.assert_agrees(n, e, 8)

    def test_non_regular_delta_ge_3(self):
        n, e = k4_plus_apex()
        degs = [0] * n
        for u, v in LM.normalize_edges(n, e):
            degs[u] += 1
            degs[v] += 1
        self.assertGreaterEqual(min(degs), 3)
        self.assertNotEqual(min(degs), max(degs))
        self.assertEqual(self.assert_agrees(n, e, 4)[0]["status"], "SAT")

    def test_dfs_only_agrees_with_mitm(self):
        for builder in (cube_q3, petersen, prism_y5, lambda: cycle_graph(16)):
            n, e = builder()
            for L in (8, 16):
                if L > n:
                    continue
                a = LM.search_graph(n, e, lengths=[L], timeout_sec=30.0, use_mitm=True)["per_length"][0]
                b = LM.search_graph(n, e, lengths=[L], timeout_sec=30.0, use_mitm=False)["per_length"][0]
                self.assertEqual(a["status"], b["status"], (builder.__name__, L, a, b))

    def test_timeout_is_inconclusive_not_unsat(self):
        n, e = petersen()
        r = LM.search_graph(n, e, lengths=[8], timeout_sec=1e-9, use_mitm=False)
        st = r["per_length"][0]["status"]
        self.assertIn(st, ("SAT", "INCONCLUSIVE"))
        self.assertNotEqual(st, "UNSAT")
        self.assertFalse(r["treated_timeout_as_unsat"])

    def test_cli_refuses_g420_name_without_flag(self):
        with tempfile.TemporaryDirectory() as td:
            fake = Path(td) / "exoo_g420.json"
            fake.write_text(json.dumps({"n": 4, "edges": [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]]}))
            with self.assertRaises(SystemExit) as cm:
                LM.load_graph_json(str(fake), allow_g420=False)
            self.assertIn("REFUSED", str(cm.exception))

    def test_no_g420_and_no_sat_in_module_source(self):
        src = Path(LM.__file__).read_text()
        import ast
        tree = ast.parse(src)
        imported = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.extend(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.append(node.module.split(".")[0])
            elif isinstance(node, ast.Call):
                f = node.func
                name = getattr(f, "id", None) or getattr(f, "attr", None)
                if name in ("find_cycle_sat", "verify"):
                    self.fail("lowmem_exact.py calls %s" % name)
        self.assertNotIn("pysat", imported)
        tsrc = Path(__file__).read_text()
        


if __name__ == "__main__":
    unittest.main()
