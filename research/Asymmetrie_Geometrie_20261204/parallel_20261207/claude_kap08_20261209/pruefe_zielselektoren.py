"""Evaluate the four Schur forms of each explicit switched BC7 witness."""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys

from pruefe_gleichheit import graph6


def psd(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    for k in range(len(a)):
        pivot = a[k][k]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(a[k][k + 1:]):
                return False
            continue
        for i in range(k + 1, len(a)):
            ratio = a[i][k] / pivot
            for j in range(k + 1, len(a)):
                a[i][j] -= ratio * a[k][j]
    return True


def audit(catalog, witness):
    doc = json.loads(witness.read_bytes())
    assert doc['graph'] == [35, 0, 1]
    graph = graph6((catalog / 'q35t0.g6').read_text('ascii').strip())
    labels = [set(row) for row in doc['labels']]
    seen = set()
    for item in doc['wechsel']:
        removed = item['R']
        axis, = set.intersection(*(labels[v] for v in removed))
        assert axis not in seen
        seen.add(axis)
        keep = sorted(set(range(21)) - set(removed))
        ids = keep + list(range(21, 27))
        edges = {tuple(sorted((u, v))) for u, v in combinations(keep, 2) if v in graph[u]}
        edges.update((v, 21 + k) for k, v in item['y_h'])
        edges.update(tuple(sorted((21 + k, 21 + j))) for k, j in item['y_y'])
        lab = {v: labels[v] for v in keep}
        lab.update({21 + k: {7} | (labels[v] - {axis}) for k, v in enumerate(removed)})
        results = []
        for d, a, b, c in [(84, -28, 1, 0), (28, 7, -2, 0), (24, -8, 2, -3), (60, 15, -2, -4)]:
            matrix = [[d * (i == j) + a * (tuple(sorted((i, j))) in edges)
                       + b + c * len(lab[i] & lab[j]) for j in ids] for i in ids]
            results.append(psd(matrix))
        print(axis, *results)
    assert seen == set(range(7))


if __name__ == '__main__':
    audit(*map(Path, sys.argv[1:]))
