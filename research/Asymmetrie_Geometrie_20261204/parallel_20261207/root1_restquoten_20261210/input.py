from pathlib import Path
import sys
import json
from itertools import product

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'dreistern_20261210'))
from daten import input_data

s, ids, cats, _ = input_data()
assert s['lc'] == s['rc'] == [list(range(2, 12))] * 2
pairs = [(0, 1900)]
a = 1
b = next(j for j, mask in enumerate(cats[1]) if not cats[0][a] & mask)
pairs.append((a, b))
print('pairs', pairs)
for a, b in pairs:
    A, B = cats[0][a], cats[1][b]
    assert not A & B
    triples = [(k, z) for k, z in enumerate(cats[2]) if (z & A).bit_count() == (z & B).bit_count() == 1]
    if a == 0:
        assert len(triples) == 26336 and triples[0][0] == 138
    pos = [i for i, p in enumerate(s['l']) if set(p) & set(ids)]
    with (here / f'input{a}.txt').open('w') as f:
        def line(*v):
            print(*v, file=f)
        line(*ids)
        for row in s['t']: line(*row)
        for p in s['r']: line(*p)
        line(len(pos))
        for i in pos: line(i, *s['l'][i])
        line(A, B, len(triples))
        for k, z in triples: line(k, z)
    print(a,b,len(triples),ids)
    for m,i in zip((A,B,triples[0][1]),ids):
        r=s['t'][i].copy()
        for h,q in enumerate(s['r']):
            if m>>h&1:
                for v in q:r[v]-=1
        print(i,r)
from struct import pack
with (here / 'catalog.bin').open('wb') as stream:
    for cat in cats[:2]:
        stream.write(pack('<I', len(cat)))
        stream.write(pack('<'+'Q'*len(cat), *cat))
