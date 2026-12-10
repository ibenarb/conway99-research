"""Independently verify the margin census, all surviving C and both positive controls."""
from analyse import *
from zylinder import Cylinder,raw


def marge_test(left,right):
    # Plain tuple sets instead of packed arithmetic. Reserve all unchanged
    # ordinary contributions; each changed position consumes four cells.
    ordinary=[i for i in range(len(left)) if not left[i]&right[i]]
    private=lambda m: tuple(entries(m & ~bits([2,4])))
    cells={(i,j):tuple((a,b) for a in private(left[i]) for b in private(right[j]))
           for i in ordinary for j in ordinary}
    baseline=Counter((a,b) for l,r in zip(left,right) if l&r
                     for a in private(l) for b in private(r))
    positive=set(baseline)
    valid = []
    for size in (0,2,3,4):
        for support in combinations(ordinary,size):
            available=positive.union(*(cells[i,i] for i in support))
            candidates={i:[j for j in support if i!=j and all(c in available for c in cells[i,j])] for i in support}
            if any(not opts for opts in candidates.values()):
                continue
            for images in product(*candidates.values()):
                if len(set(images))<size:
                    continue
                residual=baseline.copy()
                for i,j in zip(support,images):
                    residual.update(cells[i,i])
                    residual.subtract(cells[i,j])
                if min(residual.values())<0:
                    continue
                # Independently enumerate the special positions via fixed right
                # images and the margins, with no cycle-decoding code.
                moved=right.copy()
                for i,j in zip(support,images):
                    moved[i]=right[j]
                todo=sorted(set(range(71))-set(ordinary))
                def visit(open_rows, remaining):
                    if not open_rows:
                        assert not any(residual.values())
                        valid.append(tuple(moved))
                        return
                    best=None
                    for i in open_rows:
                        a,=private(left[i])
                        opt=[(j,private(right[j])[0]) for j in remaining
                             if left[i]&right[j]&bits([2,4]) and residual[a,private(right[j])[0]]]
                        if not opt:
                            return
                        if best is None or len(opt)<len(best[2]):
                            best=i,a,opt
                    i,a,opt=best
                    for j,b in opt:
                        residual[a,b]-=1
                        moved[i]=right[j]
                        visit(open_rows-{i},remaining-{j})
                        residual[a,b]+=1
                visit(set(todo),set(todo))
    return set(valid)


def verify():
    spectra=json.loads((HERE/'schichten.json').read_text())
    certificates=json.loads((HERE/'zylinder.json').read_text())
    summary={}
    union=set()
    balls=[]
    for item in spectra:
        seed=item['seed']
        left,right=load(seed)
        groups,deltas,trades=switches(left,right)
        ball={tuple(right)} | {tuple(changes(right,[s])) for entries_ in deltas.values() for s in entries_}
        balls.append(ball)
        assert len(ball)==1366
        expected={tuple(r) for r in item['solutions']}
        assert marge_test(left,right)==expected
        assert ball & expected=={tuple(right)}
        assert union.isdisjoint(expected)
        union.update(expected)
        frame=None
        counts=[]
        for r in sorted(expected):
            m=matrix(left,r)
            frame=[bits(j for j in range(28) if m[i][j]) for i in range(28)]
            empty=[x['v'] for x in domains(m,28) if not x['anzahl']]
            assert empty
            counts.append(len(empty))
        common=[i for i in range(71) if len({r[i] for r in expected})==1]
        pool={a|b for r in expected for a,b in zip(left,r)}
        bad=[i+28 for i in common if not row_possible(frame,left[i]|right[i],pool)]
        assert bad
        sections=[]
        for cert in certificates:
            if cert['seed']!=seed:
                continue
            free=set(cert['free'])
            v=cert['target']-28
            c=Cylinder(left,right,free)
            assert v not in free and not row_possible(frame,left[v]|right[v],c.pool())
            assert c.count()[0]==cert['valid'] and raw(left,free)==cert['raw']
            in_band=sum(all(r[i]==right[i] for i in c.fixed) for r in expected)
            assert in_band==cert['valid']
            sections.append(in_band)
        summary[seed]=dict(count=len(expected),empty_range=[min(counts),max(counts)],
                           common_bad_rows=bad,pool=len(pool),cylinder_counts=sections)
        print(seed,summary[seed],flush=True)
    assert balls[0].isdisjoint(balls[1])
    sample=[]
    for name in ['bvls','djematene']:
        m,h,order,oracle=control(name)
        f=[bits(j for j in range(h) if m[i][j]) for i in range(h)]
        for v in range(h,len(m)):
            target=bits(i for i in range(h) if m[i][v])
            actual=[bits(i for i in range(h) if m[i][j]) for j in range(h,len(m)) if oracle(v)[j]]
            assert row_possible(f,target,actual)
        sample.append([name,len(m)-h])
        print(sample[-1],flush=True)
    summary.update(positive=sample,ball_overlap=0)
    (HERE/'pruefung.json').write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    verify()
