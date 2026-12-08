"""Kann eine freie Außenzeile alle 21 festgelegten Zeilen gleichzeitig treffen?"""
import csv
from itertools import combinations
import json
from zipfile import ZipFile

from gegenprobe import ADR, BASIS, Y, Z, U, V, W, graph, maske


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length()-1
        m ^= b


def zeile(nb,fest,r):
    fix=maske(fest)
    frei=[v for v in range(15,99) if v!=r and v not in fest]
    bedarf=[2-int(bool(nb[r]&(1<<a)))-(nb[r]&nb[a]&fix).bit_count() for a in fest]
    if min(bedarf)<0:
        return None
    gruppen=[sum(1<<j for j,v in enumerate(frei) if nb[v]&(1<<a)) for a in fest]
    spalten=[tuple(bits(sum(1<<i for i,g in enumerate(gruppen) if g&(1<<j)))) for j in range(len(frei))]
    feste_nachbarn=list(bits(nb[r]&fix))
    def vertraeglich(v):
        if (nb[r]&nb[v]&fix).bit_count()>=2:
            return False
        # Bei r~v wäre r zusätzlich gemeinsamer Nachbar von v und jedem
        # festen Nachbarn von r. Auch diese Paare müssen noch Platz haben.
        return all((nb[a]&nb[v]&fix).bit_count() < 2-((nb[a]>>v)&1) for a in feste_nachbarn)
    erlaubt=sum(1<<j for j,v in enumerate(frei) if vertraeglich(v))
    konflikt=[0]*len(frei)
    for i,j in combinations(range(len(frei)),2):
        if (nb[frei[i]]&nb[frei[j]]&fix).bit_count()>=2:
            konflikt[i] |= 1<<j
            konflikt[j] |= 1<<i
    def suche(rest,kandidaten):
        if not any(rest):
            return 0
        for need,g in zip(rest,gruppen):
            if need==0:
                kandidaten &= ~g
        wahl=None
        kosten=None
        for need,g in zip(rest,gruppen):
            if need:
                s=kandidaten&g
                n=s.bit_count()
                if n<need:
                    return None
                preis=n if need==1 else n*(n-1)//2
                if kosten is None or preis<kosten:
                    kosten=preis
                    wahl=need,s
        need,menge=wahl
        for teil in combinations(bits(menge),need):
            neu=list(rest)
            weiter=kandidaten&~menge
            gesetzt=0
            for j in teil:
                if konflikt[j]&gesetzt:
                    break
                gesetzt |= 1<<j
                weiter &= ~konflikt[j]
                for i in spalten[j]:
                    neu[i]-=1
            else:
                if min(neu)>=0:
                    loesung=suche(neu,weiter)
                    if loesung is not None:
                        return loesung|gesetzt
        return None
    result=suche(bedarf,erlaubt)
    if result is None:
        return None
    neu=(nb[r]&fix) | maske([frei[j] for j in bits(result)])
    assert neu.bit_count()==14
    assert all((nb[a]&neu).bit_count()==2-int(bool(neu&(1<<a))) for a in fest)
    assert all(not (konflikt[j]&result) for j in bits(result))
    return f'{neu:025x}'


def main():
    aus=[]
    modelle={}
    with ZipFile(next(BASIS.glob('Conway99_Dreifachspitze_Beilagen*.zip'))) as z:
        for n in sorted(z.namelist()):
            if '/aus/fall2_' not in n or not n.endswith('_0_8.json') or '_ax_' in n:
                continue
            d=json.loads(z.read(n))
            if 'kanten' not in d:
                continue
            nb=graph(d['kanten'])
            fest=[*range(15),Y,Z,U,V,W,ADR[tuple(d['wstrich'])]]
            werte={r:zeile(nb,fest,r) for r in range(15,99) if r not in fest}
            assert len(werte)==78
            name=n.rsplit('/',1)[1]
            modelle[name]=werte
            unmoeglich=[r for r,wert in werte.items() if wert is None]
            aus.append((name,len(unmoeglich),' '.join(map(str,unmoeglich))))
    with (BASIS/'einzelzeilen.csv').open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('datei','unmoegliche_zeilen','ecken'))
        out.writerows(aus)
    (BASIS/'einzelzeilen_zeugen.json').write_text(json.dumps(modelle,separators=(',',':'))+'\n',encoding='ascii',newline='\n')
    print([(n,anz) for n,anz,_ in aus])


if __name__=='__main__':
    main()
