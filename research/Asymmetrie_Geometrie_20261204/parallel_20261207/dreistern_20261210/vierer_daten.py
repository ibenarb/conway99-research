from daten import HERE,OLD,input_data,read_catalog
import gzip
import struct
s,ids,cats,paths=input_data()
allsets=list(read_catalog(gzip.decompress((OLD/'katalog.dat.gz').read_bytes())))
with (HERE/'vier.bin').open('wb') as f:
    for label in [8,11]:
        a=s['private'][0].index(label)
        pattern=sum(1<<j for j,b in enumerate(ids) if sorted([a,b]) in s['l'])
        data=allsets[a]
        f.write(struct.pack('<III',label,pattern,len(data)))
        f.write(struct.pack('<'+'Q'*len(data),*data))
