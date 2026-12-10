"""Exact enumeration with unrestricted shared-address permutations."""
from analyse import *
SHARED = bits([2,4])


def decode(left,right,ordinary,rest):
    # Decompose the bipartite residual multigraph into two prescribed
    # partial matchings. Branch once per unpinned alternating cycle.
    special = [i for i in range(71) if left[i] & SHARED]
    targets = {(r & SHARED,(r & ~SHARED).bit_length()-1):r for r in right if r & SHARED}
    edges = Counter(rest)
    result = ordinary.copy()

    def assign(todo, used):
        if not todo:
            assert not any(edges.values())
            yield tuple(result)
            return
        best = None
        for i in todo:
            a = (left[i] & ~SHARED).bit_length()-1
            color = left[i] & SHARED
            options = [(b,r) for (c,b),r in targets.items()
                       if c==color and r not in used and edges[a,b]>0]
            if not options:
                return
            if best is None or len(options)<len(best[2]):
                best = (i,a,options)
        i,a,options = best
        for b,r in options:
            result[i]=r
            edges[a,b]-=1
            yield from assign(todo-{i},used|{r})
            edges[a,b]+=1
    yield from assign(set(special),set())


def enumerate_seed(seed):
    left,right=load(seed)
    ordinary=[i for i,l in enumerate(left) if not l & SHARED]
    la=sorted(set(a for l in left for a in entries(l & ~SHARED)))
    rb=sorted(set(b for r in right for b in entries(r & ~SHARED)))
    labels=list(product(la,rb))
    idx={ab:1<<(5*k) for k,ab in enumerate(labels)}
    high=16*sum(idx.values())
    def code(l,r):
        return sum(idx[a,b] for a in entries(l & ~SHARED) for b in entries(r & ~SHARED))
    baseline=high+sum(code(left[i],right[i]) for i in range(71) if i not in ordinary)
    delta={(i,j):code(left[i],right[i])-code(left[i],right[j]) for i in ordinary for j in ordinary}
    stats=defaultdict(Counter)
    witnesses=[]
    for size in [0,2,3,4]:
        rules=[p for p in permutations(range(size)) if all(i!=j for i,j in enumerate(p))]
        rec=stats[size]
        for group in combinations(ordinary,size):
            for rule in rules:
                value=baseline
                for a,b in enumerate(rule):
                    value+=delta[group[a],group[b]]
                rec['ord']+=1
                if value & high != high:
                    continue
                rec['nonnegative']+=1
                rem={ab:((value>>(5*k))&31)-16 for k,ab in enumerate(labels)}
                assert min(rem.values())>=0 and max(rem.values())<=2
                move=right.copy()
                for a,b in enumerate(rule):
                    move[group[a]]=right[group[b]]
                solutions=list(decode(left,right,move,rem))
                rec['extendible']+=bool(solutions)
                rec['C']+=len(solutions)
                for sol in solutions:
                    witnesses.append(sol)
        print(seed,size,dict(rec),flush=True)
    assert len(set(witnesses))==len(witnesses)
    return dict(seed=seed,stats=stats,solutions=witnesses)


if __name__=='__main__':
    result=[enumerate_seed(seed) for seed in [3101,3102]]
    (HERE/'schichten.json').write_text(json.dumps(result,separators=(',',':'))+'\n')

