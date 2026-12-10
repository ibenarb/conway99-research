"""Burnside-Zählung für isolierte kubische Teilmengen auf vier oder sechs Labels."""
import csv
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAT = HERE.parent / 'wurzeltransport_katalog_20261208'
sys.path.insert(0, str(CAT))
from katalog import ADRESSEN, sortpaar
from rollentausch import TERM, automorphismen, dual, farbungen, wege


def subset_masks(edges):
    paths, rings = wege(edges)
    result = []
    for n in range(1, len(rings) + 1):
        for chosen in combinations(rings, n):
            left = set().union(*map(set, chosen))
            if len(left) in (4, 6):
                right = {i for i, pair in enumerate(sorted(edges)) if pair[0] in left and pair[1] in left}
                assert len(right) == len(left)
                result.append((left, right))
    return result


def signatures(matchings, subsets):
    return [sum(1 << i for i, part in enumerate(subsets)
                if all((a in part) == (b in part) for a, b in m)) for m in matchings]


def image(g, matching):
    return frozenset(sortpaar(g[a], g[b]) for a, b in matching)


def fixed(g, matchings, tags):
    if all(a == b for a, b in enumerate(g)):
        return Counter(tags)
    return Counter(tag for m, tag in zip(matchings, tags)
                   if all(sortpaar(g[a], g[b]) in m for a, b in m))


def compute(row, mask):
    edges = {p for j, p in enumerate(ADRESSEN) if mask >> j & 1}
    subsets = subset_masks(edges)
    if not subsets:
        return 0, 0
    rear, term2, back = dual(edges)
    u, v = farbungen(edges, TERM), farbungen(rear, term2)
    a = signatures(u, [p[0] for p in subsets])
    b = signatures(v, [p[1] for p in subsets])
    ordered_sum = fixed_swap_sum = size = 0
    edge_list = sorted(edges)
    pos = {e:i for i,e in enumerate(edge_list)}
    for g in automorphismen(edges, TERM, edges, TERM):
        g2 = tuple(pos[sortpaar(g[i], g[j])] for i,j in edge_list) + (12 + g[0]//2, 12 + g[2]//2)
        left, right = fixed(g, u, a), fixed(g2, v, b)
        ordered_sum += sum(n*m for key,n in left.items() for tag,m in right.items() if key & tag)
        size += 1
    assert size == int(row['rahmenstabilisator']) and ordered_sum % size == 0
    vi = {m:i for i,m in enumerate(v)}
    if row['familie'] == row['gegenfamilie']:
        swaps = 0
        for g in automorphismen(edges, TERM, rear, term2):
            h = tuple(back[sortpaar(g[i], g[j])] for i,j in edge_list) + (2*(g[0]-12), 2*(g[2]-12))
            square = tuple(h[g[i]] for i in range(14))
            swaps += 1
            for m, tag in zip(u,a):
                if tag and image(square,m) == m and tag & b[vi[image(g,m)]]:
                    fixed_swap_sum += 1
        assert swaps == size and fixed_swap_sum % size == 0
    return ordered_sum // size, fixed_swap_sum // size


def main():
    with (CAT / 'root_zuordnung.csv').open() as source:
        reps = {r['familie']:int(r['mask'],16) for r in csv.DictReader(source)}
    with (CAT / 'familien.csv').open() as source:
        rows = list(csv.DictReader(source))
    results = []
    for row in rows:
        bad, symmetric = compute(row, reps[row['familie']])
        assert symmetric <= min(bad, int(row['lokal_tauschbar']))
        results.append(dict(familie=int(row['familie']), gegenfamilie=int(row['gegenfamilie']),
                            alle=int(row['geordnete_sterne']), ausgeschlossen=bad, davon_tauschbar=symmetric))
    for r in results:
        assert results[r['gegenfamilie']-1]['ausgeschlossen'] == r['ausgeschlossen']
    total = sum(r['ausgeschlossen'] for r in results)
    swap = sum(r['davon_tauschbar'] for r in results)
    assert (total+swap)%2 == 0 and sum(r['alle'] for r in results) == 2677638
    summary = dict(geordnet=total, tauschbar=swap, ungeordnet=(total+swap)//2,
                   familien_mit_ausschluss=sum(r['ausgeschlossen']>0 for r in results),
                   ganze_familien=sum(r['ausgeschlossen']==r['alle'] for r in results))
    (HERE/'rahmenzahlen.json').write_text(json.dumps(dict(summen=summary,familien=results),indent=2)+'\n')
    print(summary)


if __name__ == '__main__':
    main()
