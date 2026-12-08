"""Listet kleinste mögliche Zeilenwechsel bei punktweise festen Rahmeninzidenzen."""
import argparse
import csv
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys


def auswerten(spalten):
    assert len(set(spalten)) == len(spalten)
    paarsummen = defaultdict(list)
    for i, j in combinations(range(len(spalten)), 2):
        a, b = spalten[i], spalten[j]
        # Vereinigung und Schnitt codieren jede Koordinate der ganzzahligen Summe.
        paarsummen[(a | b, a & b)].append((i, j))
    wechsel = []
    for paare in paarsummen.values():
        for links, rechts in combinations(paare, 2):
            assert not set(links).intersection(rechts)
            wechsel.append((*links, *rechts))
    punkte = {i for w in wechsel for i in w}
    return len(spalten), len(wechsel), len(punkte)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('daten', type=Path)
    basis = parser.parse_args().daten
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['graph', 'rahmen', 'aussenpunkte', 'viererwechsel_bis_vorzeichen', 'beteiligte_punkte'])
    for z in json.loads((basis/'zeugen.json').read_text('utf8')):
        spalten = [sum(1 << i for i in set(a + b)) for a, b in z['paare']]
        out.writerow(['99', z['rahmen'], *auswerten(spalten)])
    for name in ('bvls_243', 'djematene_243'):
        nachbarn = [set() for _ in range(243)]
        for zeile in (basis/(name + '.edges')).read_text('ascii').splitlines():
            i, j = map(int, zeile.split())
            nachbarn[i].add(j)
            nachbarn[j].add(i)
        rahmen = sorted({0, 4} | nachbarn[0] | nachbarn[4])
        aussen = sorted(set(range(243)) - set(rahmen))
        spalten = [sum(1 << i for i, v in enumerate(rahmen) if v in nachbarn[u]) for u in aussen]
        out.writerow([name, '(0,4)', *auswerten(spalten)])


if __name__ == '__main__':
    main()
