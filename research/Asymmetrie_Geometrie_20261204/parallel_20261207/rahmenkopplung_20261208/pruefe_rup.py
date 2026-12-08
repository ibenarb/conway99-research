"""Prüft die 18 mitgelieferten RUP-Beweise durch direkte Einheitspropagation."""
import hashlib
import json
from zipfile import ZipFile

from aussenzeile import BASIS, formel, instanzen


def masken(zeile):
    literale = list(map(int, zeile.split()))
    assert literale and literale[-1] == 0
    pos = neg = 0
    for lit in literale[:-1]:
        assert 1 <= abs(lit) <= 71
        bit = 1 << (abs(lit)-1)
        if lit > 0:
            pos |= bit
        else:
            neg |= bit
    return pos, neg


def widerspruch(formel, wahr, falsch):
    if wahr & falsch:
        return True
    while True:
        belegt = wahr | falsch
        for pos, neg in formel:
            if pos & wahr or neg & falsch:
                continue
            frei = (pos | neg) & ~(wahr | falsch)
            if frei == 0:
                return True
            if frei & (frei-1) == 0:
                wahr |= frei & pos
                falsch |= frei & neg
        if belegt == wahr | falsch:
            return False


def main():
    daten = instanzen()
    with ZipFile(BASIS/'aussenbeweise.zip') as archiv:
        index = json.loads(archiv.read('index.json'))
        assert [x['rahmen'] for x in index] == list(range(1, 19))
        for eintrag in index:
            nr, r = eintrag['rahmen'], eintrag['aussenecke']
            d, z = daten[nr-1]
            assert d['root_id'] == eintrag['root_id'] == z['root_id']
            assert eintrag['adresse'] == z['paare'][r-28]
            cnf = formel(d, z, r)
            assert hashlib.sha256(cnf).hexdigest() == eintrag['cnf_sha256']
            kopf, *zeilen = cnf.splitlines()
            assert kopf == f'p cnf 71 {len(zeilen)}'.encode('ascii')
            klauseln = [masken(l) for l in zeilen]
            beweis = archiv.read(f'{nr:02}.rup').splitlines()
            assert beweis[-1] == b'0'
            for l in beweis:
                pos, neg = masken(l)
                # Negation der neuen Klausel als Annahme.
                assert widerspruch(klauseln, neg, pos), (nr, l)
                klauseln.append((pos, neg))
            print(nr, d['root_id'], r, len(beweis), 'RUP_OK')


if __name__ == '__main__':
    main()
