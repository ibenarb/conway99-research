"""Disjoint perfect-matching cover for the negative B branch of the F97 pilot."""
import gzip
import hashlib
import itertools
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parent
out=root/'matchingregister'
out.mkdir(exist_ok=True)
def write(path,data):
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(data,sort_keys=True))
    temp.replace(path)
def digest(path):
    with path.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
f=json.loads((root/'typ81_id0.json').read_bytes())
meta=json.loads((root/'formel.json').read_bytes())
x=tuple(f['x'])
C=set(map(tuple,f['C']))
V=list(itertools.combinations(range(14),2))
V=[v for v in V if v[0]//2!=v[1]//2]
pairs=list(itertools.combinations(V,2))
bits={e:i+1 for i,e in enumerate(pairs)}
assert all(bits[tuple(sorted(((a,b),(c,d))))]==i for i,a,b,c,d in meta['kantenbits'])
neutral=tuple(sorted(v for v in C if set(v).isdisjoint(x)))
assert len(neutral)==10
def covers(vertices):
    if not vertices:
        yield ()
        return
    a,*others=vertices
    for b in others:
        if set(a).isdisjoint(b):
            for sub in covers(tuple(v for v in others if v!=b)):
                yield (bits[(a,b)],)+sub
allmatches=list(covers(neutral))
B={34,54,68,78}
leaves=[m for m in allmatches if B.isdisjoint(m)]
assert len(allmatches)==len(set(allmatches))==372
with gzip.open(root/'pilot81.cnf.gz','rb') as fp:
    header=fp.readline()
    body=fp.read()
assert hashlib.sha256(header+body).hexdigest()==meta['dimacs_sha256']
_,_,nv,nc=header.split()
parent_units=sorted(-t for t in B)
branch=root/'Chatty.cnf'
with branch.open('rb') as fp:
    assert fp.readline().split()==[b'p',b'cnf',nv,str(int(nc)+4).encode()]
    assert fp.read(len(body))==body
    assert sorted(int(row.split()[0]) for row in fp if row.strip())==parent_units
registry=out/'deckung.json'
cover=dict(formel=meta['dimacs_sha256'],zweig=digest(branch),insgesamt=len(allmatches),ada=len(allmatches)-len(leaves),chatty=len(leaves),faelle=leaves)
if registry.exists():assert json.loads(registry.read_bytes())==json.loads(json.dumps(cover))
else:write(registry,cover)
print('Abdeckung:',len(allmatches),len(leaves),flush=True)

def check_graph(sol,required):
    pos={int(t) for l in sol.read_text().splitlines() if l.startswith('v ') for t in l.split()[1:] if 0<int(t)<=len(pairs)}
    assert set(required)<=pos and B.isdisjoint(pos)
    G=[set() for _ in range(99)]
    def link(i,j):G[i].add(j);G[j].add(i)
    for l in range(14):
        link(0,1+l)
        if l%2==0:link(1+l,2+l)
    for i,(l,k) in enumerate(V):
        link(i+15,1+l);link(i+15,1+k)
    for t in pos:
        a,b=pairs[t-1];link(15+V.index(a),15+V.index(b))
    H=[15+V.index(tuple(h)) for h in f['h']]
    assert all(v not in G[w] for v,w in itertools.combinations(H,2))
    assert {V[v-15] for v in G[15+V.index(x)] if v>=15}==C
    assert all(len(n)==14 for n in G)
    assert all(len(G[i]&G[j])==2-int(j in G[i]) for i,j in itertools.combinations(range(99),2))
    return [sorted(n) for n in G]

def solve(i,units,budget):
    cnf=out/'aktiv.cnf'
    with cnf.open('wb') as fp:
        fp.write(f'p cnf {int(nv)} {int(nc)+9}\n'.encode());fp.write(body)
        for t in parent_units+list(units):fp.write(f'{t} 0\n'.encode())
    sol=out/'aktiv.sol'
    cmd=['cadical','-q','-w',str(sol)]
    if budget:cmd+=['-c',str(budget)]
    write(out/'aktiv.json',dict(fall=i,budget=budget))
    with (out/'solver.log').open('w') as log:
        rc=subprocess.run(cmd+[str(cnf)],stdout=log,stderr=subprocess.STDOUT).returncode
    if rc==0 and budget:return 'offen'
    if rc==10:
        write(out/'GRAPH.json',check_graph(sol,units));return 'graph'
    if rc!=20:raise RuntimeError(('solver',rc))
    proof=out/f'{i}.drat'
    with (out/'beweislauf.log').open('w') as log:
        assert subprocess.run(['cadical','-q',str(cnf),str(proof)],stdout=log).returncode==20
    checker=out/'drat-trim'
    if not checker.exists():subprocess.run(['cc','-O2',str(root/'drat-trim.c'),'-o',str(checker)],check=True)
    logfile=out/f'{i}_pruefung.log'
    with logfile.open('w') as log:
        rc=subprocess.run([str(checker),str(cnf),str(proof)],stdout=log,stderr=subprocess.STDOUT).returncode
    assert rc==0 and 's VERIFIED' in logfile.read_text(errors='replace')
    write(out/f'{i}_geschlossen.json',dict(annahmen=units,cnf=digest(cnf),drat=digest(proof)))
    return 'zertifiziert'

for budget in (3000,0):
    for i,units in enumerate(leaves):
        if (out/'GRAPH.json').exists() or (root/'Chatty_GRAPH.json').exists():raise SystemExit()
        if (out/f'{i}_geschlossen.json').exists():continue
        if budget and (out/f'{i}_pilot.json').exists():continue
        status=solve(i,units,budget)
        if budget:write(out/f'{i}_pilot.json',dict(status=status))
        if status=='graph':raise SystemExit()
assert all((out/f'{i}_geschlossen.json').exists() for i in range(len(leaves)))
write(out/'ZWEIG_GESCHLOSSEN.json',dict(bestaetigte_blaetter=len(leaves),deckung=digest(registry)))
