"""Prüft erzwungene Außenkanten an beiden Zerlegungen mit derselben Ganzzahlregel."""
from collections import defaultdict, deque
import csv
from itertools import combinations
import json
import sys
from zipfile import ZipFile

from zweigpruefung import ADR, BASIS, MARK, REST, innen, pruefe


def gleichungen(gruppen, soll):
    anzahl = len(soll)
    kanten = {e:i for i,e in enumerate(combinations(range(anzahl),2))}
    result = []
    for r,zeile in enumerate(soll):
        for gruppe,ziel in zip(gruppen,zeile,strict=True):
            ids = [kanten[tuple(sorted((r,t)))] for t in sorted(gruppe) if t != r]
            result.append((ids,ziel))
    return result, len(kanten)


def fortpflanzen(system, anzahl, werte=None):
    if werte is None:
        werte = []
    werte.extend([-1]*anzahl)
    zuordnung = defaultdict(list)
    frei, rest = [], []
    for i,(variablen,ziel) in enumerate(system):
        frei.append(len(variablen))
        rest.append(ziel)
        for k in variablen:
            zuordnung[k].append(i)
    queue = deque(range(len(system)))
    while queue:
        i = queue.popleft()
        if not 0 <= rest[i] <= frei[i]:
            return 'Widerspruch',sum(v >= 0 for v in werte),i
        if not frei[i] or rest[i] not in (0,frei[i]):
            continue
        wert = int(rest[i] != 0)
        for k in system[i][0]:
            if werte[k] >= 0:
                continue
            werte[k] = wert
            for j in zuordnung[k]:
                frei[j] -= 1
                rest[j] -= wert
                queue.append(j)
    return 'Fixpunkt',sum(v >= 0 for v in werte),''


def claude(key,masken,letztes_label):
    fix = innen(key)
    columns = [{i for i in range(8) if mask & (1<<i)} for mask in masken]
    labels = range(letztes_label+1)
    gruppen = [{k for k,a in enumerate(REST) if c in a} for c in labels]
    gruppen += [{k for k,s in enumerate(columns) if i in s} for i in range(8)]
    soll = []
    for a,s in zip(REST,columns,strict=True):
        zeile = [2-(c in a)-((c^1) in a)-sum(c in MARK[i] for i in s) for c in labels]
        zeile += [2-(i in s)-len(set(a)&set(e))-len(fix[i]&s) for i,e in enumerate(MARK)]
        soll.append(zeile)
    return gleichungen(gruppen,soll)


def claudebelege():
    with ZipFile(next(BASIS.glob('Conway99_Zwei_Aussenzeilen_Beilagen*.zip'))) as z:
        for name in ['leiter_0-6_pq','f29_0-6']:
            d = json.loads(z.read(next(n for n in z.namelist() if n.endswith('/'+name+'.json'))))
            adj = [set() for a in ADR]
            for i,j in d['kanten']:
                adj[i].add(ADR[j])
                adj[j].add(ADR[i])
            from zweigpruefung import SICHT
            names = []
            for u,einzeln in [(6,'z'),(7,'y')]:
                sieht = {i for i in range(6) if MARK[i] in adj[ADR.index(MARK[u])]}
                names.append(next(n for n in ('-',einzeln,'v','w',"w'",einzeln+",w'") if set(SICHT[n])==sieht))
            key = (*names,int(MARK[7] in adj[ADR.index(MARK[6])]))
            masken = [sum(1<<i for i,e in enumerate(MARK) if a in adj[ADR.index(e)]) for a in REST]
            yield name,key,masken


def zweirahmen():
    pfad = BASIS.parent/'rahmenkopplung_20261208'
    sys.path.insert(0,str(pfad))
    from pruefe_zeugen import rahmen
    z = json.loads((pfad/'zeugen.json').read_text('utf8'))
    d = json.loads((BASIS.parent/'wurzeltransport_katalog_20261208'/'ordnung4_belege.json').read_text('utf8'))
    for beleg,rahmendaten in zip(z,d,strict=True):
        nachbarn = [set() for _ in range(28)]
        for a,b in rahmen(rahmendaten):
            nachbarn[a].add(b)
            nachbarn[b].add(a)
        rand = [set(a+b) for a,b in beleg['paare']]
        gruppen = [{i for i,s in enumerate(rand) if k in s} for k in range(28)]
        soll = [[2-(k in s)-len(n&s) for k,n in enumerate(nachbarn)] for s in rand]
        yield beleg['rahmen'],gleichungen(gruppen,soll)


def main():
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['herkunft','beleg','exakte_zeilen','gleichungen','kantenvariablen','stand','festlegungen','konfliktgleichung_ab_null'])
    def bericht(quelle,beleg,exakt,instanz):
        system,anzahl = instanz
        stand,n,i = fortpflanzen(system,anzahl)
        out.writerow([quelle,beleg,exakt,len(system),anzahl,stand,n,i])
        return stand
    for name,key,m in claudebelege():
        for l in (6,7,8):
            stand = bericht('Claude_Kantenliste',name,l+10,claude(key,m,l))
            if l==6:
                assert stand == 'Fixpunkt'
    for i,d in enumerate(json.loads((BASIS/'spaltenzeugen.json').read_text('ascii')),1):
        key = tuple(d['zweig'])
        pruefe(key,d['masken'])
        bericht('Eigene_acht_Spalten',i,18,claude(key,d['masken'],8))
    for nr,instanz in zweirahmen():
        bericht('Zweiwurzel',nr,'28_Rahmenzeilen_als_Ziel',instanz)


if __name__ == '__main__':
    main()
