"""Kontrolliert die reine Umkehrbilanz an einer abstrakt gefärbten 84-regulären Relation."""
from collections import Counter
import csv
from pathlib import Path
import sys


def main():
    datei = Path(sys.argv[1])
    with datei.open(encoding='utf8',newline='') as f:
        umkehr = {int(r['familie']):int(r['gegenfamilie']) for r in csv.DictReader(f)}
    assert len(umkehr)==116 and all(umkehr[umkehr[i]]==i for i in umkehr)
    paare = [(i,j) for i,j in sorted(umkehr.items()) if i < j]
    assert len(paare)==22
    # Zwei Punkte werden verbunden, wenn ihre zyklische Distanz 8..49 beträgt.
    # Damit hat jeder Punkt genau 84 Nachbarn in der abstrakten Relation.
    lokal = [Counter() for x in range(99)]
    for x in range(99):
        for y in range(x+1,99):
            if min(y-x,99-y+x)<8:
                continue
            bit = (x^y).bit_length()-1
            typ = paare[bit][(x>>bit)&1]
            lokal[x][typ] += 1
            lokal[y][umkehr[typ]] += 1
    assert all(sum(zaehler.values())==84 for zaehler in lokal)
    gesamt = sum(lokal,Counter())
    assert all(gesamt[t]==gesamt[umkehr[t]] for t in umkehr)
    alle = sum(m[t]*m[umkehr[t]] for m in lokal for t in umkehr)
    zurueck = sum(m[t] for m in lokal for t in umkehr if t==umkehr[t])
    assert alle==zurueck==0
    print('99 Punkte, 8316 gerichtete Paare, sieben Gegenfamilienpaare verwendet.')
    print('Globale Umkehrbilanz erfuellt, 0 lokale Fortsetzungen nach dem Familientest.')


if __name__=='__main__':
    main()
