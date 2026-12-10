from pilot import *
from full import s
def violations(C,verts,rows):
    mat=check(C)
    N=[{w for w in range(99) if mat[v][w]==1} for v in range(99)]
    for v,rowset in zip(verts,rows):
        for w in rowset:N[v].add(w);N[w].add(v)
    errors=[]
    for i,j in combinations(range(99),2):
        got=len(N[i]&N[j]);goal=2-int(j in N[i])
        if got>goal or ((i<28 or i in verts) and (j<28 or j in verts) and got!=goal):
            errors.append((i,j))
    assert all(len(N[i])==14 and i not in N[i] for i in list(range(28))+list(verts))
    return errors
