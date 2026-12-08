"""Prüft die freien Zeilen der beiden konkreten Claude-Vorlagen im linearen Restmodell."""
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from restgleichungen import claudebelege, claude, fortpflanzen
from zweigpruefung import REST, BASIS


def teilformel(system, werte, r, spalten):
    kanten = list(combinations(range(76),2))
    variablen = {i:j for j,i in enumerate((i for i,p in enumerate(kanten) if r in p),1)}
    klauseln = set()
    for i,j in variablen.items():
        if werte[i] >= 0:
            klauseln.add((j if werte[i] else -j,))
    for gruppe,k in system[r*spalten:(r+1)*spalten]:
        positive = [variablen[i] for i in gruppe]
        if not 0 <= k <= len(positive):
            klauseln.add(())
            continue
        klauseln.update(tuple(-i for i in v) for v in combinations(positive,k+1))
        klauseln.update(combinations(positive,len(positive)-k+1))
    return sorted(klauseln)


def dimacs(klauseln):
    return ('p cnf 75 '+str(len(klauseln))+'\n'+''.join(' '.join(map(str,(*c,0)))+'\n' for c in klauseln)).encode('ascii')


def main():
    suchlauf = len(sys.argv) > 2
    solver = Path(sys.argv[1]).resolve() if suchlauf else None
    checker = Path(sys.argv[2 if suchlauf else 1]).resolve() if len(sys.argv)>1 else None
    datei = BASIS/'einzelzeilen_belege.zip'
    with tempfile.TemporaryDirectory() as tr, ZipFile(datei,'w' if suchlauf else 'r') as z:
        t = Path(tr)
        def speichern(n,b):
            i = ZipInfo(n,(2026,12,8,17,0,0))
            i.compress_type = ZIP_DEFLATED
            z.writestr(i,b)
        for name,key,m in claudebelege():
            for level in (7,8):
                zeilen = level+9
                system,n = claude(key,m,level)
                werte = []
                assert fortpflanzen(system,n,werte)[0] == 'Fixpunkt'
                marke = name+'_'+str(level+10)
                positive = {}
                negativ = []
                for r in range(76):
                    cs = teilformel(system,werte,r,zeilen)
                    (t/'row.cnf').write_bytes(dimacs(cs))
                    pf = f'{marke}_{r:02}.rup'
                    if suchlauf:
                        result = subprocess.run([solver,t/'row.cnf',t/'pico.rup',t/'modell','-1'],capture_output=True)
                        if result.returncode == 10:
                            assert (t/'modell').stat().st_size > 0
                            mod = set(map(int,(t/'modell').read_text('ascii').split()))
                            mask = sum(1<<(j-1) for j in range(1,76) if j in mod)
                        else:
                            assert result.returncode == 20
                            kopf,*beweis = (t/'pico.rup').read_bytes().splitlines()
                            assert kopf.startswith(b'%RUP') and beweis[-1] == b'0'
                            speichern(pf,b'\n'.join(beweis)+b'\n')
                    if pf in z.namelist():
                        assert checker is not None, 'Pfad zum RUP-Prüfer angeben'
                        (t/'row.rup').write_bytes(z.read(pf))
                        v = subprocess.run([checker,t/'row.cnf',t/'row.rup'],capture_output=True,check=True)
                        assert b's VERIFIED' in v.stdout.splitlines()
                        negativ.append(REST[r])
                    else:
                        if not suchlauf:
                            mask = int(json.loads(z.read(marke+'.json'))[str(r)],16)
                        assert all(any(bool(mask & (1<<(abs(j)-1))) == (j>0) for j in c) for c in cs)
                        kanten = [i for i,paar in enumerate(combinations(range(76),2)) if r in paar]
                        auswahl = {i for j,i in enumerate(kanten) if mask & (1<<j)}
                        for gruppe,sollwert in system[r*zeilen:(r+1)*zeilen]:
                            assert sum(i in auswahl for i in gruppe) == sollwert
                        assert all(werte[i] == -1 or werte[i] == int(i in auswahl) for i in kanten)
                        positive[r] = format(mask,'x')
                if suchlauf:
                    speichern(marke+'.json',json.dumps(positive,separators=(',',':')).encode('ascii'))
                print(marke,len(positive),'SAT',len(negativ),'UNSAT',negativ,flush=True)


if __name__ == '__main__':
    main()
