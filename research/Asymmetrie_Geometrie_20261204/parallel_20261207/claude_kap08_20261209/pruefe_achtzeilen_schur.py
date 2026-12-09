"""Exact one- and two-vertex spectral tests for fixed 7+8 templates."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys


ADDRESSES = [p for p in combinations(range(14), 2) if p[0] // 2 != p[1] // 2]


def partial_graph(masks):
    marked = sorted(map(int, masks))
    rest = sorted(set(range(84)) - set(marked))
    edges = {(0, i + 1) for i in range(14)}
    edges.update((i + 1, i + 2) for i in range(0, 14, 2))
    edges.update((i + 1, 15 + v) for v, pair in enumerate(ADDRESSES) for i in pair)
    for v in marked:
        mask = int(masks[str(v)], 16)
        neighbors = {w for w in range(84) if mask >> w & 1}
        assert mask.bit_length() <= 84 and len(neighbors) == 12
        assert neighbors.isdisjoint(marked)
        edges.update(tuple(sorted((15 + v, 15 + w))) for w in neighbors)
    assert len(marked) == 8
    order = list(range(15)) + [15 + v for v in marked + rest]
    return order, rest, edges


def test_form(order, edges, diag, edge, constant):
    # Unknown edges are set to zero temporarily. Pivot only on the 23 known rows.
    mat = [[diag * (v == w) + constant + edge * (tuple(sorted((v, w))) in edges)
            for w in order] for v in order]
    denominator = 1
    for k in range(23):
        pivot = mat[k][k]
        if pivot < 0 or (pivot == 0 and any(mat[k][k+1:])):
            return None
        if pivot == 0:
            continue
        for i in range(k + 1, len(order)):
            cross = mat[k][i]
            row = mat[i]
            pivot_row = mat[k]
            for j in range(i, len(order)):
                # The Bareiss identity gives exact division, also after a skipped null pivot.
                row[j] = (pivot * row[j] - cross * pivot_row[j]) // denominator
        denominator = pivot
    if any(mat[i][i] < 0 for i in range(23, len(order))):
        return None
    allowed = []
    for i, j in combinations(range(23, len(order)), 2):
        product = mat[i][i] * mat[j][j]
        inner = mat[i][j]
        zero = inner**2 <= product
        one = (inner + denominator * edge)**2 <= product
        allowed.append(int(zero) + 2 * int(one))
    return allowed


def results(source):
    data = json.loads(source.read_bytes())
    for kind in sorted(data, key=int):
        order, rest, edges = partial_graph(data[kind])
        plus = test_form(order, edges, 44, 11, -2)
        minus = test_form(order, edges, 27, -9, 1)
        if plus is None or minus is None:
            yield [kind, 'early', '', '', '', '', '', '', '', '', '']
            continue
        values = [a & b for a, b in zip(plus, minus, strict=True)]
        counts = [values.count(v) for v in range(4)]
        assert sum(counts) == 2850
        pairs = list(combinations(rest, 2))
        example = next((f'{u}-{v}' for (u, v), a in zip(pairs, values) if a == 0), '')
        marked = {int(v): int(m, 16) for v, m in data[kind].items()}
        spectral = [pair for pair, bits in zip(pairs, values) if bits == 1]
        def known_common(u, v):
            return (len(set(ADDRESSES[u]) & set(ADDRESSES[v]))
                    + sum(((mask >> u) & (mask >> v) & 1) for mask in marked.values()))
        additional = [pair for pair in spectral if known_common(*pair) < 2]
        impossible = [pair for pair in pairs if known_common(*pair) > 2]
        yield [kind, 'pair', *counts, example, len(additional),
               ' '.join(f'{u}-{v}' for u, v in spectral), len(impossible),
               ' '.join(f'{u}-{v}' for u, v in impossible)]


if __name__ == '__main__':
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['typ', 'stufe', 'kein_bit', 'nur_null', 'nur_eins', 'beide',
                     'erstes_konfliktpaar', 'null_bei_weniger_als_zwei_gemeinsamen', 'nullpaare',
                     'mehr_als_zwei_gemeinsame', 'konfliktpaare_gemeinsame'])
    writer.writerows(results(Path(sys.argv[1])))
