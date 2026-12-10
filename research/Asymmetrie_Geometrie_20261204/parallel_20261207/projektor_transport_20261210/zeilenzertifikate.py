"""Unabhängige CNF-Prüfung aller veröffentlichten neuen Außenzeilenbelege."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED
from eingaben import HERE,PAIR
from root1 import data
sys.path.insert(0,str(PAIR))
from aussenzeile import formel
from pruefe_rup import masken,widerspruch


def verify(cnf,proof):
    clauses=[masken(line) for line in cnf.splitlines()[1:]]
    steps=proof.splitlines()
    assert steps and steps[-1]==b'0'
    for line in steps:
        pos,neg=masken(line)
        assert widerspruch(clauses,neg,pos)
        clauses.append((pos,neg))
    return len(steps)


def main():
    make=len(sys.argv)>1
    if make:
        solver,checker=map(lambda s:str(Path(s).resolve()),sys.argv[1:3])
    dest=HERE/'root1_rup.zip'
    index=[]
    with ZipFile(dest,'w' if make else 'r',compression=ZIP_DEFLATED) as z, tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for seed in ('3101','3102'):
            record=json.loads((HERE/('root1_'+seed+'.json')).read_text())
            rows=json.loads((HERE/('root1_zeilen_'+seed+'.json')).read_text())
            for row in rows:
                v=row['v']
                cnf=formel(data(),record,v)
                if row['anzahl']:
                    mask=sum(1<<(w-28) for w in row['zeuge'])
                    assert all(p&mask or n&~mask for p,n in (masken(l) for l in cnf.splitlines()[1:]))
                    continue
                path=f'{seed}/{v}.rup'
                if make:
                    (tmp/'input.cnf').write_bytes(cnf)
                    proc=subprocess.run([solver,'input.cnf','raw.rup','model','-1'],cwd=tmp,capture_output=True)
                    assert proc.returncode==20,proc.stdout
                    raw=(tmp/'raw.rup').read_bytes().splitlines()
                    assert raw[0].lstrip().startswith(b'%RUP') or raw[0].lstrip().startswith(b'%RPT')
                    proof=b'\n'.join(raw[1:]).strip()+b'\n'
                    (tmp/'proof.drat').write_bytes(proof)
                    check=subprocess.run([checker,'input.cnf','proof.drat'],cwd=tmp,capture_output=True)
                    assert check.returncode==0 and b's VERIFIED' in check.stdout.splitlines(),check.stdout
                    z.writestr(path,proof)
                else:
                    proof=z.read(path)
                count=verify(cnf,proof)
                index.append(dict(seed=seed,v=v,schritte=count,cnf=hashlib.sha256(cnf).hexdigest()))
        if make:
            z.writestr('index.json',json.dumps(index,indent=2)+'\n')
        else:
            assert json.loads(z.read('index.json'))==index
    print(len(index),'geprüfte RUP-Widersprüche,',sum(x['schritte'] for x in index),'RUP-Schritte.')


if __name__=='__main__':
    main()
