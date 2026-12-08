"""Katalog der markierten Kontaktgraphen an einem geordneten Nichtkantenpaar (99,14,1,2)."""
import argparse
import csv
import gzip
import io
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial, prod
from pathlib import Path


ADRESSEN = [e for e in combinations(range(14), 2) if e[0] // 2 != e[1] // 2]
BIT = {e: 1 << i for i, e in enumerate(ADRESSEN)}
GRUPPE = 2 * 2**5 * factorial(5)


def partitionen(rest, minimum):
    if rest == 0:
        yield ()
    for k in range(minimum, rest + 1):
        for ende in partitionen(rest - k, k):
            yield (k,) + ende


def gerueste():
    for p in range(2, 8):
        for q in range(p, 15 - p):
            for kreise in partitionen(14 - p - q, 3):
                yield (p, q), kreise


def paarungen(punkte):
    if not punkte:
        yield ()
        return
    a = punkte[0]
    for i, b in enumerate(punkte[1:], 1):
        for rest in paarungen(punkte[1:i] + punkte[i + 1:]):
            yield ((a, b),) + rest


def geruest(pfade, kreise):
    komponenten = []
    kanten = set()
    generatoren = []

    def erzeuge(alt, neu):
        perm = list(range(14))
        for a, b in zip(alt, neu):
            perm[a] = b
        generatoren.append(perm)

    start = 0
    for i, k in enumerate(pfade + kreise):
        punkte = list(range(start, start + k))
        start += k
        kanten.update(zip(punkte, punkte[1:]))
        erzeuge(punkte, punkte[::-1])
        if i >= 2:
            kanten.add((punkte[0], punkte[-1]))
            erzeuge(punkte, punkte[1:] + punkte[:1])
        if i not in (0, 2) and len(komponenten[-1]) == k:
            vorher = komponenten[-1]
            erzeuge(vorher + punkte, punkte + vorher)
        komponenten.append(punkte)
    enden = [x for c in komponenten[:2] for x in (c[0], c[-1])]
    ordnung = 4 * (1 + (pfade[0] == pfade[1])) * prod(2 * k for k in kreise)
    ordnung *= prod(factorial(n) for n in Counter(kreise).values())
    return enden, kanten, generatoren, ordnung


def sortpaar(a, b):
    return (min(a, b), max(a, b))


def endnorm(t):
    return min(t, t[2:] + t[:2])


@lru_cache(maxsize=None)
def matchingzahl(verbot):
    # Die zehn übrigen H-Kanten als Ecken. Verbot enthält alle gemeinsamen Labels.
    @lru_cache(maxsize=None)
    def rek(maske):
        if not maske:
            return 1
        a = maske & -maske
        rest = maske ^ a
        wahl = rest & ~verbot[a.bit_length() - 1]
        summe = 0
        while wahl:
            b = wahl & -wahl
            summe += rek(rest ^ b)
            wahl ^= b
        return summe
    return rek(1023)


def matchingdaten(kanten, a, b):
    rest = [e for e in sorted(kanten) if a not in e and b not in e]
    assert len(rest) == 10
    return matchingzahl(tuple(sum(1 << j for j, f in enumerate(rest) if set(e) & set(f)) for e in rest))


def typen(pfade, kreise, index=None):
    enden, kanten, generatoren, ordnung = geruest(pfade, kreise)
    terminale = sorted(set(endnorm(t) for t in permutations(enden)))
    rest = tuple(sorted(set(range(14)) - set(enden)))
    paar = list(paarungen(rest))
    ti = {x: i for i, x in enumerate(terminale)}
    pi = {x: i for i, x in enumerate(paar)}
    if index is not None:
        index['terminale'], index['paarungen'], index['klassen'] = ti, pi, {}
    aktionen = []
    for g in generatoren:
        ta = [ti[endnorm(tuple(g[i] for i in t))] for t in terminale]
        pa = [pi[tuple(sorted(sortpaar(g[a], g[b]) for a, b in m))] for m in paar]
        aktionen.append((ta, pa))
    ok = [not kanten.intersection(m) for m in paar]
    besucht = bytearray(len(terminale) * len(paar))
    for k, (a, ap, b, bp) in enumerate(terminale):
        if any(sortpaar(i, j) in kanten for i, j in ((a, ap), (b, bp), (a, b))):
            continue
        anzahl = matchingdaten(kanten, a, b)
        for j, m in enumerate(paar):
            code = k * len(paar) + j
            if besucht[code] or not ok[j]:
                continue
            orbit = [code]
            besucht[code] = 1
            for z in orbit:
                u, v = divmod(z, len(paar))
                for ta, pa in aktionen:
                    bild = ta[u] * len(paar) + pa[v]
                    if not besucht[bild]:
                        besucht[bild] = 1
                        orbit.append(bild)
            assert ordnung % len(orbit) == 0
            aut = ordnung // len(orbit)
            assert GRUPPE % aut == 0
            labels = {a: 0, ap: 1, b: 2, bp: 3}
            for h, (u, v) in enumerate(m):
                labels[u], labels[v] = 4 + 2*h, 5 + 2*h
            maske = sum(BIT[sortpaar(labels[u], labels[v])] for u, v in kanten)
            assert maske.bit_count() == 12 and not maske & BIT[(0, 2)]
            if index is not None:
                for code in orbit:
                    index['klassen'][code] = maske
            yield f'{maske:021x}', aut, GRUPPE // aut, anzahl


def fest_beschriftet():
    # Unabhängig vom Komponentenaufbau. Jeweils alle Nachbarn des kleinsten
    # noch ungesättigten Labels wählen und dessen Restgrad auf null setzen.
    @lru_cache(maxsize=None)
    def rek(d):
        if not any(d):
            return 1
        a = next(i for i, n in enumerate(d) if n)
        erlaubt = [b for b in range(a + 1, 14) if d[b] and (a, b) in BIT and (a, b) != (0, 2)]
        zahl = 0
        for nachbarn in combinations(erlaubt, d[a]):
            neu = list(d)
            neu[a] = 0
            for b in nachbarn:
                neu[b] -= 1
            zahl += rek(tuple(neu))
        return zahl
    return rek((1,)*4 + (2,)*10)


def main(ziel):
    verteilung = Counter()
    autom = Counter()
    masse = 0
    beides = 0
    anzahl = 0
    skeletons = []
    with gzip.GzipFile(ziel/'typen.csv.gz', 'wb', mtime=0) as compressed, io.TextIOWrapper(compressed, encoding='ascii', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['mask','pfad1','pfad2','zyklen','aut','beschriftungen','matchings'])
        for pfade, kreise in gerueste():
            sk = 0
            for maske, aut, gewicht, matchings in typen(pfade, kreise):
                writer.writerow([maske,*pfade,'+'.join(map(str,kreise)),aut,gewicht,matchings])
                verteilung[matchings] += 1
                autom[aut] += 1
                masse += gewicht
                beides += gewicht * matchings
                anzahl += 1
                sk += 1
            skeletons.append([*pfade,list(kreise),sk])
    unabhaengig = fest_beschriftet()
    assert masse == unabhaengig
    out = dict(typen=anzahl, beschriftet=masse, beschriftet_mit_matching=beides,
               unabhaengige_massensumme=unabhaengig, matchingzahlen=dict(sorted(verteilung.items())),
               stabilisatoren=dict(sorted(autom.items())), gerueste=skeletons)
    (ziel/'zaehlung.json').write_text(json.dumps(out, indent=2)+'\n', encoding='ascii', newline='\n')
    print(anzahl, masse, beides, min(verteilung), max(verteilung), len(skeletons), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ziel', type=Path)
    main(parser.parse_args().ziel)
