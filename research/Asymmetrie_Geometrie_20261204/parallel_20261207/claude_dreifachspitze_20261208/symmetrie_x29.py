"""Transport der Einzelzeilenbelege innerhalb von Bahn 3, Profil (0,1,0)."""
import json
from zipfile import ZipFile

from beleg_x29 import NEGATIV, punkte, pruefe_zeile
from gegenprobe import ADR, BASIS, Y, Z, U, V, W, graph


def main():
    # Vertauscht die beiden Zellachsen mit umgekehrter Orientierung.
    labels = [3, 2, 1, 0, *range(4, 14)]
    perm = {0: 0, **{a + 1: b + 1 for a, b in enumerate(labels)}}
    for adresse, i in ADR.items():
        perm[i] = ADR[tuple(sorted(labels[a] for a in adresse))]
    assert len(set(perm.values())) == 99 and all(perm[perm[i]] == i for i in perm)
    assert all(labels[a] ^ 1 == labels[a ^ 1] for a in range(14))
    assert {perm[Y], perm[Z]} == {Y, Z}
    with ZipFile(next(BASIS.glob('Conway99_Dreifachspitze_Beilagen*.zip'))) as archiv:
        name = next(n for n in archiv.namelist() if n.endswith('/' + NEGATIV))
        d = json.loads(archiv.read(name))
    spitze = ADR[tuple(d['wstrich'])]
    assert all(perm[i] == i for i in (U, V, W, spitze))
    assert {labels[a] for a in d['labels']} == set(d['labels'])
    basis = [punkte(m) for m in graph(d['kanten'])]
    reihen = [{perm[k] for k in basis[perm[i]]} for i in range(99)]
    fest = {*range(15), Y, Z, U, V, W, spitze}
    modelle = json.loads((BASIS / 'einzelzeilen_zeugen.json').read_text('ascii'))[NEGATIV]
    a, b = ADR[(1, 9)], ADR[(2, 9)]
    assert perm[a] == b and modelle[str(b)] is None
    zeile = punkte(int(modelle[str(a)], 16))
    pruefe_zeile(reihen, fest, b, {perm[i] for i in zeile})
    print('X(2,9) besteht einzeln im umbenannten Zeugen. Der Ausschluss wandert zu X(1,9).')


if __name__ == '__main__':
    main()
