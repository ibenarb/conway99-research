from itertools import combinations
from collections import Counter
from pathlib import Path
import json
import sys
def verify(path):
    neighbors={}
    for line in path.read_text().splitlines():
        p,q=map(int,line.split())
        neighbors.setdefault(p,set()).add(q)
        neighbors.setdefault(q,set()).add(p)
    root=0
    labels=neighbors[root]
    partner={i:next(iter(neighbors[i]&labels)) for i in labels}
    assert all((neighbors[i]&labels)=={partner[i]} and partner[partner[i]]==i for i in labels)
    outer=set(neighbors)-labels-{root}
    stars={i:outer&neighbors[i] for i in labels}
    checked=0
    histogram=Counter()
    for a in labels:
        axis={a,partner[a]}
        star=stars[a]
        outside=outer-stars[a]-stars[partner[a]]
        edge={w:frozenset(neighbors[w]&star) for w in outside}
        assert set(edge.values())=={frozenset((p,q)) for p,q in combinations(star,2) if q not in neighbors[p]}
        assert len(edge)==len(set(edge.values()))
        slices={}
        for b in labels-axis:
            es={edge[w] for w in outside&stars[b]}
            assert len(es)==len(star)-2
            adj={p:set() for p in star}
            for p,q in es: adj[p].add(q);adj[q].add(p)
            assert max(map(len,adj.values()))<=2
            todo=set(star)
            paths=cycles=0
            while todo:
                component=set()
                queue=[next(iter(todo))]
                while queue:
                    p=queue.pop()
                    if p in component: continue
                    component.add(p)
                    queue.extend(adj[p])
                todo-=component
                if all(len(adj[p])==2 for p in component): cycles+=1
                else: paths+=1
            assert paths==2
            histogram[cycles]+=1
            slices[b]=es
            checked+=1
        for b,c in combinations(slices,2):
            assert len(slices[b]&slices[c])==int(partner[b]!=c)
        assert all(sum(e in es for es in slices.values())==2 for e in edge.values())
    return dict(graph=path.name,root=root,slices=checked,cycles=dict(histogram))
if __name__=='__main__':
    for filename in sys.argv[1:]: print(json.dumps(verify(Path(filename))))
