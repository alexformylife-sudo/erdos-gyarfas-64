#!/usr/bin/env python3
"""Positive and negative controls for the 2^k-cycle detectors.

These tests check detector correctness on named graphs. A pass does not
claim anything about the Erdős–Gyárfás conjecture or any open graph class.
"""

from __future__ import annotations

import unittest

from cycle_detect import (
    CycleHit,
    detect_power_of_two_cycles,
    find_c4,
    find_cycle_of_length,
    adjacency_bitsets,
    adjacency_lists,
    normalize_edges,
    min_degree_of,
)
from sample_graphs import (
    cube_q3,
    cycle_graph,
    k4,
    path_graph,
    petersen,
    prism_y5,
    utility_k33,
)


def _prep(n, edges):
    e = normalize_edges(n, edges)
    bits = adjacency_bitsets(n, e)
    lists = adjacency_lists(n, e)
    return bits, lists


def _is_simple_cycle(n, edges, hit: CycleHit) -> bool:
    if hit.length != len(hit.vertices):
        return False
    if len(set(hit.vertices)) != hit.length:
        return False
    if any(not (0 <= v < n) for v in hit.vertices):
        return False
    edge_set = set()
    for u, v in normalize_edges(n, edges):
        edge_set.add((u, v))
    verts = hit.vertices
    for i, u in enumerate(verts):
        v = verts[(i + 1) % len(verts)]
        a, b = (u, v) if u < v else (v, u)
        if (a, b) not in edge_set:
            return False
    return True


class TestC4(unittest.TestCase):
    def test_c4_has_c4(self):
        n, edges = cycle_graph(4)
        bits, _ = _prep(n, edges)
        hit = find_c4(bits)
        self.assertIsNotNone(hit)
        self.assertEqual(hit.length, 4)
        self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_c5_has_no_c4(self):
        n, edges = cycle_graph(5)
        bits, _ = _prep(n, edges)
        self.assertIsNone(find_c4(bits))

    def test_k4_has_c4(self):
        n, edges = k4()
        bits, _ = _prep(n, edges)
        hit = find_c4(bits)
        self.assertIsNotNone(hit)
        self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_petersen_has_no_c4(self):
        n, edges = petersen()
        bits, _ = _prep(n, edges)
        self.assertIsNone(find_c4(bits))

    def test_k33_has_c4(self):
        n, edges = utility_k33()
        bits, _ = _prep(n, edges)
        hit = find_c4(bits)
        self.assertIsNotNone(hit)
        self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_path_has_no_c4(self):
        n, edges = path_graph(10)
        bits, _ = _prep(n, edges)
        self.assertIsNone(find_c4(bits))


class TestC8(unittest.TestCase):
    def test_c8_has_c8_not_c4(self):
        n, edges = cycle_graph(8)
        result = detect_power_of_two_cycles(n, edges, max_len=8, find_all_lengths=True)
        lengths = {h.length for h in result.hits}
        self.assertEqual(lengths, {8})
        self.assertTrue(_is_simple_cycle(n, edges, result.hits[0]))

    def test_petersen_has_c8(self):
        n, edges = petersen()
        bits, lists = _prep(n, edges)
        hit = find_cycle_of_length(bits, lists, 8)
        self.assertIsNotNone(hit)
        self.assertEqual(hit.length, 8)
        self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_cube_has_c4_and_c8(self):
        n, edges = cube_q3()
        result = detect_power_of_two_cycles(n, edges, max_len=8, find_all_lengths=True)
        lengths = {h.length for h in result.hits}
        self.assertEqual(lengths, {4, 8})
        for hit in result.hits:
            self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_prism_has_c4_and_c8(self):
        n, edges = prism_y5()
        result = detect_power_of_two_cycles(n, edges, max_len=8, find_all_lengths=True)
        lengths = {h.length for h in result.hits}
        self.assertEqual(lengths, {4, 8})
        for hit in result.hits:
            self.assertTrue(_is_simple_cycle(n, edges, hit))

    def test_k33_has_c4_no_c8(self):
        n, edges = utility_k33()
        result = detect_power_of_two_cycles(n, edges, max_len=8, find_all_lengths=True)
        lengths = {h.length for h in result.hits}
        self.assertEqual(lengths, {4})
        self.assertEqual(result.n, 6)


class TestC16AndGeneral(unittest.TestCase):
    def test_c16_has_c16_only(self):
        n, edges = cycle_graph(16)
        result = detect_power_of_two_cycles(n, edges, max_len=16, find_all_lengths=True)
        lengths = {h.length for h in result.hits}
        self.assertEqual(lengths, {16})
        self.assertTrue(_is_simple_cycle(n, edges, result.hits[0]))

    def test_c5_has_no_power_of_two_cycle(self):
        n, edges = cycle_graph(5)
        result = detect_power_of_two_cycles(n, edges, max_len=16, find_all_lengths=True)
        self.assertFalse(result.has_power_of_two_cycle)
        self.assertEqual(result.hits, [])

    def test_c7_has_no_power_of_two_cycle(self):
        n, edges = cycle_graph(7)
        result = detect_power_of_two_cycles(n, edges, max_len=16)
        self.assertFalse(result.has_power_of_two_cycle)

    def test_path_has_no_cycle(self):
        n, edges = path_graph(20)
        result = detect_power_of_two_cycles(n, edges, max_len=16)
        self.assertFalse(result.has_power_of_two_cycle)
        self.assertEqual(result.min_degree, 1)

    def test_early_stop_on_c4(self):
        n, edges = cube_q3()
        result = detect_power_of_two_cycles(n, edges, max_len=8, find_all_lengths=False)
        self.assertEqual([h.length for h in result.hits], [4])
        self.assertEqual(result.checked_lengths, [4])


class TestGraphHygiene(unittest.TestCase):
    def test_rejects_loops(self):
        with self.assertRaises(ValueError):
            normalize_edges(3, [[0, 0]])

    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            normalize_edges(3, [[0, 3]])

    def test_deduplicates_undirected_edges(self):
        edges = normalize_edges(3, [[0, 1], [1, 0], [0, 1]])
        self.assertEqual(edges, [(0, 1)])

    def test_k4_min_degree(self):
        n, edges = k4()
        bits, _ = _prep(n, edges)
        self.assertEqual(min_degree_of(bits), 3)


if __name__ == "__main__":
    unittest.main()
