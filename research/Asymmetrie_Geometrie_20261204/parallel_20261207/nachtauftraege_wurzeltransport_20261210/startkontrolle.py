"""Prüft die mitgelieferten Graphen und den lokalen Tausch ohne fremde Pakete."""
import hashlib
import itertools
import json
from pathlib import Path


def neighbors(n, edges):
    graph = [set() for _ in range(n)]
    for a, b in edges:
        assert 0 <= a < n and 0 <= b < n and a != b and b not in graph[a]
        graph[a].add(b)
        graph[b].add(a)
    return graph


def verify(base):
    for line in (base / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest, name
    d = json.loads((base / 'Daten' / 'start_28.json').read_text(encoding='utf-8'))
    h = neighbors(28, d['kanten'])
    phi = d['tausch']
    assert len(d['kanten']) == 64 and len(phi) == 28 and set(phi) == set(range(28))
    assert phi[0] == 1 and phi[1] == 0 and h[0].isdisjoint({1})
    assert len(h[0]) == len(h[1]) == 14 and len(h[0] & h[1]) == 2
    assert {0, 1} | h[0] | h[1] == set(range(28))
    for a in range(28):
        assert phi[phi[a]] == a and {phi[b] for b in h[a]} == h[phi[a]]
    for a, b in itertools.combinations(range(28), 2):
        cap = 2 - int(b in h[a])
        assert len(h[a] & h[b]) <= cap
        if a < 2:
            assert len(h[a] & h[b]) == cap
    print('28er-Rahmen: 64 Kanten, Tauscher der Ordnung zwei.')
    for name in ('bvls', 'djematene'):
        source = base / 'Kontrollen' / (name + '_243.edges')
        edges = [tuple(map(int, row.split())) for row in source.read_text().splitlines() if row.strip()]
        g = neighbors(243, edges)
        assert len(edges) == 2673 and all(len(row) == 22 for row in g)
        for a, b in itertools.combinations(range(243), 2):
            assert len(g[a] & g[b]) == 2 - int(b in g[a])
        assert 4 not in g[0] and len({0, 4} | g[0] | g[4]) == 44
        print(name, 'SRG(243,22,1,2), 44 Rahmenpunkte, 199 Aussenpunkte.')


if __name__ == '__main__':
    verify(Path(__file__).resolve().parent)
