from common import *
from collections import Counter
import time

def main():
    report={}
    for a,b in [(0,1900),(1,1909)]:
        keymap={}
        for cols,sig,k,path in json.loads((here/f'klassen{a}.json').read_text()):
            assert len(path)==51
            keymap[tuple(cols),tuple(sig)]=path
        unique=set()
        hist=Counter()
        started=time.perf_counter()
        for k in cases(a):
            R=groups(a,b,k)
            fixed=needs(R)
            sat=tuple(j for j in range(2,12) if sum(row[j] for row in fixed)==2)
            hist[str(sat)]+=1
            for cols in [(j,) for j in sat]+[sat,(0,1)+sat]:
                patterns=[sum(1<<j for j,c in enumerate(cols) if c in p) for p in right]
                buckets=Counter(zip(R,patterns))
                sig=tuple(buckets[g,p] for g in range(8) for p in sorted(set(patterns)))
                key=cols,sig
                path=keymap[key]
                if key in unique:continue
                unique.add(key)
                assert Counter(zip(L,path))==buckets
                for j,col in enumerate(cols):
                    for u in range(12):
                        used=sum(u in p and mask>>j&1 for p,mask in zip(left,path))
                        special=fixed[ids.index(u)][col] if u in ids else 0
                        assert used+special==t[u][col]
        assert unique==set(keymap)
        report[str(a)]={'classes':len(unique),'triples':sum(hist.values()),'hist':dict(hist),'verify_seconds':round(time.perf_counter()-started,2)}
        print(a,report[str(a)],flush=True)
    (here/'bilanz.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
