"""Run an unrestricted control instance and validate a returned positive model."""
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
import subprocess
from datetime import datetime


def stamp():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def save(path, record):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(record, indent=2) + '\n', encoding='utf8')
    tmp.replace(path)


def run(graph, cnf, solver, out):
    out.mkdir(parents=True, exist_ok=True)
    state = out / 'status.json'
    if state.exists():
        raise FileExistsError(state)
    model = out / 'model.txt'
    record = {'start': stamp(), 'input': graph.name, 'formula': cnf.name,
              'sha256': hashlib.sha256(cnf.read_bytes()).hexdigest()}
    with (out / 'solver.log').open('x') as log:
        proc = subprocess.Popen([str(solver), str(cnf), '-', str(model), '-1'], stdout=log,
                                stderr=subprocess.STDOUT)
        record.update(phase='SOLVE', pid=proc.pid)
        save(state, record)
        result = proc.wait()
    record.update(end=stamp(), solver_code=result)
    if result == 10:
        try:
            edges = [tuple(map(int, x.split())) for x in graph.read_text().splitlines()]
            nb = [set() for _ in range(243)]
            for a, b in edges:
                nb[a].add(b)
                nb[b].add(a)
            S = nb[0] | nb[4] | {0, 4}
            O = sorted(set(range(243)) - S)
            pairs = list(combinations(O, 2))
            with model.open() as f:
                block = []
                for i, e in enumerate(pairs, 1):
                    val = int(next(f))
                    if abs(val) != i:
                        raise ValueError('variable order')
                    if val > 0:
                        block.append(e)
            if (8, 17) in block:
                raise ValueError('target')
            alt = [set() for _ in nb]
            for a, b in [e for e in edges if e[0] in S or e[1] in S] + block:
                alt[a].add(b)
                alt[b].add(a)
            if any(len(alt[s] & alt[u]) != 2 - int(u in alt[s]) for s in S for u in O):
                raise ValueError('mixed row')
            (out / 'block.edges').write_text(''.join(f'{a} {b}\n' for a, b in block), encoding='ascii')
            record.update(phase='SAT_VERIFIED', checked=len(S)*len(O))
        except Exception as exc:
            record.update(phase='FAILED_MODEL_CHECK', error=str(exc))
    elif result == 20:
        record.update(phase='UNSAT_REPORTED_PROOF_PENDING')
    else:
        record.update(phase='SOLVER_FAILED')
    save(state, record)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('graph', 'cnf', 'solver', 'out'):
        parser.add_argument(key, type=Path)
    p = parser.parse_args()
    run(p.graph.resolve(), p.cnf.resolve(), p.solver.resolve(), p.out.resolve())
