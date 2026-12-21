"""Separate classification by exact covers of the columns. Python >= 3.10."""
from itertools import permutations, combinations
from collections import defaultdict, Counter
from math import gcd
from pathlib import Path
import zipfile,json,hashlib
assert __debug__
z=zipfile.ZipFile("Conway99_R36_Public_1.0.1.zip")
get=lambda p:z.read('chatty_review/'+p)
K='Stand/Kernraum/Voll016/'
types=json.loads(get(K+'T.json'))
marks=[json.loads(line) for line in get('HKante/input/Vergleich/Eingang.jsonl').splitlines()]
I=range(8)
pairs=list(combinations(I,2))
def bits(m):
    while m:
        yield (m&-m).bit_length()-1
        m&=m-1
def trans(B):
    return tuple(sum(1<<j for j in I if B[j]>>i&1) for i in I)
def covers(part):
    cycles=[]
    for n in part:
        start=sum(map(len,cycles))
        cycles.append(list(range(start,start+n)))
    loss=Counter(tuple(sorted((i,j))) for c in cycles for i,j in zip(c,c[1:]+c[:1]))
    goal=[2-loss[e] for e in pairs]
    blocks=[b for b in range(256) if b.bit_count()==4 and all(sum(b>>i&1 for i in c)==len(c)//2 for c in cycles)]
    hit={b:set(combinations(bits(b),2)) for b in blocks}
    allowed={e:[b for b in blocks if e in hit[b]] for e in pairs}
    demand=dict(zip(pairs,goal))
    out=set()
    def choose(S,pool):
        if len(S)==8:
            if not any(demand.values()):
                assert all(sum(b>>i&1 for b in S)==4 for i in I)
                out.add(tuple(sorted(S)))
            return
        if len(pool)<8-len(S):return
        avail=None
        for e,n in demand.items():
            if n==0:continue
            opts=pool.intersection(allowed[e])
            if len(opts)<n:return
            if avail is None or len(opts)<len(avail):avail=opts
        if not avail:return
        pool=pool.copy()
        for b in sorted(avail):
            pool.remove(b)
            for e in hit[b]:demand[e]-=1
            q={a for a in pool if (a&b).bit_count()<=2 and all(demand[e]>0 for e in hit[a])}
            choose(S+[b],q)
            for e in hit[b]:demand[e]+=1
    choose([],{a for a in blocks if all(demand[e]>0 for e in hit[a])})
    return out
def move(m,p):
    return sum(1<<p[j] for j in bits(m))
def iso(B,C):
    index={v:i for i,v in enumerate(C)}
    support=[tuple(bits(b)) for b in B]
    for p in permutations(I):
        v=[sum(1<<p[i] for i in s) for s in support]
        if all(x in index for x in v):
            yield p+tuple(8+index[x] for x in v)
def raw(B):
    R=trans(B)+B
    def stubs(M):
        return [2**i+2**j for i,j in pairs for _ in range(2-(M[i]&M[j]).bit_count())]
    A=stubs(R[:8])
    D=Counter(stubs(B))
    out=set()
    def search(S,used):
        if len(S)==8:
            out.add(tuple(sorted(S)))
            return
        a=A[len(S)]
        for b in D:
            if not D[b]:continue
            m=a+256*b
            if any((m&k).bit_count()>2 for k in S):continue
            if any((B[j]&a).bit_count()>1 for j in bits(b)) or any((R[i]&b).bit_count()>1 for i in bits(a)):continue
            cross=sum(1<<(8*j+i) for i in bits(a) for j in bits(b))
            if used & cross:continue
            D[b]-=1
            search(S+[m],used | (cross & sum(x<<(8*j) for j,x in enumerate(B))))
            D[b]+=1
    search([],0)
    return out
def psd(A):
    M=[[28 if i==j else 1-9*((m>>j)&1) for j in range(len(A))] for i,m in enumerate(A)]
    d=1
    for k in range(len(M)):
        p=M[k][k]
        if p<0:return False
        if not p:
            if any(M[k][k+1:]):return False
            continue
        for i in range(k+1,len(M)):
            for j in range(i,len(M)):
                v,r=divmod(p*M[i][j]-M[k][i]*M[k][j],d)
                assert not r
                M[i][j]=v
        d=p
    return True
def graph(B,S,a,b):
    rows=[0]*8+list(B)+list(S)
    for i,m in enumerate(rows):
        for j in bits(m):rows[j]|=1<<i
    rows[16+a]|=1<<(16+b)
    rows[16+b]|=1<<(16+a)
    return rows
def cycle(S):
    edges=[(i,j)for i,j in pairs if (S[i]&S[j]).bit_count()==2]
    C=list(I)
    for i,j in edges:
        if C[i]==C[j]:return True
        C=[C[i] if v==C[j] else v for v in C]
    return False
def signature(S):
    return ''.join(str((S[i]&S[j]).bit_count()) for i,j in pairs)
def key(S,P,ab=()):
    return min((tuple(sorted(move(s,p) for s in S)),tuple(sorted(move(S[t],p) for t in ab)))for p in P)
def orbits(pool,P):
    pool=set(pool)
    while pool:
        S=min(pool)
        O={tuple(sorted(move(s,p) for s in S)) for p in P}
        assert O<=pool and len(P)%len(O)==0
        pool-=O
        yield S,len(O)
out=open('pref.txt','w')
edge=open('mark.txt','w')
report=open('ufer.tsv','w')
print('form','index','class','raw_orbit','group','stabilizer','H_actions','canonical_masks','H_permutations',sep='\t',file=report)
allkeys=set()
for f,part in enumerate([(8,),(6,2),(4,4),(4,2,2),(2,2,2,2)]):
    L=[list(map(int,l.split()))for l in get(K+f'F{f}_in.txt').splitlines()]
    B=tuple(L[0][2:10])
    CS=covers(part)
    assert CS and all(next(iso(trans(A),B),None) for A in CS)
    P=list(iso(B,B))
    U=P+[tuple(i^8 for i in p)for p in iso(B,trans(B))]
    assert len(U)==2*len(P)
    pool=raw(B)
    O=dict(orbits(pool,U))
    normal=dict(orbits(pool,P))
    assert sum(O.values())==len(pool)
    acyclic=valid=passed=0
    edgekeys=Counter()
    for S in normal:
        acyclic+=not cycle(S)
        for a,b in pairs:
            if S[a]&S[b]:continue
            t={i:(m&(S[a]|S[b])).bit_count() for i,m in enumerate(S) if i not in (a,b)}
            if sorted(t.values())!=[1]*4+[2]*2:continue
            i,j=[x for x in t if t[x]==2]
            if S[i]&S[j]:continue
            assert not cycle(S)
            valid+=1
            if not psd(graph(B,S,a,b)):continue
            passed+=1
            edgekeys[key(S,P,(a,b))]+=1
            print(f,a,b,*B,*S,file=edge)
    cmp=Counter(key(row['H'],P,(row['a'],row['b'])) for row in marks if row['d']==f)
    assert cmp==edgekeys,(len(cmp),len(edgekeys))
    keys=set()
    acts=0
    for idx,(i,j,*m) in enumerate(L):
        S=m[8:]
        assert i==idx and tuple(m[:8])==B
        K0=key(S,U)[0]
        size=O.pop(K0)
        sig=signature(S)
        assert sig==types[j]['key']
        keys.add(sig)
        pi=[tuple(S.index(move(s,p))for s in S)for p in U if set(move(s,p)for s in S)==set(S)]
        assert len(pi)*size==len(U)
        perm=sorted(set(pi))
        acts+=len(perm)
        print(f,i,j,len(perm),*m,*(x for t in perm for x in t),file=out)
        print(f,i,j,size,len(U),len(pi),len(perm),','.join(map(str,K0)),','.join(''.join(map(str,t))for t in perm),sep='\t',file=report)
    assert not O
    allkeys.update(keys)
    print(f,'columns',len(CS),'group',len(P),'raw',len(pool),'orbits',len(normal),len(L),'actions',acts,'types',len(keys),'edge',acyclic,valid,passed,len(edgekeys),flush=True)
assert len(allkeys)==len(types)==86
print('SUPPORT PASS')
