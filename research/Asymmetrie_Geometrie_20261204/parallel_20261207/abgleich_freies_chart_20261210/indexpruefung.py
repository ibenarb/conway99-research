"""Prüft Adas ersten offenen Index direkt in zwei beschrifteten ROOT1-Teilzeugen."""
from pathlib import Path
from itertools import combinations, permutations
from tempfile import TemporaryDirectory
import subprocess
import sys
import json

here = Path(__file__).resolve().parent
old = here.parent / 'root1_variable_zeile_20261210'
sys.path.insert(0, str(old))
from audit import check_witness

def test(M, exe, folder):
    p = folder / 'matrix'
    p.write_text('\n'.join(' '.join(map(str,row)) for row in M))
    subprocess.run([exe,p],check=True,capture_output=True)
    mask = (folder/'matrix.bits').read_bytes()
    N = [{j for j,x in enumerate(row) if x==1} for row in M]
    axes = [(i,j) for i,j in combinations(sorted(N[0]),2) if j in N[i]]
    labels = [(a,b) for a,b in combinations(range(14),2) if a//2!=b//2]
    vertex = {tuple(sorted(N[0]&N[v])):v for v in range(1,99) if v not in N[0]}
    positive = [(14,0),(14,25),(2,0),(2,12),(43,42),(14,13),(14,34)]
    negative = list(combinations([19,21,23,37,41,43,53,55],2))+[(2,14)]
    for j,L in enumerate(labels):
        if 2 in L:
            negative.extend((w,j) for w,yes in [(2,(0,12)),(14,(0,25))] if j not in yes)
        if 3 in L:
            if j not in (13,34):negative.append((14,j))
            if j not in (42,43):negative.append((43,j))
            if j not in (42,43):negative.append((42,j))
            if j in (13,34):negative.append((2,j))
    survivors = []
    for h,order in enumerate(permutations(axes)):
        for f in range(128):
            idx=128*h+f
            if not (mask[idx//8]>>(idx%8))&1:continue
            perm=[x for j,axis in enumerate(order) for x in (axis[::-1] if f>>j&1 else axis)]
            ids=[vertex[tuple(sorted((perm[a],perm[b])))] for a,b in labels]
            if any(M[ids[i]][ids[j]]==1 for i,j in negative):continue
            if any(M[ids[i]][ids[j]]==0 for i,j in positive):continue
            known=[r.copy() for r in N]
            for i,j in positive:
                u,v=ids[i],ids[j];known[u].add(v);known[v].add(u)
            if any(len(r)>14 for r in known):continue
            if any(len(known[i]&known[j])>2-int(j in known[i]) for i,j in combinations(range(99),2)):continue
            survivors.append(idx)
    return dict(base=sum(v.bit_count() for v in mask),survivors=survivors)
with TemporaryDirectory() as temp:
    folder=Path(temp);exe=folder/'mapping'
    subprocess.run(['g++','-O3','-std=c++17',old/'bruecke.cpp','-o',exe],check=True)
    result={}
    for name,rows in [('erste',[29]),('zweite',[29,31])]:
        matrix=check_witness(json.loads((old/(name+'.json')).read_text()),rows)
        result[name]=test(matrix,exe,folder)
        print(name,result[name]['base'],len(result[name]['survivors']),flush=True)
    assert not set(result['erste']['survivors']) & set(result['zweite']['survivors'])
    (here/'index_42_13_34.json').write_text(json.dumps(result)+'\n')
