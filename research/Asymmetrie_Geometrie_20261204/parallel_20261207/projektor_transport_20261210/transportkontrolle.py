"""Positivzertifikat einer tatsächlichen Dreiwurzelbewegung im vollständigen 243er."""
import json
from itertools import combinations
from eingaben import HERE,control
from anschlussproben import address_certificate


def graph(name):
    matrix,h,order,oracle=control(name)
    return {v:{order[j] for j,b in enumerate(oracle(i)) if b} for i,v in enumerate(order)},matrix,h,order


def positive_H(g,x,y):
    # Die erste Wurzel samt Adressen ist per Konstruktion abgebildet.
    labels=g[x]
    common=g[y]&labels
    star=g[y]-labels
    assert y not in labels and len(common)==2 and len(star)==len(labels)-2
    p,q=next((a,b) for a,b in combinations(sorted(star),2) if g[a]&g[b]&labels)
    star_checks=[(y,v) for v in sorted(star-{p,q})]
    private={v for v in star if not (g[v]&common)}
    matching=[(v,w) for v,w in combinations(sorted(private),2) if w in g[v]]
    assert len(private)==2*len(matching)
    return star_checks+matching[:-1]


def positive_C(g,x,y):
    common=g[x]&g[y]
    S={x,y}|g[x]|g[y]
    V=g.keys()-S
    addr={v:frozenset(g[v]&g[y]) for v in V}
    byaddr={p:v for v,p in addr.items()}
    checks=[]
    for l in common:
        group=sorted(v for v in V if l in addr[v])
        checks.extend((v,next(iter(addr[v]-{l}))) for v in group[:-1])
    edges={p for p in byaddr if not p&common}
    private=g[y]-common
    tree=set()
    seen={min(private)}
    while seen!=private:
        p=next(p for p in sorted(edges,key=lambda s:tuple(sorted(s))) if len(p&seen)==1)
        tree.add(p)
        seen.update(p)
    for p in edges-tree:
        checks.extend((byaddr[p],v) for v in p)
    while len(tree)>1:
        v=min(w for w in private if sum(w in p for p in tree)==1)
        p=next(p for p in tree if v in p)
        checks.append((byaddr[p],v))
        tree.remove(p)
    return checks


def translation(v):
    return sum(((v//(3**i) + 4//(3**i))%3)*3**i for i in range(5))


def extend(g,x,target,labelmap):
    a,b=g[x],g[target]
    assert set(labelmap)==a and set(labelmap.values())==b
    assert all((v in g[u])==(labelmap[v] in g[labelmap[u]]) for u,v in combinations(a,2))
    ans={x:target,**labelmap}
    target_addresses={frozenset(g[v]&b):v for v in g.keys()-b-{target}}
    ans.update({v:target_addresses[frozenset(labelmap[w] for w in g[v]&a)] for v in g.keys()-a-{x}})
    assert set(ans)==set(ans.values())==set(g)
    return ans


def main():
    g,a,h,order=graph('bvls')
    p=extend(g,0,4,{v:translation(v) for v in g[0]})
    assert p=={v:translation(v) for v in g} and p[4]==8
    hc=positive_H(g,0,4)
    cc=positive_C(g,0,4)
    assert len(cc)==address_certificate(a,h,order.index(0),order.index(4))['positive']
    rows=json.loads((HERE/'bvls_positiv.json').read_text())['beleg']
    dc=sorted({tuple(sorted((r['zeile'],v))) for r in rows for v in r['positive']})
    all_checks=hc+cc+dc
    assert all(v in g[u] and p[v] in g[p[u]] for u,v in all_checks)
    assert all((v in g[u])==(p[v] in g[p[u]]) for u,v in combinations(g,2))
    # Negative Kontrolle: zwei Partnerachsen-Enden an der Quelle vertauschen.
    f=next(iter(sorted(g[0])))
    mate=next(iter(g[f]&g[0]))
    bad={v:translation(mate if v==f else f if v==mate else v) for v in g[0]}
    trial=extend(g,0,4,bad)
    failures=[(u,v) for u,v in all_checks if trial[v] not in g[trial[u]]]
    assert failures
    summary=dict(zyklus=[0,4,8],H=len(hc),C=len(cc),D=len(dc),gesamt=len(all_checks),
                 vollvergleich=len(g)*(len(g)-1)//2,falsche_partnerlage_verfehlt=len(failures),
                 erste_verfehlung=failures[0],partnerlabels=sorted(pairs for pairs in p.items() if pairs[0] in g[0]))
    (HERE/'dreiwurzel_kontrolle.json').write_text(json.dumps(summary,indent=2)+'\n')
    print({k:v for k,v in summary.items() if k!='partnerlabels'})


if __name__=='__main__':
    main()
