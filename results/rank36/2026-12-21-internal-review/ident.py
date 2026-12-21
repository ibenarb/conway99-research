exec(open("schnitt.py",encoding="utf-8-sig").read().split("P={};J")[0])
from itertools import groupby
import csv
rows=defaultdict(list)
for row in csv.DictReader(open('ENDPUNKTE.tsv'),delimiter='\t'):
    rows[int(row['form']),int(row['index'])].append(row)
canon=open('NAMEN.tsv','w')
print('form','index','support','to_H','source_line','columns','edges','transport_U','transport_Z',sep='\t',file=canon)
seen=set()
mult=Counter()
prefixes=set()
C=Counter()
U=None
for l in open('pref.txt'):
    f,i,t,g,*m=map(int,l.split())
    B=tuple(m[:8]);S=m[8:16]
    if i==0:U=list(iso(B,B))+[tuple(v^8 for v in p)for p in iso(B,trans(B))]
    def transform(p):
        a=[move(s,p)for s in S]
        h=tuple(sorted(a))
        return h,tuple(h.index(s)for s in a),p
    E=sorted(map(transform,U))
    H=E[0][0]
    E=[(pi,p) for h,pi,p in E if h==H]
    assert (B,H)not in prefixes
    prefixes.add((B,H))
    if cycle(H):
        edges=[(u,v)for u,v in pairs if (H[u]&H[v]).bit_count()==2]
        if len(edges)==8 and all(sum((u in e)for e in edges)==2 for u in I):
            r={0}
            for k in I:r.update([u for e in edges if set(e)&r for u in e])
            if len(r)==8:C[f]+=len({tuple(sorted(move(h,p)for h in H))for p in U})//len({tuple(sorted(move(h,p)for h in H))for p in U[:len(U)//2]})
    fmt=lambda seq:','.join(map(str,seq))
    prefix=fmt(B+H)
    print(f,i,prefix,fmt(E[0][0]),'-','-','-',fmt(E[0][1]),'-',sep='\t',file=canon)
    for row in rows[f,i]:
        A=list(map(int,row['adj35'].split(',')))
        X=[(v>>16)&255 for v in A[24:]]
        Y=[v>>24 for v in A[24:]]
        def key0(pi,p):
            x=[move(v,pi)for v in X]
            order=sorted(range(11),key=x.__getitem__)
            z=tuple(order.index(j)for j in range(11))
            return tuple(x[j]for j in order),tuple(move(Y[j],z)for j in order),pi,p,z
        V,L,pi,p,zz=min(key0(pi,p) for pi,p in E)
        rho=p+tuple(h+16 for h in pi)+tuple(h+24 for h in zz)
        T=[sum((v>>j&1)<<k for k,v in enumerate(V))for j in I]
        R=build(list(B+H),T,L)
        assert all(move(v,rho)==R[rho[j]]for j,v in enumerate(A))
        mult[B,H,V,L]+=1
        print(f,i,prefix,fmt(pi),row['line'],fmt(V),fmt(L),fmt(p),fmt(zz),sep='\t',file=canon)
canon.close()
print('U H Z all edges transported',len(prefixes),sum(mult.values()),len(mult),Counter(mult.values()))
print('C8 preserving',C)
assert len(prefixes)==338 and sum(mult.values())==480 and len(mult)==463
for f in range(5):
    raw=Counter();stab=Counter()
    for r in csv.DictReader(open('ufer.tsv'),delimiter='\t'):
        if int(r['form'])==f:
            raw[int(r['raw_orbit'])]+=1
            stab[int(r['H_actions'])]+=1
    print(f,'orbit histogram',sorted(raw.items()),'actions',sorted(stab.items()))
for v in types:
    g=[[0]*8 for _ in I]
    for (i,j),val in zip(pairs,v['key']):g[i][j]=g[j][i]=int(val)
    for p in permutations(I):
        for i,j in pairs:
            k=g[p[i]][p[j]]-g[i][j]
            assert k<=0
            if k:break
print('G MAX PASS',len(types))
