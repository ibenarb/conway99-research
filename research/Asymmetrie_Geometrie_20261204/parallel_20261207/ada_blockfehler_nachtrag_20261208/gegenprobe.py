"""Unabhängige Kontrolle der neun Sternprüfungen am historischen ROOT8105-CSV-Index."""
import csv
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path


HIER = Path(__file__).resolve().parent
ADRESSEN = [e for e in combinations(range(14),2) if e[0]//2 != e[1]//2]


@lru_cache(maxsize=None)
def gradrealisierungen(grade):
    # Unter allen einfachen Graphen mit drei Kanten die geforderten Randgrade wählen.
    n = len(grade)
    kanten = list(combinations(range(n),2))
    aus = []
    for drei in combinations(kanten,3):
        d = [0]*n
        for a,b in drei:
            d[a] += 1
            d[b] += 1
        if tuple(d) == grade:
            aus.append(tuple(kanten.index(e) for e in drei))
    return aus


def anzahl_rest(drei, gesperrt):
    labels = sorted({v for e in drei for v in e})
    grade = tuple(sum(v in e for e in drei) for v in labels)
    bits = [e not in gesperrt or e in drei for e in combinations(labels,2)]
    return sum(bits[i] and bits[j] and bits[k] for i,j,k in gradrealisierungen(grade))


def nachtrag():
    assert [(g,m) for g,m in product(range(3,8),range(22)) if g<=2*m and g+m<=5] == [(3,2)]
    maxzahlen = []
    for geteilt in (True,False):
        werte = []
        for a,b,c,d in product(range(12), repeat=4):
            aus = (a+c,b,d) if geteilt else (a,b,c,d)
            ein = (b+d,a,c) if geteilt else (b,a,d,c)
            if sum(v>0 for v in aus)==3 and max(aus+ein)<=11 and all(abs(i-j)<=2 for i,j in zip(aus,ein)):
                werte.append(sum(aus))
        maxzahlen.append((len(werte),max(werte)))
    assert maxzahlen == [(887,22),(392,24)]
    return maxzahlen


def main():
    print('Flusskontrolle',nachtrag(),flush=True)
    with (HIER/'neun_sternproben.csv').open() as f:
        zeugen = {int(row[0]):tuple(ADRESSEN[int(j)] for j in row[1:]) for row in list(csv.reader(f))[1:]}
    rest = set(json.loads((HIER/'sternprobe.json').read_text())['ids_zehn'])
    assert set(zeugen).isdisjoint(rest) and set(zeugen)|rest == set(range(1,8106))
    exakte, varianten = 0,0
    quelle = HIER.parent/'wurzeltransport_katalog_20261208'/'root_zuordnung.csv'
    with quelle.open() as f:
        for d in csv.DictReader(f):
            i,maske = int(d['ROOT8105_id']),int(d['mask'],16)
            kanten = tuple(p for j,p in enumerate(ADRESSEN) if (maske >> j) & 1)
            gesperrt = set(kanten)|{(0,2)}|{(j,j+1) for j in range(0,14,2)}
            if i in zeugen:
                t = zeugen[i]
                assert len(set(t))==3 and set(t)<=set(kanten) and anzahl_rest(t,gesperrt)==1
                exakte += 1
            else:
                for t in combinations(kanten,3):
                    assert anzahl_rest(t,gesperrt)>=2
                    varianten += 1
    print('Eindeutige Belege',exakte,'mehrdeutige Restprobleme',varianten,flush=True)


if __name__ == '__main__':
    main()
