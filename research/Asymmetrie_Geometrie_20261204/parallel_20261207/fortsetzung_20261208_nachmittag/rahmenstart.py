"""Erzeuge die Eingaben für die 144 Restgleichungen in den 18 Zweierwurzelrahmen."""
import argparse
from collections import Counter
import csv
from itertools import combinations
import json
from pathlib import Path
import sys


def adressen(graph, wurzel):
    labels = graph[wurzel]
    erlaubt = {paar for paar in combinations(sorted(labels), 2) if paar[1] not in graph[paar[0]]}
    belegt = [tuple(sorted(graph[i] & labels)) for i in range(len(graph)) if i != wurzel and i not in labels]
    assert len(erlaubt) == 84 and len(set(belegt)) == len(belegt) == 13
    assert set(belegt) <= erlaubt
    return sorted(erlaubt - set(belegt))


def rahmen(daten, graph):
    g = graph(daten)
    links, rechts = adressen(g, 0), adressen(g, 1)
    gemeinsam = g[0] & g[1]
    privat_l = sorted(g[0] - gemeinsam)
    privat_r = sorted(g[1] - gemeinsam)
    assert len(links) == len(rechts) == 71 and len(privat_l) == len(privat_r) == 12
    klassen_l = Counter(tuple(sorted(set(a) & gemeinsam)) for a in links)
    klassen_r = Counter(tuple(sorted(set(b) & gemeinsam)) for b in rechts)
    assert klassen_l == klassen_r
    paare = [(i, j, 2 - int(j in g[i]) - len(g[i] & g[j])) for i in privat_l for j in privat_r]
    assert len(paare) == 144 and all(0 <= v <= 2 for i, j, v in paare)
    # Summiere die 144 Gleichungen zuerst längs einer linken bzw. rechten
    # Zeile. Die Anzahl privater Gegenlabels ist 2 minus gemeinsame Labels.
    for seite, privat, adressliste in ((0, privat_l, links), (1, privat_r, rechts)):
        for i in privat:
            erwartet = sum(2 - len(set(a) & gemeinsam) for a in adressliste if i in a)
            assert sum(p[2] for p in paare if p[seite] == i) == erwartet
    return (len(links), sorted(klassen_l.values()), sum(v*v for v in klassen_l.values()),
            sorted(Counter(v for i, j, v in paare).items()), sum(v for i, j, v in paare))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('quellen', nargs='?', default=str(Path(__file__).resolve().parent))
    args = parser.parse_args()
    basis = Path(args.quellen).resolve()
    sys.path.insert(0, str(basis))
    from direktpruefung import graph
    daten = json.loads((basis / 'ordnung4_belege.json').read_text(encoding='utf8'))
    assert len(daten) == 18
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['rahmen', 'root_id', 'adressen_je_seite', 'klassengroessen', 'kandidaten_vor_nullfilter',
                     'soll_0', 'soll_1', 'soll_2', 'summe_soll'])
    for nummer, eintrag in enumerate(daten, 1):
        anzahl, klassen, kandidaten, histogramm, gesamt = rahmen(eintrag, graph)
        h = dict(histogramm)
        writer.writerow([nummer, eintrag['root_id'], anzahl, '+'.join(map(str, klassen)),
                         kandidaten, h.get(0, 0), h.get(1, 0), h.get(2, 0), gesamt])


if __name__ == '__main__':
    main()
