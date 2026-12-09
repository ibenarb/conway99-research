"""Reproduce the exact row domains using PicoSAT and the full 99 vertex indices."""
from array import array
import csv
import ctypes
from itertools import combinations
import json
from pathlib import Path
import sys

import kopple_zeilendomaenen as census
from propagiere_paare import vertices


def load_solver(path):
    lib = ctypes.CDLL(str(path.resolve()))
    ptr = ctypes.POINTER(ctypes.c_int)
    handle = ctypes.c_void_p
    for name, args, result in [
            ('init_context', [ctypes.c_int], handle),
            ('add_block', [handle, ptr, ctypes.c_size_t], None),
            ('test_set', [handle, ptr, ctypes.c_int, ctypes.c_int], ctypes.c_int),
            ('close_context', [handle], None)]:
        fn = getattr(lib, name)
        fn.argtypes, fn.restype = args, result
    return lib


def solver_domain(lib, v, frame, rest, yes, possible):
    body = array('i')
    def add(literals):
        body.extend(literals)
        body.append(0)
    for w in range(99):
        if (yes[v] >> w) & 1:
            add([w + 1])
        elif not ((possible[v] >> w) & 1):
            add([-(w + 1)])
    for i in frame:
        support = [w + 1 for w in vertices(yes[i])]
        target = 2 - ((yes[i] >> v) & 1)
        for group in combinations(support, target + 1):
            add(-x for x in group)
        for group in combinations(support, len(support) - target + 1):
            add(group)
    for a, b in combinations(rest, 2):
        others = (yes[a] & yes[b] & ~(1 << v)).bit_count()
        if others + 1 > 2 - ((yes[a] >> b) & 1):
            add([-(a + 1), -(b + 1)])
    solver = lib.init_context(99)
    try:
        ptr = ctypes.POINTER(ctypes.c_int)
        lib.add_block(solver, ctypes.cast(body.buffer_info()[0], ptr), len(body))
        def sat(lit=None):
            a = (ctypes.c_int * 1)(lit or 0)
            code = lib.test_set(solver, a, int(lit is not None), -1)
            assert code in (10, 20)
            return code == 10
        if not sat():
            return None
        zeros = ones = 0
        for w in vertices(possible[v] ^ yes[v]):
            if not sat(w + 1):
                zeros |= 1 << w
            elif not sat(-(w + 1)):
                ones |= 1 << w
        return zeros, ones
    finally:
        lib.close_context(solver)


if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_bytes())
    with Path(sys.argv[2]).open() as source:
        expected = list(csv.reader(source))[1:]
    lib = load_solver(Path(sys.argv[3]))
    census.row_domain = lambda *args: solver_domain(lib, *args)
    for kind, *ref in expected:
        result = census.examine(data[kind])
        assert [str(x) for x in result] == ref, (kind, result, ref)
    assert len(expected) == len(data) == 97
    print('All 97 terminal records reproduced using the independent SAT row encoding.')
