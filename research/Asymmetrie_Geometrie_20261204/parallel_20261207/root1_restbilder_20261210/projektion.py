from signatures import *
from ortools.sat.python import cp_model

def classify(a,b):
    cache={}
    counts=Counter()
    for k,sat in records(a,b,cases(a)):
        for mode,cols in [('einzeln',(j,)) for j in sat]+[('gemeinsam',sat),('mit_farbfreien',(0,1)+sat)]:
            sig=signature(a,b,k,cols)
            key=cols,sig
            if key not in cache:
                R=groups(a,b,k)
                demands=needs(R)
                pats=[pattern for pattern,mask in classes(cols)]
                model=cp_model.CpModel()
                x={}
                for i,g in enumerate(L):
                    for j,p in enumerate(pats):
                        if sig[g*len(pats)+j]:
                            x[i,p]=model.new_bool_var('')
                    model.add_exactly_one(v for (u,p),v in x.items() if u==i)
                for g in set(L):
                    for j,p in enumerate(pats):
                        model.add(sum(x[i,p] for i,h in enumerate(L) if h==g and (i,p) in x)==sig[g*len(pats)+j])
                for j,col in enumerate(cols):
                    for u in range(12):
                        goal=t[u][col]-(demands[ids.index(u)][col] if u in ids else 0)
                        model.add(sum(v for (i,p),v in x.items() if u in left[i] and p>>j&1)==goal)
                solver=cp_model.CpSolver()
                solver.parameters.num_search_workers=1
                status=solver.solve(model)
                assert status in (cp_model.OPTIMAL,cp_model.INFEASIBLE)
                selected=[p for (i,p),v in x.items() if status==cp_model.OPTIMAL and solver.value(v)]
                # Signature fixes the demands of each selected focus star at these columns.
                cache[key]=(k,selected)
            counts[mode,bool(cache[key][1])]+=1
    print(a,counts,len(cache),flush=True)
    (here/f'klassen{a}.json').write_text(json.dumps([[list(c),list(sig),k,sol] for (c,sig),(k,sol) in cache.items()]))
if __name__=='__main__':
    for a,b in [(0,1900),(1,1909)]:classify(a,b)
