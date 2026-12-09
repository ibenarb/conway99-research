"""Konstruiert acht kompatible Zeilen fuer jede vorgegebene Kokliquenform."""
import csv
import json
import random
import sys
from itertools import combinations
from pathlib import Path

ADDRESSES = [p for p in combinations(range(14),2) if p[0]//2 != p[1]//2]
INDEX = {p:i for i,p in enumerate(ADDRESSES)}


def first_row(rng, address, forbidden):
    a,b = ADDRESSES[address]
    stubs = [l for l in range(14) for _ in range(2-int(l//2 in (a//2,b//2)))]
    while True:
        rng.shuffle(stubs)
        pairs = {tuple(sorted(e)) for e in zip(stubs[::2],stubs[1::2])}
        if len(pairs)==12 and pairs <= INDEX.keys():
            row = [INDEX[e] for e in sorted(pairs)]
            if forbidden.isdisjoint(row):
                return row


def construct(selected, seed):
    rng = random.Random(seed)
    forbidden = set(selected)
    goals = [[2-len(set(ADDRESSES[i]) & set(ADDRESSES[j])) for j in selected] for i in selected]
    for restart in range(25):
        rows = [first_row(rng,i,forbidden) for i in selected]
        masks = [sum(1<<j for j in row) for row in rows]
        for iteration in range(15000):
            errors = [(i,j) for i,j in combinations(range(8),2) if (masks[i]&masks[j]).bit_count()!=goals[i][j]]
            if not errors:
                return masks
            i = rng.choice(rng.choice(errors))
            old = masks[i]
            row = rows[i]
            def cost(mask):
                return sum(abs((mask&m).bit_count()-g) for j,(m,g) in enumerate(zip(masks,goals[i])) if j!=i)
            before = cost(old)
            for attempt in range(32):
                u,v = rng.sample(range(12),2)
                a,b = ADDRESSES[row[u]]
                c,d = ADDRESSES[row[v]]
                if rng.randrange(2):
                    c,d = d,c
                p = INDEX.get(tuple(sorted((a,c))))
                q = INDEX.get(tuple(sorted((b,d))))
                if p is None or q is None or p==q or p in forbidden or q in forbidden or p in row or q in row:
                    continue
                candidate = old ^ (1<<row[u]) ^ (1<<row[v]) ^ (1<<p) ^ (1<<q)
                after = cost(candidate)
                if after < before or (after==before and rng.random()<0.45) or rng.random()<0.012:
                    row[u],row[v] = p,q
                    masks[i] = candidate
                    break
    return None


if __name__ == '__main__':
    with Path(sys.argv[1]).open() as f:
        forms = list(csv.DictReader(f))
    out = {}
    for form in forms:
        typ = int(form['typ'])
        selected = [INDEX[tuple(map(int,e.split('-')))] for e in form['acht_adressen_ungerade_endlabels'].split()]
        masks = construct(selected,20261209+typ)
        if masks is not None:
            out[str(typ)] = {str(i):hex(m) for i,m in zip(selected,masks)}
        else:
            print('Offen:',typ,flush=True)
    Path(sys.argv[2]).write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(len(out),'von',len(forms),'Achtzeilenbelege konstruiert.')
