"""Direkter Test der 99er-Kantenlisten einschließlich festliegender gemeinsamer Nachbarn."""
from collections import Counter
import csv
from itertools import combinations
import json
from pathlib import Path
from zipfile import ZipFile


BASIS = Path(__file__).resolve().parent
ADRESSEN = [p for p in combinations(range(14),2) if p[0]//2 != p[1]//2]
ADR = {p:15+i for i,p in enumerate(ADRESSEN)}
Y,Z,U,V,W = [ADR[p] for p in [(0,2),(1,3),(0,3),(1,2),(4,6)]]
VERTRETER = [(4,7),(4,8),(5,7),(5,8),(8,10)]


def graph(kanten):
    nb = [0]*99
    def kante(a,b):
        assert 0<=a<b<99 and not (nb[a]>>b)&1
        nb[a] |= 1<<b
        nb[b] |= 1<<a
    for a in range(14):
        kante(0,1+a)
        if a%2==0:
            kante(a+1,a+2)
    for (a,b),i in ADR.items():
        kante(1+a,i)
        kante(1+b,i)
    for a,b in kanten:
        kante(15+a,15+b)
    return nb


def maske(punkte):
    return sum(1<<p for p in punkte)


def pruefe(d):
    nb = graph(d['kanten'])
    def k(a,b):
        return (nb[a]>>b)&1
    blatt = d['blatt']
    sp = ADR[VERTRETER[blatt-1]]
    assert list(d['wstrich']) == list(VERTRETER[blatt-1])
    mark = [Y,Z,U,V,W,sp]
    innen = {(0,1),(0,4),(1,4),(2,3),(2,4),(2,5),(3,5)}
    assert {(i,j) for i,j in combinations(range(6),2) if k(mark[i],mark[j])} == innen
    exakt = {a for a in range(99) if nb[a].bit_count()==14}
    verletzt = 0
    for a,b in combinations(range(99),2):
        if (nb[a]&nb[b]).bit_count()+k(a,b)!=2:
            exakt.difference_update((a,b))
            verletzt += 1
    assert exakt == {0,*[a+1 for a in d['labels']],*mark}
    assert verletzt and len(exakt)==d['exakte_zeilen']
    kern = maske([0,1,2,3,4,Y,Z,U,V])
    alle = kern | maske([W,sp])
    zahlen = Counter(((nb[i]&kern).bit_count(),k(i,W),k(i,sp)) for i in range(99) if not ((alle>>i)&1))
    schichten = Counter()
    for (grad,_,__),n in zahlen.items():
        schichten[grad]+=n
    assert schichten=={0:9,1:69,2:10}
    a2=sum(n for (grad,w,s),n in zahlen.items() if grad==2 and w)
    b2=sum(n for (grad,w,s),n in zahlen.items() if grad==2 and s)
    stern = nb[W]&nb[sp]
    assert stern.bit_count()==2 and (stern>>U)&1
    c = (stern ^ (1<<U)).bit_length()-1
    gamma = (nb[c]&kern).bit_count()
    assert gamma in (0,1) and not nb[c]&maske([Y,Z,U,V])
    assert zahlen[0,0,0] == 3-a2-b2-gamma
    assert sum(n for (grad,w,s),n in zahlen.items() if grad+w+s in (1,2)) == 85
    for schluessel,wert in [('a2',a2),('b2',b2),('gamma',gamma)]:
        assert str(d[schluessel]) in ('x',str(wert))
    # Alle Wurzellabel-Inzidenzen sind vorgegeben. Die Adjazenzen der sechs
    # Außenzeilen bleiben bei diesem Erweiterungstest ebenfalls fest.
    fest = maske([*range(15),*mark])
    unbekannt = [i for i in range(15,99) if i not in mark]
    zu_viele,beleg=0,None
    for i,j in combinations(unbekannt,2):
        gemein = nb[i]&nb[j]&fest
        if gemein.bit_count()>=3:
            zu_viele+=1
            if beleg is None:
                beleg = (i,j,[a for a in range(99) if (gemein>>a)&1])
    return (blatt,a2,b2,gamma,len(exakt),verletzt,zu_viele,beleg)


def main():
    rows = []
    with ZipFile(next(BASIS.glob('Conway99_Dreifachspitze_Beilagen*.zip'))) as z:
        for n in sorted(z.namelist()):
            if '/aus/fall2_' not in n or not n.endswith('.json'):
                continue
            d=json.loads(z.read(n))
            if 'kanten' in d:
                rows.append((Path(n).name,*pruefe(d)))
    explizit=[r for r in rows if '_ax_' not in r[0]]
    sechzehn=[r for r in explizit if r[5]==16]
    assert len({r[1:5] for r in explizit if r[5]==15})==42
    offen={(k,0,b,g) for k in range(1,6) for b,g in ([(0,1)] if k<=2 else [(0,0),(0,1),(1,0)])}
    assert len(sechzehn)==11 and {r[1:5] for r in sechzehn}==offen
    assert offen <= {r[1:5] for r in explizit if r[5]==15}
    with (BASIS/'zeugenpruefung.csv').open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('datei','bahn','a2','b2','gamma','exakte_zeilen','verletzte_paare','fest_uebersaettigte_paare','erster_beleg'))
        out.writerows(rows)
    print('Alle Kantenlisten:',len(rows),'explizite 15/16:',len(explizit)-len(sechzehn),len(sechzehn))
    print('16 Zeilen, fest uebersaettigte Paare:',[(r[1:5],r[7]) for r in sechzehn])
    print('Verletzte Paare',min(r[6] for r in rows),max(r[6] for r in rows))


if __name__=='__main__':
    main()
