"""Fügt direkt geprüfte Zeilenfolgen an beiden Kantenenden hinzu."""
import argparse
import json

from pathlib import Path
from formel import frame, encode

HERE = Path(__file__).resolve().parent


def generate(graph, output):
    name = graph.name.split('_')[0]
    data = json.loads((HERE / (name + '.json')).read_text())
    S, O, links = frame(graph)
    pairs, n, clauses = encode(S, O, links, O)
    index = {e: k for k, e in enumerate(pairs, 1)}
    group = [tuple(range(243))]
    seen = set(group)
    for p in group:
        for g in data['symmetry']['generators']:
            q = tuple(g[i] for i in p)
            if q not in seen:
                seen.add(q)
                group.append(q)
    def variable(a, b):
        return index[tuple(sorted((a, b)))]
    cuts = set()
    for u, v in ((8, 17), (17, 8)):
        r = data['rows'][str(u)]

        # These sets and all their images are candidates for valid implications.
        # The independent verifier proves each source implication from one CD column.
        for p in group:
            cond = [variable(p[u], p[a]) for a in r['additional']]
            cuts.add(tuple(sorted([-x for x in cond] + [variable(p[u], p[v])])))
    clauses.extend(sorted(cuts))
    with output.open('w', encoding='ascii', newline='\n') as f:
        f.write(f'p cnf {n} {len(clauses)}\n')
        for c in clauses:
            f.write(' '.join(map(str, (*c, 0))) + '\n')
    print(name, len(cuts), n, len(clauses))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph', type=Path)
    parser.add_argument('cnf', type=Path)
    args = parser.parse_args()
    generate(args.graph, args.cnf)
