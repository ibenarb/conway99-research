from collections import Counter
import gzip
import json
from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'dreistern_20261210'))
from daten import input_data
s, ids, cats, _ = input_data()
positions = [i for i, p in enumerate(s['l']) if set(p) & set(ids)]
report = {}

def margin(assignment):
    rem = [r.copy() for r in s['t']]
    for i, h in assignment.items():
        for a,b in product(s['l'][i], s['r'][h]):
            rem[a][b] -= 1
    return rem

def check_special(edges):
    # Split the integral degree-two bipartite multigraph into two matchings.
    # A two-edge parallel component is valid and receives different colours.
    left = {a: [] for a in range(2, 12)}
    right = {b: [] for b in range(2, 12)}
    for j, (a,b) in enumerate(edges):
        left[a].append(j)
        right[b].append(j)
    assert all(len(v) == 2 for v in [*left.values(), *right.values()])
    colors = {}
    for j in range(len(edges)):
        if j in colors:
            continue
        colors[j] = 0
        stack = [j]
        while stack:
            e = stack.pop()
            a,b = edges[e]
            for incident in [left[a], right[b]]:
                other = next(k for k in incident if k != e)
                c = 1 - colors[e]
                if other not in colors:
                    colors[other] = c
                    stack.append(other)
                assert colors[other] == c
    for c in range(2):
        pairs = [p for j,p in enumerate(edges) if colors[j] == c]
        assert sorted(a for a,b in pairs) == sorted(s['lc'][c])
        assert sorted(b for a,b in pairs) == sorted(s['rc'][c])

control = json.loads((here.parent/'dreistern_20261210'/'restmargen.json').read_text())
for name in ['bad','good']:
    assignment = {int(i): h for i,h in control[name].items()}
    assert len(set(assignment.values())) == len(assignment) == 22
    assert [sum(1<<h for i,h in assignment.items() if a in s['l'][i]) for a in ids] == [cat[k] for cat,k in zip(cats,control['triple'])]
    assert (min(map(min,margin(assignment))) < 0) == (name == 'bad')
for a,b in [(0,1900),(1,1909)]:
    A,B = cats[0][a],cats[1][b]
    expected = [k for k,Z in enumerate(cats[2]) if (A&Z).bit_count() == (B&Z).bit_count() == 1]
    result = {}
    statuses = {}
    for stage in range(2):
        counts, conflicts = Counter(), Counter()
        p = here/f'out{a}.{stage}'
        payload = p.read_bytes() if p.exists() else gzip.decompress((here/(p.name+'.gz')).read_bytes())
        records = payload.decode().splitlines()
        assert len(records) == len(expected)
        for k,line in zip(expected,records):
            idx, status, nodes, *data = line.split()
            assert int(idx) == k
            counts[status] += 1
            if stage == 0:
                statuses[k] = status
            stars = [A,B,cats[2][k]]
            if status == 'Q':
                # Independent aggregate proof from fixed image degrees alone.
                assert stage == 1 and statuses[k] == 'Y'
                needs = [sum(s['t'][i][j] - sum(j in pair for h,pair in enumerate(s['r']) if mask>>h&1)
                             for i,mask in zip(ids,stars)) for j in range(12)]
                fail = tuple(s['private'][1][j] for j,v in enumerate(needs) if v > sum(j in c for c in s['rc']))
                assert fail
                conflicts[str(fail)] += 1
                continue
            assert status == 'Y'
            data = list(map(int,data))
            assert len(data) == 22+20*stage
            chosen = dict(zip(positions,data[:22]))
            assert len(set(chosen.values())) == 22 and all(0<=h<51 for h in chosen.values())
            assert [sum(1<<h for i,h in chosen.items() if t in s['l'][i]) for t in ids] == stars
            rem = margin(chosen)
            if stage:
                edges = [divmod(x,12) for x in data[22:]]
                check_special(edges)
                for i,j in edges:
                    rem[i][j] -= 1
                assert all(not any(rem[t]) for t in ids)
            assert min(map(min,rem)) >= 0
        result[stage] = dict(counts=dict(counts),overloads=dict(conflicts))
    report[str((a,b))] = result
print(json.dumps(report,indent=2))
(here/'bilanz.json').write_text(json.dumps(report,indent=2)+'\n')
