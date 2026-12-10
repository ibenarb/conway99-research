"""Canonical input from H and its address lists, without a seed permutation."""
from pathlib import Path
from itertools import product
import sys
import json

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'projektor_transport_20261210'
sys.path.insert(0,str(OLD))
from root1 import data,instanz
from eingaben import control


def model(addresses,private,margin):
    left,right=[sorted(tuple(sorted(p)) for p in side) for side in addresses]
    common=sorted(set(x for p in left for x in p)&set(x for p in right for x in p))
    assert len(common)==2
    def split(side,labels):
        plain=[p for p in side if not set(p)&set(common)]
        ordinary=[tuple(labels.index(x) for x in p) for p in plain]
        colors=[[labels.index(x) for p in side if c in p for x in p if x!=c] for c in common]
        return plain,ordinary,colors
    ln,l,lc=split(left,private[0])
    rn,r,rc=split(right,private[1])
    target=[margin[i:i+len(private[1])] for i in range(0,len(margin),len(private[1]))]
    degree=[sum(all(target[a][b] for a in p for b in q) for q in r) for p in l]
    # Start on a shortest star. Tie-break by total initial domain size, then label.
    pivot=min(range(len(target)),key=lambda a:(sum(a in p for p in l),sum(n for p,n in zip(l,degree) if a in p),a))
    order=sorted(range(len(l)),key=lambda i:(pivot not in l[i],degree[i],ln[i]))
    return dict(l=[l[i] for i in order],r=r,lc=lc,rc=rc,t=target,focus=pivot,
                left=[ln[i] for i in order],right=rn,private=private)


def root():
    sides,private,t=instanz(data())
    return model(sides,private,t)


def positive(name):
    m,h,order,_=control(name)
    x,y=order.index(0),order.index(4)
    la,lb=[{i for i in range(h) if m[z][i]==1} for z in (x,y)]
    private=[sorted(la-lb),sorted(lb-la)]
    z=[(tuple(sorted(i for i in la if m[i][v])),tuple(sorted(j for j in lb if m[j][v]))) for v in range(h,len(m))]
    t=[2-m[i][j]-sum(m[i][k]*m[j][k] for k in range(h)) for i,j in product(*private)]
    return model(list(zip(*z)),private,t),dict(z)


def export():
    s=root()
    (HERE/'instanz.json').write_text(json.dumps(s,indent=2))
    seq=[s['focus']]+[x for p in s['l']+s['r']+s['t'] for x in p]
    for side in ['lc','rc']:
        seq.extend(sum(1<<j for j in color) for color in s[side])
    (HERE/'root.in').write_text(' '.join(map(str,seq))+'\n')
    print(s['focus'],s['private'][0][s['focus']],s['left'][:9])


if __name__=='__main__':
    export()
