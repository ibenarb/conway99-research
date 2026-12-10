from common import *
from full import check as verify_perm
from collections import Counter
from itertools import combinations
base=here.parent
sys.path.insert(0,str(base/'projektor_transport_20261210'))
from root1 import data,check
from zeilensuche import domains
from aussenzeile import formel
from pysat.solvers import Solver
from pysat.formula import CNF
from pruefe_rup import masken,widerspruch

def colourings(edges):
    def visit(a,occupied,first):
        if a==12:
            second=Counter(map(tuple,edges))-Counter(first)
            yield first,list(second.elements())
            return
        for b in sorted({v for u,v in edges if u==a}-occupied):
            yield from visit(a+1,occupied|{b},first+[(a,b)])
    yield from visit(2,set(),[])

def recon(path,edges):
    leftpriv,rightpriv=s['private']
    for red,blue in colourings(edges):
        pairs=[[s['left'][i],s['right'][h]] for i,h in enumerate(path)]
        for col,matching in zip((2,4),(red,blue)):
            pairs.extend([[sorted([leftpriv[a],col]),sorted([rightpriv[b],col])] for a,b in matching])
        yield pairs

def bridge(matrix):
    N={v for v in range(28) if matrix[0][v]==1}
    outside=set(range(99))-{0}-N
    labels={v:{a for a in N if matrix[a][v]==1} for v in outside}
    assert len(labels)==84 and all(len(p)==2 for p in labels.values())
    result={}
    for a in sorted(N):
        b,=[x for x in N if matrix[a][x]==1]
        A={v for v,p in labels.items() if a in p}
        W={v for v,p in labels.items() if not p&{a,b}}
        assert len(A)==12 and len(W)==60
        result[a]=sum(u>=28 and w>=28 for u in A for w in W)
    return result

def audit():
    leaves=json.loads((base/'root1_suchtiefe_20261210'/'kontrollen.json').read_text())['leaves']
    control_count=0
    for leaf,idx in zip(leaves,known):
        path=leaf['path']
        rem=[r.copy() for r in t]
        for i,h in enumerate(path):
            for a,b in product(left[i],right[h]):rem[a][b]-=1
        edges=[(a,b) for a,b in product(range(12),repeat=2) for _ in range(rem[a][b])]
        verify_perm(groups(*idx),path,edges)
        pairs=list(recon(path,edges))
        assert len(pairs)==leaf['layers']
        for C in pairs:check(C)
        control_count+=len(pairs)
    results=[]
    for f in sorted(here.glob('full_*.json')):
        doc=json.loads(f.read_text())
        if 'path' not in doc:continue
        path,edges=doc['path'],doc['special']
        assert path not in [leaf['path'] for leaf in leaves]
        verify_perm(groups(*doc['triple']),path,edges)
        for nr,C in enumerate(recon(path,edges)):
            matrix=check(C)
            z={'paare':C}
            # Seek a row with an independently verified RUP contradiction.
            for v in range(28,99):
                cnf=formel(data(),z,v)
                with Solver(name='g4',bootstrap_with=CNF(from_string=cnf.decode()).clauses,with_proof=True) as solver:
                    if solver.solve():continue
                    proof=solver.get_proof()
                clauses=[masken(l) for l in cnf.splitlines()[1:]]
                assert proof and proof[-1]=='0'
                for line in proof:
                    if line.startswith('d '):continue
                    pos,neg=masken(line.encode())
                    assert widerspruch(clauses,neg,pos)
                    clauses.append((pos,neg))
                results.append(dict(triple=doc['triple'],colour=nr,row=v,pairs=C,proof=proof,unknown_chart_cells=bridge(matrix)))
                break
            else:
                results.append(dict(triple=doc['triple'],colour=nr,pairs=C,row=None,unknown_chart_cells=bridge(matrix)))
    print('controls',control_count,'results',[(r['triple'],r['colour'],r['row']) for r in results], 'chart',results[0]['unknown_chart_cells'],flush=True)
    (here/'anschluesse.json').write_text(json.dumps(results)+'\n')
if __name__=='__main__':audit()
