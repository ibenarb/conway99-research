"""Überprüft Restprojektoren, Blockgleichungen und eine rationale Alternative ganzzahlig."""
import json
from functools import reduce
from math import gcd
from eingaben import HERE,control
from gram import from_frame


def normalize(m,d):
    factor=d
    for row in m:
        factor=reduce(gcd,row,factor)
    return [[x//factor for x in row] for row in m],d//factor


def product(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def certify(name):
    matrix,h,ids,reveal=control(name)
    n=len(ids)
    full=[reveal(i) for i in range(n)]
    c=[row[h:] for row in matrix[:h]]
    block=[row[h:] for row in full[h:]]
    H=[row[:h] for row in matrix[:h]]
    m=len(block)
    sgn=from_frame(matrix,h,22)
    projections=[]
    for g in sgn:
        raw=[[g.base[i][j]+g.det*g.adjacency*block[i][j] for j in range(m)] for i in range(m)]
        p,d=normalize(raw,g.det*g.gap)
        p2=product(p,p)
        assert all(p2[i][j]==d*p[i][j] for i in range(m) for j in range(m))
        assert not any(sum(row) for row in p) and not any(any(row) for row in product(c,p))
        assert sum(p[i][i] for i in range(m))==d*(g.rank_limit-g.rank)
        eig=-5 if g is sgn[0] else 4
        dp=product(block,p)
        assert all(dp[i][j]==eig*p[i][j] for i in range(m) for j in range(m))
        projections.append((p,d))
    assert not any(any(r) for r in product(projections[0][0],projections[1][0]))

    # Vollständige Prüfung einer rationalen hohlen Alternative aus der publizierten Viererrelation.
    w=[int(ids[j] in (10,21))-int(ids[j] in (12,19)) for j in range(h,n)]
    assert sum(w)==0 and sum(x*x for x in w)==4 and all(sum(x*y for x,y in zip(row,w))==0 for row in c)
    dw=[sum(x*y for x,y in zip(row,w)) for row in block]
    u=[x+y for x,y in zip(dw,w)]
    alt=[[2*block[i][j]-w[i]*u[j]-u[i]*w[j] for j in range(m)] for i in range(m)]
    assert all(alt[i][i]==0 for i in range(m)) and min(map(min,alt))==-1
    assert all(sum(alt[i])==2*(22-sum(row[i] for row in c)) for i in range(m))
    Hc=product(H,c)
    cd=product(c,alt)
    assert all(cd[i][j]==2*(2-c[i][j]-Hc[i][j]) for i in range(h) for j in range(m))
    ctc=product(list(zip(*c)),c)
    d2=product(alt,alt)
    assert all(d2[i][j]+2*alt[i][j]==4*(20*(i==j)+2-ctc[i][j]) for i in range(m) for j in range(m))
    return dict(projektor_nenner=[x[1] for x in projections],rest_raenge=[g.rank_limit-g.rank for g in sgn],
                alternative_geaenderte_paare=sum(alt[i][j]!=2*block[i][j] for i in range(m) for j in range(i)),
                min_alternative_doppelt=min(map(min,alt)),max_alternative_doppelt=max(map(max,alt)))


if __name__=='__main__':
    out={name:certify(name) for name in ('bvls','djematene')}
    (HERE/'matrixpruefung.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
