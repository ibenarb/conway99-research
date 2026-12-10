"""Liefert für eine kanonische Orientierung die ROOT1-Vorgaben in Adas Adressen."""
import sys,json,gzip
from pathlib import Path
from itertools import combinations,permutations
d=Path(__file__).resolve().parent
M=[list(map(int,row.split())) for row in (d/'frame.in').read_text().splitlines()]
reps=list(map(int,gzip.decompress((d/'representatives.txt.gz').read_bytes()).split()))
idx=int(sys.argv[1]) if len(sys.argv)>1 else reps[0]
if idx not in set(reps):raise ValueError('Kein kanonischer Vertreter dieses Index')
axes=[(i,j) for i,j in combinations(range(2,16),2) if M[i][j]==1]
order=list(permutations(axes))[idx//128]
f=[v for j,p in enumerate(order) for v in (p[::-1] if (idx%128)>>j&1 else p)]
lookup={tuple(a for a in range(2,16) if M[a][v]==1):v for v in range(1,99) if v not in range(2,16)}
labels=[(a,b) for a,b in combinations(range(14),2) if a//2!=b//2]
v=[lookup[tuple(sorted([f[a],f[b]]))] for a,b in labels]
lit=[[i,j,M[v[i]][v[j]]] for i,j in combinations(range(84),2) if M[v[i]][v[j]]>=0]
star=[p for p in lit if {2,3}.intersection(labels[p[0]]+labels[p[1]])]
print(json.dumps(dict(id=idx,labels=f,vertices=v,known_outer_edges=lit,visible_double_star=star)))
