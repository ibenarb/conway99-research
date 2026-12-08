"""Generiert eine unabhängige SAT-Kodierung der acht markierten Spalten."""
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from zweigpruefung import BASIS, MARK, REST, daten, innen, partner, pruefe


class Formel:
    def __init__(self):
        self.variablen = 0
        self.klauseln = []

    def neu(self):
        self.variablen += 1
        return self.variablen

    def und(self, a, b):
        v = self.neu()
        self.klauseln.extend([(-v,a),(-v,b),(v,-a,-b)])
        return v

    def hoechstens(self, werte, ziel):
        if ziel < len(werte):
            self.klauseln.extend(tuple(-v for v in g) for g in combinations(werte,ziel+1))

    def exakt(self, werte, ziel):
        if not 0 <= ziel <= len(werte):
            self.klauseln.append(())
        elif not ziel:
            self.klauseln.extend([(-v,) for v in werte])
        elif len(werte) <= 14:
            self.hoechstens(werte,ziel)
            self.klauseln.extend(combinations(werte,len(werte)-ziel+1))
        else:
            # prev[j] bedeutet: bisher mindestens j+1 wahre Eingaben.
            prev = []
            for x in werte:
                neu = [self.neu() for j in range(min(len(prev)+1,ziel))]
                if len(prev) == ziel:
                    self.klauseln.append((-prev[-1],-x))
                for j,v in enumerate(neu):
                    alt = prev[j:j+1]
                    davor = prev[j-1:j] if j else []
                    if alt:
                        self.klauseln.append((-alt[0],v))
                    self.klauseln.append(tuple([-x,*[-a for a in davor],v]))
                    self.klauseln.append(tuple([-v,*alt,x]))
                    if davor:
                        self.klauseln.append(tuple([-v,*alt,*davor]))
                prev = neu
            self.klauseln.append((prev[-1],))

    def schreiben(self, path):
        with path.open('w',encoding='ascii') as f:
            print('p cnf',self.variablen,len(self.klauseln),file=f)
            for k in self.klauseln:
                print(*k,0,file=f)


def instanz(key):
    fix = innen(key)
    f = Formel()
    b = [[f.neu() for a in REST] for i in MARK]
    for i,e in enumerate(MARK):
        for c in range(14):
            bedarf = 2-(c in e)-((c^1) in e)-sum(c in MARK[j] for j in fix[i])
            f.exakt([v for a,v in zip(REST,b[i]) if c in a],bedarf)
    for i,j in combinations(range(8),2):
        ziel = 2-(j in fix[i])-len(set(MARK[i])&set(MARK[j]))-len(fix[i]&fix[j])
        if ziel == 0:
            f.klauseln.extend((-a,-c) for a,c in zip(b[i],b[j]))
        else:
            f.exakt([f.und(a,c) for a,c in zip(b[i],b[j])],ziel)
    treffer = []
    for k,a in enumerate(REST):
        for i,e in enumerate(MARK):
            f.hoechstens([b[j][k] for j in sorted(fix[i]|{i})],2-len(set(a)&set(e)))
        for c in range(14):
            f.hoechstens([b[i][k] for i,e in enumerate(MARK) if c in e],2-(c in a)-((c^1) in a))
        if a[1] >= 4 and a[0] <= 3:
            if a[0] in (1,2):
                f.klauseln.extend([(-b[3][k],-b[4][k]),(-b[4][k],-b[5][k])])
            i = 0 if a[0] in (0,2) else 1
            treffer.append(f.und(b[i][k],b[5][k]))
    f.exakt(treffer,1-int(key[0]=="z,w'")-int(key[1]=="y,w'"))
    return f,b


def main():
    # PicoSAT-DIMACS-Treiber aus dem Forschungsprojekt: CNF, Beweis, Modell, Entscheidungsbudget.
    solver = Path(sys.argv[1]).resolve()
    ziel = Path(sys.argv[2])
    erlaubt,_ = daten()
    aus = []
    with tempfile.TemporaryDirectory() as tr:
        t = Path(tr)
        for key in sorted(k for k in erlaubt if k <= partner(k)):
            f,b = instanz(key)
            f.schreiben(t/'phase1.cnf')
            run = subprocess.run([solver,t/'phase1.cnf','-',t/'modell','-1'],capture_output=True)
            if run.returncode != 10:
                raise RuntimeError((key,run.returncode,run.stdout[-300:]))
            modell = set(map(int,(t/'modell').read_text('ascii').split()))
            masken = [sum(1<<i for i in range(8) if b[i][k] in modell) for k in range(76)]
            pruefe(key,masken)
            aus.append({'zweig':key,'masken':masken})
            print(len(aus),key,flush=True)
    ziel.write_text(json.dumps(aus,separators=(',',':'))+'\n',encoding='ascii',newline='\n')


if __name__ == '__main__':
    main()
