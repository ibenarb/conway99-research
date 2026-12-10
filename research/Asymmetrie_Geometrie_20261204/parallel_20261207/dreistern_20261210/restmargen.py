"""Two assignments on the same local triple, checked directly on the partial 144 margins."""
from daten import HERE,input_data
from itertools import product
import json
import random


def run():
    s,ids,cats,_=input_data()
    A,B,C=cats;j=next(j for j,b in enumerate(B) if not A[0]&b)
    k=next(k for k,c in enumerate(C) if (A[0]&c).bit_count()==1 and (B[j]&c).bit_count()==1)
    sets=[A[0],B[j],C[k]]
    domains={}
    for i,p in enumerate(s['l']):
        relevant=[m for a,m in zip(ids,sets) if a in p]
        if not relevant:continue
        mask=relevant[0]
        for m in relevant[1:]:mask&=m
        domains[i]=[h for h,q in enumerate(s['r']) if mask>>h&1 and all(s['t'][a][b] for a,b in product(p,q))]
    def check(sol):
        assert len(set(sol.values()))==len(domains)==len(sol)
        for a,w in zip(ids,sets):assert sum(1<<v for i,v in sol.items() if a in s['l'][i])==w
        residual=[r.copy() for r in s['t']]
        for i,v in sol.items():
            assert v in domains[i]
            for a,b in product(s['l'][i],s['r'][v]):residual[a][b]-=1
        return residual
    def find(coupled,seed):
        rng=random.Random(seed)
        rem=[r.copy() for r in s['t']]
        def visit(assigned,free):
            if len(assigned)==len(domains):return assigned.copy()
            options={i:[v for v in dom if v in free and (not coupled or all(rem[a][b]>0 for a,b in product(s['l'][i],s['r'][v])))]
                     for i,dom in domains.items() if i not in assigned}
            i=min(options,key=lambda y:(len(options[y]),y));choices=options[i];rng.shuffle(choices)
            for v in choices:
                cells=list(product(s['l'][i],s['r'][v]))
                for a,b in cells:rem[a][b]-=1
                assigned[i]=v
                result=visit(assigned,free-{v})
                if result is not None:return result
                del assigned[i]
                for a,b in cells:rem[a][b]+=1
            return None
        return visit({},set(range(51)))
    for trial in range(100):
        bad=find(False,trial);r=check(bad)
        violations=[(a,b) for a,row in enumerate(r) for b,v in enumerate(row) if v<0]
        if violations:break
    assert violations
    good=find(True,0);assert good is not None and min(map(min,check(good)))>=0
    a,b=violations[0];terms=[(i,v) for i,v in bad.items() if a in s['l'][i] and b in s['r'][v]]
    result=dict(triple=[0,j,k],ordinary_rows=len(domains),bad=bad,good=good,
        margin=[s['private'][0][a],s['private'][1][b]],target=s['t'][a][b],
        uses=[(s['left'][i],s['right'][v]) for i,v in terms])
    (HERE/'restmargen.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['triple'],result['margin'],result['target'],result['uses'])
if __name__=='__main__':run()
