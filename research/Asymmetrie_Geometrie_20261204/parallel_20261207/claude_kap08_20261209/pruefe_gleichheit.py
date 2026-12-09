"""Reproduce the finite checks in the 21-vertex equality proof, Python 3.10+."""
from itertools import combinations
from pathlib import Path
import sys


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def bicycle(k):
    edges = []
    for i in range(k):
        ci = 2 * k + i
        edges.extend([(ci, 2 * k + (i + 1) % k), (ci, i), (ci, k + i),
                      (i, k + (i + 1) % k), (i, k + (i + 2) % k)])
    return graph(3 * k, edges)


def check_chains():
    for i in range(3, 9):
        g = bicycle(i + 1)
        keep = set(range(len(g))) - {0} - g[0]
        h = {v: g[v] & keep for v in keep}
        pairs = [(x, y) for x in h for y in h[x] if x < y and len(h[x]) == len(h[y]) == 2]
        assert len(pairs) == 2
        for x, y in pairs:
            u, = h[x] - {y}
            v, = h[y] - {x}
            assert len(h[u] & h[v]) == 2
    print("F3..F8: all 12 potential subdivision pairs have two common neighbours outside the path.")


def graph6(line):
    values = [ord(c) - 63 for c in line.strip()]
    n = values[0]
    bits = [x >> i & 1 for x in values[1:] for i in range(5, -1, -1)]
    pairs = [(u, v) for v in range(n) for u in range(v)]
    assert n == 21 and len(bits) == len(pairs)
    return graph(n, [e for e, bit in zip(pairs, bits) if bit])


def isomorphism(g, h):
    mapping = {}
    def extend(free):
        if not free:
            return True
        def choices(v):
            return [w for w in free if len(h[w]) == len(g[v]) and all(
                (other in g[v]) == (image in h[w]) for other, image in mapping.items())]
        candidates, v = min(
            ((choices(v), v) for v in range(len(g)) if v not in mapping),
            key=lambda item: len(item[0]))
        for w in candidates:
            mapping[v] = w
            if extend(free - {w}):
                return True
            del mapping[v]
        return False
    assert extend(set(range(len(h))))
    assert len(set(mapping.values())) == len(g) == len(h)
    assert all((v in g[u]) == (mapping[v] in h[mapping[u]]) for u, v in combinations(range(len(g)), 2))
    return [mapping[i] for i in range(len(g))]


def check_catalog(folder):
    for t in range(8):
        lines = (folder / f'q35t{t}.g6').read_text('ascii').splitlines()
        assert len(lines) == int(t in {0, 1, 2, 3, 7})
        if not lines:
            continue
        g = bicycle(7 - t) if t != 7 else []
        for _ in range(t):
            v = len(g)
            g.extend([{v+1, v+2}, {v, v+2}, {v, v+1}])
        print(f't={t} isomorphism to catalog: {isomorphism(g, graph6(lines[0]))}')


if __name__ == '__main__':
    check_chains()
    check_catalog(Path(sys.argv[1]))
    feasible = [(j, b) for j in range(-84, 21) for b in range(141)
                if 3*b >= 84+j and 2*j-b-4 >= 0]
    assert feasible == [(20, 35), (20, 36)]
    assert 4*99*20 + 30*13 <= 8316 < 4*99*20 + 30*14
    print('Q >= 36 everywhere with j <= 20 forces', feasible, '; prism threshold P=14.')
