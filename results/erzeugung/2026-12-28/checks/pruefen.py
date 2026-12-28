"""Conway 99. Exact arithmetic for the search-space note, 27 Dec 2026.
No enumeration of graphs, lattices, or the universal family is performed.
Uses Python 3.10+ and the standard library. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import comb, prod, factorial, ceil
from pathlib import Path
import re

assert __debug__
T = 4_000_000
TF = 7780720444396740507874653749918323277156643206855251290386004827265581
OLD = 32138681021024671648165688790558768128069877765168012379296861443398237492913791499322869624519930220668236830484995293235634752976523298853217255
SETUP = 10**90


def gegen(h):
    x = Q(12 * h + 1, 37)
    a = [Q(1), x]
    for j in range(2, 7):
        a.append(((2 * j + 37) * x * a[-1] - (j - 1) * a[-2]) / (j + 38))
    return [a[j] for j in (2, 3, 6)]


def solve():
    m = [gegen(h) + [Q(-1)] for h in (-1, 0, 1)]
    for i in range(3):
        m[i] = [x / m[i][i] for x in m[i]]
        for j in range(3):
            if i != j:
                m[j] = [x - m[j][i] * y for x, y in zip(m[j], m[i])]
    return [row[-1] for row in m]


c = solve()
assert min(c) > 0
print("Positive coefficients", *c)


def f(h):
    return 1 + sum(x * y for x, y in zip(c, gegen(h)))


assert all(f(h) == 0 for h in (-1, 0, 1))
assert f(2) == Q(54877100670, 211514309)
assert f(3) == Q(896508599400, 211514309)
N = 6 * comb(60, 6) + 4 * comb(60, 4)
assert N == 302333700
assert N * (1 + Q(T, 10**10)) < sum(Q(20**j, factorial(j)) for j in range(50))
assert T * 60 * 60 * N * 100 < 10**22
assert 1 + Q(3, 2) + (Q(3, 2)**2 / 2) / (1 - Q(1, 2)) < 5
assert Q(1, 25) - Q(1, 25)**2 / 2 == Q(49, 1250)

log = Path(__file__).with_name("dreiecksbit.log")
if log.exists():
    lines = log.read_text(encoding="utf-8-sig").splitlines()
    totals = [int(s.split()[1]) for s in lines if s.startswith("total ")]
    assert totals[-2:] == [OLD, TF]
    jobs = [s for s in lines if s.startswith("choice ")]
    assert len(jobs) == 10
    for s in jobs:
        assert int(s.split(") ")[1].split()[3]) > 0
    pre = [s for s in lines if " True " in s and " base " in s]
    assert len(pre) >= len(jobs)
    vals = [Q(v) for s in pre for v in re.findall(r"(?:base|front|back) ([0-9.e+\-]+)", s)]
    assert len(vals) == 3 * len(pre)
    assert 2 * sum(vals) < 10**82
    print("Imported profile totals and magnitude of printed prefix bounds checked.")
    print("This does not certify the imported enumeration or its hypotheses.")


def pair_kernel(h):
    x = Q(108 * h - 61, 263)
    p = [Q(1), x]
    for j in range(2, 5):
        p.append(((2 * j + 36) * x * p[-1] - (j - 1) * p[-2]) / (j + 37))
    return 1 + Q(549425795467528, 14376227003601) * p[3] + Q(5156415151077287, 14376227003601) * p[4]


assert pair_kernel(0) == pair_kernel(1) == 0
assert 397 < pair_kernel(3) < 398
assert Q(1, 12) - Q(1, 2) - Q(4, 27) == -Q(61, 108)
assert 4286**2 <= 4286 * f(3) + 794 * f(2)
assert 4287**2 > 4287 * f(3) + 794 * f(2)
print("Pair kernel diagonal", pair_kernel(3))


def report(degree, exceptions, expected, k=0, refine=False):
    bound = f(3) + degree * f(2)
    n = int(bound)
    if refine:
        assert degree == 1
        n = min(n, 4286)
    assert n == expected
    m = 60 - k
    size = n - k
    a = []
    for i in range(m):
        p6 = Q(comb(m - 1 - i, 5), comb(m - 1, 5))
        p4 = Q(comb(m - 1 - i, 3), comb(m - 1, 3))
        assert p6 <= p4
        a.append(1 + ((n - 60 - exceptions) * p6 + exceptions * p4) / m)
    S = sum((x - 1) / x for x in a)
    delta = (Q(n - 60, 8000) + S / 50) * Q(50, 49)
    assert delta < Q(3, 2)
    limit = ceil(5 * prod(a))
    leaves = T * limit
    nodes = leaves * (m + 1)
    q, r = divmod(size, m)
    raw = q**(m - r) * (q + 1)**r
    setup_per_form = (4 * 60**3)**2
    slots = SETUP + TF * (setup_per_form + nodes * (2 * n + 100))
    slow = SETUP + TF * (setup_per_form + nodes * (n * n + 1))
    print("\nFixed", k, "degree", degree, "first list bound", bound, "used", n, "exceptions", exceptions)
    print("delta <=", Q(ceil(delta * 10**8), 10**8), "(rounded up)")
    print("permutation product cutoff", limit)
    for name, value in [("raw per form", raw), ("full inputs per form", leaves),
                        ("nodes per form", nodes), ("global full inputs conditional", TF * leaves),
                        ("global slots conditional", slots), ("global slots quadratic tariff", slow)]:
        print(name, value, f"{value:.8e}", "at 1 ms in hours", f"{value / 3600000:.8e}")
    for a0, a1 in [(raw, leaves), (OLD, slots)]:
        bits = (a0 // a1).bit_length() - 1
        assert a1 * 2**bits <= a0 < a1 * 2**(bits + 1)
        print("floor log2 ratio of ceilings", bits)
    return leaves, slots


baseline = report(6, 360, 5795)
stage1 = report(1, 14, 4497)
universal = report(6, 164, 5795)
stage2 = report(1, 4, 4286, refine=True)
rootless = report(0, 0, 4238)
for degree, exc, expected, improve, target in [
        (6, 164, 5795, False, (5791 * 10**47, 3160 * 10**123)),
        (1, 4, 4286, True, (5491 * 10**42, 2223 * 10**118))]:
    a = report(degree, exc, expected, 1, improve)
    b = report(degree, exc, expected, 2, improve)
    assert b[0] < a[0] < target[0]
    assert b[1] < a[1] < target[1]
    assert TF * a[0] < (4506 * 10**117 if degree == 6 else 4273 * 10**112)
assert 2**35 <= 36_000_000_000 < 2**36
assert 36_000_000_000 * Q(1, 1000) == 10_000 * 3600
print("All arithmetic checks passed.")
