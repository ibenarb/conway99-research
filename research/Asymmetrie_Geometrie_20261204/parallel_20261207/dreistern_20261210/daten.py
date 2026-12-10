from pathlib import Path
from hashlib import sha256
from struct import pack
import json
import gzip
import sys

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'root1_suchtiefe_20261210'
sys.path.insert(0,str(OLD))
from katalogpruefung import read_catalog

def input_data():
    raw=gzip.decompress((OLD/'katalog.dat.gz').read_bytes())
    assert sha256(raw).hexdigest()=='f55d3b0a82a264751ebce840ae89e8c875b59c05f9f73494897bce5af197a758'
    sets=list(read_catalog(raw))
    s=json.loads((OLD/'instanz.json').read_text())
    ids=[s['private'][0].index(a) for a in (6,7,9)]
    catalogs=[sets[i] for i in ids]
    known=[]
    for leaf in json.loads((OLD/'kontrollen.json').read_text())['leaves']:
        masks=[sum(1<<j for p,j in zip(s['l'],leaf['path']) if a in p) for a in ids]
        known.append([c.index(m) for c,m in zip(catalogs,masks)])
    return s,ids,catalogs,known

if __name__=='__main__':
    s,ids,cats,paths=input_data()
    for a,catalog in zip(ids,cats):
        rows=[p for p in s['l'] if a in p]
        assert len(rows)==8
        forbidden=[sum(1<<i for i,p in enumerate(rows) if any(s['t'][v][b]==0 for v in p for b in q)) for q in s['r']]
        assert all(mask.bit_count()<=2 or all(not (S>>j&1) for S in catalog) for j,mask in enumerate(forbidden))
        violations=[sum(1<<j for j,mask in enumerate(forbidden) if mask>>i&1) for i in range(8)]
        for S in catalog:
            assert all((S&f).bit_count()<=2 for f in violations)
        print(a,len(catalog),'boards verified')
    for i,j,k in paths:
        A,B,C=[c[x] for c,x in zip(cats,[i,j,k])]
        assert not A&B and (A&C).bit_count()==1 and (B&C).bit_count()==1
    with (HERE/'daten.bin').open('wb') as f:
        for c in cats:
            f.write(pack('<I',len(c)))
            f.write(pack('<'+'Q'*len(c),*c))
    selected=sorted(set(range(32))|{len(cats[0])*i//16 for i in range(16)}|{p[0] for p in paths}|{len(cats[0])-1})
    (HERE/'auswahl.txt').write_text(' '.join(map(str,selected))+'\n')
    print('Kontrolltripel',paths,'S6-Indexzahl',len(selected))
