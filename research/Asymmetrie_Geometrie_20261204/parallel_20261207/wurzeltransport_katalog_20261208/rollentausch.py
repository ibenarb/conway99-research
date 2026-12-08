"""ROOT8105-ID-Abgleich und vollständiger Katalog des lokalen Wurzelwechsels."""
import csv
import gzip
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import chain, permutations, product
from pathlib import Path

from katalog import ADRESSEN, endnorm, paarungen, sortpaar, typen


BASIS = Path(__file__).resolve().parent
TERM = (0, 1, 2, 3)


def wege(kanten):
    nb = [set() for _ in range(14)]
    for i, j in kanten:
        nb[i].add(j)
        nb[j].add(i)
    pfade, kreise = [], []
    rest = set(range(14))
    while rest:
        enden = [i for i in rest if len(nb[i]) == 1]
        a = min(enden or rest)
        folge = [a]
        rest.remove(a)
        while wahl := nb[folge[-1]] & rest:
            v = min(wahl)
            folge.append(v)
            rest.remove(v)
        (pfade if enden else kreise).append(tuple(folge))
    return sorted(pfade, key=lambda p: (len(p), p)), sorted(kreise, key=lambda p: (len(p), p))


def familientyp(kanten, term):
    pfade, kreise = wege(kanten)
    t = {v: i for i, v in enumerate(term)}
    def sign(tausch):
        return tuple(sorted((len(p), *sorted((t[p[0]] ^ tausch, t[p[-1]] ^ tausch))) for p in pfade))
    return min(sign(0), sign(2)), tuple(map(len, kreise))


@lru_cache(maxsize=None)
def index(pfade, kreise):
    idx = {}
    for _ in typen(pfade, kreise, idx):
        pass
    return idx


def klassifizierer(kanten, term):
    pfade, kreise = wege(kanten)
    um = {x:i for i, x in enumerate(chain.from_iterable(pfade + kreise))}
    idx = index(tuple(map(len, pfade)), tuple(map(len, kreise)))
    t = idx['terminale'][endnorm(tuple(um[a] for a in term))]
    def klasse(paare):
        key = tuple(sorted(sortpaar(um[a], um[b]) for a, b in paare))
        m = idx['paarungen'][key]
        return idx['klassen'][945*t + m]
    return klasse


def dual(kanten):
    # Die zwölf H-Kanten sind die privaten Labels der anderen Wurzel.
    # Auf dieser Seite stehen 12 und 13 für die physischen gemeinsamen Labels 0 und 2.
    ecken = sorted(kanten)
    herkunft = {}
    for a in range(14):
        if a in (0, 2):
            continue
        rel = [i for i, e in enumerate(ecken) if a in e]
        if a in (1, 3):
            rel.append(12 + (a // 2))
        assert len(rel) == 2 and sortpaar(*rel) not in herkunft
        herkunft[sortpaar(*rel)] = a
    sp = [next(i for i, e in enumerate(ecken) if a in e) for a in (0, 2)]
    return set(herkunft), (12, sp[0], 13, sp[1]), herkunft


def automorphismen(quelle, qt, ziel, zt):
    pq, cq = wege(quelle)
    pz, cz = wege(ziel)
    quelle_teile = pq + cq
    ziel_teile = pz + cz
    if familientyp(quelle, qt) != familientyp(ziel, zt):
        return
    for s in (0, 2):
        marken = {v: zt[i ^ s] for i, v in enumerate(qt)}
        moeglich = []
        for j, p in enumerate(quelle_teile):
            optionen = []
            for k, z in enumerate(ziel_teile):
                if (j < 2) != (k < 2) or len(p) != len(z):
                    continue
                for richtung in (z, z[::-1]):
                    for rotation in range(1 if j < 2 else len(z)):
                        bild = richtung[rotation:] + richtung[:rotation]
                        if all(v not in marken or marken[v] == w for v, w in zip(p, bild)):
                            optionen.append((k, bild))
            moeglich.append(optionen)
        for teile in product(*moeglich):
            if len({k for k, _ in teile}) != len(teile):
                continue
            g = [None] * 14
            for p, (_, bild) in zip(quelle_teile, teile):
                for v, w in zip(p, bild):
                    g[v] = w
            yield tuple(g)


def fixzahlen(g, objekte, auswahl):
    # Bei der Identität bleiben sämtliche zugelassenen Färbungen erhalten.
    if all(g[i] == i for i in range(len(g))):
        return len(objekte), sum(auswahl)
    alles = teil = 0
    for m, erlaubt in zip(objekte, auswahl):
        if all(sortpaar(g[a], g[b]) in m for a, b in m):
            alles += 1
            teil += erlaubt
    return alles, teil


def farbungen(kanten, term):
    return [frozenset(p) for p in paarungen(tuple(sorted(set(range(14)) - set(term)))) if not kanten.intersection(p)]


def schreibe_csv(datei, felder, daten):
    with (BASIS/datei).open('w', encoding='ascii', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(felder)
        writer.writerows(daten)


def abgleich():
    with gzip.open(BASIS/'typen.csv.gz', 'rt') as f:
        daten = {int(row['mask'], 16):row for row in csv.DictReader(f)}
    idmap = {}
    with gzip.open(BASIS/'ROOT8105_original.tsv.gz','rt') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            kenn, stab, orbit, *edges = line.split()
            def label(a):
                return 2*(a % 7) + a//7
            kanten = {sortpaar(*(label(int(v)) for v in edge.split('-'))) for edge in edges}
            maske = klassifizierer(kanten, TERM)([(a, a+1) for a in range(4, 14, 2)])
            assert maske not in idmap and int(stab) == int(daten[maske]['aut'])
            assert int(orbit) == int(daten[maske]['beschriftungen'])
            idmap[maske] = int(kenn)
    assert set(idmap) == set(daten) and set(idmap.values()) == set(range(1,8106))
    return idmap, daten


def main():
    idmap, daten = abgleich()
    alt = json.loads((BASIS/'historischer_rollentausch.json').read_text())
    auswahl = {r['root_id']:r['raw_local_matchings'] for r in alt['per_root']}
    gruppen = defaultdict(list)
    beispiel = {}
    for maske in idmap:
        kanten = {p for j,p in enumerate(ADRESSEN) if maske >> j & 1}
        sig = familientyp(kanten, TERM)
        gruppen[sig].append(idmap[maske])
        beispiel.setdefault(sig, kanten)
        if idmap[maske] in auswahl:
            assert int(daten[maske]['matchings']) == auswahl[idmap[maske]]
    schluessel = sorted(gruppen)
    fid = {s:i+1 for i,s in enumerate(schluessel)}
    gegen = {}
    bilanz = Counter()
    tab = []
    for sig in schluessel:
        vorn = beispiel[sig]
        hinten, term2, rueck = dual(vorn)
        k2 = familientyp(hinten, term2)
        gegen[sig] = k2
        u, v = farbungen(vorn, TERM), farbungen(hinten, term2)
        c1, c2 = klassifizierer(vorn,TERM), klassifizierer(hinten,term2)
        uids = [idmap[c1(m)] for m in u]
        vids = [idmap[c2(m)] for m in v]
        assert set(uids) == set(gruppen[sig]) and set(vids) == set(gruppen[k2])
        assert all(int(daten[c1(m)]['matchings']) == len(v) for m in u)
        a1, a2 = [i in auswahl for i in uids], [i in auswahl for i in vids]
        kanten = sorted(vorn)
        ordnung = ordered = selected = both = 0
        pos = {e:i for i,e in enumerate(kanten)}
        for g in automorphismen(vorn,TERM,vorn,TERM):
            g2 = tuple(pos[sortpaar(g[a],g[b])] for a,b in kanten) + (12 + g[0]//2, 12 + g[2]//2)
            f1,s1 = fixzahlen(g,u,a1)
            f2,s2 = fixzahlen(g2,v,a2)
            ordered += f1*f2
            selected += s1*f2
            both += s1*s2
            ordnung += 1
        selbst = selbst_alt = 0
        umkehrungen = 0
        for g in automorphismen(vorn,TERM,hinten,term2):
            g2 = tuple(rueck[sortpaar(g[a],g[b])] for a,b in kanten) + (2*(g[0]-12), 2*(g[2]-12))
            quadrat = tuple(g2[g[i]] for i in range(14))
            alle, teil = fixzahlen(quadrat,u,a1)
            selbst += alle
            selbst_alt += teil
            umkehrungen += 1
        assert umkehrungen == (ordnung if sig == k2 else 0)
        werte = [ordered,selected,both,selbst,selbst_alt]
        assert all(w % ordnung == 0 for w in werte)
        ordered,selected,both,selbst,selbst_alt = (w//ordnung for w in werte)
        bilanz.update(geordnet=ordered,selbsttausch=selbst,stichprobe=selected,
                       stichprobe_beidseitig=both,stichprobe_selbst=selbst_alt)
        tab.append([fid[sig],fid[k2],str(sig[0]),str(sig[1]),len(set(uids)),len(set(vids)),
                    ordnung,len(u),len(v),ordered,selbst])
    assert all(gegen[gegen[s]] == s for s in schluessel)
    bilanz['ungeordnet'] = (bilanz['geordnet'] + bilanz['selbsttausch']) // 2
    bilanz['stichprobe_ungeordnet'] = bilanz['stichprobe'] - (bilanz['stichprobe_beidseitig'] - bilanz['stichprobe_selbst']) // 2
    assert bilanz['stichprobe_ungeordnet'] == alt['distinct_unordered_roles_within_sample']
    assert bilanz['stichprobe'] == alt['distinct_ordered_roles_within_sample']
    assert sum(auswahl.values()) == alt['raw_two_star_objects']
    bilanz['familien'] = len(schluessel)
    bilanz['selbstduale_familien'] = sum(s == gegen[s] for s in schluessel)
    bilanz['potentiell_reziproke_roottypen'] = sum(len(gruppen[s]) for s in schluessel if s==gegen[s])
    bilanz['geordnete_typpaare'] = sum(len(gruppen[s])*len(gruppen[gegen[s]]) for s in schluessel)
    bilanz['raw_je_typrep'] = sum(int(r['matchings']) for r in daten.values())
    schreibe_csv('familien.csv',['familie','gegenfamilie','pfade_mit_endrollen','zyklen','quelltypen','zieltypen',
                                'rahmenstabilisator','quellpaarungen','zielpaarungen','geordnete_sterne','lokal_tauschbar'],tab)
    fam = {i:fid[s] for s,ids in gruppen.items() for i in ids}
    schreibe_csv('root_zuordnung.csv',['ROOT8105_id','mask','familie'],sorted((i,f'{m:021x}',fam[i]) for m,i in idmap.items()))
    print(json.dumps(bilanz, indent=2))
    (BASIS/'rollentausch.json').write_text(json.dumps(bilanz,indent=2)+'\n',encoding='ascii', newline='\n')


if __name__ == '__main__':
    main()
