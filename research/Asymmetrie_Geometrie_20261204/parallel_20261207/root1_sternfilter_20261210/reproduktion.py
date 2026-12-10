from pathlib import Path
import gzip,json,subprocess,sys,tempfile
here=Path(__file__).resolve().parent
prior=here.parent/'gemeinsamer_pilotindex_20261210'
def run(*args,**kw):
    return subprocess.run(args,cwd=here,check=True,**kw)
if __name__=='__main__':
    run(sys.executable,'filter.py')
    stats=json.loads((here/'bilanz.json').read_text())
    assert stats['counts']=={'open':26968} and stats['unique']==23894
    run(sys.executable,'domains.py')
    with tempfile.TemporaryDirectory() as t:
        temp=Path(t)
        reps=temp/'reps'
        reps.write_bytes(gzip.decompress((prior/'representatives.txt.gz').read_bytes()))
        for name in ['zweiter_anker','gegenpruefung']:
            run('g++','-O3','-march=native','-std=c++17',name+'.cpp','-o',temp/name)
        result=run(temp/'zweiter_anker',prior/'frame.in',here/'domains.in',reps,capture_output=True).stdout
        assert result==gzip.decompress((here/'zweige.txt.gz').read_bytes())
        decisions=temp/'result'
        decisions.write_bytes(result)
        run(temp/'gegenpruefung',prior/'frame.in',decisions)
    print('Beide vollständigen Zählungen bestätigt.')
