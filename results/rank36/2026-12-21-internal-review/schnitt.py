from struct import unpack
from functools import lru_cache
exec(open('ufer.py',encoding='utf-8-sig').read().split("out=open")[0])
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(Path(z.filename).read_bytes())=='a4a3a84a7b26af8edf1759d3aba4d999719c1a76a18974df8db05efbd1f89710'
sums=z.read('SHA256SUMS').decode().splitlines()
for line in sums:
    h,p=line.split('  ',1)
    assert sha(z.read(p))==h
print('SHA PASS',len(sums))
def build(m,t=[],y=[]):
    A=[0]*8+m+[sum((r>>j&1)<<(16+i) for i,r in enumerate(t)) for j in range(len(y))]
    for i,b in enumerate(A):
        for j in bits(b):A[j]|=1<<i
    for j,u in enumerate(y):A[j+24]|=u<<24
    for i,b in enumerate(A):
        assert not (b>>i&1) and b.bit_count()<=14
        for j in range(i):
            assert b>>j&1==A[j]>>i&1
            assert (b&A[j]).bit_count()+(b>>j&1)<=2
    return A
def D(A,v):
    return 27*sum(x*x for x in v)+sum(v)**2-9*sum(v[i]*v[j]for i,b in enumerate(A)for j in bits(b))
P={};J={};Q={};blocks={};intervals={};orig=Counter()
for f in range(5):
    for i,line in enumerate(get(K+f'F{f}_group.txt').splitlines()):Q[f,i]=list(map(int,line.split()))
    for line in get(K+f'form_{f}.jsonl').splitlines():
        obj=json.loads(line)
        k=tuple(obj['task'])
        assert k not in J and k[0]==f
        J[k]=obj
for line in open('pref.txt'):
    f,i,t,g,*m=map(int,line.split())
    cut=lambda a:{tuple(a[j:j+8])for j in range(0,len(a),8)}
    q=Q.pop((f,i))
    assert q[0]==g==len(cut(q[1:])) and cut(q[1:])==cut(m[16:])
    P[f,i]=t,m[:16],sorted(cut(m[16:]))
    build(m[:16])
assert not Q
for r in marks:assert r['W']==P[r['d'],0][1][:8]
for t,v in enumerate(types):
    data=Path(f'T{t}.bin').read_bytes()
    assert v['id']==t and len(data)==16*v['n'] and sha(data)==v['sha256'],t
    for a in range(0,max(v['n'],1),4096):
        b=min(v['n'],a+4096)
        blocks[t,a,b]=sha(data[a*16:b*16])
    for line in open(f'T{t}.txt'):
        f,i,u,a,b,*s=map(int,line.split())
        assert t==u and (f,i,t,a,b) not in intervals
        intervals[f,i,t,a,b]=s
print('TABLE PASS',len(types),sum(v['n']for v in types),len(blocks))
F=defaultdict(Counter)
out=open('SCHNITTSTELLE.tsv','w')
print('form index type lo hi case pref_line1 sha256_block tables wedge orbits graphs orbit_mass graph_mass sig64 journal_admissible journal_single'.replace(' ','\t'),file=out)
C=Counter()
for ln,((f,i),(t,m,G))in enumerate(P.items(),1):
    n=types[t]['n']
    raw=ok=0
    for a in range(0,max(1,n),4096):
        b=min(n,a+4096)
        k=f,i,t,a,b
        r=J.pop(k)
        s=r['stats']
        assert s['tables']==b-a
        tag='regular' if n else 'empty'
        if s.get('excluded24'):
            tag='early'
            val,*w=r['certificate']
            assert len(w)==24 and val==D(build(m),w)<0 and s['excluded24']==b-a
            assert k not in intervals
            counts=['-']*6
        else:
            counts=intervals.pop(k)
            assert counts[1:3]==[s['orbits'],s['graphs']],(k,counts,s)
            raw+=counts[3];ok+=counts[0]
            orig[k]=s['single']
            for name,v in zip(['wedge','orbits','graphs','raw','lab'],counts):F[f][name]+=v
        print(*k,tag,ln,blocks[t,a,b],b-a,*counts,s.get('admissible','-'),s.get('single','-'),sep='\t',file=out)
        F[f][tag]+=1;F[f]['jobs']+=1;F[f]['tables']+=b-a
        if b-a and b-a<4096:F[f]['partial']+=1
        if tag=='early':F[f]['skipped']+=b-a
    assert raw==ok
assert not J and not intervals
out.close()
for f in F:print(f,dict(F[f]))
print('JOBS PASS',dict(sum(F.values(),Counter())),sum(orig.values()),sum(v>0 for v in orig.values()))
def cols(t):return [sum((r>>j&1)<<i for i,r in enumerate(t))for j in range(11)]
def normal(x,y,G):
    for i,j in combinations(range(11),2):
        if x[i]==x[j]:assert not y[i] and not y[j]
    def image(p):
        u=[move(a,p) for a in x]
        o=sorted(range(11),key=u.__getitem__)
        return tuple(u[j]for j in o),tuple(sum((y[j]>>w&1)<<k for k,w in enumerate(o))for j in o)
    return min(map(image,G))
@lru_cache(None)
def extra(S):
    g=signature(S)
    return [p for p in permutations(I) if signature([S[i]for i in p])==g]
found=False
out=open('ENDPUNKTE.tsv','w')
print('line form index type lo hi table0 columns_min Z_min multiplicity_so_far adj35'.replace(' ','\t'),file=out)
for ln,l in enumerate(get('Endtest/kerne480.jsonl').splitlines(),1):
    f,i,t,a,b,R=json.loads(l)
    j=R[0];u,m,G=P[f,i]
    assert a<=j<b and t==u and R[1:17]==m and len(R)==36
    with open(f'T{t}.bin','rb')as stream:
        stream.seek(16*j)
        T=list(unpack('<8H',stream.read(16)))
    assert T==R[17:25]
    Y=R[25:];X=cols(T)
    A=build(m,T,Y)
    assert all(v.bit_count()+2==x.bit_count()for x,v in zip(X,Y))
    V,L=normal(X,Y,G)
    assert tuple(sorted(X))==V
    key0=(f,i,j,tuple(Y))
    assert key0 not in C
    C[key0]=1
    C[f,i,V,L]+=1
    orig[f,i,t,a,b]-=1
    fmt=lambda seq:','.join(map(str,seq))
    print(ln,f,i,t,a,b,j,fmt(V),fmt(L),C[f,i,V,L],fmt(A),sep='\t',file=out)
    if not found:
        for p in extra(tuple(m[8:])):
            if p in G:continue
            X2=[move(v,p)for v in X]
            V2,L2=normal(X2,Y,G)
            if V2==V:continue
            T2=[T[p.index(j)]for j in I]
            A2=build(m,T2,Y)
            print('FALSE SYMMETRY',ln,f,i,p,G,T,T2,Y,V,V2)
            found=True;break
out.close()
assert not +orig and not -orig and ln==480
print('HITS PASS',Counter(v for k,v in C.items()if isinstance(k[2],tuple)))
