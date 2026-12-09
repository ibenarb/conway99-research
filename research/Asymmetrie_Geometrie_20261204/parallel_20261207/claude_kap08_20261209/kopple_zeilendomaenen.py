"""Iterate exact row constraints and reciprocal bit decisions for a fixed template."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

from propagiere_paare import initial, positive_control, propagate_bounds, vertices
from pruefe_einzelzeilen import bits, exists


def row_domain(v, frame, rest, yes, possible, degree=14):
    free_mask = sum(1 << x for x in rest)
    remaining = (possible[v] ^ yes[v]) & free_mask
    chosen = yes[v] & free_mask
    equations = []
    for i in frame:
        target = 2 - ((yes[i] >> v) & 1) - (yes[v] & yes[i] & ~free_mask).bit_count()
        equations.append((yes[i] & free_mask, target))
    equations.append((free_mask, degree - (yes[v] & ~free_mask).bit_count()))
    forbidden = {1 << w: 0 for w in rest}
    for a, b in combinations(vertices(chosen | remaining), 2):
        used = (yes[a] & yes[b] & ~(1 << v)).bit_count()
        if used >= 2 - ((yes[a] >> b) & 1):
            forbidden[1 << a] |= 1 << b
            forbidden[1 << b] |= 1 << a
    blocked = 0
    for bit in bits(chosen):
        blocked |= forbidden[bit]
    if blocked & chosen:
        return None
    free = remaining & ~blocked
    if not exists(equations, forbidden, free, chosen):
        return None
    zeros, ones = remaining & blocked, 0
    for bit in bits(free):
        if not exists(equations, forbidden, free & ~(bit | forbidden[bit]), chosen | bit):
            zeros |= bit
        elif not exists(equations, forbidden, free ^ bit, chosen):
            ones |= bit
    return zeros, ones


def examine(template):
    yes, possible = initial(template)
    frame = list(range(15)) + [15 + int(i) for i in template]
    rest = sorted(set(range(99)) - set(frame))
    cycles = local_bits = 0
    while True:
        cycles += 1
        _, reason, u, v, _, _ = propagate_bounds(yes, possible, 14)
        if reason != 'Fixpunkt':
            return cycles, local_bits, reason, u, v
        before = local_bits
        for u in rest:
            domain = row_domain(u, frame, rest, yes, possible)
            if domain is None:
                return cycles, local_bits, 'Leere Zeile', u, ''
            zeros, ones = domain
            local_bits += zeros.bit_count() + ones.bit_count()
            possible[u] &= ~zeros
            yes[u] |= ones
            for v in vertices(zeros):
                possible[v] &= ~(1 << u)
            for v in vertices(ones):
                yes[v] |= 1 << u
        if before == local_bits:
            return cycles, local_bits, 'Fixpunkt', '', ''


def check_row_domains():
    # Compare every returned domain on the 3x3 rook graph with a direct subset census.
    rook = [sum(1 << v for v in range(9) if u != v and
                (u // 3 == v // 3 or u % 3 == v % 3)) for u in range(9)]
    for unknown in range(1, 1 << 9):
        rest = list(vertices(unknown))
        frame = sorted(set(range(9)) - set(rest))
        holes = [(unknown & ~(1 << u)) if u in rest else 0 for u in range(9)]
        yes = [s & ~t for s, t in zip(rook, holes)]
        possible = [s | t for s, t in zip(rook, holes)]
        v = rest[0]
        zeros, ones = row_domain(v, frame, rest, yes, possible, 4)
        assert not (zeros & rook[v]) and not (ones & ~rook[v])
        allowed = []
        for extra in combinations(rest[1:], 4 - yes[v].bit_count()):
            row = yes[v] | sum(1 << w for w in extra)
            if any((row & rook[i]).bit_count() != 2 - ((rook[i] >> v) & 1) for i in frame):
                continue
            if all((yes[a] & yes[b] & ~(1 << v)).bit_count() + 1 <= 2 - ((yes[a] >> b) & 1)
                   for a, b in combinations(extra, 2)):
                allowed.append(row)
        assert allowed
        assert all(((zeros >> w) & 1) == all(not ((s >> w) & 1) for s in allowed)
                   and ((ones >> w) & 1) == all((s >> w) & 1 for s in allowed) for w in rest[1:])


if __name__ == '__main__':
    positive_control()
    check_row_domains()
    data = json.loads(Path(sys.argv[1]).read_bytes())
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['typ', 'durchgaenge', 'durch_einzelzeilen_fixierte_bits', 'grund', 'u', 'v'])
    for kind in sorted(data, key=int):
        writer.writerow([kind, *examine(data[kind])])
        sys.stdout.flush()
