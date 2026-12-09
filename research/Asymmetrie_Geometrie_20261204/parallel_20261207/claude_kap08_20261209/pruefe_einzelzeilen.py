"""Exhaust one open row using known common neighbours and fixed template entries."""
import csv
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

from pruefe_achtzeilen_schur import ADDRESSES


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def exists(equations, forbidden, remaining, chosen=0):
    while True:
        choice = None
        fixed_zero = fixed_one = 0
        for support, target in equations:
            need = target - (support & chosen).bit_count()
            free = support & remaining
            n = free.bit_count()
            if need < 0 or need > n:
                return False
            if need == 0:
                fixed_zero |= free
            elif need == n:
                fixed_one |= free
            else:
                candidate = (comb(n, need), free, need)
                if choice is None or candidate < choice:
                    choice = candidate
        for bit in bits(fixed_one):
            fixed_zero |= forbidden[bit]
        if fixed_one & fixed_zero:
            return False
        if fixed_one or (fixed_zero & remaining):
            chosen |= fixed_one
            remaining &= ~(fixed_zero | fixed_one)
            continue
        if choice is None:
            return True
        _, free, need = choice
        for selected in combinations(bits(free), need):
            blocked = 0
            for bit in selected:
                blocked |= forbidden[bit]
            take = sum(selected)
            if not (take & blocked) and exists(equations, forbidden,
                                               remaining & ~(free | blocked), chosen | take):
                return True
        return False


def test_rows(template, spectral):
    marked = {int(v): int(m, 16) for v, m in template.items()}
    rest = sorted(set(range(84)) - set(marked))
    rest_mask = sum(1 << v for v in rest)
    contacts = {v: {i for i, mask in marked.items() if mask >> v & 1} for v in rest}
    pairs = list(combinations(rest, 2))
    common = {(u, v): len(set(ADDRESSES[u]) & set(ADDRESSES[v]))
              + len(contacts[u] & contacts[v]) for u, v in pairs}
    if max(common.values()) > 2:
        return None
    saturated = {e for e in pairs if common[e] == 2}
    forbidden = {1 << v: 0 for v in rest}
    zero = {v: 0 for v in rest}
    for u, v in saturated | spectral:
        zero[u] |= 1 << v
        zero[v] |= 1 << u
    for u, v in saturated:
        forbidden[1 << u] |= 1 << v
        forbidden[1 << v] |= 1 << u
    empty = dict.fromkeys(forbidden, 0)
    stages = [[], []]
    for v in rest:
        equations = []
        for label in range(14):
            target = 2 - int(label // 2 in {x // 2 for x in ADDRESSES[v]})
            target -= sum(label in ADDRESSES[i] for i in contacts[v])
            support = sum(1 << w for w in rest if label in ADDRESSES[w])
            equations.append((support, target))
        for i, mask in marked.items():
            target = 2 - int(i in contacts[v]) - len(set(ADDRESSES[i]) & set(ADDRESSES[v]))
            equations.append((mask, target))
        remaining = rest_mask & ~((1 << v) | zero[v])
        if not exists(equations, empty, remaining):
            stages[0].append(v)
        elif not exists(equations, forbidden, remaining):
            stages[1].append(v)
    return stages


if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open() as source:
        spectral = list(csv.DictReader(source))
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['typ', 'stufe', 'unloesbare_zeilen_nach_nullbits', 'weitere_durch_paarsperren'])
    for item in spectral:
        kind = item['typ']
        zeros = {tuple(map(int, s.split('-'))) for s in item['nullpaare'].split()}
        stages = test_rows(data[kind], zeros)
        if stages is None:
            writer.writerow([kind, 'drei_gemeinsame', '', ''])
        else:
            writer.writerow([kind, 'zeile', *[' '.join(map(str, vs)) for vs in stages]])
