"""Determine the non-edge-critical part of Q=36 from the five Q=35 graphs."""
import csv
from itertools import combinations
from pathlib import Path
import sys


def read_graphs(directory, q):
    graphs = {}
    for t in range(8):
        for i, line in enumerate((directory / f'q{q}t{t}.g6').read_text('ascii').splitlines(), 1):
            assert ord(line[0]) - 63 == 21
            bits = [(ord(c) - 63) >> j & 1 for c in line[1:] for j in reversed(range(6))]
            g = [0] * 21
            for bit, (v, u) in zip(bits, ((v, u) for v in range(21) for u in range(v)), strict=True):
                if bit:
                    g[u] |= 1 << v
                    g[v] |= 1 << u
            graphs[t, i] = g
    return graphs


def independent(g, mask, k):
    if k == 0:
        return True
    while mask.bit_count() >= k:
        bit = mask & -mask
        mask ^= bit
        if independent(g, mask & ~g[bit.bit_length() - 1], k - 1):
            return True
    return False


def isomorphic(g, h):
    n = len(g)
    colors = [v.bit_count() for v in g + h]
    while True:
        ids = {}
        def refined(i):
            group, v = divmod(i, n)
            row = (g, h)[group][v]
            key = (colors[i], tuple(sorted(colors[group*n+w] for w in range(n) if row >> w & 1)))
            return ids.setdefault(key, len(ids))
        new = [refined(i) for i in range(2*n)]
        if sorted(new[:n]) != sorted(new[n:]):
            return False
        if len(set(new)) == len(set(colors)):
            break
        colors = new
    domains = [[w for w in range(n) if new[v] == new[n+w]] for v in range(n)]
    def extend(pairs, used):
        if len(pairs) == n:
            return True
        def choices(v):
            return [w for w in domains[v] if w not in used and all(
                ((g[v] >> a) & 1) == ((h[w] >> b) & 1) for a,b in pairs.items())]
        v, options = min(((v, choices(v)) for v in range(n) if v not in pairs),
                         key=lambda item:len(item[1]))
        for w in options:
            if extend({**pairs, v:w}, used | {w}):
                return True
        return False
    return extend({}, set())


def run(directory):
    small, large = read_graphs(directory, 35), read_graphs(directory, 36)
    ext = dict.fromkeys(large, 0)
    for (t, _), base in small.items():
        for u, v in combinations(range(21), 2):
            if base[u] >> v & 1 or base[u] & base[v]:
                continue
            g = base.copy()
            g[u] |= 1 << v
            g[v] |= 1 << u
            if any((g[a] & g[b]).bit_count() > 2 - (g[a] >> b & 1)
                   for a, b in combinations(range(21), 2)):
                continue
            matches = [key for key, h in large.items() if key[0] == t and isomorphic(g, h)]
            assert len(matches) == 1, (t, u, v, matches)
            ext[matches[0]] += 1
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['dreiecke','graph6_zeile','unkritische_kanten','erzeugende_kanten_am_35er'])
    full = (1 << 21) - 1
    for key, g in large.items():
        assert independent(g, full, 7) and not independent(g, full, 8)
        noncritical = 0
        for u, v in combinations(range(21), 2):
            if g[u] >> v & 1:
                available = full & ~(g[u] | g[v] | 1 << u | 1 << v)
                if not independent(g, available, 6):
                    assert not (g[u] & g[v])
                    noncritical += 1
        assert bool(noncritical) == bool(ext[key])
        out.writerow([*key, noncritical, ext[key]])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
