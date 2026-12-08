"""Mixed frame equations, exact cardinalities and DIMACS export. Python >= 3.10."""
from itertools import combinations
from pathlib import Path
import argparse

def frame(path):
    edges = [tuple(map(int, line.split())) for line in path.read_text().splitlines()]
    vertices = set(range(243))
    S = {0, 4}
    for a, b in edges:
        if a in (0, 4):
            S.add(b)
        if b in (0, 4):
            S.add(a)
    links = {a: set() for a in vertices}
    for a, b in edges:
        if a in S or b in S:
            links[a].add(b)
            links[b].add(a)
    return sorted(S), sorted(vertices - S), links

def equations(S, O, links, selected):
    outer = set(O)
    for u in selected:
        for s in S:
            pairs = [tuple(sorted((u, v))) for v in sorted(links[s] & outer) if v != u]
            target = 2 - int(s in links[u]) - len((links[s] & set(S)) & links[u])
            yield pairs, target

def encode(S, O, links, selected, target=(8, 17), value=0):
    pairs = list(combinations(O, 2))
    index = {p: i for i, p in enumerate(pairs, 1)}
    clauses = []
    count = len(index)
    rows = list(equations(S, O, links, selected))
    # A zero sum fixes each edge in its support separately.
    zero = {p for ps, t in rows if t == 0 for p in ps}
    clauses.extend([(-index[p],) for p in sorted(zero)])
    clauses.append((index[target] if value else -index[target],))
    for ps, t in rows:
        if t == 0:
            continue
        xs = [index[p] for p in ps if p not in zero]
        if t > len(xs):
            clauses.append(())
            continue
        if t == len(xs):
            clauses.extend((x,) for x in xs)
            continue
        # The unary vector records whether the prefix count is at least j.
        # Constants in the recurrence are simplified at its boundaries.
        if len(xs) <= 6 or len(selected) <= 3:
            clauses.extend(tuple(-v for v in q) for q in combinations(xs, t + 1))
            clauses.extend(combinations(xs, len(xs) - t + 1))
            continue
        prev = []
        for x in xs:
            curr = []
            for j in range(1, min(len(prev) + 1, t + 1) + 1):
                count += 1
                y = count
                curr.append(y)
                a = prev[j - 1] if j <= len(prev) else None
                b = prev[j - 2] if j > 1 else None
                if a is not None:
                    clauses.append((-a, y))
                clauses.append((-x, -b, y) if b is not None else (-x, y))
                left = (-y, a) if a is not None else (-y,)
                clauses.append(left + (x,))
                if b is not None:
                    clauses.append(left + (b,))
            prev = curr
        clauses.extend([(prev[t-1],), (-prev[t],)])
    return pairs, count, clauses

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph', type=Path)
    parser.add_argument('cnf', type=Path)
    args = parser.parse_args()
    S, O, links = frame(args.graph)
    pairs, n, clauses = encode(S, O, links, O)
    with args.cnf.open('w', encoding='ascii', newline='\n') as f:
        f.write(f'p cnf {n} {len(clauses)}\n')
        for c in clauses:
            f.write(' '.join(map(str, (*c, 0))) + '\n')
