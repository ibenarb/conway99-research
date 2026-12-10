"""Audit, short contradiction witnesses and the entropy upper bound."""
from instanz import HERE,root,positive
from kontrolle import state
from collections import Counter
from itertools import product,permutations,combinations
import json
from math import isqrt,prod


def verify_sets(s,path):
    sets=[{j for i,j in enumerate(path) if a in s['l'][i]} for a in range(len(s['t']))]
    assert all(sum(j in x for x in sets)==2 for j in range(len(s['r'])))
    for a,c in combinations(range(len(sets)),2):
        together=sets[a]&sets[c]
        assert len(together)==int((a,c) in s['l'])
        if together:
            assert together=={path[s['l'].index((a,c))]}
    return sets


def hall(domains):
    owner={}
    for i in domains:
        seen=set();rows=set()
        def visit(p):
            rows.add(p)
            for j in sorted(domains[p]-seen):
                if j in seen:continue
                seen.add(j)
                if j not in owner or visit(owner[j]):
                    owner[j]=p;return True
            return False
        if not visit(i):
            neighborhood=set.union(*(domains[p] for p in rows))
            assert neighborhood==seen and len(rows)>len(seen)
            # Shrink the Hall set without losing the deficiency.
            for p in sorted(rows.copy()):
                if len(rows)>1 and len(rows)-1>len(set.union(*(domains[q] for q in rows-{p}))):
                    rows.remove(p)
            return sorted(rows),sorted(set.union(*(domains[p] for p in rows)))
    raise AssertionError('no Hall deficiency')


def explain(s,path):
    t=state(s,path);free=set(range(51))-set(path)
    return t,{i:{j for j in free if all(t[a][b]>0 for a,b in product(s['l'][i],s['r'][j]))}
              for i in range(len(path),51)}


def main():
    s=root()
    controls=json.loads((HERE/'kontrollen.json').read_text())
    for item in controls['leaves']:verify_sets(s,item['path'])
    for name in controls['controls']:
        model,mapping=positive(name)
        verify_sets(model,[model['right'].index(mapping[tuple(p)]) for p in model['left']])
    reports=(HERE/'stufe6.txt').read_text().splitlines()
    def example(code):
        return list(map(int,next(x for x in reports if x.startswith(f'example 6 {code} ')).split()[3:]))
    path=example(1)
    _,domains=explain(s,path)
    rows,images=hall(domains)
    result={'Hall':dict(path=path,rows=rows,images=images)}
    path=example(4);t,domains=explain(s,path);a=s['focus']
    slots=[i for i in domains if a in s['l'][i]]
    opts=[sorted(domains[i]) for i in slots]
    colors=[s['rc'][c] for c in range(2) if a in s['lc'][c]]
    possible=Counter();admissible=[]
    for targets in product(*opts):
        if len(set(targets))!=len(targets):continue
        possible['distinct_ordinary']+=1
        need=t[a].copy()
        for j in targets:
            for b in s['r'][j]:need[b]-=1
        if min(need)<0:continue
        possible['ordinary_within_margin']+=1
        if any(Counter(bs)==Counter({b:k for b,k in enumerate(need) if k}) for bs in product(*colors)):
            admissible.append(targets)
    assert not admissible
    result['star']=dict(path=path,slots=slots,options=opts,residual=t[a],color_domains=colors,counts=possible)
    lines=(HERE/'sterne.txt').read_text().splitlines()
    records=[list(map(int,l.split())) for l in lines if l[0].isdigit()]
    assert len(records)==12
    check=list(map(int,(HERE/'sternkontrolle.txt').read_text().split()))
    assert [records[a][i] for a,i in [(s['focus'],0),(s['focus'],4),(s['focus'],5)]]==check
    result['ordinary_bound']=isqrt(prod(row[5] for row in records))
    result['C_bound']=32*result['ordinary_bound']
    result['previous_bound']=json.loads((HERE.parent/'zwischen_root1_20261210'/'schranke.json').read_text())['C_bound']
    for k in range(1,7):
        line=next(l for l in reports if l.startswith(str(k)+' '))
        assert line in (HERE/f'stufe{k}.txt').read_text().splitlines()
        _,*counter,digest=map(int,line.split())
        assert sum(counter)==(1 if k==1 else prev)*(52-k)
        prev=counter[-1]
    (HERE/'bilanz.json').write_text(json.dumps(result,indent=2))
    print(result)


if __name__=='__main__':main()
