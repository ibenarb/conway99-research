"""Prüft an Claudes 200 ersten leeren Zeilendomänen eine notwendige Teilbedingung."""
import csv
import io
import itertools
import json
import sys
import zipfile
from collections import Counter
from pathlib import Path


LABELS = [frozenset(pair) for pair in itertools.combinations(range(14), 2)
          if pair[0] // 2 != pair[1] // 2]
MARKS = {19, 21, 23, 37, 41, 43, 53, 55}


def capacity(v, label):
    return 1 if any(x // 2 == label // 2 for x in LABELS[v]) else 2


def obstruction(v, rows):
    fixed = {k for k, row in rows.items() if v in row}
    remaining = [capacity(v, l) - sum(l in LABELS[f] for f in fixed)
                 for l in range(14)]
    demand = {k: 2 - int(k in fixed) - len(LABELS[v] & LABELS[k]) - len(fixed & row)
              for k, row in rows.items()}
    if min(remaining) < 0 or min(demand.values()) < 0:
        return 0
    candidates = set(range(84)) - rows.keys() - {v}
    if v in MARKS:
        candidates -= MARKS
    candidates = {x for x in candidates if all(remaining[l] > 0 for l in LABELS[x])}
    for k, d in demand.items():
        if d == 0:
            candidates -= rows[k]

    def compatible(subset):
        counts = Counter(l for x in subset for l in LABELS[x])
        if any(n > remaining[l] for l, n in counts.items()):
            return False
        if any(len(subset & row) > demand[k] for k, row in rows.items()):
            return False
        for x, y in itertools.combinations(subset, 2):
            known = len(LABELS[x] & LABELS[y]) + sum(x in row and y in row for row in rows.values())
            if known >= 2:
                return False
        return True

    options = {}
    for k, d in demand.items():
        if d == 0:
            continue
        choices = (frozenset(s) for s in itertools.combinations(sorted(candidates & rows[k]), d))
        options[k] = [s for s in choices if compatible(s)]
        if not options[k]:
            return 1
    for a, b in itertools.combinations(options, 2):
        if not any(compatible(s | t) for s in options[a] for t in options[b]):
            return 2
    return None


def audit(archive):
    base = 'typ65_adresspilot/'
    with zipfile.ZipFile(archive) as data:
        summary = list(csv.DictReader(io.StringIO(data.read(base + 'tiefe_pfade.csv').decode())))
        def paths(kind, seed):
            name = base + f'aus/tiefe/{kind}_s{seed}.jsonl'
            return {p['pfad']: p for p in (json.loads(row) for row in data.read(name).splitlines())}
        result = []
        for seed in sorted({int(p['saat']) for p in summary}):
            runs = paths('pfade', seed)
            probes = paths('vorausschau', seed)
            for record in (p for p in summary if int(p['saat']) == seed):
                index = int(record['pfad'])
                probe = next(q for q in probes[index]['praefixe'] if q['leer_bei'] >= 0)
                depth, v = probe['m'], probe['leer_bei']
                assert depth == int(record['erste_vorausschau_luecke_m'])
                rows = {}
                for step in runs[index]['schritte'][:depth]:
                    bits = int(step['zeile'], 16)
                    rows[step['ziel']] = {x for x in range(84) if bits >> x & 1}
                kind = obstruction(v, rows)
                result.append((seed, index, depth, v, kind))
    return result


if __name__ == '__main__':
    cases = audit(Path(sys.argv[1]))
    print('Kerne nach Zahl der unteren Paargleichungen', Counter(c[-1] for c in cases))
    print('Nach Tiefe und Zahl der unteren Paargleichungen', Counter((c[2], c[-1]) for c in cases))
    print('Nach Saat und Zahl der unteren Paargleichungen', Counter((c[0], c[-1]) for c in cases))
    print('Frühestes Beispiel', min(cases, key=lambda c: c[2]))
