"""Erster exakter Momententest fuer die 97 Achtadress-Formen."""
import csv
import sys
from itertools import product
from math import comb
from pathlib import Path


def main(source, target):
    with source.open() as f:
        rows = list(csv.DictReader(f))
    with target.open('w',newline='') as f:
        out = csv.writer(f)
        out.writerow(('typ','paare_mit_gemeinsamem_label','soll_gemeinsame_aussennachbarn',
                      'n00_n01_n02','n10_n11_n12','n20_n21_n22'))
        for row in rows:
            edges = [tuple(map(int,e.split('-'))) for e in row['achsenpaare'].split()]
            shared = sum(comb(sum(v in e for e in edges),2) for v in range(7))
            goal = 56-shared
            groups, totals = (13,42,21), (20,56,20)
            for doubles in product(*(range(max(0,t-n),t//2+1) for n,t in zip(groups,totals))):
                if sum(doubles) != goal:
                    continue
                hist = [(n-t+d,t-2*d,d) for n,t,d in zip(groups,totals,doubles)]
                assert all(min(h)>=0 and sum(h)==n for h,n in zip(hist,groups))
                assert sum(h[1]+2*h[2] for h in hist)==96
                assert sum(r*(h[1]+2*h[2]) for r,h in enumerate(hist))==96
                assert sum(h[2] for h in hist)==goal
                out.writerow([row['typ'],shared,goal,*[' '.join(map(str,h)) for h in hist]])
                break
            else:
                raise ValueError(f"Kein Momentenbeleg in der gewaehlten Teilklasse: {row['typ']}")
    print(len(rows),'Formen bestehen die drei aggregierten Momentengleichungen.')


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
