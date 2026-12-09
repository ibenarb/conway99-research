"""Alle Tausche und Stabilisatoren des geordneten Wurzelpaars am festen H,C."""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path


def bijections(graph, left, right):
    while True:
        def signatures(colors):
            return [(c, tuple(sorted(colors[j] for j in graph[i]))) for i,c in enumerate(colors)]
        a, b = signatures(left), signatures(right)
        if Counter(a) != Counter(b):
            return
        idx = {s:i for i,s in enumerate(sorted(set(a)))}
        old_count = len(set(left))
        left, right = [idx[s] for s in a], [idx[s] for s in b]
        if len(idx) == old_count:
            break
    counts = Counter(left)
    tied = [(n,c) for c,n in counts.items() if n > 1]
    if not tied:
        inverse = {c:j for j,c in enumerate(right)}
        p = [inverse[c] for c in left]
        assert all({p[j] for j in graph[i]} == graph[p[i]] for i in range(len(p)))
        yield p
        return
    _, color = min(tied)
    marker = len(counts)
    left[left.index(color)] = marker
    for j,c in enumerate(right):
        if c == color:
            new = right.copy()
            new[j] = marker
            yield from bijections(graph,left,new)


def compare(file):
    edges = {tuple(sorted(map(int,line.split()))) for line in file.read_text().splitlines()}
    graph = [set() for _ in range(243)]
    for u,v in edges:
        graph[u].add(v)
        graph[v].add(u)
    assert all(len(n)==22 for n in graph)
    assert all(len(graph[u] & graph[v]) == 2-int((u,v) in edges) for u,v in combinations(range(243),2))
    S = {0,4} | graph[0] | graph[4]
    outer = {e for e in edges if S.isdisjoint(e)}
    assert (len(S),len(outer)) == (44,1809) and (8,17) in outer
    skeleton = [n if i in S else n&S for i,n in enumerate(graph)]
    left = [0 if i==0 else 1 if i==4 else 2 if i in S else 3 for i in range(243)]
    out = {}
    for swap in (False,True):
        right = left.copy()
        if swap:
            right[0],right[4] = right[4],right[0]
        stats, example = Counter(), {}
        for p in bijections(skeleton,left,right):
            assert (p[0],p[4]) == ((4,0) if swap else (0,4))
            lost = sum(v not in graph[u] for u,v in ((p[i],p[j]) for i,j in outer))
            bit = int(p[17] in graph[p[8]])
            stats[lost,bit] += 1
            example.setdefault((lost,bit),p)
        out['tausch' if swap else 'fest'] = [
            dict(verloren=l,bit_8_17=t,anzahl=n,beispiel=example[l,t]) for (l,t),n in sorted(stats.items())]
        print(file.stem,swap,sorted(stats.items()),flush=True)
    return out


if __name__ == '__main__':
    data = Path(sys.argv[1])
    results = {name:compare(data/(name+'_243.edges')) for name in ('bvls','djematene')}
    Path(sys.argv[2]).write_text(json.dumps(results,separators=(',',':'))+'\n',encoding='utf-8')
