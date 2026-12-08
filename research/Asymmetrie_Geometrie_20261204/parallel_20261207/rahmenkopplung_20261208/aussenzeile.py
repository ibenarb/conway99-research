"""Generiert notwendige Klauseln für eine einzige Außenzeile bei festem Rahmenrand."""
from itertools import combinations
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from pruefe_zeugen import rahmen

BASIS = Path(__file__).resolve().parent


def instanzen():
    d = json.loads((BASIS.parent / 'wurzeltransport_katalog_20261208' / 'ordnung4_belege.json').read_text('utf8'))
    z = json.loads((BASIS / 'zeugen.json').read_text('utf8'))
    return list(zip(d, z))


def formel(d, z, r):
    # r und alle Variablennummern beziehen sich hier auf globale Ecken 28..98.
    innen = [set() for _ in range(28)]
    for i, j in rahmen(d):
        innen[i].add(j)
        innen[j].add(i)
    rand = {v: set(a+b) for v, (a, b) in enumerate(z['paare'], 28)}
    fest = rand[r]
    rest = [2 - int(s in fest) - len(innen[s] & fest) for s in range(28)]
    klauseln = set()
    erlaubt = []
    for v, nachbarn in rand.items():
        # Bei r~v darf das Paar (r,v) erst einen gemeinsamen Nachbarn haben.
        # Für s~r fügt die Wahl von v dem Paar (s,v) den gemeinsamen Nachbarn r hinzu.
        if (v == r or len(fest & nachbarn) >= 2
                or any(rest[s] == 0 for s in nachbarn)
                or any(len(innen[s] & nachbarn) >= 2 - int(s in nachbarn) for s in fest)):
            klauseln.add((-(v-27),))
        else:
            erlaubt.append(v)
    for s, ziel in enumerate(rest):
        gruppe = [v-27 for v in erlaubt if s in rand[v]]
        if ziel < 0 or ziel > len(gruppe):
            klauseln.add(())
            continue
        for werte in combinations(gruppe, ziel + 1):
            klauseln.add(tuple(-x for x in werte))
        klauseln.update(combinations(gruppe, len(gruppe) - ziel + 1))
    for v, w in combinations(erlaubt, 2):
        if len(rand[v] & rand[w]) >= 2:
            klauseln.add((-(v-27), -(w-27)))
    zeilen = [f'p cnf 71 {len(klauseln)}']
    for k in sorted(klauseln):
        zeilen.append(' '.join(map(str, (*k, 0))))
    return ('\n'.join(zeilen) + '\n').encode('ascii')


def main():
    checker = sys.argv[1]
    daten = instanzen()
    with ZipFile(BASIS/'aussenbeweise.zip') as archiv, tempfile.TemporaryDirectory() as temp:
        t = Path(temp)
        kandidaten = json.loads(archiv.read('index.json'))
        assert [x['rahmen'] for x in kandidaten] == list(range(1, 19))
        for eintrag in kandidaten:
            nr, r = eintrag['rahmen'], eintrag['aussenecke']
            d, z = daten[nr-1]
            assert d['root_id'] == eintrag['root_id'] == z['root_id']
            assert eintrag['adresse'] == z['paare'][r-28]
            cnf = formel(d, z, r)
            assert hashlib.sha256(cnf).hexdigest() == eintrag['cnf_sha256']
            (t/'zeile.cnf').write_bytes(cnf)
            (t/'zeile.rup').write_bytes(archiv.read(f'{nr:02}.rup'))
            result = subprocess.run([checker, str(t/'zeile.cnf'), str(t/'zeile.rup')],
                                    capture_output=True, check=True)
            assert b's VERIFIED' in result.stdout.splitlines()
            print(nr, d['root_id'], r, 'VERIFIED')


if __name__ == '__main__':
    main()
