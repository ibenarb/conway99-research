"""Kann man drei der zwölf positiven Sternprüfungen allein aus den Labelgraden zurückgewinnen?"""
import csv
from itertools import combinations
import json
from pathlib import Path


HIER = Path(__file__).resolve().parent
ADRESSEN = [e for e in combinations(range(14), 2) if e[0] // 2 != e[1] // 2]


def paarungen(punkte):
    if not punkte:
        yield ()
        return
    a = punkte[0]
    for i, b in enumerate(punkte[1:], 1):
        for rest in paarungen(punkte[1:i] + punkte[i + 1:]):
            yield ((a,b),) + rest


PAARUNGEN = {n: list(paarungen(tuple(range(2*n)))) for n in (2,3)}


def alternative(alt, erlaubt):
    enden = [a for e in alt for a in e]
    for muster in PAARUNGEN[len(alt)]:
        neu = []
        for i,j in muster:
            e = tuple(sorted((enden[i],enden[j])))
            if e not in erlaubt or e in neu:
                break
            neu.append(e)
        else:
            return tuple(sorted(neu))
    return None


def trippel(kanten):
    erlaubt = set(ADRESSEN) - set(kanten) - {(0,2)}
    sicher = {frozenset((a,b)) for a,b in combinations(kanten,2) if alternative((a,b),erlaubt) is None}
    for t in combinations(kanten,3):
        if all(frozenset(p) in sicher for p in combinations(t,2)) and alternative(t,erlaubt) is None:
            return t
    return None


def main():
    quelle = HIER.parent/'wurzeltransport_katalog_20261208'/'root_zuordnung.csv'
    ausgabe = []
    rest = []
    with quelle.open() as f:
        for d in csv.DictReader(f):
            maske = int(d['mask'], 16)
            kanten = [e for j,e in enumerate(ADRESSEN) if maske >> j & 1]
            t = trippel(kanten)
            i = int(d['ROOT8105_id'])
            if t:
                ausgabe.append((i, *[ADRESSEN.index(e) for e in t]))
            else:
                rest.append(i)
    assert len(ausgabe) + len(rest) == 8105
    with (HIER/'neun_sternproben.csv').open('w', encoding='ascii', newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(('ROOT8105_id','auslassen_1','auslassen_2','auslassen_3'))
        w.writerows(ausgabe)
    erg = dict(neun_genuegen=len(ausgabe),zehn_erforderlich=len(rest),ids_zehn=rest)
    (HIER/'sternprobe.json').write_text(json.dumps(erg,separators=(',',':'))+'\n',encoding='ascii',newline='\n')
    print(len(ausgabe),len(rest),rest[:10])


if __name__ == '__main__':
    main()
