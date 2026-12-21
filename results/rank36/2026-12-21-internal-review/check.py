"""Read the pinned v1.0.1 archive. No extraction or execution of archive code."""
from collections import Counter
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import sys
import zipfile

HERE = Path(__file__).resolve().parent
NAME = 'Conway99_R36_Public_1.0.1.zip'
DIGEST = 'a4a3a84a7b26af8edf1759d3aba4d999719c1a76a18974df8db05efbd1f89710'
ARCHIVE = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / '2026-12-19-v1.0.1' / NAME
if not __debug__:
    raise RuntimeError('Assertions must be enabled')


def rank41(adj):
    # 27I - 9A + J has diagonal 0 modulo 7 and off-diagonal 6 or 1.
    # Pack 41 entries into base 256. Entries stay <= 6+6*6 before reduction.
    unit = sum(1 << (8*i) for i in range(41))
    mod = bytes(x % 7 for x in range(256))
    basis = {}
    for i, mask in enumerate(adj):
        assert 0 <= mask < 1 << 41 and not (mask >> i & 1)
        v = unit - (1 << (8*i))
        while mask:
            j = (mask & -mask).bit_length() - 1
            assert adj[j] >> i & 1
            v += 5 << (8*j)
            mask &= mask - 1
        while v:
            h = ((v & -v).bit_length() - 1) // 8
            x = v >> (8*h) & 255
            if h not in basis:
                row = (v * pow(x, -1, 7)).to_bytes(41, 'little')
                basis[h] = int.from_bytes(row.translate(mod), 'little')
                break
            row = (v + (7-x) * basis[h]).to_bytes(41, 'little')
            v = int.from_bytes(row.translate(mod), 'little')
    return len(basis)


def core(data):
    assert len(data) == 36
    adj = [0]*35
    for start, offset, width, masks in [(8, 0, 8, data[1:9]), (16, 0, 16, data[9:17]),
                                        (16, 24, 11, data[17:25]), (24, 24, 11, data[25:])]:
        for u, mask in enumerate(masks, start):
            assert 0 <= mask < 1 << width
            for j in range(width):
                if mask >> j & 1:
                    if start == offset:
                        assert masks[j] >> (u-start) & 1
                    adj[u] |= 1 << (offset+j)
                    adj[offset+j] |= 1 << u
    return adj


def check_stars(z):
    records = z.read('chatty_review/Endtest/kerne480.jsonl').splitlines()
    blocks = z.read('chatty_review/Endtest/beleg480.txt').decode().split('I ')[1:]
    assert len(records) == len(blocks) == 480
    ranks, pairs = Counter(), Counter()
    count37 = count38 = 0
    for i, (record, block) in enumerate(zip(records, blocks)):
        f, prefix, typ, lo, hi, data = json.loads(record)
        assert lo <= data[0] < hi
        a = core(data)
        lines = block.splitlines()
        assert list(map(int, lines[0].split())) == [i, f, prefix, typ, data[0]]
        assert lines[-1] == f'END {i} 1' and lines[-2].startswith('T ')
        for line in lines[1:-2]:
            assert line.startswith('F ')
            h, p, q, d, total, bad, r34, r35, r36, r37, r38, *words = map(int, line.split()[1:])
            assert len(words) == 6 and all(0 <= w < 1 << 41 for w in words)
            assert h == 16 and 0 <= p < 8 <= q < 16
            assert d == 1 and not (bad or r34 or r35 or r36) and total == r37+r38 > 0
            graph = a + words
            for u, w in enumerate(words, 35):
                assert w >> h & 1
                for j in range(35):
                    if w >> j & 1:
                        graph[j] |= 1 << u
            edge = graph[p] >> q & 1
            assert edge + (graph[p] & graph[q]).bit_count() == 1
            pairs[edge] += 1
            ranks[rank41(graph)] += 1
            count37 += r37
            count38 += r38
    assert ranks == {35: 64, 36: 26224} and pairs == {0: 25921, 1: 367}
    assert (count37, count38) == (21095, 1038696)
    print('Recomputed ranks on 41 vertices', sorted(ranks.items()))
    print('Selected pairs by adjacency', sorted(pairs.items()))
    print('Recorded totals for ranks 37 and 38 on 42 vertices', count37, count38)


def check_nines(z):
    original = set()
    for filename in ['nachlauf.txt', 'rest2.txt']:
        for line in z.read('chatty_review/Stand/Teilung/' + filename).splitlines():
            index, p, e, columns, status, *_ = map(int, line.split())
            assert index not in original and status == 0 and p == 5 and e in (11, 12)
            original.add(index)
    rows = (HERE / 'nine-classes.tsv').read_text('ascii').splitlines()
    assert rows[0] == 'record\tclass'
    mapping = dict(tuple(map(int, row.split())) for row in rows[1:])
    assert len(rows)-1 == len(mapping) == 32667 and set(mapping) == original
    assert set(mapping.values()) == set(range(18730))
    assert mapping[26011] == mapping[26014] == 18182
    print('Index coverage and distinct class IDs', len(mapping), len(set(mapping.values())))


if __name__ == '__main__':
    assert sha256(ARCHIVE.read_bytes()).hexdigest() == DIGEST
    n = 1217177783118513216
    lower = -(-n // (2*97322540298984))
    upper = 2*99*comb(7, 4)*16 // 18
    assert (lower, upper) == (6254, 6160)
    print('Conditional lower and upper bounds', lower, upper)
    with zipfile.ZipFile(ARCHIVE) as archive:
        check_nines(archive)
        check_stars(archive)
    print('PASS')

