"""Exakte orthogonale Spiegelungen bei punktgleichem H,C in vollständigen Kontrollen."""
import json
from collections import defaultdict, Counter
from itertools import combinations
from eingaben import HERE,control


def search(name):
    matrix,h,ids,oracle=control(name)
    n=len(ids)
    full=[oracle(i) for i in range(n)]
    cols={v:sum(matrix[i][v]<<i for i in range(h)) for v in range(h,n)}
    table=defaultdict(list)
    for i,j in combinations(cols,2): table[cols[i]&cols[j],cols[i]|cols[j]].append((i,j))
    summary=Counter()
    examples={}
    for pairs in table.values():
        for left,right in combinations(pairs,2):
            assert not set(left)&set(right)
            summary['viererrelationen']+=1
            w=[0]*n
            for i in left: w[i]=1
            for i in right: w[i]=-1
            T=left+right
            dw=[sum(row[i]*w[i] for i in T) for row in full]
            c=dw[left[0]]
            if any(dw[i]!=c*w[i] for i in T): continue
            summary['hohl']+=1
            u=[a-c*b for a,b in zip(dw,w)]
            assert not any(u[:h])
            if not any(u):
                summary['identisch']+=1
                continue
            # 2D' = 2D - w uᵀ - u wᵀ, da wᵀw=4.
            changed=[(i,j,2*full[i][j]-w[i]*u[j]-u[i]*w[j])
                     for i in T for j in range(h,n) if u[j]]
            vals=Counter(t for _,_,t in changed)
            kind='binaer' if set(vals)<={0,2} else 'rational_im_intervall' if set(vals)<={0,1,2} else 'rational_ausserhalb'
            summary[kind]+=1
            if kind not in examples:
                examples[kind]=dict(plus=[ids[i] for i in left],minus=[ids[i] for i in right],eigenwert_traeger=c,
                                    doppelte_werte=dict(vals),geaenderte_paare=len(changed),
                                    zielbit_8_17_doppelt=2*full[ids.index(8)][ids.index(17)]-w[ids.index(8)]*u[ids.index(17)]-u[ids.index(8)]*w[ids.index(17)])
    return dict(summen=dict(summary),beispiele=examples)


if __name__=='__main__':
    out={name:search(name) for name in ('bvls','djematene')}
    (HERE/'spiegelungen.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
