"""One representative per process: free ROOT1 C and the free double-star share edge bits."""
from filter import *
from itertools import product
from pysat.card import CardEnc,EncType
import resource
def build(idx):
    order=orders[idx//128]
    f=[u for j,p in enumerate(order) for u in (p[::-1] if idx>>j&1 else p)]
    rev={lookup[tuple(sorted((f[a],f[b])))]:i for i,(a,b) in enumerate(labels)}
    vars_by_pair={}
    marks={19,21,23,37,41,43,53,55}
    def bit(i,j):
        if i==j:return False
        i,j=sorted((i,j))
        if (i,j) in vars_by_pair:return vars_by_pair[i,j]
        value=M[i][j]
        uv=tuple(sorted((rev[i],rev[j]))) if i in rev and j in rev else None
        x=edgevar[uv] if uv else None
        zero=uv and (set(uv)<=marks or uv==(2,14))
        if zero:
            if value==1:m.clause([])
            value=0
        if value>=0:
            z=bool(value)
            if x is not None:m.clause([x if z else -x])
        elif x is not None:z=x
        else:z=m.ids.id(('frame',i,j))
        vars_by_pair[i,j]=z
        return z
    for i,j,_ in fixed_pairs:bit(i,j)
    for i in range(28):
        m.count([bit(i,v) for v in range(99)],14)
        for j in range(i):
            m.count([m.prod(bit(i,v),bit(j,v)) for v in range(99)],2-M[i][j])
    return vars_by_pair,rev
def run(idx,budget):
    pairs,rev=build(idx)
    # Apply whole C known-pair caps in any SAT return by refinement.
    start=time.monotonic()
    with Solver(name='cadical195',bootstrap_with=m.cnf,with_proof=True) as ss:
        ss.conf_budget(budget)
        ok=ss.solve_limited()
        res=dict(id=idx,conflict_budget=budget,decision=ok,stats=ss.accum_stats(),seconds=round(time.monotonic()-start,3),variables=m.ids.top,clauses=len(m.cnf))
        if ok is False:
            (here/f'{idx}.cnf').write_text(m.core())
            (here/f'{idx}.drat').write_text('\n'.join(ss.get_proof() or [])+'\n')
        if ok is True:
            pos={x for x in ss.get_model() if x>0}
            E=set()
            for (i,j),x in pairs.items():
                if m.val(x,pos):E.add((i,j))
            back={v:k for k,v in rev.items()}
            for (u,v),x in edgevar.items():
                if x is not None and m.val(x,pos):E.add(tuple(sorted((back[u],back[v]))))
            N=[set() for _ in range(99)]
            for i,j in E:N[i].add(j);N[j].add(i)
            assert all(len(N[i])==14 for i in range(28))
            assert all(len(N[i]&N[j])==2-int(i in N[j]) for i,j in combinations(range(28),2))
            res['cap_errors']=[(i,j) for i,j in combinations(range(99),2) if len(N[i]&N[j])>2-int(j in N[i])]
            res['known_edges']=sorted(E)
        (here/f'pilot_{idx}.json').write_text(json.dumps(res)+'\n')
        print(idx,ok,res['stats']['conflicts'],res['seconds'],flush=True)
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]))
