from pathlib import Path
import sys
import random
import time
from itertools import combinations
out=Path(__file__).resolve().parent
old=out.parent/'root1_restbilder_20261210'
sys.path.insert(0,str(old))
from anschluss import recon,check,data,formel,Solver,CNF,domains
from full import build,groups,cp_model
import json
R=groups(0,1900,141)
doc=json.loads((old/'full_0_1900_141.json').read_text())
def clauses(C,v):
    return CNF(from_string=formel(data(),{'paare':C},v).decode()).clauses
def row(C,v):
    with Solver(name='g4',bootstrap_with=clauses(C,v)) as sol:
        if sol.solve():
            return [x+27 for x in sol.get_model() if x>0]
def two(C,v,w):
    # Second row uses offset 71. Shared outer neighbours use variables 143 onward.
    from pysat.card import CardEnc
    A=clauses(C,v)
    B=[[x+71 if x>0 else x-71 for x in clause] for clause in clauses(C,w)]
    a=w-27;b=71+v-27
    cs=A+B+[[-a,b],[a,-b]]
    common=len(set(sum(C[v-28],[]))&set(sum(C[w-28],[])))
    products=[]
    for i in range(71):
        u=i+1;t=u+71;p=u+142
        cs.extend([[-p,u],[-p,t],[p,-u,-t]])
        products.append(p)
    target=2-common
    if target<0:return
    cs.extend(CardEnc.equals(products+[a],bound=target,top_id=213).clauses)
    with Solver(name='g4',bootstrap_with=cs) as sol:
        if sol.solve():
            vals=set(sol.get_model())
            return [[i+28 for i in range(71) if i+off in vals] for off in (1,72)]
def main():
    rng=random.Random(3471)
    first=out/'erste.json'
    goal=json.loads(first.read_text())['second'] if first.exists() else None
    references=[doc['path']]
    if goal:references.append(json.loads(first.read_text())['path'])
    seen=set()
    for trial in range(300):
        model,x,e=build(R)
        base=rng.choice(references)
        fixed=rng.sample(range(51),rng.choice([13,18,23,28]))
        for i in fixed:model.add(x[i,base[i]]==1)
        model.add(sum(x[i,base[i]] for i in range(51))<=49)
        sol=cp_model.CpSolver()
        sol.parameters.num_search_workers=1
        sol.parameters.random_seed=rng.randrange(1000000)
        sol.parameters.max_deterministic_time=0.8
        status=sol.solve(model)
        if status not in (cp_model.OPTIMAL,cp_model.FEASIBLE):continue
        path=[next(h for (j,h),v in x.items() if j==i and sol.value(v)) for i in range(51)]
        if tuple(path) in seen:continue
        seen.add(tuple(path))
        edges=[p for p,v in e.items() for _ in range(sol.value(v))]
        references.append(path)
        for nr,C in enumerate(recon(path,edges)):
            one=row(C,29)
            if one is None:continue
            if goal is None:
                dom=domains(check(C),28)
                goal=min((j['anzahl'],j['v']) for j in dom if j['v']!=29)[1]
                first.write_text(json.dumps(dict(path=path,C=C,row=one,second=goal,domains=dom,trial=trial))+'\n')
                print('FIRST',trial,goal,flush=True)
            result=two(C,29,goal)
            if result:
                check(C)
                (out/'zweite.json').write_text(json.dumps(dict(path=path,C=C,rows=result,second=goal,trial=trial))+'\n')
                print('BOTH',trial,goal,flush=True)
                return
        if trial%10==0:print('trial',trial,len(seen),flush=True)
if __name__=='__main__':main()
