from itertools import permutations,combinations
from pathlib import Path
import gzip,json
here=Path(__file__).resolve().parent
M=[list(map(int,row.split())) for row in (here/'frame.in').read_text().splitlines()]
N=[i for i in range(28) if M[0][i]==1]
axes=[(i,j) for i,j in combinations(N,2) if M[i][j]==1]
lookup={tuple(i for i in N if M[i][v]==1):v for v in range(1,99) if v not in N}
frame=[(p,v) for p,v in lookup.items() if v<28]
common=next(p for p,v in frame if v==1)
orders=list(permutations(range(7)))
def to_labels(o,flip):
    return [v for i,k in enumerate(o) for v in (axes[k][::-1] if flip>>i&1 else axes[k])]
group=[]
for o in orders:
    for flip in range(128):
        f=to_labels(o,flip);g=dict(zip(sum((list(a) for a in axes),[]),f))
        pair=lambda p:tuple(sorted(g[x] for x in p))
        if pair(common)!=common:continue
        mapping={0:0,**g}
        for p,v in frame:
            target=lookup[pair(p)]
            if target>=28:break
            mapping[v]=target
        if len(mapping)!=28:continue
        if all(M[i][j]==M[mapping[i]][mapping[j]] for i,j in combinations(range(28),2)):group.append(g)
bits=(here/'index.bits').read_bytes()
open_ids={i for i in range(645120) if bits[i//8]>>(i%8)&1}
order_ids={v:i for i,v in enumerate(orders)}
which={a:i for i,p in enumerate(axes) for a in p}
def number(v):
    o=tuple(which[x] for x in v[::2]);return 128*order_ids[o]+sum((v[2*i]!=axes[k][0])<<i for i,k in enumerate(o))
covered=set();reps=[]
for idx in sorted(open_ids):
    if idx in covered:continue
    f=to_labels(orders[idx//128],idx%128)
    orbit={number([g[x] for x in f]) for g in group}
    assert len(orbit)==len(group) and orbit<=open_ids and not covered&orbit
    reps.append(idx);covered.update(orbit)
assert covered==open_ids
(here/'representatives.txt.gz').write_bytes(gzip.compress(('\n'.join(map(str,reps))+'\n').encode(),mtime=0))
result=dict(survivors=len(open_ids),group=len(group),orbits=len(reps),generating_list=[list(g.values()) for g in group],example=to_labels(orders[reps[0]//128],reps[0]%128))
(here/'bilanz.json').write_text(json.dumps(result,indent=2)+'\n')
print({k:v for k,v in result.items() if k!='generating_list'})
