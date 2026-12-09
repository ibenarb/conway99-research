"""Direkter Pruefer. Verwendet weder die Suche noch deren Hilfsfunktionen."""
import csv
import json
import sys
from itertools import combinations
from pathlib import Path


def verify(forms, file, capacity_report=None):
    with forms.open() as f:
        catalog = {r['typ']:r for r in csv.DictReader(f)}
    witness = json.loads(file.read_bytes())
    addresses = [(u,v) for u in range(14) for v in range(u+1,14) if v != (u^1)]
    assert len(addresses)==84 and set(witness) <= catalog.keys()
    seen = 0
    screening = []
    for kind, stored in witness.items():
        ids = {int(i) for i in stored}
        expected = {tuple(map(int,e.split('-'))) for e in catalog[kind]['acht_adressen_ungerade_endlabels'].split()}
        assert len(ids)==8 and {addresses[i] for i in ids}==expected
        neighbors = {}
        for i in ids:
            mask = int(stored[str(i)],16)
            assert 0<=mask<2**84
            row = {k for k in range(84) if mask & 2**k}
            assert len(row)==12 and not row&ids
            labels = addresses[i]
            for l in range(14):
                inner_common = int((l^1) in labels)
                outer_common = sum(l in addresses[j] for j in row)
                assert inner_common+outer_common == 2-int(l in labels)
            neighbors[i] = {('a',j) for j in row} | {('l',l) for l in labels}
            assert len(neighbors[i])==14
        for i,j in combinations(ids,2):
            assert len(neighbors[i]&neighbors[j])==2
        violations = []
        for v,(a,b) in enumerate(addresses):
            if v in ids:
                continue
            incoming = [i for i in ids if ('a',v) in neighbors[i]]
            for label in range(14):
                used = sum(label in addresses[i] for i in incoming)
                capacity = 2-int(label//2 in (a//2,b//2))
                if used > capacity:
                    violations.append((v,label,used,capacity))
        screening.append([kind,len(violations),*(violations[0] if violations else ('','','',''))])
        seen += int(catalog[kind]['bahngroesse'])
    print(len(witness),'gepruefte Formen;',seen,'beschriftete Achtkantenmengen;',
          28*len(witness),'korrekte Paarzahlen;',112*len(witness),'korrekte Label-Aussen-Gleichungen.')
    if capacity_report:
        with capacity_report.open('w',newline='') as f:
            w = csv.writer(f)
            w.writerow(('typ','ueberfuellte_labelgleichungen','erste_aussenadresse','label','bereits_besetzt','zulassung'))
            w.writerows(screening)
        print(sum(row[1]==0 for row in screening),'feste Zeugen ohne lokale Ueberfuellung.')
    return len(witness)


if __name__ == '__main__':
    assert __debug__
    verify(*map(Path,sys.argv[1:]))
