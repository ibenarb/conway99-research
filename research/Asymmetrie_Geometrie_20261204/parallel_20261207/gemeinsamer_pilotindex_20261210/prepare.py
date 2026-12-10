from pathlib import Path
import sys
import json
from tempfile import TemporaryDirectory
import subprocess
here=Path(__file__).resolve().parent
old=here.parent/'root1_variable_zeile_20261210'
sys.path.insert(0,str(old))
from audit import check_witness
a=check_witness(json.loads((old/'erste.json').read_text()),[29])
b=check_witness(json.loads((old/'zweite.json').read_text()),[29,31])
frame=[[v if max(i,j)<28 or min(i,j)<16 or i==j else -1 for j,v in enumerate(row)] for i,row in enumerate(a)]
# Extend the independently tested fixed-edge counter by the additional index literals.
src=(old/'bruecke.cpp').read_text()
at=src.index('    array<int,7> perm')
src=src[:at]+'''
    positive.insert(positive.end(),{{43,42},{14,13},{14,34}});
    negative.emplace_back(2,14);
    for(int j=0;j<84;j++)if(label[j].first==3 || label[j].second==3){
        if(j!=13 && j!=34)negative.emplace_back(14,j);
        if(j!=42 && j!=43){negative.emplace_back(43,j);negative.emplace_back(42,j);}
        if(j==13 || j==34)negative.emplace_back(2,j);
    }
'''+src[at:]
with TemporaryDirectory() as t:
    temp=Path(t)
    for name,m in [('frame',frame),('C1',a),('C2',b)]:
        path=temp/name
        path.write_text('\n'.join(' '.join(map(str,row)) for row in m))
        if name=='frame':(here/'frame.in').write_bytes(path.read_bytes())
        for version in ['base','index']:
            cpp=temp/(version+'.cpp');exe=temp/version
            if not exe.exists():
                cpp.write_text(src if version=='index' else (old/'bruecke.cpp').read_text())
                subprocess.run(['g++','-O3','-march=native','-std=c++17',cpp,'-o',exe],check=True)
            print(name,version,subprocess.check_output([exe,path],text=True).strip(),flush=True)
            bits=Path(str(path)+'.bits').read_bytes()
            if version=='base':basebits=bits
            else:
                assert not any(v&~u for u,v in zip(basebits,bits))
                if name in ['C1','C2']:
                    ref=json.loads((here.parent/'abgleich_freies_chart_20261210'/'index_42_13_34.json').read_text())
                    assert [i for i in range(645120) if bits[i//8]>>(i%8)&1]==ref['erste' if name=='C1' else 'zweite']['survivors']
                else:(here/'index.bits').write_bytes(bits)
