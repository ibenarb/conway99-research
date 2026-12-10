from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import gzip

d = Path(__file__).resolve().parent
def run(*args):
    subprocess.run(args,cwd=d,check=True)
run(sys.executable,'input.py')
with TemporaryDirectory() as t:
    for name in ['solve','gegenprobe']:
        run('g++','-O3','-std=c++17',name+'.cpp','-o',Path(t)/name)
    for a in range(2):
        for stage in range(2):
            out = d/f'out{a}.{stage}'
            run(Path(t)/'solve',f'input{a}.txt',out,'2000',str(stage))
            assert out.read_bytes() == gzip.decompress((d/(out.name+'.gz')).read_bytes())
    run(Path(t)/'gegenprobe','input0.txt','catalog.bin')
run(sys.executable,'verify.py')
run(sys.executable,'paarzensus.py')
