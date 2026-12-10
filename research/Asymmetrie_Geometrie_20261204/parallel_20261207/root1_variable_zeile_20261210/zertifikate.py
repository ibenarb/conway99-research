from pilot import *
from anschluss import masken,widerspruch
from hashlib import sha256
def main():
    report=[]
    for name,v in [('erste',31),('zweite',28)]:
        obj=json.loads((out/(name+'.json')).read_text())
        ds=domains(check(obj['C']),28)
        nulls=[r['v'] for r in ds if r['anzahl']==0]
        assert v in nulls
        cnf=formel(data(),{'paare':obj['C']},v)
        with Solver(name='g4',bootstrap_with=CNF(from_string=cnf.decode()).clauses,with_proof=True) as sol:
            assert not sol.solve()
            proof=sol.get_proof()
        cls=[masken(l) for l in cnf.splitlines()[1:]]
        assert proof[-1]=='0'
        for line in proof:
            if line.startswith('d '):continue
            plus,neg=masken(line.encode())
            assert widerspruch(cls,neg,plus)
            cls.append((plus,neg))
        report.append(dict(name=name,row=v,empty=nulls,sizes=[r['anzahl'] for r in ds],cnf_sha256=sha256(cnf).hexdigest(),rup=proof))
    (out/'d_belege.json').write_text(json.dumps(report)+'\n')
    print([(r['name'],r['row'],len(r['empty'])) for r in report])
if __name__=='__main__':main()
