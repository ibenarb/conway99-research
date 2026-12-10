"""Erzeugt kleine direkt prüfbare Negativzeugen für Zwei-Spalten-Regeln."""
import json
from functools import reduce
from itertools import combinations
from math import gcd
from eingaben import HERE,CAT
from root1 import data
from spaltenpaare import mat_h,Form


def proof(h,cols,val):
    n=len(h)
    a=[h[i]+[int(i in c) for c in cols] for i in range(n)]
    a += [[int(i in c) for i in range(n)]+([0,val] if j==0 else [val,0]) for j,c in enumerate(cols)]
    for i,j in combinations(range(n+2),2):
        actual=sum(p*q for p,q in zip(a[i],a[j]))
        if actual>2-a[i][j]:
            return dict(art='zu_viele_gemeinsame',paar=[i,j],zahl=actual)
    for negative in (True,False):
        f=Form(h,negative)
        p,q=map(f.project,cols)
        off=f.off(p,cols[1],val)
        if off*off<=p[2]*q[2]: continue
        if p[2]:
            outer=(-off,p[2])
        else:
            outer=(-(q[2]+1)*(1 if off>0 else -1),1)
        w=[-(outer[0]*i+outer[1]*j) for i,j in zip(p[0],q[0])]+[f.den*t for t in outer]
        divisor=reduce(gcd,w)
        w=[t//divisor for t in w]
        value=f.diag*sum(t*t for t in w)+f.c*sum(w)**2+f.b*sum(w[i]*a[i][j]*w[j] for i in range(n+2) for j in range(n+2))
        assert value<0
        return dict(art='quadratisch',spektrum='minus' if negative else 'plus',vektor=w,wert=value)
    raise AssertionError('Kein Widerspruch')


def main():
    allproof=[]
    for key in ('root1','13'):
        d=data() if key=='root1' else json.loads((CAT/'ordnung4_belege.json').read_text())[12]
        h=mat_h(d)
        samples=json.loads((HERE/('spaltentypen_'+key+'.json')).read_text())['beispiele']
        for mark,item in samples.items():
            cols=[item['spalte_u'],item['spalte_v']]
            after=int(mark[-1])
            forbidden={str(x):proof(h,cols,x) for x in (0,1) if not (after>>x)&1}
            allproof.append(dict(rahmen=key,rahmenkanten=[p for p in combinations(range(28),2) if h[p[0]][p[1]]],
                                 spalten=cols,regel=mark,widerlegt=forbidden))
    (HERE/'zweispalten_belege.json').write_text(json.dumps(allproof,indent=2)+'\n')
    print([(a['rahmen'],a['regel'],[(x,b.get('wert',b.get('zahl'))) for x,b in a['widerlegt'].items()]) for a in allproof])


if __name__=='__main__':
    main()
