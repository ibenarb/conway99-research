"""Separate set-based prefix checker, exact layer reconstruction and graph controls."""
from itertools import product
from pathlib import Path
from collections import Counter
import json
import subprocess
import sys
from instanz import HERE,root,positive


def matches(domains):
    # Alternating paths by breadth-first search in a bipartite graph.
    owner={}
    image={}
    for i,domain in enumerate(domains):
        if loose:=domain-owner.keys():
            j=min(loose);owner[j]=i;image[i]=j
            continue
        queue=[i];parent={};seen=set()
        found=False
        for p in queue:
            for j in domains[p]-seen:
                seen.add(j);parent[j]=p
                if j not in owner:
                    while True:
                        u=parent[j];owner[j]=u
                        old=image.get(u);image[u]=j
                        if old is None:break
                        j=old
                    found=True;break
                queue.append(owner[j])
            if found:break
        if not found:return False
    return True


def state(s,path):
    t=[r.copy() for r in s['t']]
    for p,j in zip(s['l'],path):
        for a,b in product(p,s['r'][j]):t[a][b]-=1
    return t


def test(s,path,true_map=None):
    if len(set(path))!=len(path):raise ValueError('duplicate right image')
    t=state(s,path)
    if min(map(min,t))<0:return 0
    free=set(range(len(s['r'])))-set(path)
    positive=[{b for b,v in enumerate(row) if v} for row in t]
    allowed={tuple(p):{j for j in free if set(s['r'][j])<=positive[p[0]]&positive[p[1]]}
             for p in s['l'][len(path):]}
    if true_map is None:
        if not matches(list(allowed.values())):return 1
    else:
        # A supplied full injective assignment certifies the matching directly.
        assert all(true_map[p] in opts for p,opts in allowed.items())
    a=s['focus']
    touched=[opts for p,opts in allowed.items() if a in p]
    colors=[set(s['rc'][c]) for c in range(2) if a in s['lc'][c]]
    for b,v in enumerate(t[a]):
        opts=[{j for j in q if b in s['r'][j]} for q in touched]
        if v>sum(b in q for q in colors)+min(sum(bool(q) for q in opts),len(set().union(*opts))):return 2
    for c in range(2):
        if not matches([positive[i]&set(s['rc'][c]) for i in s['lc'][c]]):return 3
    if len(touched)<=5:
        # Try special endpoints first, then ordinary edges. Model has at most
        # two special rows at this left label.
        from functools import lru_cache
        groups=list(sorted(touched,key=len))
        @lru_cache(None)
        def search(k,occupied,need):
            if k==len(groups):return not any(need)
            for j in groups[k]:
                b,d=s['r'][j]
                if (occupied>>j)&1 or min(need[b],need[d])<=0:continue
                q=list(need);q[b]-=1;q[d]-=1
                if search(k+1,occupied|1<<j,tuple(q)):return True
            return False
        for ends in product(*colors):
            need=t[a].copy()
            for b in ends:need[b]-=1
            if min(need)>=0 and search(0,0,tuple(need)):return 5
        return 4
    return 5


def layers(s,path):
    t=state(s,path)
    if min(map(min,t))<0:return []
    positions=[(c,a) for c in range(2) for a in s['lc'][c]]
    results=[]
    def visit(todo,used,sel):
        if not todo:
            assert not any(map(any,t))
            results.append(frozenset(sel))
            return
        c,a=min(todo,key=lambda ca:sum(t[ca[1]][b]>0 and (ca[0],b) not in used for b in s['rc'][ca[0]]))
        for b in s['rc'][c]:
            if (c,b) in used or not t[a][b]:continue
            t[a][b]-=1
            visit(todo-{(c,a)},used|{(c,b)},sel+[(c,a,b)])
            t[a][b]+=1
    visit(set(positions),set(),[])
    return results


def validate_graph(s,mapping):
    path=[s['right'].index(tuple(mapping[tuple(p)])) for p in s['left']]
    truth=dict(zip(map(tuple,s['l']),path))
    for k in range(len(path)+1):
        assert test(s,path[:k],truth)==5
    results=layers(s,path)
    private=s['private']
    common=sorted(set(x for p in mapping for x in p)-set(private[0]))
    witness=frozenset((common.index(next(i for i in p if i in common)),
                       private[0].index(next(i for i in p if i not in common)),
                       private[1].index(next(i for i in q if i not in common)))
                      for p,q in mapping.items() if set(p)&set(common))
    assert witness in results
    return path,len(results)


def main():
    s=root()
    data=json.loads((HERE.parent/'zwischen_root1_20261210'/'schichten.json').read_text())
    left=json.loads((HERE.parent/'projektor_transport_20261210'/'root1_3101.json').read_text())['paare']
    allpaths={}
    seen=set()
    for item in data:
        for encoded in item['solutions']:
            mapping={tuple(sorted(p)):tuple(i for i in range(28) if r>>i&1) for (p,_),r in zip(left,encoded)}
            key=tuple(sorted(mapping.items()))
            assert key not in seen;seen.add(key)
            path,count=validate_graph(s,mapping)
            allpaths[tuple(path)]=count
    assert sum(allpaths.values())==len(seen)==28
    report={'leaves':[dict(path=list(p),layers=c) for p,c in allpaths.items()],'controls':{}}
    for name in ['bvls','djematene']:
        path,count=validate_graph(*positive(name))
        report['controls'][name]=dict(prefixes=len(path)+1,layers=count)
        print(name,len(path)+1,count,flush=True)
    (HERE/'kontrollen.json').write_text(json.dumps(report,indent=2))
    counts=Counter();digest=0
    for i in range(51):
        if test(s,[i])!=5:continue
        for j in set(range(51))-{i}:
            code=test(s,[i,j]);counts[code]+=1
            if code==5:digest=(digest+53*(i+1)+j+1)%1000000007
    expected=list(map(int,next(line for line in (HERE/'stufe2.txt').read_text().splitlines() if line.startswith('2 ')).split()))
    assert [counts[i] for i in range(6)]+[digest]==expected[1:]
    print('depth 2',counts,digest,flush=True)
    for file in sorted(HERE.glob('*.txt')):
        if file.name.startswith(('stufe','teil')):
            for line in file.read_text().splitlines():
                if line.startswith('example'):
                    _,d,c,*p=line.split();assert test(s,list(map(int,p)))==int(c),(file,line)
    print('all supplied example paths verified')


if __name__=='__main__':main()
