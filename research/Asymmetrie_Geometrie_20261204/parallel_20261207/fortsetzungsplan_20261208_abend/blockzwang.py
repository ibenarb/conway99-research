"""Propagiert sämtliche linearen Rahmenbedingungen mit einer Variablen pro Blockkante."""
import argparse
from collections import deque
import csv
from itertools import combinations
from pathlib import Path
import sys


def kontrollgraph(pfad):
    g = [set() for _ in range(243)]
    for zeile in pfad.read_text('ascii').splitlines():
        a, b = map(int, zeile.split())
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    assert all(len(s) == 22 for s in g)
    assert all(len(g[a] & g[b]) == 2 - int(b in g[a]) for a, b in combinations(range(243), 2))
    return g


def propagate(g, x, y):
    rahmen = sorted({x, y} | g[x] | g[y])
    block = sorted(set(range(len(g))) - set(rahmen))
    paare = list(combinations(block, 2))
    kanten_id = {paar: i for i, paar in enumerate(paare)}
    system = []
    rest = []
    for a in rahmen:
        anker = g[a].intersection(rahmen)
        aussen = g[a].intersection(block)
        for u in block:
            ziel = 2 - int(u in g[a]) - len(anker.intersection(g[u]))
            ids = [kanten_id[tuple(sorted((u, v)))] for v in sorted(aussen) if v != u]
            system.append(ids)
            rest.append(ziel)
    besucht = [[] for _ in paare]
    for j, ids in enumerate(system):
        for i in ids:
            besucht[i].append(j)
    werte = [-1] * len(paare)
    frei = [len(ids) for ids in system]
    wartend = deque(range(len(system)))
    while wartend:
        j = wartend.popleft()
        assert 0 <= rest[j] <= frei[j]
        if frei[j] == 0 or rest[j] not in (0, frei[j]):
            continue
        wert = int(rest[j] != 0)
        for i in system[j]:
            if werte[i] >= 0:
                continue
            werte[i] = wert
            for z in besucht[i]:
                rest[z] -= wert
                frei[z] -= 1
                wartend.append(z)
    gesetzt = werte.count(1)
    kanten = sum(int(v in g[u]) for u, v in paare)
    # Der tatsächliche Außenblock wird ausschließlich hier als unabhängige Kontrolle verwendet.
    assert all(w < 0 or w == int(v in g[u]) for w, (u, v) in zip(werte, paare))
    return len(system), len(paare), gesetzt, werte.count(0), werte.count(-1), kanten, kanten - gesetzt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('daten', type=Path)
    p = parser.parse_args().daten
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['graph', 'wurzelpaar', 'gleichungen', 'ungeordnete_paare', 'erzwungene_kanten',
                  'erzwungene_nichtkanten', 'offene_paare', 'blockkanten', 'verlust_hoechstens'])
    for name in ('bvls_243', 'djematene_243'):
        g = kontrollgraph(p / (name + '.edges'))
        out.writerow([name, '(0,4)', *propagate(g, 0, 4)])


if __name__ == '__main__':
    main()
