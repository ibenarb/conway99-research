"""Positives Kurzzeugnis für die zweite Adresse, wenn der erste Wurzeltransport festliegt."""
import json
from itertools import combinations
from eingaben import HERE, cases99,control
from root1 import check


def address_certificate(a,h,x,y):
    n=len(a)
    A={i for i in range(h) if a[x][i]}
    B={i for i in range(h) if a[y][i]}
    common=A&B
    assert len(common)==2 and not a[x][y]
    allowed={frozenset((i,j)) for i,j in combinations(B,2) if not a[i][j]}
    occupied={frozenset(i for i in B if a[v][i]) for v in range(h) if v!=y and v not in B}
    allowed-=occupied
    left={v:frozenset(i for i in A if a[v][i]) for v in range(h,n)}
    right={v:frozenset(i for i in B if a[v][i]) for v in range(h,n)}
    assert set(right.values())==allowed and len(allowed)==len(right)
    inverse={s:v for v,s in right.items()}
    sent={v:set() for v in right}
    for l in common:
        group=sorted(v for v in right if l in left[v])
        assert all(l in right[v] for v in group)
        for v in group[:-1]: sent[v].update(right[v]-{l})
    private=B-common
    edges={p for p in allowed if not p&common}
    tree=set()
    seen={min(private)}
    while seen!=private:
        crossing=sorted([tuple(sorted(e)) for e in edges if len(e&seen)==1])
        assert crossing
        edge=frozenset(crossing[0])
        seen.update(edge)
        tree.add(edge)
    for edge in edges-tree:
        sent[inverse[edge]].update(edge)
    while len(tree)>1:
        leaf=min(l for l in private if sum(l in e for e in tree)==1)
        edge=next(e for e in tree if leaf in e)
        sent[inverse[edge]].add(leaf)
        tree.remove(edge)
    # Rekonstruktion aus erlaubten Zieladressen, bekannter erster Adresse und Prüfungen allein.
    poss={v:{p for p in allowed if p&common==left[v]&common and sent[v]<=p} for v in right}
    recovered={}
    while poss:
        singles=[v for v,choices in poss.items() if len(choices)==1]
        assert singles
        for v in singles:
            assert len(poss[v])==1
            q=poss.pop(v).pop()
            recovered[v]=q
            for choices in poss.values(): choices.discard(q)
    assert recovered==right
    sizes=sorted(sum(l in q for q in allowed) for l in common)
    optimum=sum(x-1 for x in sizes)+2*len(edges)-len(private)
    assert sum(map(len,sent.values()))==optimum
    return dict(positive=optimum,randgruppen=sizes,innere_adressen=len(edges),private_labels=len(private))


if __name__=='__main__':
    out={}
    for name in ('bvls','djematene'):
        a,h,order,_=control(name)
        out[name]=address_certificate(a,h,order.index(0),order.index(4))
    for key,a in cases99():
        out[key]=address_certificate(a,28,0,1)
    for seed in ('3101','3102'):
        a=check(json.loads((HERE/('root1_'+seed+'.json')).read_text())['paare'])
        out['root1_'+seed]=address_certificate(a,28,0,1)
    (HERE/'anschlussproben.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:out[k] for k in ('01','root1_3101','bvls','djematene')})
