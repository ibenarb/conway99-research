from collections import Counter
import hashlib
def elim(M,d=1,end=None):
    if end==None:end=len(M)
    for k in range(end):
        p=M[k][k]
        if p<0:return 0
        if not p:
            if any(M[k][k+1:]):return 0
            continue
        v=M[k]
        for i in range(k+1,len(M)):
            w=M[i]
            for j in range(i,len(M)):
                u,r=divmod(p*w[j]-v[i]*v[j],d)
                assert r==0
                w[j]=u
        d=p
    return d
def calc(A):
    global last,M,d
    base=tuple(A[:24])
    if base!=last:
        last=base
        T=[[28 if i==j else 1-9*((m>>j)&1) for j in range(35)] if i<24 else [28 if i==j else 1 for j in range(35)]for i,m in enumerate(A)]
        d=elim(T,1,24)
        M=[r[24:] for r in T[24:]]
    if not d:return False
    R=[r.copy()for r in M]
    for i,m in enumerate(A[24:]):
        z=m>>24
        while z:
            j=(z&-z).bit_length()-1
            R[i][j]-=9*d
            z&=z-1
    return bool(elim(R,d))
last=None
C=Counter()
with open('entscheid35.txt','w')as out:
    for line in open('offen35.txt'):
        k,*A=map(int,line.split())
        v=A.pop() if len(A)==36 else 0
        assert len(A)==35
        verdict=calc(A)
        C['accept' if verdict else 'reject']+=1
        C['pass43' if verdict else 'skip43']+=v
        print(int(verdict),file=out)
print(C)
tot=list(map(int,open('kante.log').read().split()))
assert C['accept']+C['reject']==tot[8] and C['pass43']+C['skip43']==tot[9]
print('PSD35',tot[4]-C['reject'],'pairs43',tot[6]-C['skip43'])
