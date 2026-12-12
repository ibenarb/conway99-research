"""Emit a full decision CNF, with no row witness or matching assumptions."""
import gzip
import json
import shutil
import tempfile
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

here = Path(__file__).resolve().parent
f = json.loads((here / "typ81_id0.json").read_bytes())
V = [e for e in combinations(range(14), 2) if e[0]//2 != e[1]//2]
pairs = list(combinations(range(84), 2))
pool = IDPool()
edge = {pair: pool.id(pair) for pair in pairs}
def bit(i,j):
    return edge[min(i,j),max(i,j)]

H = [V.index(tuple(h)) for h in f["h"]]
x = V.index(tuple(f["x"]))
C = {V.index(tuple(v)) for v in f["C"]}
assert len(set(H)) == 8 and x in H and len(C) == 12 and not C.intersection(H)
count = 0
with tempfile.TemporaryFile() as body:
    def emit(rows):
        global count
        body.write("".join(" ".join(map(str,row))+" 0\n" for row in rows).encode("ascii"))
        count += len(rows)
    emit([[-bit(i,j)] for i,j in combinations(H,2)])
    emit([[bit(x,j) if j in C else -bit(x,j)] for j in range(84) if j!=x])
    for i,v in enumerate(V):
        for l in range(14):
            terms = [bit(i,j) for j,w in enumerate(V) if j!=i and l in w]
            bound = 1 if any(a//2 == l//2 for a in v) else 2
            emit(CardEnc.equals(terms,bound=bound,vpool=pool,encoding=EncType.seqcounter).clauses)
    for i,j in pairs:
        terms = [bit(i,j)]
        forced = []
        for k in range(84):
            if k in (i,j):
                continue
            t = pool.id()
            terms.append(t)
            forced.append([-bit(i,k),-bit(j,k),t])
        emit(forced)
        bound = 2 - len(set(V[i]) & set(V[j]))
        emit(CardEnc.atmost(terms,bound=bound,vpool=pool,encoding=EncType.seqcounter).clauses)
    header = f"p cnf {pool.top} {count}\n".encode("ascii")
    digest = sha256(header)
    body.seek(0)
    with gzip.open(here/"pilot81.cnf.gz","wb",compresslevel=1) as out:
        out.write(header)
        while chunk := body.read(1<<20):
            digest.update(chunk)
            out.write(chunk)
(here/"formel.json").write_text(json.dumps(dict(variablen=pool.top,klauseln=count,dimacs_sha256=digest.hexdigest(),kantenbits=[[idx,*V[i],*V[j]] for (i,j),idx in edge.items()]),indent=1))
print(pool.top,count,digest.hexdigest(),flush=True)
