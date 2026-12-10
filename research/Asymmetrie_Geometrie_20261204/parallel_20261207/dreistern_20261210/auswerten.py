"""Audit samples, leaf-consistency, marginals and exact partial coverage."""
import csv
import json
import struct
import gzip
from collections import Counter, defaultdict
from daten import HERE,input_data


def matching(domains,used=0):
    if not domains:return True
    candidates=[d&~used for d in domains]
    i=min(range(len(domains)),key=lambda k:candidates[k].bit_count())
    pool=candidates[i]
    while pool:
        bit=pool & -pool
        if matching(domains[:i]+domains[i+1:],used|bit):return True
        pool-=bit
    return False


def verify_local(s,ids,sets):
    for i,(a,S) in enumerate(zip(ids,sets)):
        domains=[]
        for p in s['l']:
            if a not in p:continue
            opts=S
            for j,b in enumerate(ids):
                if i!=j and b in p:opts&=sets[j]
            opts=sum(1<<j for j,q in enumerate(s['r']) if opts>>j&1 and all(s['t'][v][w] for v in p for w in q))
            domains.append(opts)
        assert matching(domains)


def summarize(h):
    n=sum(h.values());total=sum(k*v for k,v in h.items());cum=0;median=None
    for k in sorted(h):
        cum+=h[k]
        if cum*2>=n:median=k;break
    return dict(pairs=n,triples=total,zero=h.get(0,0),minimum=min(h),maximum=max(h),lower_median=median)


def hist_file(name):
    with (HERE/name).open(encoding='utf-8-sig') as f:
        rows=csv.reader(f,delimiter='\t');next(rows)
        return Counter({int(x):int(y) for x,y in rows})


def main():
    s,ids,cats,paths=input_data();A,B,C=cats
    for p in paths:verify_local(s,ids,[cat[i] for cat,i in zip(cats,p)])
    data=defaultdict(Counter)
    record=struct.Struct('<III')
    # Read in S7 order as emitted; every (S6,S7) occurs at most once.
    last={}
    raw=(HERE/'pilot_paare.bin')
    packed=raw.read_bytes() if raw.exists() else gzip.decompress((HERE/'pilot_paare.bin.gz').read_bytes())
    for i,j,n in record.iter_unpack(packed):
        assert j>last.get(i,-1) and not A[i]&B[j] and 0<=n<=len(C)
        last[i]=j;data[i][n]+=1
    for i in data:assert sum(data[i].values())==sum(not A[i]&b for b in B)
    stored=defaultdict(Counter)
    path=HERE/'pilot_hist.tsv'
    with (path.open() if path.exists() else gzip.open(HERE/'pilot_hist.tsv.gz','rt')) as f:
        lines=csv.reader(f,delimiter='\t');next(lines)
        for i,k,n in lines:stored[int(i)][int(k)]=int(n)
    assert stored==data
    wider=hist_file('bereich_0_1024_hist.tsv')
    with (HERE/'bereich_0_1024_zeilen.tsv').open() as f:
        lines=csv.reader(f,delimiter='\t');next(lines)
        per={int(i):tuple(map(int,[p,t,m,M])) for i,p,t,m,M in lines}
    assert sorted(per)==list(range(1024))
    for i,h in data.items():
        if i in per:
            x=summarize(h);assert per[i]==(x['pairs'],x['triples'],x['minimum'],x['maximum'])
    outside=[i for i in data if i>=1024]
    union=wider.copy()
    for i in outside:union.update(data[i])
    anchors=list(map(int,(HERE/'anker.txt').read_text().split()))
    assert len(set(anchors))==len(anchors)==256
    parts=(HERE/'global.log').read_text('utf-8-sig').splitlines()[0].split()
    n67,n69,minimum,i,j=map(int,[parts[1],parts[3],parts[5],parts[7],parts[8]])
    assert n67==3373532734 and n69==8708641593 and not A[i]&B[j]
    h=hist_file('global.tsv');assert sum(h.values())==n67 and min(h)==minimum
    count=lambda c:(c&A[i]).bit_count()==1 and (c&B[j]).bit_count()==1
    assert sum(count(C[k]) for k in anchors)==minimum
    ext=list(k for k,c in enumerate(C) if count(c))
    for k in ext[:4]:verify_local(s,ids,[A[i],B[j],C[k]])
    fail=next(k for k,c in enumerate(C) if not count(c))
    for k in [fail]:
        assert (A[i]&C[k]).bit_count()!=1 or (B[j]&C[k]).bit_count()!=1
    report=dict(pair67=n67,pair69=n69,raw_triples=len(A)*len(B)*len(C),
                compatible_pair_times_C=n67*len(C),small_catalog=summarize(h),
                exact_contiguous=summarize(wider),additional_indices=sorted(outside),
                total_exact=summarize(union),unmeasured_pairs=n67-sum(union.values()),
                control_triples=paths,anchor_min_example=[i,j,len(ext)],negative_triplet=[i,j,fail],
                negative_intersections=[(C[fail]&A[i]).bit_count(),(C[fail]&B[j]).bit_count()])
    (HERE/'bilanz.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))


if __name__=='__main__':main()
