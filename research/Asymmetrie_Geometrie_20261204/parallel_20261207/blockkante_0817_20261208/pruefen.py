"""Unabhängiger Prüfer für die beiden Blockkantentests. Nur Python-Standardbibliothek."""
import argparse
import hashlib
import json
import math
import zipfile
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_ZIP = HERE.parent / 'chatwechsel_20261208_abend' / 'Conway99_Hauptchat_Kontext_20261208.zip'


def adjacent_sets(edges):
    graph = [set() for _ in range(243)]
    for a, b in edges:
        assert 0 <= a < b < 243 and b not in graph[a]
        graph[a].add(b)
        graph[b].add(a)
    return graph


def close_group(generators):
    identity = tuple(range(243))
    group = {identity}
    pending = [identity]
    for g in generators:
        assert sorted(g) == list(identity)
    for p in pending:
        for g in generators:
            q = tuple(g[i] for i in p)
            if q not in group:
                group.add(q)
                pending.append(q)
    return pending


def admits_row(counts, options):
    """Exakte Mehrfachüberdeckung der Rahmenlabels, Verzweigung nach einem Label."""
    if any(v < 0 for v in counts.values()):
        return False
    active = {a for a, v in counts.items() if v}
    if not active:
        return True
    options = [p for p in options if p <= active]
    groups = {a: [p for p in options if a in p] for a in active}
    if any(len(groups[a]) < counts[a] for a in active):
        return False
    a = min(active, key=lambda a: (math.comb(len(groups[a]), counts[a]), a))
    rest = [p for p in options if a not in p]
    for chosen in combinations(groups[a], counts[a]):
        target = counts.copy()
        for p in chosen:
            for s in p:
                target[s] -= 1
        if admits_row(target, rest):
            return True
    return False


def can_hit(family, k):
    if not family:
        return True
    if not k:
        return False
    smallest = min(family, key=len)
    return any(can_hit([f for f in family if v not in f], k - 1) for v in smallest)


def check(name, archive):
    data = json.loads((HERE / (name + '.json')).read_text())
    raw = archive.read('chatty/daten/' + name + '_243.edges')
    assert hashlib.sha256(raw).hexdigest() == data['source_sha256']
    edges = [tuple(map(int, line.split())) for line in raw.splitlines()]
    graph = adjacent_sets(edges)
    assert all(len(n) == 22 for n in graph)
    assert all(len(graph[a] & graph[b]) == 2 - int(b in graph[a])
               for a, b in combinations(range(243), 2))
    S = {0, 4} | graph[0] | graph[4]
    O = set(range(243)) - S
    pairs = list(combinations(sorted(O), 2))
    true_block = {e for e in pairs if e[1] in graph[e[0]]}
    assert (len(S), len(O), len(pairs), len(true_block)) == (44, 199, 19701, 1809)
    assert min(true_block) == (8, 17)
    C = {v: graph[v] & S for v in O}

    def target(s, u):
        return 2 - int(s in graph[u]) - len(graph[s] & graph[u] & S)

    group = close_group(data['symmetry']['generators'])
    assert len(group) == data['symmetry']['order']
    assert all(p[0] == 0 and p[4] == 4 and p[8] == 8 for p in group)
    assert all(p[b] in graph[p[a]] for p in group for a, b in edges)
    assert {p[17] for p in group} == graph[8] & O
    rep = {}
    for e in pairs:
        if e not in rep:
            for p in group:
                rep[tuple(sorted((p[e[0]], p[e[1]])))] = e

    assigned = {rep[8, 17]: 0}
    steps = data['symmetry']['steps']
    for pos, (s, u, e, value) in enumerate(steps):
        frequencies = Counter(rep[tuple(sorted((u, v)))] for v in (graph[s] & O) - {u})
        residual = target(s, u) - sum(k * assigned.get(a, 0) for a, k in frequencies.items())
        excluded = None if e is None else tuple(e)
        if excluded is not None:
            assert excluded in frequencies and excluded not in assigned and value in (0, 1)
            residual -= (1 - value) * frequencies[excluded]
        attainable = {0}
        for a, k in frequencies.items():
            if a not in assigned and a != excluded:
                attainable |= {w + k for w in attainable}
        assert residual not in attainable
        if excluded is None:
            assert pos == len(steps) - 1
        else:
            assigned[excluded] = value
    assert steps[-1][2] is None

    rational = data['fractional']
    den = rational['denominator']
    assert isinstance(den, int) and den > 0
    weights = {(a, b): k for a, b, k in rational['nonzero_orbits']}
    assert len(weights) == len(rational['nonzero_orbits'])
    assert set(weights) <= set(rep.values()) and all(isinstance(k, int) and 0 < k <= den for k in weights.values())
    assert weights.get(rep[8, 17], 0) == 0
    for s in S:
        for u in O:
            lhs = sum(weights.get(rep[tuple(sorted((u, v)))], 0) for v in (graph[s] & O) - {u})
            assert lhs == den * target(s, u)

    minima = {}
    for u, v in ((8, 17), (17, 8)):
        record = data['rows'][str(u)]
        original = graph[u] & O
        rhs = {s: target(s, u) for s in S}

        def valid(nb):
            assert nb <= O - {u, v}
            assert all(len(nb & graph[s]) == rhs[s] for s in S)

        loss = record['loss']
        k = loss['minimum']
        lost, gained = set(loss['lost']), set(loss['gained'])
        assert v in lost and lost <= original and not (gained & original)
        assert len(lost) == len(gained) == k
        valid((original - lost) | gained)
        available = O - original - {u}
        for smaller in range(1, k):
            for other in combinations(sorted(original - {v}), smaller - 1):
                marks = Counter(s for w in (v, *other) for s in C[w])
                possible = [C[w] for w in available if C[w] <= marks.keys()]
                assert not admits_row(marks, possible)
        minima[u] = k

        fixed = set(record['additional'])
        assert fixed <= original - {v}
        remainder = {s: rhs[s] - len(fixed & graph[s]) for s in S}
        assert not admits_row(remainder, [C[w] for w in O - fixed - {u, v}])
        supports = []
        for nb in record['cover']:
            assert len(nb) == len(set(nb))
            valid(set(nb))
            supports.append((original ^ set(nb)) - {v})
        assert not can_hit(supports, len(fixed) - 1)
        print(name, 'Zeile', u, 'Mindestverlust', k, 'kleinste Zusatzpruefung', sorted(fixed))
    bound = minima[8] * minima[17] - minima[8] // 2
    print(name, '8756 rationale Gleichungen und Symmetriebeleg OK. Verlust mindestens', bound)

    if name == 'bvls':
        block = [tuple(map(int, line.split())) for line in (HERE / 'bvls_alternativ.edges').read_text().splitlines()]
        assert all(e in rep for e in block)
        alt = adjacent_sets([e for e in edges if e[0] in S or e[1] in S] + block)
        assert all(len(alt[a]) == 22 for a in range(243))
        assert all(len(alt[s] & alt[u]) == 2 - int(u in alt[s]) for s in S for u in O)
        assert (8, 17) in set(block) and len(true_block - set(block)) == len(set(block) - true_block) == 108
        failures = sum(len(alt[a] & alt[b]) != 2 - int(b in alt[a]) for a, b in pairs)
        assert failures == 5436
        print(name, 'binaerer Alternativblock OK, 108 Verluste, 5436 verletzte Blockpaare')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Bitte ohne Python-Option -O ausführen.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kontext_zip', nargs='?', default=DEFAULT_ZIP, type=Path)
    with zipfile.ZipFile(parser.parse_args().kontext_zip) as archive:
        for graph_name in ('bvls', 'djematene'):
            check(graph_name, archive)
