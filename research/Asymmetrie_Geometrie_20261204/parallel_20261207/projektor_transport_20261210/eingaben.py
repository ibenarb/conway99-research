"""Liest vollständige Kontrollen und reine Rahmeninstanzen in ein gemeinsames Format."""
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
CAT = BASE / 'wurzeltransport_katalog_20261208'
PAIR = BASE / 'rahmenkopplung_20261208'


def empty_frame(n, vertices, edges, cross):
    h = len(vertices)
    matrix = [[0 if i==j else -1 for j in range(n)] for i in range(n)]
    for i in range(h):
        for j in range(i+1,n):
            val = int((i,j) in edges) if j<h else int(i in cross[j-h])
            matrix[i][j] = matrix[j][i] = val
    return matrix


def control(name):
    source = BASE / 'bilanz_20261209' / 'daten' / (name+'_243.edges')
    neighbors = [set() for _ in range(243)]
    for line in source.read_text().splitlines():
        a,b = map(int,line.split())
        assert a != b and b not in neighbors[a]
        neighbors[a].add(b)
        neighbors[b].add(a)
    for i,j in combinations(range(243),2):
        assert len(neighbors[i] & neighbors[j]) == 2-int(j in neighbors[i])
    assert all(len(s)==22 for s in neighbors)
    frame = sorted({0,4} | neighbors[0] | neighbors[4])
    outer = sorted(set(range(243))-set(frame))
    order = frame + outer
    h = len(frame)
    edges = {(i,j) for i,j in combinations(range(h),2) if order[j] in neighbors[order[i]]}
    cross = [{i for i in range(h) if order[i] in neighbors[v]} for v in outer]
    public = empty_frame(243,frame,edges,cross)
    def reveal(i):
        return [int(v in neighbors[order[i]]) for v in order]
    return public, h, order, reveal


def case99(d,z):
    edges = {(0,i) for i in range(2,16)} | {(1,2),(1,4)}
    for a,b in [(0,1),(2,3)]+list(map(tuple,d['linke_paare'])):
        edges.add((2+a,2+b))
    for k,(a,b) in enumerate(d['kontakte'],16):
        edges.update([(1,k),(2+a,k),(2+b,k)])
    edges.update((16+a,16+b) for a,b in d['rechte_paare'])
    cross=[set(left)|set(right) for left,right in z['paare']]
    matrix=empty_frame(99,list(range(28)),edges,cross)
    for i in range(28):
        assert sum(matrix[i])==14
        for j in range(i):
            assert sum(a*b for a,b in zip(matrix[i],matrix[j]))==2-matrix[i][j]
    return matrix


def cases99():
    ds=json.loads((CAT/'ordnung4_belege.json').read_text())
    zs=json.loads((PAIR/'zeugen.json').read_text())
    return [(f'{i:02}',case99(d,z)) for i,(d,z) in enumerate(zip(ds,zs),1)]


def rational_rank(rows):
    from fractions import Fraction
    base={}
    for row in rows:
        v=list(map(Fraction,row))
        for i,b in sorted(base.items()):
            if v[i]:
                t=v[i]
                v=[x-t*y for x,y in zip(v,b)]
        pivot=next((i for i,x in enumerate(v) if x),None)
        if pivot is not None:
            base[pivot]=[x/v[pivot] for x in v]
    return len(base)
