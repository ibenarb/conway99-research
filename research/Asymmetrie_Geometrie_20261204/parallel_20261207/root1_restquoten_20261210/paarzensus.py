from collections import Counter
from pathlib import Path
import sys
import json
from itertools import chain

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'dreistern_20261210'))
from daten import input_data
s, ids, cats, _ = input_data()
A,B,_ = cats
size = (len(B)+7)//8
def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit
def signature(i,mask):
    need = s['t'][ids[i]].copy()
    for h in indices(mask):
        for j in s['r'][h]:
            need[j] -= 1
    assert min(need)>=0 and sum(need)==2
    return tuple(chain.from_iterable([j]*n for j,n in enumerate(need)))
def conflict(a,b):
    return max(Counter(a+b).values())>2
by_image = [bytearray(size) for _ in range(51)]
by_sig = {}
for k,mask in enumerate(B):
    sig = signature(1,mask)
    if sig not in by_sig: by_sig[sig]=bytearray(size)
    for bits in [by_sig[sig],*(by_image[h] for h in indices(mask))]:
        bits[k//8] |= 1<<(k%8)
by_image = [int.from_bytes(bits,'little') for bits in by_image]
by_sig = {s:int.from_bytes(bits,'little') for s,bits in by_sig.items()}
bad = {}
full = (1<<len(B))-1
total = closed = 0
example = None
for i,mask in enumerate(A):
    sig = signature(0,mask)
    if sig not in bad:
        bad[sig]=sum(bits for other,bits in by_sig.items() if conflict(sig,other))
    used=0
    for h in indices(mask):
        used |= by_image[h]
    valid = full ^ used
    hits = bad[sig] & valid
    count = hits.bit_count()
    if i<4:
        direct=sum(not (mask & m) and conflict(sig,signature(1,m)) for m in B)
        assert direct==count
    if count and example is None:
        j=next(indices(hits))
        example=[i,j,[s['private'][1][v] for v in sig],[s['private'][1][v] for v in signature(1,B[j])]]
    total+=valid.bit_count()
    closed+=count
assert total==3373532734
result=dict(total=total,closed=closed,remaining=total-closed,example=example)
print(result)
(here/'paarbilanz.json').write_text(json.dumps(result,indent=2)+'\n')
