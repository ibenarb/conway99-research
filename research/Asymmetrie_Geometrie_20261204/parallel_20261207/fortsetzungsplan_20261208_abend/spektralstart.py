"""Bestimmt die möglichen Eigenraumdimensionen am festen Zweiwurzelrahmen."""
import argparse
import csv
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import sys


def rang(matrix):
    a = [row[:] for row in matrix]
    oben = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(oben, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[oben], a[pivot] = a[pivot], a[oben]
        for i in range(oben + 1, len(a)):
            u, v = a[oben][j], a[i][j]
            if not v:
                continue
            teiler = gcd(u, v)
            zeile = [(u // teiler) * y - (v // teiler) * x for x, y in zip(a[oben], a[i])]
            inhalt = gcd(*zeile)
            a[i] = [x // inhalt for x in zeile] if inhalt > 1 else zeile
        oben += 1
        if oben == len(a):
            break
    return oben


def analyse(g, s, n, k, plus, minus, rand):
    h = [[int(j in g[i]) for j in s] for i in s]
    cct = [[(k-2)*int(i == j) + 2 - h[u][v] - len((g[i] & g[j]).intersection(s))
            for v, j in enumerate(s)] for u, i in enumerate(s)]
    assert cct == [[len(a & b) for b in rand] for a in rand]
    rang_c = rang(cct)
    rang_plus = rang([[n*(x-minus*int(i==j))-(k-minus) for j,x in enumerate(row)] for i,row in enumerate(h)])
    rang_minus = rang([[n*(plus*int(i==j)-x)+(k-plus) for j,x in enumerate(row)] for i,row in enumerate(h)])
    mult_plus, rest = divmod(-k-(n-1)*minus, plus-minus)
    assert rest == 0
    d_plus = mult_plus-rang_plus
    d_minus = n-1-mult_plus-rang_minus
    assert d_plus >= 0 and d_minus >= 0 and d_plus+d_minus == n-len(s)-rang_c
    return [rang_c,n-len(s)-rang_c,d_plus,d_minus]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('daten',type=Path)
    basis = parser.parse_args().daten.resolve()
    sys.path.insert(0,str(basis))
    from direktpruefung import graph
    rahmen = json.loads((basis/'ordnung4_belege.json').read_text('utf8'))
    zeugen = json.loads((basis/'zeugen.json').read_text('utf8'))
    assert len(rahmen) == len(zeugen) == 18
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['graph','rahmen','root_id','rang_C','dim_Kern_C','dim_positiv','dim_negativ'])
    for nr,(d,z) in enumerate(zip(rahmen,zeugen),1):
        assert z['rahmen'] == nr and d['root_id'] == z['root_id']
        g = graph(d)
        rand = [set() for i in range(28)]
        for t,(a,b) in enumerate(z['paare'],28):
            for i in set(a+b):
                rand[i].add(t)
        out.writerow(['99',nr,d['root_id'],*analyse(g,list(range(28)),99,14,3,-4,rand)])
    for name in ('bvls_243','djematene_243'):
        g = [set() for i in range(243)]
        for line in (basis/(name+'.edges')).read_text('ascii').splitlines():
            i,j = map(int,line.split())
            g[i].add(j)
            g[j].add(i)
        assert all(len(nachbarn)==22 for nachbarn in g)
        assert all(len(g[i]&g[j])==2-int(i in g[j]) for i,j in combinations(range(243),2))
        s = sorted({0,4} | g[0] | g[4])
        rand = [g[i]-set(s) for i in s]
        out.writerow([name,'(0,4)','',*analyse(g,s,243,22,4,-5,rand)])


if __name__ == '__main__':
    main()
