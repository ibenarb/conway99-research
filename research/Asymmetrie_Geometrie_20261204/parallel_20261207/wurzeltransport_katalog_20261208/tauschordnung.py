"""Direkte Bahnenprüfung aller lokal vertauschbaren 28-Ecken-Rahmen und ihrer kleinsten Tauschordnung."""
import csv
import json
from collections import Counter, defaultdict
from math import lcm

from katalog import ADRESSEN, sortpaar
from rollentausch import BASIS, TERM, automorphismen, dual, farbungen, klassifizierer, schreibe_csv


def ordnung(p):
    folge = set(range(len(p)))
    erg = 1
    while folge:
        start = next(iter(folge))
        v, k = start, 0
        while v in folge:
            folge.remove(v)
            v, k = p[v], k+1
        assert v == start
        erg = lcm(erg,k)
    return erg


def erzeuger(gruppe):
    ident = tuple(range(14))
    vorhanden = {ident}
    basis = []
    for g in gruppe:
        if g in vorhanden:
            continue
        basis.append(g)
        menge = [ident]
        vorhanden = {ident}
        for v in menge:
            for h in basis:
                a = tuple(h[i] for i in v)
                if a not in vorhanden:
                    vorhanden.add(a)
                    menge.append(a)
    assert len(vorhanden) == len(gruppe)
    return basis


def bild(g, m):
    return frozenset(sortpaar(g[a], g[b]) for a,b in m)


def direkt(kanten, idmap):
    ecken = sorted(kanten)
    pos = {e:i for i,e in enumerate(ecken)}
    hinten, t2, back = dual(kanten)
    u, v = farbungen(kanten,TERM), farbungen(hinten,t2)
    ui, vi = {p:i for i,p in enumerate(u)}, {p:i for i,p in enumerate(v)}
    c1 = klassifizierer(kanten, TERM)
    ids = [idmap[c1(m)] for m in u]
    beste = {}
    for g in automorphismen(kanten,TERM,hinten,t2):
        g2 = tuple(back[sortpaar(g[a],g[b])] for a,b in ecken) + (2*(g[0]-12), 2*(g[2]-12))
        quadrat = tuple(g2[g[i]] for i in range(14))
        o = 2*ordnung(quadrat)
        for i,m in enumerate(u):
            if o != 2 and bild(quadrat,m) != m:
                continue
            j = vi[bild(g,m)]
            code = i*len(v) + j
            beste[code] = min(o,beste.get(code,o))
    aktionen = []
    for g in erzeuger(list(automorphismen(kanten,TERM,kanten,TERM))):
        g2 = tuple(pos[sortpaar(g[a],g[b])] for a,b in ecken) + (12 + g[0]//2, 12 + g[2]//2)
        aktionen.append(([ui[bild(g,m)] for m in u],[vi[bild(g2,m)] for m in v]))
    result = Counter()
    belege = []
    while beste:
        code = next(iter(beste))
        o = beste.pop(code)
        orbit = [code]
        for z in orbit:
            i,j = divmod(z,len(v))
            for a,b in aktionen:
                zz = a[i]*len(v) + b[j]
                if zz in beste:
                    assert beste.pop(zz) == o
                    orbit.append(zz)
        i,j = divmod(code,len(v))
        result[ids[i],o] += 1
        if o > 2:
            belege.append(dict(root_id=ids[i],kontakte=ecken,linke_paare=sorted(u[i]),rechte_paare=sorted(v[j])))
    return result,belege


def main():
    with (BASIS/'root_zuordnung.csv').open() as f:
        zeilen = list(csv.DictReader(f))
    idmap = {int(r['mask'],16):int(r['ROOT8105_id']) for r in zeilen}
    beispiel = {int(r['familie']):int(r['mask'],16) for r in zeilen}
    with (BASIS/'familien.csv').open() as f:
        familien = list(csv.DictReader(f))
    gesamt = Counter()
    belege = []
    for r in familien:
        if r['familie'] != r['gegenfamilie']:
            assert int(r['lokal_tauschbar']) == 0
            continue
        maske = beispiel[int(r['familie'])]
        kanten = {p for j,p in enumerate(ADRESSEN) if maske >> j & 1}
        ergebnis, ausnahmen = direkt(kanten, idmap)
        belege.extend(ausnahmen)
        assert ergebnis.total() == int(r['lokal_tauschbar'])
        gesamt.update(ergebnis)
    schreibe_csv('tauschordnung.csv',['ROOT8105_id','minimale_tauschordnung','rahmen'],
                  sorted((i,o,n) for (i,o),n in gesamt.items()))
    summen = Counter()
    typen = defaultdict(set)
    for (i,o),n in gesamt.items():
        summen[o] += n
        typen[o].add(i)
    print(dict(summen), {o:len(t) for o,t in typen.items()})
    print('Alle reversiblen Ursprungstypen',len(set.union(*typen.values())))
    aus = dict(rahmen=dict(sorted(summen.items())), roottypen_je_ordnung={o:len(t) for o,t in typen.items()},
               verschiedene_roottypen=len(set.union(*typen.values())))
    (BASIS/'tauschordnung.json').write_text(json.dumps(aus,indent=2)+'\n',encoding='ascii', newline='\n')
    (BASIS/'ordnung4_belege.json').write_text(json.dumps(belege,separators=(',',':'))+'\n',encoding='ascii', newline='\n')


if __name__ == '__main__':
    main()
