"""Vergleicht zwei Paritätsrechnungen für alle lokalen Wurzeltauscher der 18 Rahmen."""
from collections import Counter
import csv
from itertools import combinations
import json
import sys

from eingabe import KATALOG
from direktpruefung import abbildungen
from pruefe_zeugen import rahmen


def bewege(paar, perm):
    return tuple(sorted(perm[v] for v in paar))


def zweizyklen(menge, bild):
    assert set(menge) == {bild(x) for x in menge}
    assert all(bild(bild(x)) == x for x in menge)
    bewegt = sum(bild(x) != x for x in menge)
    assert bewegt % 2 == 0
    return bewegt // 2


def main():
    original = json.loads((KATALOG / 'ordnung4_belege.json').read_text('utf8'))
    referenz = json.loads((KATALOG / 'ordnung4_direkt.json').read_text('utf8'))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['rahmen', 'root_id', 'tauscher', 'zweizyklen_von_g2_auf_71', 'fixpunkte_von_g2_auf_71'])
    for nummer, (d, ref) in enumerate(zip(original, referenz), 1):
        g = [set() for _ in range(28)]
        for a, b in rahmen(d):
            g[a].add(b)
            g[b].add(a)
        tauscher = list(abbildungen(g, g, True))
        assert len(set(tauscher)) == len(tauscher) == ref['tauschordnungen']['4']
        zaehler = Counter()
        for p in tauscher:
            assert p[0] == 1 and p[1] == 0
            assert all({p[j] for j in g[i]} == g[p[i]] for i in range(28))
            h = [p[p[i]] for i in range(28)]
            assert h != list(range(28)) and all(h[h[i]] == i for i in range(28))
            ergebnis = []
            for x in (0, 1):
                labels = g[x]
                partner = {tuple(sorted((i, j))) for i in labels for j in g[i] & labels}
                verbraucht = {tuple(sorted(g[v] & labels)) for v in range(28) if v != x and v not in labels}
                potenziell = set(combinations(sorted(labels), 2))
                frei = potenziell - partner - verbraucht
                assert len(frei) == 71 and len(verbraucht) == 13 and len(partner) == 7
                n = zweizyklen(frei, lambda a: bewege(a, h))
                # Auf allen 91 Zweiermengen von 14 Labels ist das Vorzeichen
                # stets positiv. Die übrigen Teile haben 7 bzw. 13 Elemente.
                p7 = zweizyklen(partner, lambda a: bewege(a, h))
                p13 = zweizyklen(verbraucht, lambda a: bewege(a, h))
                assert (p7 + p13) % 2 == n % 2 == 1
                ergebnis.append(n)
            assert ergebnis[0] == ergebnis[1]
            zaehler[ergebnis[0]] += 1
        assert len(zaehler) == 1
        n = next(iter(zaehler))
        writer.writerow([nummer, d['root_id'], len(tauscher), n, 71-2*n])


if __name__ == '__main__':
    main()
