"""Replay the two Section 7 checks with GNU C++20 and Python 3.11+."""
from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
name = 'Conway99_R36_Public_1.0.1.zip'
archive = Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / '2026-12-19-v1.0.1' / name
digest = 'a4a3a84a7b26af8edf1759d3aba4d999719c1a76a18974df8db05efbd1f89710'
if not __debug__ or sha256(archive.read_bytes()).hexdigest() != digest:
    raise RuntimeError('Enable assertions and supply the unmodified v1.0.1 archive')
env = os.environ.copy()
env.setdefault('OMP_NUM_THREADS', '6')
phases = ['ufer.py', 'tafeln.cpp', 'schnitt.py', 'ident.py', 'kante.cpp', 'rest.py', 'schluss.py']
with tempfile.TemporaryDirectory(prefix='rank36-') as tmp:
    work = Path(tmp)
    shutil.copyfile(archive, work / name)
    for filename in phases:
        shutil.copyfile(root / filename, work / filename)
    for filename in phases:
        stem = Path(filename).stem
        if filename.endswith('.cpp'):
            subprocess.run(['g++', '-O3', '-march=native', '-fopenmp', '-std=c++20',
                            filename, '-o', stem], cwd=work, check=True)
            command = ['./' + stem]
        else:
            command = [sys.executable, '-I', '-B', '-X', 'utf8', filename]
        print('---', stem, '---', flush=True)
        result = subprocess.run(command, cwd=work, env=env, check=True, stdout=subprocess.PIPE)
        (work / (stem + '.log')).write_bytes(result.stdout)
        print(result.stdout.decode().rstrip(), flush=True)
    assert (work / 'kante.log').read_text().split() == '1310 13099 5285 263344 106698 12431 83520 2 106698 83520'.split()
    assert 'PSD35 104942 pairs43 82528' in (work / 'rest.log').read_text()
    assert (work / 'schluss.log').read_text().count('rank 36 value -8') == 2
    print('Section 7 PASS')

