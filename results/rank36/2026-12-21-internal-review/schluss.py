exec(open("schnitt.py",encoding="utf-8-sig").read().split("P={};J")[0])
def rank(A):
    basis={}
    for i,b in enumerate(A):
        v=[(1-9*(b>>j&1)+27*(i==j))%7 for j in range(len(A))]
        for j in range(len(A)):
            if not v[j]:continue
            if j in basis:v=[(a-v[j]*t)%7 for a,t in zip(v,basis[j])]
            else:
                basis[j]=[a*pow(v[j],-1,7)%7 for a in v]
                break
    return len(basis)
def iso43(A,B):
    color=lambda i:sum(i>=u for u in (8,16,24,35))
    p=[-1]*43
    def rec(L,R):
        if not L:return True
        def possible(i):
            return [j for j in R if color(i)==color(j) and A[i].bit_count()==B[j].bit_count() and
                    all((A[i]>>u&1)==(B[j]>>v&1)for u,v in enumerate(p) if v>=0)]
        opts,i=min(((possible(i),i)for i in L),key=lambda q:len(q[0]))
        for j in opts:
            p[i]=j
            if rec(L-{i},R-{j}):return True
            p[i]=-1
        return False
    if rec(set(range(43)),set(range(43))):
        assert all(move(v,p)==B[p[i]] for i,v in enumerate(A))
        return p
v=[20,15,-5,27,13,12,8,0,0,26,6,17,8,20,13,0,22,-5,29,20,-6,7,14,0,-6,8,14,0,0,-7,7,0,12,0,0,20,16,0,0,0,0,0,0]
old=[list(map(int,l.split()))[4:]for l in get('HKante/work/runs/full/1_0_118/positive43.txt.low').splitlines()]
assert len(old)==2
for B in old:assert D(B,v)==-8 and rank(B)==36
for l in open('rang43.txt'):
    r,k,*A=map(int,l.split())
    assert r==rank(A)==36 and not psd(A) and psd([b&((1<<35)-1)for b in A[:35]])
    for idx,B in enumerate(old):
        p=iso43(A,B)
        if p:
            old.pop(idx)
            w=[v[j]for j in p]
            assert D(A,w)==-8
            print('input',k,'new->old',p,'rank',r,'value',D(A,w))
            break
    else:raise AssertionError
assert not old
R=json.loads(get('Endtest/kerne480.jsonl').splitlines()[0])[-1]
w=sum(1<<j for j in (0,9,18,27,28))
for i,T in enumerate((R[17:25],R[17:23]+R[23:25][::-1])):
    A=build(R[1:17],T,R[25:])
    assert psd(A)
    assert all((A[i]&A[j]).bit_count()+(A[i]>>j&1)<2 for i,j in combinations(bits(w),2))
    hits=[(i,list(bits(v&w))) for i,v in enumerate(A) if (v&w).bit_count()+(w>>i&1)>2]
    print('word test',list(bits(w)),hits)
    assert hits==([ (22,[9,27,28]) ] if i else [])
from math import comb
n=1217177783118513216
d=2*97322540298984
print('b min/max/gap',(n+d-1)//d,2*99*comb(7,4)*16//18,n-6160*d)
