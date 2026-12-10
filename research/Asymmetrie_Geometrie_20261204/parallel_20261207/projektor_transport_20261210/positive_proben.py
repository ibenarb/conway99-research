"""Überprüfbare positive Proben: zwei Außenkanten derselben Labelklasse werden rekonstruiert."""
import json
from itertools import combinations
from eingaben import HERE, control
from gram import from_frame
from fortpflanzung import State
from blindversuch import put


def verify_row(matrix, h, k, root, u, proof):
    n=len(matrix)
    labels=[i for i in range(h) if matrix[root][i]==1]
    addr={i:frozenset(l for l in labels if matrix[l][i]) for i in range(h,n)}
    assert len(set(addr.values()))==n-h and all(len(p)==2 for p in addr.values())
    given=set(proof)
    assert len(given)==len(proof) and u not in given and all(h<=v<n for v in given)
    assert len(given)==k-sum(matrix[u][:h])-2
    remainder={}
    for l in labels:
        quota=2-matrix[l][u]-sum(matrix[l][s]*matrix[u][s] for s in range(h))
        remainder[l]=quota-sum(l in addr[v] for v in given)
    centers=[l for l in labels if remainder[l]==2]
    leaves=[l for l in labels if remainder[l]==1]
    assert len(centers)==1 and len(leaves)==2 and sum(abs(t) for t in remainder.values())==4
    needed={frozenset((centers[0],l)) for l in leaves}
    extras={v for v,a in addr.items() if a in needed}
    assert len(extras)==2 and given.isdisjoint(extras) and u not in extras
    row=matrix[u][:h]+[int(j in given|extras) for j in range(h,n)]
    assert sum(row)==k
    return row


def verify(matrix,h,k,root,order,proofs,use_counts):
    st=State(matrix,k)
    gs=from_frame(matrix,h,k)
    idx={v:i for i,v in enumerate(order)}
    put(st,gs)
    if use_counts:
        st.propagate()
    for item in proofs:
        u=idx[item['zeile']]
        row=verify_row(matrix,h,k,root,u,[idx[v] for v in item['positive']])
        for v,val in enumerate(row):
            st.fix(u,v,val)
        for g in gs: g.drop(u,row)
        put(st,gs)
        if use_counts: st.propagate()
    assert st.missing==0
    return st.a


def produce(matrix,h,k,root,order,reveal,use_counts):
    st=State(matrix,k)
    gs=from_frame(matrix,h,k)
    put(st,gs)
    if use_counts: st.propagate()
    labels={i for i in range(h) if matrix[root][i]==1}
    addr={i:{l for l in labels if matrix[l][i]} for i in range(h,len(matrix))}
    proofs=[]
    distinct=set()
    fresh=set()
    while st.missing:
        g=gs[0]
        viable=[(i,u) for i,u in enumerate(g.ids) if sum(matrix[u][:h])==4 and g.base[i][i]>0]
        assert viable
        i,u=min(viable,key=lambda t:(st.a[t[1]].count(-1),-g.base[t[0]][t[0]],order[t[1]]))
        # Die sendende Seite kennt ihren Graphen. Der getrennte Prüfer verwendet nur die Proben.
        row=reveal(u)
        pos=[v for v in range(h,len(matrix)) if row[v]]
        pairs=[(p,q) for p,q in combinations(pos,2) if addr[p]&addr[q]]
        p,q=max(pairs,key=lambda ab:(sum(st.a[u][v]<0 for v in ab),-order[ab[0]],-order[ab[1]]))
        proof=[v for v in pos if v not in (p,q)]
        assert verify_row(matrix,h,k,root,u,proof)==row
        for v in proof:
            key=tuple(sorted((u,v)))
            distinct.add(key)
            if st.a[u][v]<0: fresh.add(key)
        for v,val in enumerate(row): st.fix(u,v,val)
        for a in gs: a.drop(u,row)
        put(st,gs)
        if use_counts: st.propagate()
        proofs.append(dict(zeile=order[u],positive=[order[v] for v in proof],offen_danach=st.missing))
    output=verify(matrix,h,k,root,order,proofs,use_counts)
    assert all(r==reveal(i) for i,r in enumerate(output))
    return dict(zeilen=len(proofs),positive_eintraege=sum(len(t['positive']) for t in proofs),
                verschiedene_positive=len(distinct),zusaetzliche_positive=len(fresh),
                alle_paare_nachgezaehlt=True,beleg=proofs)


if __name__=='__main__':
    import sys
    name=sys.argv[1]
    a,h,order,oracle=control(name)
    data=produce(a,h,22,order.index(0),order,oracle,True)
    (HERE/(name+'_positiv.json')).write_text(json.dumps(data,indent=2)+'\n')
    print(name,{k:v for k,v in data.items() if k!='beleg'})
