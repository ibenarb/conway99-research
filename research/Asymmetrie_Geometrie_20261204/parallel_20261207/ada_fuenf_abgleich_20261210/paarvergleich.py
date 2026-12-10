from pathlib import Path
from zipfile import ZipFile
from itertools import combinations
import json
import sys

archives = Path(sys.argv[1])
labels = [set(p) for p in combinations(range(14), 2) if p[0] // 2 != p[1] // 2]
def data(z, name):
    return json.loads(z.read(name))
def rows(doc):
    result = [set() for _ in labels]
    for a, b in doc['edges']:
        result[a].add(b)
        result[b].add(a)
    return result
def count(g, a, b):
    return len(labels[a] & labels[b]) + len(g[a] & g[b]) + int(b in g[a])
with ZipFile(next(archives.glob('*Ada_Typ65_Ankerdreieck_Ergebnis*.zip'))) as z:
    objects = data(z, 'RESTKANTEN.json')
    assert len(objects) == 156
    for key, doc in objects.items():
        g = rows(doc)
        inner = {tuple(p) for p in combinations(sorted(doc['N']), 2) if p[1] in g[p[0]]}
        assert inner == {tuple(map(int, key.split(',')))}
        assert all(count(g, a, b) <= 2 for a, b in combinations(range(84), 2))
    print('156 distinct residual edges checked against neighbourhood and known caps')
with ZipFile(next(archives.glob('*Ada_Typ65_Paar75_83_Ergebnis*.zip'))) as z:
    old = rows(data(z, 'MIX82_NEAR.json'))
    for name in ['K5.json', 'X61.json', 'XEDGE.json']:
        doc = data(z, name)
        g = rows(doc)
        full = set(doc['full'])
        exact = set(combinations(sorted(full), 2))
        exact.update(tuple(sorted((14, u))) for u in doc['fixed'] if u != 14)
        exact.update(tuple(sorted((36, u))) for u in range(84) if u != 36 and labels[u] & {2, 3})
        assert len(exact) == 126 and all(count(g, *pair) == 2 for pair in exact)
        changed = sorted(u for u in full if old[u] != g[u])
        if name != 'XEDGE.json':
            assert changed == [23, 41, 52, 53, 55]
        print(name, '126 exact equations, changed rows', changed)
