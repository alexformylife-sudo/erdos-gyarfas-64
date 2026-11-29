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
