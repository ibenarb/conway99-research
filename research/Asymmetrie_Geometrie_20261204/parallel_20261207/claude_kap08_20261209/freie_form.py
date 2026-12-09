"""Gemeinsames binaeres Modell fuer alle 84 Zeilen mit acht frei gewaehlten exakten Zeilen."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import csv
import json


def actions(addresses, marked, axes, mode):
    sites=set(range(axes))
    isolated=sites-{l//2 for i in marked for l in addresses[i]}
    index={p:i for i,p in enumerate(addresses)}
    for p in (permutations(range(axes)) if mode!='frei' else [tuple(range(axes))]):
        if {tuple(sorted((p[x//2],p[y//2]))) for x,y in (addresses[i] for i in marked)} != {
                (x//2,y//2) for x,y in (addresses[i] for i in marked)}:
            continue
        swaps=sorted(isolated) if mode=='rahmen' else []
        for flips in product((0,1), repeat=len(swaps)):
            bit=dict(zip(swaps,flips))
            label=[2*p[i//2]+((i%2)^bit.get(i//2,0)) for i in range(2*axes)]
            perm=[index[tuple(sorted((label[a],label[b])))] for a,b in addresses]
            assert {perm[i] for i in marked}==marked
            yield label,perm


class Formula:
    def __init__(self):
        self.n=0
        self.clauses=[]
        self.products={}

    def variable(self):
        self.n+=1
        return self.n

    def conjunction(self,a,b):
        if min(a,b)==0 or a==b:
            return min(a,b)
        key=tuple(sorted((a,b)))
        if key not in self.products:
            v=self.variable()
            self.products[key]=v
            self.clauses.extend([(-v,a),(-v,b),(v,-a,-b)])
        return self.products[key]

    def exact(self,terms,t):
        freq=Counter(x for x in terms if x)
        for x in sorted(freq):
            if freq[x]>t:
                self.clauses.append((-x,))
        terms=sorted(x for x in freq if freq[x]<=t for _ in range(freq[x]))
        if not 0<=t<=len(terms):
            self.clauses.append(())
            return
        if t==len(terms):
            self.clauses.extend((x,) for x in sorted(set(terms)))
            return
        if len(terms)<=13:
            self.clauses.extend(tuple(-v for v in group) for group in combinations(terms,t+1))
            self.clauses.extend(combinations(terms,len(terms)-t+1))
            return
        prev=[]
        for x in terms:
            now=[]
            for j in range(1,min(t+1,len(prev)+1)+1):
                v=self.variable()
                now.append(v)
                keep=prev[j-1] if j<=len(prev) else None
                lower=prev[j-2] if j>1 else None
                if keep is not None:
                    self.clauses.append((-keep,v))
                self.clauses.append((-x,-lower,v) if lower is not None else (-x,v))
                base=(-v,keep) if keep is not None else (-v,)
                self.clauses.append(base+(x,))
                if lower is not None:
                    self.clauses.append(base+(lower,))
            prev=now
        if t:
            self.clauses.append((prev[t-1],))
        self.clauses.append((-prev[t],))


def encode(axes, marks, mode, stage='kopplung'):
    addresses=[p for p in combinations(range(2*axes),2) if p[0]//2!=p[1]//2]
    marks=set(marks)
    group=list(actions(addresses,marks,axes,mode))
    n=len(addresses)
    f=Formula()
    matrix=[[0]*n for _ in range(n)]
    for i,j in combinations(range(n),2):
        if matrix[i][j] or (i in marks and j in marks):
            continue
        outerpair=i not in marks and j not in marks
        if stage=='acht' and outerpair:
            continue
        v=f.variable()
        for _,p in (group[:1] if stage=='rand' and outerpair else group):
            a,b=p[i],p[j]
            matrix[a][b]=matrix[b][a]=v
    done=set()
    for i in range(n):
        if stage=='acht' and i not in marks: continue
        for l in range(2*axes):
            if (i,l) in done: continue
            done.update((p[i],q[l]) for q,p in (group[:1] if stage=='rand' and i not in marks else group))
            t=2-int(l//2 in {u//2 for u in addresses[i]})
            f.exact([matrix[i][w] for w in range(n) if l in addresses[w]],t)
    visited=set()
    for i in sorted(marks):
        for j in range(n):
            if stage=='acht' and j not in marks: continue
            if i==j or tuple(sorted((i,j))) in visited: continue
            visited.update(tuple(sorted((p[i],p[j]))) for _,p in (group[:1] if stage=='rand' and j not in marks else group))
            terms=[matrix[i][j]]+[f.conjunction(a,b) for a,b in zip(matrix[i],matrix[j])]
            f.exact(terms,2-len(set(addresses[i])&set(addresses[j])))
    return f,matrix,len(group)


def get_marks(catalog,k):
    with catalog.open() as inp:
        form=next(r for r in csv.DictReader(inp) if int(r['typ'])==k)
    addresses=[p for p in combinations(range(14),2) if p[0]//2!=p[1]//2]
    return [addresses.index(tuple(map(int,p.split('-')))) for p in form['acht_adressen_ungerade_endlabels'].split()]


def save_cnf(f,path):
    with path.open('w',encoding='ascii',newline='\n') as out:
        out.write(f'p cnf {f.n} {len(f.clauses)}\n')
        for c in f.clauses:
            out.write(' '.join(map(str,(*c,0)))+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('catalog',type=Path)
    p.add_argument('kind',type=int)
    p.add_argument('mode',choices=('frei','achsen','rahmen'))
    p.add_argument('output',type=Path)
    p.add_argument('--stufe',choices=('acht','rand','kopplung'),default='kopplung')
    a=p.parse_args()
    f,mat,order=encode(7,get_marks(a.catalog,a.kind),a.mode,a.stufe)
    save_cnf(f,a.output)
    print('Gruppenordnung',order,'Variablen',f.n,'Klauseln',len(f.clauses))
