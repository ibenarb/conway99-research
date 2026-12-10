from pathlib import Path
import json
from itertools import product
here=Path(__file__).resolve().parent
s=json.loads((here.parent/'root1_suchtiefe_20261210'/'instanz.json').read_text())
C=json.loads((here.parent/'root1_variable_zeile_20261210'/'erste.json').read_text())['C']
left,right=s['private']; common={2,4}
assert len({tuple(sorted(q)) for p,q in C})==len(C)==71
with (here/'domains.in').open('w') as f:
    for p,_ in C:
        row=[int(set(p)&common==set(q)&common and all(s['t'][left.index(a)][right.index(b)]>0 for a,b in product(set(p)-common,set(q)-common))) for _,q in C]
        print(*row,file=f)
    for _,q in C:print(*q,file=f)
