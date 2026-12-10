"""Run in Linux with Python 3 and a C++17 compiler. Recreates counts in a temporary directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import json
import sys
import gzip
from instanz import HERE,export


def run(cmd,env=None):
    return subprocess.check_output(list(map(str,cmd)),text=True,env=env)


def scientific_lines(text):
    return [l for l in text.splitlines() if not l.startswith(('cost ','seconds '))]


def main():
    export()
    with TemporaryDirectory() as temp:
        bin_dir=Path(temp)
        def replay(program,*args):
            return run([bin_dir/program,HERE/'root.in',*args])
        for name in ['baum','sternprojektion','sternkontrolle','zweilabel']:
            subprocess.run(['g++','-O3','-std=c++17',str(HERE/(name+'.cpp')),'-o',str(bin_dir/name)],check=True)
        for depth in range(1,7):
            assert scientific_lines(replay('baum',depth))==scientific_lines((HERE/f'stufe{depth}.txt').read_text())
        for file in HERE.glob('teil*.txt'):
            lines=file.read_text().splitlines()
            prefix=next(l for l in lines if l.startswith('example 7 ')).split()[3:9]
            assert scientific_lines(replay('baum',10,*prefix))==scientific_lines(file.read_text())
        for name,out in [('sternprojektion','sterne.txt'),('sternkontrolle','sternkontrolle.txt'),('zweilabel','zweilabel.txt')]:
            assert scientific_lines(replay(name))==scientific_lines((HERE/out).read_text())
        subprocess.run([sys.executable,str(HERE/'kontrolle.py')],check=True)
        subprocess.run([sys.executable,str(HERE/'auswertung.py')],check=True)
        regenerated=bin_dir/'katalog.dat'
        replay('sternprojektion',regenerated)
        assert regenerated.read_bytes()==gzip.decompress((HERE/'katalog.dat.gz').read_bytes())
        subprocess.run([sys.executable,str(HERE/'katalogpruefung.py')],check=True)
        for leaf in json.loads((HERE/'kontrollen.json').read_text())['leaves']:
            assert scientific_lines(replay('baum',51,*leaf['path']))==['layers '+str(leaf['layers'])]
    print('Alle Fallzahlen, Beispiele, Teilbaum-Pruefsummen und Blattkontrollen stimmen.')


if __name__=='__main__':main()
