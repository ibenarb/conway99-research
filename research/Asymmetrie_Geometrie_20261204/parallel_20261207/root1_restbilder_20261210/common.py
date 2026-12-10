from pathlib import Path
import gzip
import json
import sys
from itertools import product

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'dreistern_20261210'))
from daten import input_data
s, ids, cats, known = input_data()
left,right,t = (s[k] for k in ['l','r','t'])
L = [sum(1<<j for j,a in enumerate(ids) if a in p) for p in left]
def cases(a):
    rows = gzip.decompress((here.parent/'root1_restquoten_20261210'/f'out{a}.1.gz').read_bytes()).decode().splitlines()
    return [int(line.split()[0]) for line in rows if line.split()[1]=='Y']
def groups(a,b,k):
    masks = [cat[i] for cat,i in zip(cats,[a,b,k])]
    return [sum(1<<j for j,m in enumerate(masks) if m>>h&1) for h in range(51)]
def needs(R):
    return [[t[a][b]-sum((g>>j)&1 for g,p in zip(R,right) if b in p) for b in range(12)] for j,a in enumerate(ids)]
