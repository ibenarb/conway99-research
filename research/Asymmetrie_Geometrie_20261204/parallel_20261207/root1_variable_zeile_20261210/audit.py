from zeilenpruefung import *
from full import check as verify_perm
from anschluss import masken,widerspruch
from common import ids
from itertools import permutations
import subprocess
from tempfile import TemporaryDirectory
import hashlib

def check_witness(doc,vertices):
    C=doc['C'];rows=[doc['row']] if len(vertices)==1 else doc['rows']
    assert [s['left'][i] for i in [1,3]]==[[6,13],[6,10]]
    assert [c[0] for c in C[:51]]==s['left']
    path=[s['right'].index(sorted(b)) for _,b in C[:51]]
    edges=[(s['private'][0].index(next(a for a in p if a not in (2,4))),s['private'][1].index(next(a for a in q if a not in (2,4)))) for p,q in C[51:]]
    verify_perm(R,path,edges)
    assert not violations(C,vertices,rows)
    if len(vertices)==2:
        assert (31 in rows[0])==(29 in rows[1])
    matrix=check(C)
    for v,rowset in zip(vertices,rows):
        for j in range(28,99):
            bit=int(j in rowset)
            assert matrix[v][j] in (-1,bit)
            matrix[v][j]=matrix[j][v]=bit
    return matrix

def direct(m,f):
    N=[{v for v in range(99) if m[u][v]==1} for u in range(99)]
    assert len(set(f))==14 and set(f)==N[0]
    assert all(f[2*j+1] in N[f[2*j]] for j in range(7))
    addresses=[]
    for i,j in combinations(range(14),2):
        if i//2!=j//2:
            [v]=[v for v in range(1,99) if v not in N[0] and N[v]&N[0]=={f[i],f[j]}]
            addresses.append(v)
    marked=[19,21,23,37,41,43,53,55]
    for i,j in combinations(marked,2):assert m[addresses[i]][addresses[j]]!=1
    labels=[(a,b) for a,b in combinations(range(14),2) if a//2!=b//2]
    for w,pos in [(2,{0,12}),(14,{0,25})]:
        for i,p in enumerate(labels):
            if 2 not in p:continue
            u,v=addresses[w],addresses[i]
            if i in pos:
                assert m[u][v]!=0;N[u].add(v);N[v].add(u)
            else:assert m[u][v]!=1
    assert all(len(p)<=14 for p in N)
    assert all(len(N[i]&N[j])<=2-int(i in N[j]) for i,j in combinations(range(99),2))
def audit():
    start=time.monotonic()
    negatives=json.loads((old/'anschluesse.json').read_text())
    for neg in negatives:
        cnf=formel(data(),{'paare':neg['pairs']},29)
        clauses0=[masken(l) for l in cnf.splitlines()[1:]]
        assert neg['proof'][-1]=='0'
        for line in neg['proof']:
            if line.startswith('d '):continue
            pos,minus=masken(line.encode())
            assert widerspruch(clauses0,minus,pos)
            clauses0.append((pos,minus))
    first=json.loads((out/'erste.json').read_text())
    matrix=check_witness(first,[29])
    d=domains(check(first['C']),28)
    assert d==first['domains']
    assert min((u['anzahl'],u['v']) for u in d if u['v']!=29)==(0,31)
    C=check(first['C'])
    stages={'ROOT1':[[x if max(i,j)<28 or min(i,j)<16 or i==j else -1 for j,x in enumerate(r)] for i,r in enumerate(C)],'C1':C,'C1_R29':matrix}
    if (out/'zweite.json').exists():
        second=json.loads((out/'zweite.json').read_text())
        m2=check_witness(second,[29,31])
        stages['C2']=check(second['C']);stages['C2_beide']=m2
    result={}
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'bridge';p=Path(tmp)/'adj'
        subprocess.run(['g++','-std=c++17','-O3',out/'bruecke.cpp','-o',exe],check=True)
        for label,m in stages.items():
            p.write_text('\n'.join(' '.join(map(str,row)) for row in m))
            lines=subprocess.check_output([exe,p],text=True).splitlines()
            f=list(map(int,lines[0].split()[1:]));direct(m,f)
            bits=int.from_bytes(Path(str(p)+'.bits').read_bytes(),'little')
            assert bits.bit_count()==int(lines[1].split()[2])
            if label=='ROOT1':
                baseline=bits
                assert baseline.bit_count()==327020
            assert not bits&~baseline
            if label=='C1_R29':b1=bits
            if label=='C2_beide':
                result['intersection']= (b1&bits).bit_count()
                result['union']=(b1|bits).bit_count()
            result[label]={'survive':bits.bit_count(),'mapping':f}
    print(result,round(time.monotonic()-start,2),flush=True)
    (out/'bilanz.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':audit()
