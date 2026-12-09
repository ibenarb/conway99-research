"""Erzeugt die 97 Typen und kontrolliert ihre Anzahl unabhaengig nach Burnside."""
import csv
import sys
from itertools import combinations, permutations
from math import comb, factorial
from pathlib import Path


def fixed_subsets(mapping):
    free = set(range(21))
    poly = [1] + [0]*8
    while free:
        e = min(free)
        length = 0
        while e in free:
            free.remove(e)
            length += 1
            e = mapping[e]
        for i in range(8,length-1,-1):
            poly[i] += poly[i-length]
    return poly[8]


def main(output):
    edges = list(combinations(range(7),2))
    index = {e:i for i,e in enumerate(edges)}
    images = [tuple(index[tuple(sorted((p[i],p[j])))] for i,j in edges)
              for p in permutations(range(7))]
    assert sum(map(fixed_subsets,images)) == 97*factorial(7)
    bits = [[1 << e for e in p] for p in images]
    remaining = set(sum(1<<i for i in subset) for subset in combinations(range(21),8))
    count = 0
    total = 0
    with output.open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(('typ','maske_21','bahngroesse','achsenpaare','acht_adressen_ungerade_endlabels'))
        for mask in sorted(remaining):
            if mask not in remaining:
                continue
            subset = [i for i in range(21) if mask >> i & 1]
            orbit = {sum(p[i] for i in subset) for p in bits}
            assert orbit <= remaining
            remaining.difference_update(orbit)
            count += 1
            total += len(orbit)
            pairs = [edges[i] for i in subset]
            w.writerow((count,mask,len(orbit),' '.join(f'{a}-{b}' for a,b in pairs),
                        ' '.join(f'{2*a+1}-{2*b+1}' for a,b in pairs)))
    assert not remaining and total == comb(21,8) == 203490 and count == 97
    print('K7: 97 Bahnen, 203490 beschriftete Achtkantenmengen; Burnside und direkte Bahnzerlegung stimmen.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
