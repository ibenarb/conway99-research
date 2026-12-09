"""Extend an identified free type 14 or 65 CNF with necessary common-neighbour clauses."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

from pruefe_achtzeilen_schur import ADDRESSES


BASE = {
    '14': ('b0e0f3e723e7349ef493c0045a2c3e649ef29f2c4690607a60de828a599f9b92', 202632),
    '65': ('50dbf2b2d14178d30f58d15ea7519c480069ee3fa899699ba0a51f4d2bf1d616', 202968),
}


def cuts(marked):
    pairs = [p for p in combinations(range(84), 2) if not set(p) <= marked]
    index = {p: i for i, p in enumerate(pairs, 1)}
    for u, v in combinations(sorted(set(range(84)) - marked), 2):
        bound = 2 - len(set(ADDRESSES[u]) & set(ADDRESSES[v]))
        for use_edge in (0, 1):
            for group in combinations(sorted(marked), bound + 1 - use_edge):
                clause = [-index[u, v]] if use_edge else []
                for i in group:
                    clause.extend((-index[tuple(sorted((i, u)))], -index[tuple(sorted((i, v)))]))
                yield clause


def extend(kind, templates, source, target):
    digest, expected = BASE[kind]
    raw = source.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError('Input does not match the identified unrestricted base formula.')
    header, body = raw.split(b'\n', 1)
    _, fmt, variables, nclauses = header.split()
    assert fmt == b'cnf' and body.endswith(b'\n') and body.count(b'\n') == int(nclauses)
    marked = set(map(int, json.loads(templates.read_bytes())[kind]))
    assert len(marked) == 8
    with target.open('xb') as out:
        out.write(f'p cnf {int(variables)} {int(nclauses)+expected}\n'.encode('ascii'))
        out.write(body)
        count = 0
        for clause in cuts(marked):
            out.write((' '.join(map(str, clause)) + ' 0\n').encode('ascii'))
            count += 1
        assert count == expected
    print(kind, expected, sha256(target.read_bytes()).hexdigest())


if __name__ == '__main__':
    extend(sys.argv[1], *map(Path, sys.argv[2:]))
