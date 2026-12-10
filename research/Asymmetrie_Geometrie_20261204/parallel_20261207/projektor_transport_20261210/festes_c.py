"""Exakte Suche bei festem H,C und vollständigen endlichen Außenzeilendomänen."""
import argparse
import copy
import hashlib
import json
from collections import Counter
from pathlib import Path
from blindversuch import put
from eingaben import BASE,HERE,control
from fortpflanzung import State
from gram import from_frame,Infeasible
from root1 import check
from zeilensuche import domains


def solve(matrix,h,k,choices,priority=(),on_solution=None):
    n=len(matrix)
    ranking={u:i for i,u in enumerate(priority)}
    stats=Counter()
    solutions=[]

    def explore(st,gs):
        stats['knoten']+=1
        try:
            put(st,gs)
            st.propagate()
        except Infeasible:
            stats['widersprueche']+=1
            return
        avail={}
        for u,domain in choices.items():
            avail[u]=[bits for bits in domain if bits&~st.possible[u]==0 and st.ones[u]&~bits==0]
            if not avail[u]:
                stats['leere_domaene']+=1
                return
        if not st.missing:
            assert all(st.ones[i].bit_count()==k for i in range(n))
            assert all((st.ones[i]&st.ones[j]).bit_count()==2-st.a[i][j] for i in range(n) for j in range(i))
            digest=hashlib.sha256(bytes(x for row in st.a for x in row)).hexdigest()
            if on_solution is not None:
                on_solution(digest,st.a)
            solutions.append(digest)
            return
        neg=gs[0]
        eligible=[(i,u) for i,u in enumerate(neg.ids) if neg.base[i][i]>0 and sum(matrix[u][:h])==4]
        if not eligible:
            raise AssertionError('unbekanntes Bit bei erschöpftem Rest')
        _,u=min(eligible,key=lambda a:(ranking.get(a[1],len(priority)),len(avail[a[1]]),a[1]))
        stats['gesamt_zeilenoptionen']+=len(avail[u])
        for bits in avail[u]:
            # Außenbits bereits bekannter Rollen und alle Rahmenwerte gehören zur Zeile.
            row=[(bits>>j)&1 for j in range(n)]
            child=copy.deepcopy(st)
            child_grams=copy.deepcopy(gs)
            try:
                for j,x in enumerate(row): child.fix(u,j,x)
                for g in child_grams: g.drop(u,row)
            except Infeasible:
                stats['widersprueche']+=1
                continue
            explore(child,child_grams)
    try:
        grams=from_frame(matrix,h,k)
    except Infeasible:
        return dict(statistik={"unmoeglicher_rahmen":1},loesungen=[])
    explore(State(matrix,k),grams)
    assert len(solutions)==len(set(solutions))
    return dict(statistik=dict(stats),loesungen=solutions)


def mask(row):
    return sum(1<<j for j in row)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modus',choices=['kontrolle','root1','eingabe'])
    parser.add_argument('parameter',help='Name des 243ers, Saat oder JSON mit matrix (Rahmen zuerst), rahmengroesse=28')
    args=parser.parse_args()
    if args.modus=='kontrolle':
        name=args.parameter
        matrix,h,ids,oracle=control(name)
        k=22
        choices={}
        for u in range(h,len(matrix)):
            choices[u]=[mask(j for j,x in enumerate(oracle(u)) if x)]
        rows=json.loads((BASE/'blockkante_0817_20261208'/(name+'.json')).read_text())['rows']
        for original in ('8','17'):
            u=ids.index(int(original))
            extras=rows[original]['loss']
            alt=(choices[u][0]&~mask(ids.index(i) for i in extras['lost']))|mask(ids.index(i) for i in extras['gained'])
            assert alt!=choices[u][0] and alt.bit_count()==k
            choices[u].append(alt)
        result=solve(matrix,h,k,choices,priority=[ids.index(8),ids.index(17)])
        expected=hashlib.sha256(bytes(x for i in range(len(matrix)) for x in oracle(i))).hexdigest()
        assert result['loesungen']==[expected]
        (HERE/(name+'_suchkontrolle.json')).write_text(json.dumps(result,indent=2)+'\n')
    else:
        if args.modus=='root1':
            matrix=check(json.loads((HERE/('root1_'+args.parameter+'.json')).read_text())['paare'])
        else:
            d=json.loads(Path(args.parameter).read_text())
            matrix=d['matrix']
            assert d['rahmengroesse']==28 and len(matrix)==99 and all(len(row)==99 for row in matrix)
            for i,row in enumerate(matrix):
                assert row[i]==0 and all(row[j]==matrix[j][i] and row[j] in ((0,1) if min(i,j)<28 else (-1,0,1)) for j in range(99))
            if not all(sum(row)==14 for row in matrix[:28]):
                raise ValueError('Rahmengrad')
            stars=[{i for i in range(99) if matrix[t][i]==1} for t in (0,1)]
            if matrix[0][1] or set.union(*stars,{0,1})!=set(range(28)):
                raise ValueError('N[0] vereinigt mit N[1] muss der angegebene Rahmen sein')
            for i in range(28):
                for j in range(i):
                    if sum(x*y for x,y in zip(matrix[i],matrix[j]))!=2-matrix[i][j]:
                        print('{"loesungen":[],"ursache":"Rahmen-Paargleichung"}')
                        return
        choices={}
        domains(matrix,28,choices)
        def save_graph(digest,graph):
            base=Path(args.parameter).resolve().parent if args.modus=='eingabe' else HERE
            path=base/('conway99_'+digest+'.edges')
            edges=''.join(f'{i} {j}\n' for i in range(99) for j in range(i+1,99) if graph[i][j])
            if path.exists():
                assert path.read_text()==edges
            else:
                with path.open('x',encoding='ascii',newline='\n') as saved:
                    saved.write(edges)
        result=solve(matrix,28,14,choices,on_solution=save_graph)
    print(json.dumps(result))


if __name__=='__main__':
    main()
