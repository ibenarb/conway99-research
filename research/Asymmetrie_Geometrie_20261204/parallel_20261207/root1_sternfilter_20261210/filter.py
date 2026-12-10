from pathlib import Path
from hashlib import sha256
from itertools import combinations, permutations
from collections import defaultdict, Counter
import gzip,json,time,sys,types
from pysat.solvers import Solver

here=Path(__file__).resolve().parent
ada=here/'ada'
sys.path.insert(0,str(ada))
# The SAT construction only imports quotas from kap.py; its LP routine is unused.
kap=types.ModuleType('kap')
kap.__file__=str(ada/'kap.py')
src=(ada/'kap.py').read_text()
exec(compile(src.replace('from scipy.sparse import coo_matrix','').replace('from scipy.optimize import linprog',''),kap.__file__,'exec'),kap.__dict__)
sys.modules['kap']=kap
from free import make
d,edge=make(True,'upper',42)
m=d.m
assert sha256(m.core().encode()).hexdigest()=='80721d024eadd96d0ac49db183a6d71baa44ae0b1cf098a1d355cd3c9f19cf21'
m.clause([d.choice(3,(13,34),14)])
cnf=m.cnf
pilot=here.parent/'gemeinsamer_pilotindex_20261210'
M=[list(map(int,l.split())) for l in (pilot/'frame.in').read_text().splitlines()]
reps=list(map(int,gzip.decompress((pilot/'representatives.txt.gz').read_bytes()).split()))
axes=[p for p in combinations(range(2,16),2) if M[p[0]][p[1]]==1]
orders=list(permutations(axes))
lookup={tuple(a for a in range(2,16) if M[a][v]==1):v for v in range(1,99) if v not in range(2,16)}
labels=[(a,b) for a,b in combinations(range(14),2) if a//2!=b//2]
fixed_pairs=[(a,b,M[a][b]) for a,b in combinations(sorted(lookup.values()),2) if M[a][b]>=0]
edgevar={(i,j):edge(i,j) for i,j in combinations(range(84),2)}
def literals(idx):
    order=orders[idx//128]
    f=[u for j,p in enumerate(order) for u in (p[::-1] if idx>>j&1 else p)]
    rev={lookup[tuple(sorted((f[a],f[b])))]:i for i,(a,b) in enumerate(labels)}
    key=[]
    for a,b,value in fixed_pairs:
        i,j=sorted((rev[a],rev[b]))
        x=edgevar[i,j]
        if x is not None:
            assert type(x)==int and x>0
            key.append(x if value else -x)
    return tuple(sorted(set(key)))

def main():
    start=time.monotonic();groups=defaultdict(list)
    for idx in reps:groups[literals(idx)].append(idx)
    ex=json.loads((pilot/'beispiel.json').read_text())
    assert ex['id']==18432
    assert literals(18432)==tuple(sorted({edge(i,j) if b else -edge(i,j) for i,j,b in ex['visible_double_star']}))
    print('groups',len(groups),'setup',round(time.monotonic()-start,1),flush=True)
    stats=Counter();opened=[];rows=[]
    with Solver(name='g4',bootstrap_with=cnf) as g, Solver(name='m22',bootstrap_with=cnf) as alt:
        for i,(key,group) in enumerate(groups.items()):
            ok,_=g.propagate(assumptions=list(key))
            agree,_=alt.propagate(assumptions=list(key))
            assert agree==ok
            stats['open' if ok else 'closed']+=len(group)
            if ok:opened.append(group[0])
            rows.append([group[0],len(key),ok,group])
            if i%5000==0:print(i,dict(stats),flush=True)
    (here/'gruppen.json.gz').write_bytes(gzip.compress(json.dumps(rows).encode(),mtime=0))
    result=dict(counts=dict(stats),unique=len(groups),open_unique=len(opened),seconds=round(time.monotonic()-start,2))
    (here/'bilanz.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)
if __name__=='__main__':main()
