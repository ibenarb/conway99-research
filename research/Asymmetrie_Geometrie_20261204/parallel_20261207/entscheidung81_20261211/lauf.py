"""Prepare and run one of two complementary branches. Linux, CaDiCaL on PATH."""
import gzip,hashlib,itertools,json,shutil,subprocess,sys
from pathlib import Path
p=Path(__file__).resolve().parent
role=sys.argv[1]
assert role in ("Ada","Chatty")
f=json.loads((p/"typ81_id0.json").read_bytes()); meta=json.loads((p/"formel.json").read_bytes())
C=sorted(map(tuple,f["C"]));x=tuple(f["x"]);u=(0,2)
assert u in C and set(u).isdisjoint(x)
V=[v for v in itertools.combinations(range(14),2) if v[0]//2!=v[1]//2]
pairs=list(itertools.combinations(V,2))
eligible=[v for v in C if set(v).isdisjoint(u+x)]
left=eligible[::2]
bits=[1+pairs.index(tuple(sorted((u,v)))) for v in left]
extra=[bits] if role=="Ada" else [[-b] for b in bits]
dest=p/(role+".cnf")
with gzip.open(p/"pilot81.cnf.gz","rb") as src,dest.open("wb") as out:
    h=src.readline();digest=hashlib.sha256(h)
    _,_,nv,nc=h.decode().split()
    out.write(f"p cnf {nv} {int(nc)+len(extra)}\n".encode())
    while chunk:=src.read(1<<20):
        out.write(chunk);digest.update(chunk)
    for row in extra:out.write((" ".join(map(str,row))+" 0\n").encode())
assert digest.hexdigest()==meta["dimacs_sha256"]
print(role,left,bits,flush=True)
if "--prepare" in sys.argv:sys.exit(0)
with (p/(role+".log")).open("w") as log:
    status=subprocess.run(["cadical",str(dest)],stdout=log,stderr=subprocess.STDOUT).returncode
if status==10:
    positives=set()
    with (p/(role+".log")).open() as fp:
        for l in fp:
            if l.startswith("v "):positives.update(int(t) for t in l.split()[1:] if 0<int(t)<=len(pairs))
    G=[set() for _ in range(99)]
    def connect(a,b):G[a].add(b);G[b].add(a)
    for l in range(14):
        connect(0,l+1)
        if l%2==0:connect(l+1,l+2)
    for i,(a,b) in enumerate(V):
        connect(15+i,a+1);connect(15+i,b+1)
    for b in positives:
        a,c=pairs[b-1];connect(15+V.index(a),15+V.index(c))
    H=[V.index(tuple(h))+15 for h in f["h"]]
    assert all(v not in G[w] for v,w in itertools.combinations(H,2))
    assert {v-15 for v in G[V.index(x)+15] if v>=15}=={V.index(v) for v in C}
    assert all(len(n)==14 for n in G)
    assert all(len(G[a]&G[b])==2-int(b in G[a]) for a,b in itertools.combinations(range(99),2))
    (p/(role+"_GRAPH.json")).write_text(json.dumps([sorted(n) for n in G]))
elif status==20:
    subprocess.run(["cc","-O2",str(p/"drat-trim.c"),"-o",str(p/(role+"_pruefer"))],check=True)
    proof=p/(role+".drat")
    with (p/(role+"_beweislauf.log")).open("w") as log:
        assert subprocess.run(["cadical",str(dest),str(proof)],stdout=log).returncode==20
    with (p/(role+"_pruefung.log")).open("w") as log:
        run=subprocess.run([str(p/(role+"_pruefer")),str(dest),str(proof)],stdout=log,stderr=subprocess.STDOUT)
    assert run.returncode==0 and "s VERIFIED" in (p/(role+"_pruefung.log")).read_text(errors="replace")
    print("ZWEIG ZERTIFIZIERT",flush=True)
else:raise RuntimeError(f"Solverstatus {status}: offen")
