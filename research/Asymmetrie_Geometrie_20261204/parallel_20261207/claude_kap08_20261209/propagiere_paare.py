"""Replay elementary degree and common-neighbour bounds on a partial 99-graph."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

from pruefe_achtzeilen_schur import partial_graph


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def initial(template):
    order, rest, edges = partial_graph(template)
    n = len(order)
    yes = [0] * n
    for u, v in edges:
        yes[u] |= 1 << v
        yes[v] |= 1 << u
    possible = yes.copy()
    open_mask = sum(1 << (v + 15) for v in rest)
    for v in rest:
        possible[v + 15] |= open_mask ^ (1 << (v + 15))

    return yes, possible


def propagate_bounds(yes, possible, degree, reference=None):
    n = len(yes)
    def assign(u, v, value):
        nonlocal steps
        if reference is not None:
            assert value == ((reference[u] >> v) & 1)
        if value:
            assert possible[u] >> v & 1 and not (yes[u] >> v & 1)
            yes[u] |= 1 << v
            yes[v] |= 1 << u
        else:
            assert possible[u] >> v & 1 and not (yes[u] >> v & 1)
            possible[u] ^= 1 << v
            possible[v] ^= 1 << u
        steps += 1

    steps = 0
    while True:
        previous = steps
        for u in range(n):
            low, high = yes[u].bit_count(), possible[u].bit_count()
            if not low <= degree <= high:
                return steps, 'Grad', u, '', low, high
            if low == degree or high == degree:
                for v in vertices(possible[u] ^ yes[u]):
                    assign(u, v, high == degree)
        for u, v in combinations(range(n), 2):
            certain = yes[u] & yes[v]
            possible_common = possible[u] & possible[v]
            low, high = certain.bit_count(), possible_common.bit_count()
            edge_low = (yes[u] >> v) & 1
            edge_high = (possible[u] >> v) & 1
            min_target, max_target = max(low, 2 - edge_high), min(high, 2 - edge_low)
            if min_target > max_target:
                return steps, 'Paar', u, v, low, high
            if min_target != max_target:
                continue
            target = min_target
            if edge_low != edge_high:
                assign(u, v, 2 - target)
            if high == target:
                for a, b in ((u, v), (v, u)):
                    for w in vertices(possible_common & ~yes[a]):
                        assign(a, w, 1)
            elif low == target:
                for a, b in ((u, v), (v, u)):
                    for w in vertices((possible[a] ^ yes[a]) & yes[b]):
                        assign(a, w, 0)
        if previous == steps:
            return steps, 'Fixpunkt', '', '', '', ''


def positive_control():
    # The 3 by 3 rook graph has parameters (9, 4, 1, 2).
    rook = [sum(1 << v for v in range(9) if u != v and
                (u // 3 == v // 3 or u % 3 == v % 3)) for u in range(9)]
    for unknown in range(1 << 9):
        variables = [(unknown & ~(1 << u)) if (unknown >> u) & 1 else 0 for u in range(9)]
        yes = [s & ~t for s, t in zip(rook, variables)]
        possible = [s | t for s, t in zip(rook, variables)]
        assert propagate_bounds(yes, possible, 4, rook)[1] == 'Fixpunkt'


if __name__ == '__main__':
    positive_control()
    data = json.loads(Path(sys.argv[1]).read_bytes())
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['typ', 'neue_bits', 'grund', 'u', 'v', 'untergrenze', 'obergrenze'])
    for kind in sorted(data, key=int):
        writer.writerow([kind, *propagate_bounds(*initial(data[kind]), 14)])
