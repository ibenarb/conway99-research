"""Unabhängiger Prüfer: nur Ganzzahlen, 30 Ecken und die im Beleg gespeicherten Kanten."""
import json
from pathlib import Path

def main():
    data=json.loads(Path(__file__).with_name('zweispalten_belege.json').read_text())
    for example in data:
        graph=[set() for _ in range(30)]
        fixed=[tuple(p) for p in example['rahmenkanten']]
        fixed.extend((i,28+j) for j,c in enumerate(example['spalten']) for i in c)
        for i,j in fixed:
            assert i!=j and j not in graph[i]
            graph[i].add(j)
            graph[j].add(i)
        assert len(graph[0])==len(graph[1])==14 and len(graph[0]&graph[1])==2
        for bit,info in example['widerlegt'].items():
            if bit=='1':
                graph[28].add(29)
                graph[29].add(28)
            if info['art']=='zu_viele_gemeinsame':
                i,j=info['paar']
                assert len(graph[i]&graph[j])==info['zahl']>2-int(j in graph[i])
            else:
                w=info['vektor']
                assert len(w)==30
                squared=sum(t*t for t in w)
                ones=sum(w)**2
                adj=sum(v*sum(w[j] for j in graph[i]) for i,v in enumerate(w))
                value=27*squared+ones-9*adj if info['spektrum']=='minus' else 44*squared-2*ones+11*adj
                assert value == info['wert'] < 0
            if bit=='1':
                graph[28].remove(29)
                graph[29].remove(28)
    print(len(data),'Zweispaltenregeln mit allen ausgeschlossenen Bits bestätigt.')


if __name__=='__main__':
    main()
