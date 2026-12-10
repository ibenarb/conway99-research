from zeilenpruefung import *
from full import L
def alltemplates(C,v,lim=15):
    with Solver(name='g4',bootstrap_with=clauses(C,v)) as sol:
        output=[]
        while len(output)<lim and sol.solve():
            pick=[x for x in sol.get_model() if x>0]
            output.append([x+27 for x in pick])
            sol.add_clause([-x for x in pick])
        return output

def main():
    first=json.loads((out/'erste.json').read_text())
    refs=[first['path'],doc['path']]
    rng=random.Random(274)
    bank=[]
    used=set()
    for trial in range(1200):
        model,x,e=build(R)
        base=rng.choice(refs)
        for i in rng.sample(range(51),rng.choice([10,14,18,22])):model.add(x[i,base[i]]==1)
        model.add(sum(x[i,base[i]] for i in range(51))<=49)
        sol=cp_model.CpSolver();sol.parameters.num_search_workers=1
        sol.parameters.max_deterministic_time=0.7
        status=sol.solve(model)
        if status not in (cp_model.OPTIMAL,cp_model.FEASIBLE):continue
        path=[next(h for (j,h),v in x.items() if j==i and sol.value(v)) for i in range(51)]
        if tuple(path) in used:continue
        refs.append(path);used.add(tuple(path))
        edges=[p for p,v in e.items() for _ in range(sol.value(v))]
        for C in recon(path,edges):
            for v in [29,31]:
                for one in alltemplates(C,v):
                    bank.append(dict(v=v,C=C,row=one))
        if bank:
            (out/'bank.tmp').write_text(json.dumps(bank))
            (out/'bank.tmp').replace(out/'bank.json')
        if len(bank)>=1200 or (out/'zweite.json').exists():break
if __name__=='__main__':main()
