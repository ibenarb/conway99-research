"""Recheck every reported spectral zero directly on 25 vertices, using fractions."""
import csv
import json
from pathlib import Path
import sys

from pruefe_achtzeilen_schur import partial_graph
from pruefe_zielselektoren import psd


def feasible(nodes, edges, bit):
    a, b = nodes[-2:]
    graph = edges | ({tuple(sorted((a, b)))} if bit else set())
    for d, e, c in ((44, 11, -2), (27, -9, 1)):
        matrix = [[d * (i == j) + e * (tuple(sorted((i, j))) in graph) + c
                   for j in nodes] for i in nodes]
        if not psd(matrix):
            return False
    return True


if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open() as source:
        rows = list(csv.DictReader(source))
    count = 0
    for row in rows:
        order, _, edges = partial_graph(data[row['typ']])
        for pair in row['nullpaare'].split():
            u, v = map(int, pair.split('-'))
            nodes = order[:23] + [15 + u, 15 + v]
            assert feasible(nodes, edges, 0) and not feasible(nodes, edges, 1)
            count += 1
    print(f'{count} spectral zero pairs verified on both bit choices.')
