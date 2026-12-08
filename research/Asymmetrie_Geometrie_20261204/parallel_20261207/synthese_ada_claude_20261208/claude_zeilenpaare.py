"""Prüft die gemeinsame Belegbarkeit je zweier der 76 noch freien Zeilen."""
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from claude_einzelzeilen import dimacs, teilformel
from restgleichungen import claudebelege, claude, fortpflanzen
from zweigpruefung import BASIS


def main():
    suchlauf = len(sys.argv) > 1
    solver = Path(sys.argv[1]).resolve() if suchlauf else None
    datei = BASIS/'paarzeugen.json'
    daten = {} if suchlauf else json.loads(datei.read_text('ascii'))
    with tempfile.TemporaryDirectory() as tr, ZipFile(BASIS/'einzelzeilen_belege.zip') as archiv:
        t = Path(tr)
        kanten = list(combinations(range(76),2))
        for name,key,m in claudebelege():
            system,n = claude(key,m,8)
            werte = []
            assert fortpflanzen(system,n,werte)[0] == 'Fixpunkt'
            base = json.loads(archiv.read(name+'_18.json'))
            pools = [[int(base[str(r)],16)] for r in range(76)]
            if not suchlauf:
                for r,weiter in enumerate(daten[name]):
                    pools[r].extend(int(s,16) for s in weiter)
            lokal = [[i for i,e in enumerate(kanten) if r in e] for r in range(76)]
            cs = [teilformel(system,werte,r,17) for r in range(76)]
            def werte_beim_paar(r,pos):
                return {(mask>>pos)&1 for mask in pools[r]}
            offen = []
            for i,(r,s) in enumerate(kanten):
                a,b = lokal[r].index(i),lokal[s].index(i)
                if werte_beim_paar(r,a) & werte_beim_paar(s,b):
                    continue
                if suchlauf:
                    for idx,pos,wert in ((r,a,(pools[s][0]>>b)&1),(s,b,(pools[r][0]>>a)&1)):
                        literal = pos+1 if wert else -pos-1
                        (t/'fix.cnf').write_bytes(dimacs([*cs[idx],(literal,)]))
                        res = subprocess.run([solver,t/'fix.cnf','-',t/'model','-1'],capture_output=True)
                        if res.returncode == 10:
                            model = set(map(int,(t/'model').read_text('ascii').split()))
                            pools[idx].append(sum(1<<(j-1) for j in range(1,76) if j in model))
                            break
                        assert res.returncode == 20
                if not werte_beim_paar(r,a) & werte_beim_paar(s,b):
                    offen.append((r,s))
            for r,ms in enumerate(pools):
                for mask in ms:
                    assert 0 <= mask < 1<<75
                    auswahl = {i for j,i in enumerate(lokal[r]) if mask & (1<<j)}
                    assert all(werte[i]==-1 or werte[i]==int(i in auswahl) for i in lokal[r])
                    for gruppe,soll in system[17*r:17*r+17]:
                        assert sum(i in auswahl for i in gruppe) == soll
            print(name,len(kanten)-len(offen),'Paare direkt belegt;',len(offen),'ohne Beleg;',sum(map(len,pools)),'Einzelbelegungen',offen,flush=True)
            if suchlauf:
                daten[name] = [[format(i,'x') for i in ms[1:]] for ms in pools]
            else:
                assert not offen
    if suchlauf:
        datei.write_text(json.dumps(daten,separators=(',',':'))+'\n',encoding='ascii',newline='\n')


if __name__ == '__main__':
    main()
