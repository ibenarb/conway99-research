import sys
import json
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from itertools import combinations
tags=['Doppelschnittkapazitaet','Ankerdreieck','Dreierkopplung','Zeile36','Paar75_83']
download=Path(sys.argv[1])
labels=[{a,b} for a,b in combinations(range(14),2) if a//2!=b//2]
assert len(labels)==84
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    for t in tags:
        with ZipFile(next(download.glob('Conway99_Ada_Typ65_'+t+'_Ergebnis*.zip'))) as z:
            names={Path(n).name:n for n in z.namelist() if not n.endswith('/')}
            assert len(names)==len([n for n in z.namelist() if not n.endswith('/')])
            def read(n):return z.read(names[n])
            manifest=next((x for x in names if 'SHA256SUM' in x),None)
            if manifest:
                lines=read(manifest).decode('utf-8-sig').splitlines()
                for line in lines:
                    h,n=line.split(None,1)
                    assert sha256(read(Path(n.strip().lstrip('*')).name)).hexdigest()==h
                print(t,'SHA',len(lines),flush=True)
            if not (root/'checker').exists():
                (root/'tool.c').write_bytes(read('drat-trim.c'))
                subprocess.run(['cc','-O2',root/'tool.c','-o',root/'checker'],check=True)
            proofs={'Doppelschnittkapazitaet':[('no_fix','NF_TRIM.drat'),('KLEIN','KLEIN.drat')],'Dreierkopplung':[('ZWANG_43_76','ZWANG_43_76.drat')],'Zeile36':[(x,x+'.rup') for x in ['REP82_4','REP83_3']],'Paar75_83':[(x,x+'.rup') for x in ['P4','KERN26','KERN53','KERNnone']]}.get(t,[])
            for formula,proof in proofs:
                (root/'f').write_bytes(read(formula+'.cnf'));(root/'p').write_bytes(read(proof))
                res=subprocess.run([root/'checker',root/'f',root/'p','-U'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
                assert res.returncode==0 and b's VERIFIED' in res.stdout,(t,formula,res.stdout[-400:])
                print(t,formula,'RUP VERIFIED',flush=True)
            for name in ['REP82_5.json','REP83_4.json','K5.json','XEDGE.json','X61.json']:
                if name not in names:continue
                doc=json.loads(read(name));g=[set() for _ in labels]
                for a,b in doc['edges']:
                    assert a!=b and b not in g[a]
                    g[a].add(b);g[b].add(a)
                for a,b in combinations(range(84),2):
                    got=len(labels[a]&labels[b])+len(g[a]&g[b])
                    assert got<=2-(b in g[a]),(name,a,b)
                    if a in doc['full'] and b in doc['full']:assert got==2-(b in g[a])
                for a in doc['full']:assert len(g[a])==12
                if name=='XEDGE.json': assert 83 in g[75] and not g[75]&g[83]
                if name=='X61.json': assert 83 not in g[75] and g[75]&g[83]=={61}
                print(name,len(doc['full']),'complete outer degrees, full/full equalities and 3486 caps OK; pair 75/83',83 in g[75],sorted(g[75]&g[83]),flush=True)

