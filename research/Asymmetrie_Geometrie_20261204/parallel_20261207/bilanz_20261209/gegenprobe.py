"""Rekonstruiert die Zellgraphen aus Seitengraden und prueft die Sternzahlen."""
import ast
import csv
import gzip
import json
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path


def match_count(ends, local_edges):
    @lru_cache(None)
    def count(free):
        if not free:
            return 1
        x, *rest = free
        return sum(count(tuple(j for j in rest if j != v)) for v in rest
                   if (v == (x ^ 1)) == ((min(x,v), max(x,v)) in local_edges)
                   and all(x not in e and v not in e for e in local_edges if e != (min(x,v),max(x,v))))
    return count(tuple(ends))


def main(data, table, output):
    with (data/'familien.csv').open() as f:
        flag = {}
        for r in csv.DictReader(f):
            paths = [set((u,v)) for n,u,v in ast.literal_eval(r['pfade_mit_endrollen']) if n==2]
            flag[int(r['familie'])] = (sum(x in ({0,3},{1,2}) for x in paths), {1,3} in paths)
    with gzip.open(data/'relaxation.csv.gz','rt') as f:
        rows = {(int(r['y']), int(r['address'])):(int(r['family']),int(r['outer_mask'],16))
                for r in csv.DictReader(f)}
    addresses = [p for p in combinations(range(14),2) if p[0]//2 != p[1]//2]
    with table.open() as f:
        axes = {(int(r['y']),int(r['achse'])):r for r in csv.DictReader(f)}
    summary, single = Counter(), []
    checked = 0
    for y in range(99):
        cells = {}
        for i,j in combinations(range(7),2):
            corners = list(product(range(2*i,2*i+2),range(2*j,2*j+2)))
            ids = [addresses.index(v) for v in corners]
            side = [(0,1),(0,2),(1,3),(2,3)]
            cand = []
            f = [flag[rows[y,k][0]] for k in ids]
            for sides in product((0,1), repeat=4):
                edges = {p for p,b in zip(side,sides) if b}
                if any(sum(h in e for e in edges)!=f[h][0] or f[h][1]!=f[3-h][1] for h in range(4)):
                    continue
                edges.update((h,3-h) for h in (0,1) if f[h][1])
                cand.append(edges)
            assert len(cand)==1
            only, = cand
            for u,v in combinations(range(4),2):
                assert (rows[y,ids[u]][1] >> ids[v] & 1) == (rows[y,ids[v]][1] >> ids[u] & 1) == ((u,v) in only)
            cells[i,j] = sum(1 << k for k,e in enumerate(combinations(range(4),2)) if e in only)
            checked += 1
        for a in range(7):
            incident = sorted(c for c in cells if a in c)
            reported = axes[y,a]
            assert list(map(int,reported['erstes_tupel'].split())) == [cells[c] for c in incident]
            assert int(reported['zellgraph_tupel']) == int(reported['nach_sternbedingungen']) == 1
            for s in (2*a,2*a+1):
                ends = [b for b in range(14) if b//2!=a]
                local_edges = []
                for v in ends[::2]:
                    h,k = [addresses.index(tuple(sorted((s,b)))) for b in (v,v+1)]
                    if rows[y,h][1] >> k & 1:
                        local_edges.append((v,v+1))
                n = match_count(ends,tuple(local_edges))
                summary[n] += 1
                if n == 1:
                    single.append([y,s])
    patterns = {}
    for n in (12,24):
        classes = {}
        for y in range(99):
            ids = tuple(rows[y,i][0] for i in range(n))
            classes.setdefault(ids,[]).append(y)
        patterns[str(n)] = {'anzahl':len(classes),'klasse_0':next(p for p in classes.values() if 0 in p)}
    assert single == [[y,0] for y in range(98)]
    assert summary == {1:98, 8:98, 544:294, 6040:896}
    assert patterns['12']['klasse_0']==list(range(98))
    result = {'zellen':checked,'achsen':len(axes),'matchings_pro_stern':dict(sorted(summary.items())),
              'identische_familienlisten':patterns,'eindeutige_sterne':single}
    output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(checked, len(axes), sorted(summary.items()), [(n,p['anzahl']) for n,p in patterns.items()])


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
