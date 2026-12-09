"""Exakte Projektion auf die sechs internen Kanten jeder der 21 Zellen."""
import ast
import csv
import gzip
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

CELLS = list(combinations(range(7), 2))
PAIRS = list(combinations(range(4), 2))
ADDR = [p for p in combinations(range(14), 2) if p[0] // 2 != p[1] // 2]


def local_domain(cell, family_ids, short_paths):
    a, b = cell
    corners = list(product((2*a, 2*a+1), (2*b, 2*b+1)))
    masks = []
    for i, (x, y) in enumerate(corners):
        labels = (x, x ^ 1, y, y ^ 1)
        choices = set()
        for swap in (0, 2):
            neighbors = {tuple(sorted((labels[s ^ swap], labels[t ^ swap])))
                         for s, t in short_paths[family_ids[ADDR.index((x,y))]]}
            assert neighbors.issubset(corners) and (x, y) not in neighbors
            choices.add(sum(1 << corners.index(v) for v in neighbors))
        masks.append(choices)
    return tuple(m for m in range(64) if all(
        sum(1 << (j if i == k else k) for e, (k,j) in enumerate(PAIRS)
            if m >> e & 1 and i in (k,j)) in masks[i] for i in range(4)))


@lru_cache(None)
def demand(mask, side):
    # Two own matching edges (one per label), and cross edges of the permutation.
    groups = ((0,1),(2,3)) if side == 0 else ((0,2),(1,3))
    present = [1 if mask >> PAIRS.index(pair) & 1 else 0 for pair in groups]
    cross = mask.bit_count() - sum(present)
    assert 0 <= cross <= 2
    return 1-present[0], 1-present[1], 2-cross


def passes(axis, cells, masks):
    residual = [demand(m,c.index(axis)) for c,m in zip(cells,masks)]
    a, b, targets = zip(*residual)
    return sum(a) != 1 and sum(b) != 1 and 2*max(targets) <= sum(targets)


def screen(data):
    with (data/'familien.csv').open() as f:
        paths = {int(r['familie']): [(s,t) for n,s,t in ast.literal_eval(r['pfade_mit_endrollen']) if n==2]
                 for r in csv.DictReader(f)}
    by_center = {}
    with gzip.open(data/'relaxation.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            by_center.setdefault(int(r['y']), {})[int(r['address'])] = int(r['family'])
    results = []
    for y, families in sorted(by_center.items()):
        assert len(families) == 84
        domains = {c: local_domain(c, families, paths) for c in CELLS}
        for a in range(7):
            cells = [c for c in CELLS if a in c]
            combos = list(product(*(domains[c] for c in cells)))
            valid = [t for t in combos if passes(a, cells, t)]
            witness = ' '.join(map(str,valid[0])) if valid else ''
            results.append((y,a,len(combos),len(valid),witness))
    return results


if __name__ == '__main__':
    rows = screen(Path(sys.argv[1]))
    with Path(sys.argv[2]).open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(('y','achse','zellgraph_tupel','nach_sternbedingungen','erstes_tupel'))
        w.writerows(rows)
    print('Achsen',len(rows),'leer',sum(r[3]==0 for r in rows),
          'Mittelpunkte mit leerer Achse',len({r[0] for r in rows if not r[3]}))
    print('Mittelpunkt 0:',[r for r in rows if r[0]==0])
    print('Verteilung ueber alle Achsen:', sorted(Counter(r[3] for r in rows).items())[:18])
