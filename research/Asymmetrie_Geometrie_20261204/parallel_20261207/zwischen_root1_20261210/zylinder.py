"""Residual private-pair margins and enumeration of a variable subspace."""
from analyse import *
import random


class Cylinder:
    def __init__(self, left, right, free):
        self.free = sorted(free)
        self.left = left
        self.right = right
        self.fixed = [i for i in range(len(left)) if i not in free]
        shared = bits([2,4])
        self.keys = {}
        self.initial = Counter()
        for i in self.free:
            for j in self.free:
                if left[i] & shared != right[j] & shared:
                    continue
                self.keys[i,j] = tuple(28*a+b for a in entries(left[i]&~shared)
                                      for b in entries(right[j]&~shared))
            self.initial.update(self.keys[i,i])
        self.options = {i:[j for j in self.free if (i,j) in self.keys
                           and all(self.initial[k] for k in self.keys[i,j])] for i in self.free}

    def pool(self):
        return [self.left[i] | self.right[i] for i in self.fixed] + [
            self.left[i] | self.right[j] for i in self.free for j in self.options[i]]

    def count(self):
        need = self.initial.copy()
        nodes = 0
        def search(todo, used):
            nonlocal nodes
            nodes += 1
            if not todo:
                assert not any(need.values())
                return 1
            best = None
            for i in todo:
                options = [j for j in self.options[i] if j not in used
                           and all(need[k] for k in self.keys[i,j])]
                if not options:
                    return 0
                if best is None or len(options)<len(best[1]):
                    best = i,options
            i,options = best
            total = 0
            for j in options:
                keys = self.keys[i,j]
                need.subtract(keys)
                total += search(todo-{i}, used|{j})
                need.update(keys)
            return total
        return search(set(self.free),set()),nodes


def raw(left,free):
    return prod(factorial(n) for n in Counter(left[i]&bits([2,4]) for i in free).values())


def explore(seed):
    left,right,frame,groups,trades,empty = start(seed)
    trade_vertices = set(j for trade in trades for pair in trade for j in pair)
    rng = random.Random(seed)
    candidates = []
    for trial in range(3):
        order = list(set(range(71))-trade_vertices)
        rng.shuffle(order)
        v = next(i for i in empty if i not in trade_vertices and i in order[20:] and not row_possible(frame,left[i]|right[i],Cylinder(left,right,trade_vertices).pool()))
        free = set(trade_vertices)
        for i in order:
            if i==v:
                continue
            trialset = free | {i}
            cylinder = Cylinder(left,right,trialset)
            if not row_possible(frame,left[v]|right[v],cylinder.pool()):
                free = trialset
            if len(free)>=44:
                break
        c = Cylinder(left,right,free)
        assert not row_possible(frame,left[v]|right[v],c.pool())
        count,nodes=c.count()
        candidates.append(dict(seed=seed,target=v+28,free=sorted(free),raw=raw(left,free),valid=count,nodes=nodes))
        print(candidates[-1],flush=True)
    return candidates


if __name__=='__main__':
    results = [r for seed in [3101,3102] for r in explore(seed)]
    (HERE/'zylinder.json').write_text(json.dumps(results,indent=2)+'\n')

