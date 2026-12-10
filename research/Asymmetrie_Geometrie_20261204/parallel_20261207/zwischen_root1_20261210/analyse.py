"""ROOT1: variable Anschlussbilder und gemeinsame Zeilenwidersprueche."""
from collections import defaultdict, Counter
from itertools import combinations, permutations, product
from pathlib import Path
from math import comb, factorial, prod
import json
import sys
import time

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'projektor_transport_20261210'
sys.path.insert(0, str(BASE))
from root1 import data, check
from eingaben import control
from zeilensuche import domains


def bits(points):
    return sum(1 << i for i in points)


def entries(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def load(seed):
    pairs = json.loads((BASE / f'root1_{seed}.json').read_text())['paare']
    return [bits(a) for a,b in pairs], [bits(b) for a,b in pairs]


def matrix(left, right):
    return check([[list(entries(a)), list(entries(b))] for a,b in zip(left,right)])


def switches(left, right):
    groups = defaultdict(list)
    for i,(l,r) in enumerate(zip(left,right)):
        groups[l & r].append(i)
    assert sorted(map(len,groups.values())) == [10,10,51]
    deltas = defaultdict(list)
    for group in groups.values():
        for i,j in combinations(group,2):
            # Difference of the two incidence outer products after a swap.
            pos = [(a,b) for a in entries(left[i]^left[j]) for b in entries(right[i]^right[j])
                   if bool(left[i] & (1<<a)) == bool(right[i] & (1<<b))]
            neg = [(a,b) for a in entries(left[i]^left[j]) for b in entries(right[i]^right[j])
                   if bool(left[i] & (1<<a)) != bool(right[i] & (1<<b))]
            deltas[tuple(pos),tuple(neg)].append((i,j))
    trades = sorted({tuple(sorted((p,q))) for (s,t),ls in deltas.items()
                     for p in ls for q in deltas.get((t,s),[]) if len(set(p+q))==4})
    return groups, deltas, trades


def row_possible(frame, target, columns):
    # Every usable neighbour in a completion occurs in columns. Treating
    # these alternatives independently enlarges the permitted row domain.
    h = len(frame)
    need = [2-((target>>i)&1)-(target&f).bit_count() for i,f in enumerate(frame)]
    if min(need)<0:
        return False
    valid = []
    for c in sorted(set(columns)):
        if (target & c).bit_count() >= 2:
            continue
        if any((frame[i]&c).bit_count() >= 2-((c>>i)&1) for i in entries(target)):
            continue
        valid.append(c)
    labels = [bits(j for j,c in enumerate(valid) if c>>i&1) for i in range(h)]
    conflicts = [bits(j for j,d in enumerate(valid) if (c&d).bit_count()>=2) for c in valid]

    def visit(rest, pool):
        if min(rest)<0:
            return False
        for i,t in enumerate(rest):
            if t==0:
                pool &= ~labels[i]
        best = None
        for i,t in enumerate(rest):
            if t>0:
                options = pool & labels[i]
                cost = comb(options.bit_count(),t)
                if cost==0:
                    return False
                if best is None or cost < best[0]:
                    best = (cost,i,t,options)
        if best is None:
            return True
        _,i,t,options = best
        for chosen in combinations(entries(options),t):
            if any(conflicts[p]>>q&1 for p,q in combinations(chosen,2)):
                continue
            n = rest.copy()
            remain = pool & ~labels[i]
            for j in chosen:
                remain &= ~conflicts[j]
                for k in entries(valid[j]):
                    n[k] -= 1
            if visit(n,remain):
                return True
        return False

    return visit(need,(1<<len(valid))-1)


def changes(right, moves):
    result = right.copy()
    for i,j in moves:
        result[i],result[j] = result[j],result[i]
    return result


def start(seed):
    left,right = load(seed)
    m = matrix(left,right)
    frame = [bits(j for j in range(28) if m[i][j]) for i in range(28)]
    groups,delta,trades = switches(left,right)
    empty = [x['v']-28 for x in domains(m,28) if x['anzahl']==0]
    assert all(not row_possible(frame,left[i]|right[i],[a|b for a,b in zip(left,right)]) for i in empty)
    print(seed, 'single',sum(map(len,delta.values())), 'neutral',len(delta.get(((),()),[])), 'balanced doubles',len(trades),'first',trades[:4],flush=True)
    return left,right,frame,groups,trades,empty


if __name__ == '__main__':
    for seed in [3101,3102]:
        start(seed)
