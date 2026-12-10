"""Andere Zählung: historische Quelltypen einzeln und tatsächliche 26er-Komponenten."""
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
CAT = HERE.parent / 'wurzeltransport_katalog_20261208'
sys.path.insert(0,str(CAT))
from katalog import ADRESSEN
from rollentausch import automorphismen, TERM, wege


def all_pairs(items, allowed):
    if not items:
        yield ()
        return
    a = items[0]
    for j,b in enumerate(items[1:], 1):
        if (a,b) in allowed:
            for tail in all_pairs(items[1:j]+items[j+1:], allowed):
                yield ((a,b),) + tail


def components(graph):
    todo = set(range(len(graph)))
    while todo:
        found = {todo.pop()}
        queue = list(found)
        for u in queue:
            for w in graph[u]:
                if w not in found:
                    found.add(w)
                    todo.remove(w)
                    queue.append(w)
        yield found


def inspect(mask):
    edges = [e for i,e in enumerate(ADRESSEN) if mask >> i & 1]
    _, rings = wege(edges)
    # A separated cubic component avoids all four terminal labels and contains whole cycles.
    possible = False
    for n in range(1,len(rings)+1):
        for subset in combinations(rings,n):
            union = set().union(*subset)
            if len(union) in (4,6) and all((a^1) in union for a in union):
                possible = True
    if not possible:
        return 0,0,False
    fixed = [set() for _ in range(26)]
    for a in range(0,14,2):
        fixed[a].add(a+1)
        fixed[a+1].add(a)
    for i,(a,b) in enumerate(edges,14):
        fixed[a].add(i)
        fixed[b].add(i)
        fixed[i].update((a,b))
    # Common labels meet their matching partner in the second root's star as well.
    # This edge is already the incidence to the unique contact containing that label.
    pool = tuple(i+14 for i,e in enumerate(edges) if 0 not in e and 2 not in e)
    allowed = {(i,j) for i,j in combinations(pool,2) if set(edges[i-14]).isdisjoint(edges[j-14])}
    bad = set()
    count = 0
    for matching in all_pairs(pool,allowed):
        count += 1
        for a,b in matching:
            fixed[a].add(b)
            fixed[b].add(a)
        if any(len(part) in (8,12) and all(len(fixed[a])==3 for a in part)
               for part in components(fixed)):
            bad.add(frozenset(matching))
        for a,b in matching:
            fixed[a].remove(b)
            fixed[b].remove(a)
    actions = []
    pos = {e:i for i,e in enumerate(edges,14)}
    for g in automorphismen(set(edges),TERM,set(edges),TERM):
        if all(g[i^1] == (g[i]^1) for i in range(14)):
            actions.append({i:pos[tuple(sorted((g[a],g[b])))] for (a,b),i in pos.items()})
    raw, orbits = len(bad),0
    while bad:
        rep = next(iter(bad))
        orbit = {frozenset(tuple(sorted((g[a],g[b]))) for a,b in rep) for g in actions}
        assert orbit <= bad
        bad.difference_update(orbit)
        orbits += 1
    return raw,orbits,raw==count


def main():
    with (CAT/'root_zuordnung.csv').open() as f:
        rows=list(csv.DictReader(f))
    out=[]
    for row in rows:
        raw,orbits,all_bad=inspect(int(row['mask'],16))
        if raw:
            out.append(dict(root=int(row['ROOT8105_id']), familie=int(row['familie']), roh=raw, bahnen=orbits, voll=all_bad))
    sums=dict(roottypen=len(out),volle_roottypen=sum(r['voll'] for r in out),
              roh=sum(r['roh'] for r in out),geordnet=sum(r['bahnen'] for r in out))
    ref=json.loads((HERE/'rahmenzahlen.json').read_text())
    for r in ref['familien']:
        assert sum(t['bahnen'] for t in out if t['familie']==r['familie']) == r['ausgeschlossen']
    (HERE/'rootzahlen.json').write_text(json.dumps(dict(summen=sums,roottypen=out),indent=2)+'\n')
    print(sums)


if __name__ == '__main__':
    main()
