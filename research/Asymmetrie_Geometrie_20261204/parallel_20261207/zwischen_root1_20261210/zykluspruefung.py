"""Cross-check the alternating-component count against every surviving ordinary assignment."""
from analyse import *


def count_layers(left,right,shared):
    mult=Counter()
    colors=defaultdict(set)
    for l,r in zip(left,right):
        color=l&shared
        if not color:
            continue
        assert color==r&shared and color.bit_count()==1
        a,=entries(l&~shared)
        b,=entries(r&~shared)
        mult[a,b]+=1
        colors[0,a].add(color)
        colors[1,b].add(color)
    neigh=defaultdict(set)
    for a,b in mult:
        neigh[0,a].add((1,b))
        neigh[1,b].add((0,a))
    seen=set()
    cycles=0
    for v in neigh:
        if v in seen:
            continue
        component=set()
        todo=[v]
        while todo:
            u=todo.pop()
            if u not in component:
                component.add(u)
                todo.extend(neigh[u])
        seen.update(component)
        if all(len(neigh[u])==2 for u in component):
            cycles+=1
    return 2**cycles


if __name__=='__main__':
    items=json.loads((HERE/'schichten.json').read_text())
    for item in items:
        left,_=load(item['seed'])
        groups=defaultdict(list)
        for right in item['solutions']:
            groups[tuple(r for l,r in zip(left,right) if not l&r)].append(right)
        for rs in groups.values():
            assert len(rs)==count_layers(left,rs[0],bits([2,4]))
        print(item['seed'],[len(rs) for rs in groups.values()])
