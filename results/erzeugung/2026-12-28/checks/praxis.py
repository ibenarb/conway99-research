"""Small independent check of the conditional six-unit pruning rule.
The example is a combinatorial conflict table, not a Conway graph.
Python 3.10+ without third-party modules. Inputs: disjoint bins, symmetric R.
"""
from itertools import product, permutations
from math import prod


def check_data(bins, r):
    names = [u for group in bins for u in group]
    assert sorted(names) == list(range(len(r)))
    assert all(len(row) == len(r) for row in r)
    assert all(group for group in bins)
    for u, row in enumerate(r):
        assert row[u] == 0
        assert all(w in (0, 1, 3) and r[v][u] == w for v, w in enumerate(row))


def valid(picked, r):
    return all(6 * int(u in picked) + sum(row[v] for v in picked) == 6
               for u, row in enumerate(r))


def available(bins, r):
    """Candidates that are incapable of being false must be selected.
    The input is the still active list after eliminating conflicts with
    already chosen entries. This test is safe even if the bounds for
    different future groups cannot be attained simultaneously.
    """
    for group in bins:
        if not group:
            return []
    forced = []
    for u in bins[0]:
        cap = sum(max(r[u][v] for v in group) for group in bins)
        if cap < 6:
            forced.append(u)
    if len(forced) >= 2:
        return []
    return forced or list(bins[0])


def scan(bins, r, use_capacity=True, cutoff=None):
    check_data(bins, r)
    result = set()
    counts = dict(nodes=0, end=0, cuts=0, forced=0)

    def visit(rest, picked, weight):
        counts["nodes"] += 1
        if not rest:
            counts["end"] += 1
            if valid(picked, r):
                result.add(tuple(sorted(picked)))
            return
        choices = available(rest, r) if use_capacity else rest[0]
        if len(choices) == 1 and len(rest[0]) > 1:
            counts["forced"] += 1
        if not choices:
            return
        weight *= len(choices)
        if cutoff is not None and weight > cutoff:
            counts["cuts"] += 1
            return
        for u in choices:
            tail = [tuple(v for v in group if not r[u][v]) for group in rest[1:]]
            visit(tail, picked + (u,), weight)

    visit(bins, (), 1)
    if cutoff is not None:
        assert counts["nodes"] <= (len(bins) + 1) * cutoff
        assert counts["end"] <= cutoff
    return result, counts


def demo():
    # The first six bins contain the two shores of K_6,6.
    # In the last two bins the odd option conflicts with both choices
    # in each of the first six bins. The even option conflicts with neither.
    bins = [(2 * i, 2 * i + 1) for i in range(8)]
    r = [[0] * 16 for _ in range(16)]
    for i in range(6):
        for j in range(6):
            u, v = 2 * i, 2 * j + 1
            r[u][v] = r[v][u] = 1
    for u in (13, 15):
        for v in range(12):
            r[u][v] = r[v][u] = 1
    check_data(bins, r)
    truth = {tuple(sorted(p)) for p in product(*bins) if valid(p, r)}
    assert len(truth) == 2
    print("SYNTHETIC, raw", prod(map(len, bins)), "solutions", len(truth))
    totals = [0, 0]
    for order in permutations((6, 7, 0, 1, 2, 3)):
        ordered = [bins[i] for i in order + (4, 5)]
        for idx in (0, 1):
            found, stats = scan(ordered, r, bool(idx))
            assert found == truth
            totals[idx] += stats["nodes"]
            short, _ = scan(ordered, r, bool(idx), cutoff=8)
            assert short == truth
    print("720 orders, ordinary vs capacity nodes", *totals)
    assert totals[1] < totals[0]
    print("Verified against full enumeration. No graph conclusion.")


if __name__ == "__main__":
    demo()
