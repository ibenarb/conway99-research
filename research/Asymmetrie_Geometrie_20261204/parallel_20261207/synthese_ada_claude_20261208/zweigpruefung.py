"""Liest die acht markierten Außenzeilen und prüft die ganzzahlige erste Projektion."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

BASIS = Path(__file__).resolve().parent
MARK = [(0,2),(1,3),(0,3),(1,2),(4,6),(5,7),(1,9),(2,9)]
ADR = [a for a in combinations(range(14),2) if a[0]//2 != a[1]//2]
REST = [a for a in ADR if a not in MARK]
SICHT = {'-': (), 'z': (1,), 'y': (0,), 'v': (3,), 'w': (4,), "w'": (5,), "z,w'": (1,5), "y,w'": (0,5)}
TAUSCH = [3,2,1,0,*range(4,14)]
DIMACS = {a:k for k,a in enumerate(combinations(range(84),2),1)}


def bild(a):
    return tuple(sorted(TAUSCH[k] for k in a))


def einheiten(key):
    p,q,kante = key
    result = []
    for rolle, name in [(6,p),(7,q)]:
        for i in range(6):
            pos = tuple(sorted((ADR.index(MARK[i]),ADR.index(MARK[rolle]))))
            result.append(DIMACS[pos] * (1 if i in SICHT[name] else -1))
    result.append(DIMACS[tuple(sorted((ADR.index(MARK[6]),ADR.index(MARK[7]))))] * (1 if kante else -1))
    return frozenset(result)


def partner(key):
    p,q,kante = key
    return q.replace('y','z'),p.replace('z','y'),kante


def innen(key):
    kanten = {(0,1),(2,3),(0,4),(1,4),(2,4),(2,5),(3,5)}
    for j in (6,7):
        kanten.update((i,j) for i in SICHT[key[j-6]])
    if key[2]:
        kanten.add((6,7))
    return [{j for j in range(8) if tuple(sorted((i,j))) in kanten} for i in range(8)]


def daten():
    with ZipFile(next(BASIS.glob('Conway99_Zwei_Aussenzeilen_Beilagen*.zip'))) as z:
        def laden(datei):
            return json.loads(z.read(next(n for n in z.namelist() if n.endswith('/aus/'+datei))))
        zweige = laden('zweige.json')
        zert = {(e['p'],e['q'],e['pq']) for e in laden('acht_zertifikate.json')}
        phase = {(e['p'],e['q'],e['pq']):e['status'] for e in laden('phase1_tabelle.json')['tabelle']}
    erlaubt = set()
    for e in zweige:
        key = (e['p'],e['q'],e['pq'])
        assert einheiten(key) == frozenset(e['einheiten'])
        if key not in zert:
            assert phase[key] == 'OPTIMAL'
            erlaubt.add(key)
    assert len(zweige) == len(phase) == 70 and len(erlaubt) == 52 and len(zert) == 18
    assert all(TAUSCH[i^1] == TAUSCH[i]^1 for i in range(14))
    assert {TAUSCH[i] for i in range(9)} == set(range(9))
    assert [MARK.index(bild(a)) for a in MARK] == [1,0,2,3,4,5,7,6]
    for key in erlaubt | zert:
        assert (partner(key) in erlaubt) == (key in erlaubt)
        lookup = {k:a for a,k in DIMACS.items()}
        image = set()
        for lit in einheiten(key):
            left,right = lookup[abs(lit)]
            pair = tuple(sorted(ADR.index(bild(ADR[i])) for i in (left,right)))
            image.add((1 if lit>0 else -1) * DIMACS[pair])
        assert image == einheiten(partner(key))
    return erlaubt, zert


def pruefe(key, masks):
    assert len(masks) == 76 and all(isinstance(m,int) and 0 <= m < 256 for m in masks)
    fix = innen(key)
    nachbarn = [{MARK[j] for j in fix[i]} | {a for a,m in zip(REST,masks) if m & (1<<i)} for i in range(8)]
    for i,e in enumerate(MARK):
        assert len(nachbarn[i]) == 12
        for c in range(14):
            assert sum(c in a for a in nachbarn[i]) == 2-(c in e)-((c^1) in e)
        for j in range(i):
            assert len(set(e)&set(MARK[j])) + len(nachbarn[i]&nachbarn[j]) == 2-(j in fix[i])
    for a in REST:
        sieht = {i for i in range(8) if a in nachbarn[i]}
        for i,e in enumerate(MARK):
            assert len(set(a)&set(e)) + len(fix[i]&sieht) <= 2-(i in sieht)
        for c in range(14):
            assert sum(c in MARK[i] for i in sieht) <= 2-(c in a)-((c^1) in a)
    def gem(a, labels):
        return a[0] in labels and a[1] >= 4
    assert not any(gem(a,(1,2)) for a in nachbarn[3]&nachbarn[4])
    assert not any(gem(a,(1,2)) for a in nachbarn[4]&nachbarn[5])
    assert sum(gem(a,(0,2)) for a in nachbarn[0]&nachbarn[5]) + sum(gem(a,(1,3)) for a in nachbarn[1]&nachbarn[5]) == 1


def umbenennen(masks):
    abbildung = [MARK.index(bild(a)) for a in MARK]
    tab = {bild(a):sum(1<<j for i,j in enumerate(abbildung) if m & (1<<i)) for a,m in zip(REST,masks)}
    return [tab[a] for a in REST]


def main():
    erlaubt, zert = daten()
    vertreter = sorted(key for key in erlaubt if key <= partner(key))
    assert len(vertreter) == 29 and sum(k[2] for k in vertreter) == 9
    path = BASIS/'spaltenzeugen.json'
    belege = json.loads(path.read_text('ascii'))
    assert len(belege) == 29 and {tuple(d['zweig']) for d in belege} == set(vertreter)
    for d in belege:
        key = tuple(d['zweig'])
        pruefe(key,d['masken'])
        pruefe(partner(key),umbenennen(d['masken']))
    out = csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['p','q','pq','bild_p','bild_q','bahngroesse','13_einheiten_des_vertreters'])
    for k in vertreter:
        pk = partner(k)
        out.writerow([*k,*pk[:2],1 if k==pk else 2,' '.join(map(str,sorted(einheiten(k),key=abs)))])


if __name__ == '__main__':
    main()
