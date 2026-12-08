"""Unabhängige Prüfung der 18 Ausnahmen allein am ungerichteten 28-Ecken-Graphen."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


BASIS = Path(__file__).resolve().parent


def graph(d):
    nb = [set() for _ in range(28)]
    def edge(a,b):
        assert a != b and b not in nb[a]
        nb[a].add(b)
        nb[b].add(a)
    for i in range(14):
        edge(0, 2+i)
    for a,b in [(0,1),(2,3)] + d['linke_paare']:
        edge(2+a,2+b)
    edge(1,2)
    edge(1,4)
    for i,(a,b) in enumerate(d['kontakte']):
        edge(1,16+i)
        edge(16+i,2+a)
        edge(16+i,2+b)
    for i,j in d['rechte_paare']:
        edge(16+i,16+j)
    assert len(nb[0]) == len(nb[1]) == 14 and len(nb[0] & nb[1]) == 2
    for a,b in combinations(range(28),2):
        c = len(nb[a] & nb[b])
        assert c <= 2-(b in nb[a])
        if a < 2:
            assert c == 2-(b in nb[a])
    return nb


def farben(a,b,swap):
    f = [1,2] + [0]*26
    h = [2,1] + [0]*26 if swap else f[:]
    while True:
        teile = {}
        def neu(g, alt):
            sign = [(alt[i],tuple(sorted(alt[j] for j in g[i]))) for i in range(28)]
            return [teile.setdefault(s,len(teile)) for s in sign]
        n,m = neu(a,f),neu(b,h)
        if Counter(n) != Counter(m):
            return None
        if len(set(n)) == len(set(f)):
            return n,m
        f,h = n,m


def abbildungen(a,b,swap):
    paar = farben(a,b,swap)
    if paar is None:
        return
    f,h = paar
    phi = [-1]*28
    def suche(reste):
        if not reste:
            yield tuple(phi)
            return
        i = min(reste,key=lambda j:len(reste[j]))
        for z in reste[i]:
            neu = {j:[k for k in ks if k != z and ((k in b[z]) == (j in a[i]))]
                   for j,ks in reste.items() if j != i}
            if all(neu.values()):
                phi[i] = z
                yield from suche(neu)
    yield from suche({i:[j for j in range(28) if f[i] == h[j]] for i in range(28)})


def ordnung(p):
    z = tuple(range(28))
    q, n = p,1
    while q != z:
        q = tuple(p[i] for i in q)
        n += 1
    return n


def main():
    d = json.loads((BASIS/'ordnung4_belege.json').read_text())
    graphen = [graph(k) for k in d]
    befund = []
    for info,g in zip(d,graphen):
        autos = list(abbildungen(g,g,True))
        assert all(p[0] == 1 and p[1] == 0 and all({p[b] for b in g[a]} == g[p[a]] for a in range(28)) for p in autos)
        h = Counter(ordnung(p) for p in autos)
        assert min(h) == 4 and all(k % 4 == 0 for k in h)
        befund.append(dict(root_id=info['root_id'],tauschordnungen=dict(h),beispiel=next(p for p in autos if ordnung(p)==4)))
    for a,b in combinations(graphen,2):
        assert next(abbildungen(a,b,False),None) is None
        assert next(abbildungen(a,b,True),None) is None
    assert len(graphen) == 18 and len({k['root_id'] for k in d}) == 16
    (BASIS/'ordnung4_direkt.json').write_text(json.dumps(befund,separators=(',',':'))+'\n',encoding='ascii', newline='\n')
    print(len(graphen),'verschiedene Rahmen, alle Tauscher geprüft, Vergleich in beiden Orientierungen')
    print([(d['root_id'], d['tauschordnungen']) for d in befund])


if __name__ == '__main__':
    main()
