"""Generiert die 18 Instanzen aus dem veröffentlichten 28-Ecken-Rahmenkatalog."""
from itertools import product
import json
from pathlib import Path
import sys

BASIS = Path(__file__).resolve().parent
KATALOG = BASIS.parent / 'wurzeltransport_katalog_20261208'
AUFTRAG = BASIS.parent / 'fortsetzung_20261208_nachmittag'
sys.path.insert(0, str(KATALOG))
sys.path.insert(0, str(AUFTRAG))
from direktpruefung import graph
from rahmenstart import adressen


def instanz(daten):
    g = graph(daten)
    gemeinsam = g[0] & g[1]
    privat = [sorted(g[w] - gemeinsam) for w in (0, 1)]
    seiten = []
    for w in (0, 1):
        a = sorted(adressen(g, w), key=lambda p: (sorted(set(p) & gemeinsam), p))
        seiten.append(a)
    soll = [2 - (j in g[i]) - len(g[i] & g[j]) for i, j in product(*privat)]
    return seiten, privat, soll


def main():
    ziel = Path(sys.argv[1])
    ziel.mkdir(exist_ok=True, parents=True)
    for k, d in enumerate(json.loads((KATALOG / 'ordnung4_belege.json').read_text('utf8')), 1):
        seiten, privat, soll = instanz(d)
        rows = [' '.join(map(str, soll))]
        for adressliste, labels in zip(seiten, privat):
            for a in adressliste:
                pos = [labels.index(i) for i in a if i in labels]
                rows.append(' '.join(map(str, pos + [-1] * (2-len(pos)))))
        (ziel / f'{k:02}.in').write_text('\n'.join(rows)+'\n', encoding='ascii')


if __name__ == '__main__':
    main()
