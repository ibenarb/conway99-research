"""Run in Linux or WSL with Python 3 and g++, from the delivered results."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import shutil
import gzip
import json
from hashlib import sha256
from daten import HERE


def main():
    deep='--schranken' in sys.argv
    subprocess.run([sys.executable,str(HERE/'daten.py')],check=True)
    subprocess.run([sys.executable,str(HERE/'vierer_daten.py')],check=True)
    subprocess.run([sys.executable,str(HERE/'restmargen.py')],check=True)
    with TemporaryDirectory() as t:
        scratch=Path(t)
        for n in ['daten.bin','auswahl.txt','vier.bin']:shutil.copyfile(HERE/n,scratch/n)
        def run(program,*args):
            exe=scratch/program
            if not exe.exists():
                subprocess.run(['g++','-O3','-march=native','-std=c++17',str(HERE/(program+'.cpp')),'-o',str(exe)],check=True)
            out=subprocess.check_output([str(exe),str(scratch),*map(str,args)],text=True)
            print(out.strip(),flush=True)
            return out
        def compare(n):
            expected=(HERE/n).read_bytes() if (HERE/n).exists() else gzip.decompress((HERE/(n+'.gz')).read_bytes())
            assert (scratch/n).read_bytes()==expected,n
        for mode,outputs in [('global',['global.tsv','anker.txt']),('pilot',['pilot_hist.tsv','pilot_paare.bin'])]:
            run('zaehlung',mode)
            for n in outputs:compare(n)
        run('block',0,1024)
        for suffix in ['zeilen','hist']:compare('bereich_0_1024_'+suffix+'.tsv')
        for prog,outfile in [('direkt','direkt.txt'),('vierer','vierer.txt'),('obergrenze','obergrenze.txt')]:
            assert run(prog).strip()==(HERE/outfile).read_text('utf-8-sig').strip()
        if deep:
            target=json.loads((HERE/'schranken.json').read_text())['guaranteed']
            output=run('gruppen',target,30000)
            assert f'Untergrenze {target} ' in output
    print('Alle angeforderten Kontrollen bestanden.')


if __name__=='__main__':main()
