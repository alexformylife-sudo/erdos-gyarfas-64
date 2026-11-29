"""Small named graphs used as positive/negative controls for cycle detectors."""

from __future__ import annotations


def cycle_graph(n: int) -> tuple[int, list[list[int]]]:
    edges = [[i, (i + 1) % n] for i in range(n)]
    return n, edges


def path_graph(n: int) -> tuple[int, list[list[int]]]:
    edges = [[i, i + 1] for i in range(n - 1)]
    return n, edges


def complete_graph(n: int) -> tuple[int, list[list[int]]]:
    edges = [[i, j] for i in range(n) for j in range(i + 1, n)]
    return n, edges


def complete_bipartite(a: int, b: int) -> tuple[int, list[list[int]]]:
    n = a + b
    edges = [[i, a + j] for i in range(a) for j in range(b)]
    return n, edges


def cube_q3() -> tuple[int, list[list[int]]]:
    """3-cube: 8 vertices, 3-regular, has C4 and C8."""
    n = 8
    edges = []
    for u in range(n):
        for bit in range(3):
            v = u ^ (1 << bit)
            if u < v:
                edges.append([u, v])
    return n, edges


def petersen() -> tuple[int, list[list[int]]]:
    """Petersen graph: 3-regular, girth 5, has C8, no C4."""
    # Outer 5-cycle, spokes, and inner star (i -- i+2 mod 5) on vertices 5..9.
    edges = []
    for i in range(5):
        edges.append([i, (i + 1) % 5])
        edges.append([i, i + 5])
        edges.append([i + 5, ((i + 2) % 5) + 5])
    return 10, edges


def utility_k33() -> tuple[int, list[list[int]]]:
    return complete_bipartite(3, 3)


def prism_y5() -> tuple[int, list[list[int]]]:
    """Pentagonal prism: two C5s with matching spokes. Girth 4, has C4 and C8, n=10."""
    # Vertices 0..4 and 5..9.
    edges = []
    for i in range(5):
        edges.append([i, (i + 1) % 5])
        edges.append([i + 5, ((i + 1) % 5) + 5])
        edges.append([i, i + 5])
    return 10, edges


def k4() -> tuple[int, list[list[int]]]:
    return complete_graph(4)
