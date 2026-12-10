from common import *
from collections import Counter
from functools import lru_cache

@lru_cache(None)
def classes(cols):
    groups={}
    for h,p in enumerate(right):
        key=sum(1<<j for j,b in enumerate(cols) if b in p)
        groups[key]=groups.get(key,0)|(1<<h)
    return sorted(groups.items())

def records(a,b,indices):
    A,B=cats[0][a],cats[1][b]
    colm=[sum(1<<h for h,p in enumerate(right) if j in p) for j in range(12)]
    base=[t[ids[0]][j]+t[ids[1]][j]+t[ids[2]][j]-(A&colm[j]).bit_count()-(B&colm[j]).bit_count() for j in range(12)]
    for k in indices:
        Z=cats[2][k]
        sat=tuple(j for j in range(2,12) if base[j]-(Z&colm[j]).bit_count()==2)
        yield k,sat

def signature(a,b,k,cols):
    A,B,Z=[c[i] for c,i in zip(cats,[a,b,k])]
    universe=(1<<51)-1
    cells=[universe&(-1 if not g&1 else A)&(-1 if not g&2 else B)&(-1 if not g&4 else Z) for g in range(8)]
    for g in range(8):
        if not g&1:cells[g]&=~A
        if not g&2:cells[g]&=~B
        if not g&4:cells[g]&=~Z
    return tuple((mask&cells[g]).bit_count() for g in range(8) for _,mask in classes(cols))
if __name__=='__main__':
    for a,b in [(0,1900),(1,1909)]:
        caseset=list(records(a,b,cases(a)))
        for mode in ['free','sat','joint']:
            sigs={(cols,signature(a,b,k,cols)) for k,sat in caseset for cols in [sat if mode=='sat' else ((0,1)+sat if mode=='joint' else (0,1))]}
            print(a,mode,len(sigs),Counter(sat for _,sat in caseset),flush=True)
