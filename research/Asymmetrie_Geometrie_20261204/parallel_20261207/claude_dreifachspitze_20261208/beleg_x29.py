"""Prüft die Einzelzeilenbelege und erzeugt die notwendige CNF für X_{2,9}."""
from itertools import combinations
import json
from zipfile import ZipFile

from gegenprobe import ADR, BASIS, Y, Z, U, V, W, graph

NEGATIV = 'fall2_b3_a0_b1_g0_0_8.json'


def punkte(bits):
    return {i for i in range(99) if (bits >> i) & 1}


def negativ_cnf(reihen, fest, r):
    frei = sorted(set(range(99)) - fest - {r})
    variable = {s: i for i, s in enumerate(frei, 1)}
    nachbarn = reihen[r] & fest
    klauseln = set()

    def exakt(menge, ziel):
        if not 0 <= ziel <= len(menge):
            klauseln.add(())
            return
        for gruppe in combinations(sorted(menge), ziel + 1):
            klauseln.add(tuple(-x for x in gruppe))
        for gruppe in combinations(sorted(menge), len(menge) - ziel + 1):
            klauseln.add(gruppe)

    # Alle festen Zeilen sind vollständig bekannt. Für jedes a muss die
    # neue Zeile genau den geforderten Rest an gemeinsamen Nachbarn treffen.
    for a in fest:
        soll = 2 - int(a in nachbarn)
        rest = soll - len(reihen[a] & nachbarn)
        exakt({variable[s] for s in frei if s in reihen[a]}, rest)

    for s in frei:
        # Das Paar (r,s) hätte bei Adjazenz höchstens einen gemeinsamen Nachbarn.
        if len(reihen[s] & nachbarn) >= 2:
            klauseln.add((-variable[s],))
        # Die Wahl von s fügt r als gemeinsamen Nachbarn von a und s hinzu.
        for a in nachbarn:
            grenze = 2 - int(s in reihen[a])
            if len(fest & reihen[s] & reihen[a]) >= grenze:
                klauseln.add((-variable[s],))

    for s, t in combinations(frei, 2):
        if len(fest & reihen[s] & reihen[t]) >= 2:
            klauseln.add((-variable[s], -variable[t]))

    zeilen = [f'p cnf {len(frei)} {len(klauseln)}']
    for k in sorted(klauseln):
        zeilen.append(' '.join(map(str, (*k, 0))))
    (BASIS / 'x29.cnf').write_text('\n'.join(zeilen) + '\n', encoding='ascii', newline='\n')


def pruefe_zeile(reihen, fest, r, nachbarn):
    assert r not in nachbarn and len(nachbarn) == 14
    assert (nachbarn & fest) == (reihen[r] & fest)
    for a in fest:
        assert len(nachbarn & reihen[a]) == 2 - int(a in nachbarn)
    # Unter allen Paaren mit r bzw. unter seinen Nachbarn gelten die
    # Obergrenzen schon für die bekannten gemeinsamen Nachbarn.
    for s in range(99):
        if s != r:
            assert len(nachbarn & fest & reihen[s]) <= 2 - int(s in nachbarn)
    for s, t in combinations(nachbarn, 2):
        adj = (s in fest or t in fest) and t in reihen[s]
        assert len(fest & reihen[s] & reihen[t]) + 1 <= 2 - int(adj)


def main():
    modelle = json.loads((BASIS / 'einzelzeilen_zeugen.json').read_text('ascii'))
    anzahl = 0
    leer = []
    with ZipFile(next(BASIS.glob('Conway99_Dreifachspitze_Beilagen*.zip'))) as archiv:
        dateien = {n.rsplit('/', 1)[-1]: n for n in archiv.namelist() if '/aus/' in n}
        for name, werte in modelle.items():
            d = json.loads(archiv.read(dateien[name]))
            reihen = [punkte(m) for m in graph(d['kanten'])]
            fest = {*range(15), Y, Z, U, V, W, ADR[tuple(d['wstrich'])]}
            assert set(map(int, werte)) == set(range(99)) - fest
            for index, maske in werte.items():
                r = int(index)
                if maske is None:
                    leer.append((name, r))
                    continue
                pruefe_zeile(reihen, fest, r, punkte(int(maske, 16)))
                anzahl += 1
            if name == NEGATIV:
                negativ_cnf(reihen, fest, ADR[(2, 9)])
    assert len(modelle) == 11 and anzahl == 857 and leer == [(NEGATIV, ADR[(2, 9)])]
    print('857 Zeugen unabhängig nachgeprüft; x29.cnf erzeugt.')


if __name__ == '__main__':
    main()
