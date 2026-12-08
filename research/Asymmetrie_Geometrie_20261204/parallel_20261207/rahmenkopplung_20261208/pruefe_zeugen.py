"""Liest nur Rahmen und explizite Viererlisten und rekonstruiert 99er-Teilgraphen."""
from collections import Counter
import csv
from itertools import combinations
import json
from pathlib import Path
import sys


def rahmen(d):
    kanten = {(0, a) for a in range(2, 16)}
    kanten.update({(1, 2), (1, 4)})
    for a, b in [(0, 1), (2, 3), *d['linke_paare']]:
        kanten.add((2+a, 2+b))
    for k, (a, b) in enumerate(d['kontakte'], 16):
        kanten.update({(1, k), (2+a, k), (2+b, k)})
    kanten.update((16+a, 16+b) for a, b in d['rechte_paare'])
    return {tuple(sorted(e)) for e in kanten}


def pruefe(d, paare, umgekehrt):
    x, y = (1, 0) if umgekehrt else (0, 1)
    kanten = rahmen(d)
    nachbarn = {i: set() for i in range(99)}
    def add(i, j):
        assert i != j and j not in nachbarn[i]
        nachbarn[i].add(j)
        nachbarn[j].add(i)
    for i, j in kanten:
        add(i, j)
    l, r = nachbarn[x].copy(), nachbarn[y].copy()
    assert len(l) == len(r) == 14 and len(l & r) == 2 and y not in l
    assert len(paare) == 71
    for v, eintrag in enumerate(paare, 28):
        a, b = [set(seite) for seite in (reversed(eintrag) if umgekehrt else eintrag)]
        assert len(a) == len(b) == 2 and a <= l and b <= r
        assert (a & r) == (b & l)
        for label in a | b:
            add(v, label)
    for wurzel, labels in ((x, l), (y, r)):
        erfasst = Counter(tuple(sorted(nachbarn[v] & labels)) for v in range(99) if v != wurzel and v not in labels)
        erlaubt = {tuple(sorted((i, j))) for i, j in combinations(labels, 2) if j not in nachbarn[i]}
        assert len(erlaubt) == 84 and erfasst == Counter({a: 1 for a in erlaubt})
    geprueft = 0
    for i in l-r:
        for j in r-l:
            assert len(nachbarn[i] & nachbarn[j]) == 2 - int(j in nachbarn[i]), (i,j)
            geprueft += 1
    assert geprueft == 144
    # Zusätzlich sämtliche Rahmeneckenpaare direkt am Teilgraphen prüfen.
    for i, j in combinations(range(28), 2):
        assert len(nachbarn[i] & nachbarn[j]) == 2 - int(j in nachbarn[i])
    assert all(len(nachbarn[v]) == 14 for v in range(28))
    return geprueft


def main():
    basis = Path(__file__).resolve().parent
    original = json.loads((basis.parent / 'wurzeltransport_katalog_20261208' / 'ordnung4_belege.json').read_text('utf8'))
    zeugen = json.loads((basis / 'zeugen.json').read_text('utf8'))
    assert [z['rahmen'] for z in zeugen] == list(range(1, 19))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['rahmen', 'root_id', 'status_144', 'private_paare_hin', 'private_paare_zurueck',
                     'alle_rahmenpaare_je_sicht', 'zeugendatei', 'zeugenschluessel'])
    for nr, (d, z) in enumerate(zip(original, zeugen), 1):
        assert d['root_id'] == z['root_id']
        hin = pruefe(d, z['paare'], False)
        zurueck = pruefe(d, z['paare'], True)
        writer.writerow([nr, d['root_id'], 'SAT_GEPRUEFT', hin, zurueck, 378, 'zeugen.json', nr])


if __name__ == '__main__':
    main()
