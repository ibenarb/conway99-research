"""Exakte Außenzeilen zu vorgegebenem H,C, mit unabhängiger paarweiser Obergrenze."""
import json
from itertools import combinations
from math import comb
from eingaben import HERE
from root1 import check


def domains(a,h,domain_masks=None):
    n=len(a)
    out=list(range(h,n))
    C={v:frozenset(i for i in range(h) if a[i][v]) for v in out}
    hm=[{j for j in range(h) if a[i][j]} for i in range(h)]
    common={(i,v):len(hm[i]&C[v]) for i in range(h) for v in out}
    compatible={v:sum(1<<j for j in out if v!=j and len(C[v]&C[j])<2) for v in out}
    bylabel=[sum(1<<j for j in out if i in C[j]) for i in range(h)]
    result=[]
    for v in out:
        demand=tuple(2-a[i][v]-common[i,v] for i in range(h))
        cand=compatible[v]
        for j in out:
            if any(common[i,j]>=2-a[i][j] for i in C[v]):
                cand &= ~(1<<j)
        if domain_masks is not None:
            domain_masks[v]=[]
        count=nodes=0
        witness=None
        def visit(need,pool,row):
            nonlocal count,nodes,witness
            nodes+=1
            if min(need)<0:
                return
            for i,t in enumerate(need):
                if t==0: pool &= ~bylabel[i]
            key=None
            for i,t in enumerate(need):
                if t>0:
                    choices=pool&bylabel[i]
                    m=choices.bit_count()
                    if m<t: return
                    cost=comb(m,t)
                    if key is None or cost<key[0]:
                        key=(cost,i,t,choices)
            if key is None:
                if len(row)!=14-len(C[v]): raise AssertionError('Grad')
                count+=1
                if domain_masks is not None:
                    domain_masks[v].append(sum(1<<t for t in C[v])+sum(1<<t for t in row))
                if witness is None: witness=sorted(row)
                return
            _,i,t,choices=key
            members=[]
            while choices:
                lo=choices&-choices
                members.append(lo.bit_length()-1)
                choices^=lo
            for selected in combinations(members,t):
                if any(not (compatible[p]>>q)&1 for p,q in combinations(selected,2)): continue
                new=list(need)
                remain=pool&~bylabel[i]
                for p in selected:
                    remain &= compatible[p]
                    for s in C[p]: new[s]-=1
                visit(tuple(new),remain,row+selected)
        visit(demand,cand,())
        if witness is not None:
            assert len(set(witness))==14-len(C[v]) and v not in witness
            assert all(sum(a[i][w] for w in witness)==demand[i] for i in range(h))
        result.append(dict(v=v,anzahl=count,knoten=nodes,zeuge=witness))
    return result


if __name__=='__main__':
    import sys
    seed=sys.argv[1]
    result=domains(check(json.loads((HERE/('root1_'+seed+'.json')).read_text())['paare']),28)
    (HERE/('root1_zeilen_'+seed+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(seed,[(r['v'],r['knoten']) for r in result if not r['anzahl']],
          'max_domain',max(r['anzahl'] for r in result),'nodes',sum(r['knoten'] for r in result))
