"""Second check: enumerate eight-sets inducing at most one edge in the original graph."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

from pruefe_gleichheit import graph6


def witnesses(graph):
    out = {}
    def visit(selected, first, edge):
        if len(selected) == 8:
            assert edge is not None, ('independent eight', selected)
            out.setdefault(edge, selected)
            return
        for u in range(first, len(graph) - (8 - len(selected)) + 1):
            neighbors = graph[u].intersection(selected)
            if len(neighbors) + int(edge is not None) > 1:
                continue
            visit(selected + (u,), u + 1, (next(iter(neighbors)), u) if neighbors else edge)
    visit((), 0, None)
    return out


def check(folder, table):
    with table.open() as f:
        rows = list(csv.DictReader(f))
    result = {}
    for row in rows:
        t, i = int(row['dreiecke']), int(row['graph6_zeile'])
        g = graph6((folder / f'q36t{t}.g6').read_text('ascii').splitlines()[i-1])
        certs = witnesses(g)
        size = sum(map(len, g)) // 2
        assert size - len(certs) == int(row['unkritische_kanten'])
        if size == len(certs):
            for edge, eight in certs.items():
                assert [pair for pair in combinations(eight, 2) if pair[1] in g[pair[0]]] == [edge]
            result[f'{t},{i}'] = {f'{u},{v}': eight for (u, v), eight in sorted(certs.items())}
    assert len(rows) == 41 and len(result) == 8
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    check(*map(Path, sys.argv[1:]))
