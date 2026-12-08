"""Überführt die numerischen Permutationen in ausdrücklich benannte Adresspaarungen."""
import json
from pathlib import Path
import sys

from eingabe import BASIS, KATALOG, instanz


def main():
    loesungen = Path(sys.argv[1])
    daten = json.loads((KATALOG / 'ordnung4_belege.json').read_text('utf8'))
    zeugen = []
    for nr, d in enumerate(daten, 1):
        (links, rechts), _, _ = instanz(d)
        perm = list(map(int, (loesungen / f'{nr:02}.sol').read_text('ascii').split()))
        if sorted(perm) != list(range(71)):
            raise ValueError(f'Rahmen {nr} hat keine vollständige Permutation')
        paare = [[a, rechts[j]] for a, j in zip(links, perm)]
        zeugen.append(dict(rahmen=nr, root_id=d['root_id'], paare=paare))
    (BASIS / 'zeugen.json').write_text(json.dumps(zeugen, separators=(',', ':')) + '\n',
                                       encoding='ascii', newline='\n')


if __name__ == '__main__':
    main()
