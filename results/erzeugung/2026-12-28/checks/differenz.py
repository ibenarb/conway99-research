"""Exact rank-four difference obstruction for two SRG(99,14,1,2).
No input data, floating point, linear programming, or graph search.
"""
from itertools import product, permutations, combinations
from collections import Counter
import math

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def det(A):
    if len(A)==1:
        return A[0][0]
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in A[1:]])
               for i,x in enumerate(A[0]) if x)

def adj(A):
    return [[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in A[:j]+A[j+1:]])
             for j in range(len(A))] for i in range(len(A))]

def vec(a,M):
    return [dot(a,r) for r in zip(*M)]

def outer(rows):
    return [[dot(a,b) for b in rows]for a in rows]

def rep(v):
    return tuple(v if next(x for x in v if x)>0 else [-x for x in v])

pairs=list(combinations(range(4),2))
alphabet=(-1,0,1)

def bases():
    unseen=set(product(alphabet,repeat=6))
    while unseen:
        key=min(unseen)
        B=[[0]*4 for _ in range(4)]
        for (i,j),x in zip(pairs,key):
            B[i][j]=B[j][i]=x
        for p in permutations(range(4)):
            for s in product((-1,1),repeat=4):
                unseen.discard(tuple(s[i]*s[j]*B[p[i]][p[j]]for i,j in pairs))
        if det(B)>0:
            yield B

def supports(B):
    d=det(B)
    J=adj(B)
    base=[rep(row) for row in B]
    pool=[v for v in product(alphabet,repeat=4)
          if any(v) and v==rep(v) and v not in base and dot(v,vec(v,J))==0]
    def extend(V,rest):
        yield V
        for i,v in enumerate(rest):
            w=vec(v,J)
            if any(abs(dot(w,u)) not in (0,d)for u in V):
                continue
            if any(abs(det([v,*T]))>d for T in combinations(V,3)):
                continue
            yield from extend(V+[v],rest[i+1:])
    for V in extend(base,pool):
        R=[[dot(vec(v,J),u)//d for u in V]for v in V]
        assert all(R[i][i]==0 for i in range(len(R)))
        yield V,R

def weights(R):
    # A sign class is at most two. If the total is >=3 the degree is 4.
    n=len(R)
    neigh=[[i for i,x in enumerate(r)if x]for r in R]
    hi=[4 if len(L)<=4 else 2 for L in neigh]
    order=sorted(range(n),key=lambda j:-len(neigh[j]))
    t=[0]*n
    deg=[0]*n
    def add(k,ms,cap):
        if ms+cap<16:
            return
        if k==n:
            if all(x>=4 and x%2==0 for x in deg):
                yield tuple(t)
            return
        j=order[k]
        cap-=hi[j]
        for x in range(max(1,16-ms-cap),hi[j]+1):
            t[j]=x
            for i in neigh[j]:
                deg[i]+=x
            if all(t[i]<=2 or deg[i]<=4 for i in order[:k+1]):
                yield from add(k+1,ms+x,cap)
            for i in neigh[j]:
                deg[i]-=x
        t[j]=0
    yield from add(0,0,sum(hi))

def oriented(V,R,t):
    # Solve the zero sum of all signed vectors by a lookup in the first four.
    n=len(t)
    choices=[range(max(0,x-2),min(2,x)+1)for x in t]
    def block(start,counts):
        return tuple(sum((2*c-t[i])*V[i][j] for i,c in enumerate(counts,start))
                     for j in range(4))
    left={block(0,c):c for c in product(*choices[:4])}
    for b in product(*choices[4:]):
        a=left.get(tuple(-x for x in block(4,b)))
        if a is None:
            continue
        c=a+b
        if c<tuple(x-y for x,y in zip(t,c)):
            continue
        tags=[(i,u) for i in range(n)for u in [1]*c[i]+[-1]*(t[i]-c[i])]
        D=[[u*v*R[i][j]for j,v in tags]for i,u in tags]
        assert all(sum(r)==0 for r in D)
        yield D

def signs(D):
    return [[sum(1<<j for j,x in enumerate(row)if x==s) for row in D]
            for s in (-1,1)]

def forced_ok(D):
    for A in signs(D):
        for i,j in combinations(range(len(D)),2):
            if (A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2:
                return False
    return True

def row_test(D):
    # Orthogonal projection onto the column space, in a basis of actual rows.
    L=[]
    for row in D:
        if det(outer(L+[row]))>0:
            L.append(row)
        if len(L)==4:
            break
    assert len(L)==4
    H=outer(L)
    K=adj(H)
    def sq(x):
        return dot(x,vec(x,K))
    m=len(D)
    U=signs(D)
    for i in sorted(range(m),key=lambda j:D[j].count(0)):
        v=[r[i] for r in L]
        target=49*sq(v)
        free=((1<<m)-1) ^ (1<<i) ^ U[0][i] ^ U[1][i]
        bits=free
        while True:
            for A in U:
                row=bits|A[i]
                if row.bit_count()>14 or any((row & A[j]).bit_count()+((row>>j)&1)>2
                                               for j in range(m)if j!=i):
                    break
                x=[y+2*sum(u for j,u in enumerate(r) if row>>j&1) for r,y in zip(L,v)]
                if sq(x)!=target:
                    break
            else:
                break
            if bits==0:
                return False
            bits=(bits-1)&free
    return True

def check():
    count=Counter()
    for B in bases():
        count['bases']+=1
        for V,R in supports(B):
            count['supports']+=1
            count['raw']+=4**len(V)
            for t in weights(R):
                count['weights']+=1
                for D in oriented(V,R,t):
                    count['balanced']+=1
                    if not forced_ok(D):
                        continue
                    count['forced']+=1
                    if row_test(D):
                        count['survive']+=1
                        print('needs further test',D)
    print(dict(count))
    assert count['bases']==7 and count['forced']>0 and count['survive']==0
    print('PASS all rank-four differences with at least two exchanges per changed row excluded')

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
