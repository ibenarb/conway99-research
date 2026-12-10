"""Audit the twelve saved catalogs and the five completed positive paths."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
from instanz import HERE,root
from auswertung import verify_sets


def read_catalog(data):
    pos=0
    def varint():
        nonlocal pos
        result=shift=0
        while True:
            byte=data[pos];pos+=1
            result|=(byte&127)<<shift
            if byte<128:return result
            shift+=7
    for _ in range(12):
        n=varint();prev=0;values=[]
        for i in range(n):
            new=prev+varint();assert new>prev and new<1<<51
            values.append(new);prev=new
        yield values
    assert pos==len(data)


def main():
    s=root()
    stats=[list(map(int,l.split())) for l in (HERE/'sterne.txt').read_text().splitlines() if l[0].isdigit()]
    paths=[v['path'] for v in json.loads((HERE/'kontrollen.json').read_text())['leaves']]
    required=[verify_sets(s,path) for path in paths]
    raw=gzip.decompress((HERE/'katalog.dat.gz').read_bytes())
    for a,masks in enumerate(read_catalog(raw)):
        assert len(masks)==stats[a][4]
        assert all(m.bit_count()==stats[a][1] for m in masks)
        for sets in required:assert sum(1<<j for j in sets[a]) in masks
    repeat=lambda path:[l for l in path.read_text().splitlines() if not l.startswith(('cost ','seconds '))]
    assert repeat(HERE/'stufe6.txt')==repeat(HERE/'wiederholung6.txt')
    z=list(map(int,(HERE/'zweilabel.txt').read_text().splitlines()[5].split()))
    row=list(map(int,next(l for l in repeat(HERE/'stufe6.txt') if l.startswith('6 ')).split()))
    assert z[1]==row[6] and z[2:7]==[0,*row[2:6]]
    print('Katalog geprueft. SHA256 (unkomprimiert)',sha256(raw).hexdigest())


if __name__=='__main__':main()
