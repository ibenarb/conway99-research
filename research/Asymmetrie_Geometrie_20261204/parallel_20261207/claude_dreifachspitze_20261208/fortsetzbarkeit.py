"""Notwendige Grad- und Paarbedingungen bei festgehaltenen markierten Zeilen."""
from collections import Counter
import csv
from itertools import combinations
import json
from zipfile import ZipFile

from gegenprobe import ADR, BASIS, VERTRETER, Y, Z, U, V, W, graph, maske


N = 99
ALLES = (1 << N) - 1


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length()-1
        m ^= b


def pruefe(nb, fest):
    fix = maske(fest)
    ja = [nb[i] if fix & (1<<i) else nb[i]&fix for i in range(N)]
    offen_moeglich = ALLES ^ fix
    darf = [nb[i] if fix & (1<<i) else (nb[i]&fix) | (offen_moeglich ^ (1<<i)) for i in range(N)]
    runden = 0
    schritte = 0
    while True:
        hinzu = [0]*N
        weg = [0]*N
        for i in range(N):
            dmin,dmax = ja[i].bit_count(),darf[i].bit_count()
            if dmin>14 or dmax<14:
                return ('Grad',runden,schritte,i,-1,dmin,dmax)
            if dmin==14:
                weg[i] |= darf[i] & ~ja[i]
            if dmax==14:
                hinzu[i] |= darf[i] & ~ja[i]
        for i,j in combinations(range(N),2):
            sicher = ja[i]&ja[j]
            moeglich = darf[i]&darf[j]
            lo,hi = sicher.bit_count(),moeglich.bit_count()
            unter = 1 if darf[i] & (1<<j) else 2
            ober = 1 if ja[i] & (1<<j) else 2
            if lo>ober or hi<unter:
                return ('Paar',runden,schritte,i,j,lo,hi)
            if lo==2:
                weg[i] |= 1<<j
                ober=unter=2
            if hi==1:
                hinzu[i] |= 1<<j
                ober=unter=1
            if ober==unter:
                if lo==ober:
                    weg[i] |= (ja[j]&darf[i]) & ~sicher
                    weg[j] |= (ja[i]&darf[j]) & ~sicher
                if hi==unter:
                    hinzu[i] |= moeglich & ~ja[i]
                    hinzu[j] |= moeglich & ~ja[j]
        for i in range(N):
            for j in bits(hinzu[i]):
                hinzu[j] |= 1<<i
            for j in bits(weg[i]):
                weg[j] |= 1<<i
        neue = 0
        for i in range(N):
            gegensatz = (hinzu[i]&weg[i]) | (hinzu[i]&~darf[i]) | (weg[i]&ja[i])
            if gegensatz:
                return ('Gegensatz',runden+1,schritte,i,next(bits(gegensatz)),-1,-1)
            neue += ((hinzu[i]&~ja[i])|(weg[i]&darf[i])).bit_count()
            ja[i] |= hinzu[i]
            darf[i] &= ~weg[i]
        if neue==0:
            return ('offen',runden,schritte,-1,-1,-1,-1)
        assert neue%2==0
        schritte += neue//2
        runden += 1


def main():
    rows = []
    with ZipFile(next(BASIS.glob('Conway99_Dreifachspitze_Beilagen*.zip'))) as z:
        for n in sorted(z.namelist()):
            if '/aus/fall2_' not in n or not n.endswith('.json') or '_ax_' in n:
                continue
            d=json.loads(z.read(n))
            if 'kanten' not in d:
                continue
            nb = graph(d['kanten'])
            mark=[Y,Z,U,V,W,ADR[tuple(d['wstrich'])]]
            r=pruefe(nb,[*range(15),*mark])
            rows.append((n.rsplit('/',1)[1],d['exakte_zeilen'],*r))
    with (BASIS/'fortsetzbarkeit.csv').open('w',encoding='utf8',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('datei','zeilen','status','runde','gesetzte_kantenwerte','i','j','minimum','maximum'))
        out.writerows(rows)
    print(Counter((z,r) for _,z,r,*rest in rows))
    print(rows[:4])


if __name__=='__main__':
    main()
