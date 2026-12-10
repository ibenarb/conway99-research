from common import *
from ortools.sat.python import cp_model

def build(R):
    model = cp_model.CpModel()
    assign = {(i,h):model.new_bool_var(f'x{i}_{h}') for i,p in enumerate(left) for h,q in enumerate(right)
              if L[i]==R[h] and all(t[a][b] for a,b in product(p,q))}
    for i in range(51):
        model.add_exactly_one(v for (u,h),v in assign.items() if u==i)
    for h in range(51):
        model.add_exactly_one(v for (i,u),v in assign.items() if u==h)
    y = {}
    for i in range(51):
        for b in range(12):
            vs=[v for (u,h),v in assign.items() if u==i and b in right[h]]
            if vs:
                y[i,b]=model.new_bool_var('')
                model.add(y[i,b]==sum(vs))
    e={(a,b):model.new_int_var(0,min(2,t[a][b]),'') for a in range(2,12) for b in range(2,12)}
    for j in range(2,12):
        model.add(sum(e[j,b] for b in range(2,12))==2)
        model.add(sum(e[a,j] for a in range(2,12))==2)
    for a,b in product(range(12),repeat=2):
        model.add(sum(y[i,b] for i,p in enumerate(left) if a in p and (i,b) in y)+e.get((a,b),0)==t[a][b])
    return model,assign,e

def check(R,path,edges):
    assert sorted(path)==list(range(51))
    assert all(L[i]==R[h] for i,h in enumerate(path))
    rem=[r.copy() for r in t]
    for i,h in enumerate(path):
        for a,b in product(left[i],right[h]):rem[a][b]-=1
    for a,b in edges:rem[a][b]-=1
    assert all(v==0 for r in rem for v in r)
    assert all(sum(a==j for a,b in edges)==sum(b==j for a,b in edges)==2 for j in range(2,12))
    assert all(a>=2 and b>=2 for a,b in edges)
if __name__=='__main__':
    a,b,k=map(int,sys.argv[1:4])
    R=groups(a,b,k)
    model,x,e=build(R)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=2
    solver.parameters.max_deterministic_time=8
    status=solver.solve(model)
    result={'triple':[a,b,k], 'status':solver.status_name(status),'seconds':solver.wall_time}
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        path=[next(h for (u,h),v in x.items() if u==i and solver.value(v)) for i in range(51)]
        edges=[p for p,v in e.items() for _ in range(solver.value(v))]
        check(R,path,edges)
        result.update(path=path,special=edges)
    print(result,flush=True)
    (here/f'full_{a}_{b}_{k}.json').write_text(json.dumps(result)+'\n')
