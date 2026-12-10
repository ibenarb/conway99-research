"""Generiert und prüft freie Anschlussbelegungen für den Start-Rahmen des Nachtpakets."""
import json
from itertools import combinations
from pathlib import Path
import sys
from eingaben import HERE,BASE,PAIR,case99
sys.path.insert(0,str(PAIR))
from eingabe import instanz
from pruefe_zeugen import pruefe
from blindversuch import partial_trial


def data():
    return json.loads((BASE/'nachtauftraege_wurzeltransport_20261210/start_28.json').read_text())


def generate(path):
    lists, labels, target=instanz(data())
    text=[' '.join(map(str,target))]
    for addresses,private in zip(lists,labels):
        for pair in addresses:
            positions=[private.index(u) for u in pair if u in private]
            text.append(' '.join(map(str,positions+[-1]*(2-len(positions)))))
    path.write_text('\n'.join(text)+'\n',encoding='ascii')


def check(pairs):
    d=data()
    for rev in (False,True):
        assert pruefe(d,pairs,rev)==144
    return case99(d,dict(paare=pairs))


if __name__=='__main__':
    source=Path(sys.argv[2])
    if sys.argv[1]=='generate':
        generate(source)
    else:
        lists,_,_=instanz(data())
        perm=list(map(int,source.read_text().split()))
        assert sorted(perm)==list(range(71))
        pairs=[[a,lists[1][j]] for a,j in zip(lists[0],perm)]
        matrix=check(pairs)
        result=dict(seed=int(sys.argv[3]),paare=pairs,pruefung=partial_trial(matrix))
        (HERE/('root1_'+sys.argv[3]+'.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        print(result['pruefung'])
