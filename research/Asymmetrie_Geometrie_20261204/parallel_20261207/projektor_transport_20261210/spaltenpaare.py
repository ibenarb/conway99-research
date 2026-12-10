"""Alle Zweispaltentypen an einem festen Rahmen: exakte Geometrie und Gram-Minoren."""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm
from eingaben import HERE,CAT,BASE,case99
from root1 import data,instanz


def inv(a):
    n=len(a)
    m=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        t=next(i for i in range(j,n) if m[i][j])
        m[j],m[t]=m[t],m[j]
        div=m[j][j]
        m[j]=[x/div for x in m[j]]
        for i in range(n):
            if i!=j and m[i][j]:
                c=m[i][j]
                m[i]=[x-c*y for x,y in zip(m[i],m[j])]
    return [row[n:] for row in m]


def mat_h(d):
    from direktpruefung import graph
    g=graph(d)
    return [[int(j in g[i]) for j in range(28)] for i in range(28)]


class Form:
    def __init__(self,h,negative):
        # Primitive positive Vielfache der beiden 99er-Projektoren.
        self.diag,self.c,self.b=(27,1,-9) if negative else (44,-2,11)
        K=[[self.diag*(i==j)+self.c+self.b*h[i][j] for j in range(28)] for i in range(28)]
        # Beibehaltene unabhängige Anker über die exakten positiven Pivots.
        basis=[]
        active=[row.copy() for row in K]
        previous=1
        for i in range(len(h)):
            pivot=active[0][0]
            assert pivot>=0
            if pivot:
                basis.append(i)
                active=[[(pivot*row[j]-row[0]*active[0][j])//previous for j in range(1,len(active))] for row in active[1:]]
                previous=pivot
            else:
                assert not any(active[0])
                active=[row[1:] for row in active[1:]]
        self.basis=basis
        self.K=K
        inverse=inv([[K[i][j] for j in basis] for i in basis])
        self.den=lcm(*(x.denominator for row in inverse for x in row))
        self.inv=[[int(self.den*x) for x in row] for row in inverse]

    def project(self,col):
        d=self.den
        vals=[self.c+self.b*(i in col) for i in self.basis]
        small=[sum(a*b for a,b in zip(row,vals)) for row in self.inv]
        vec=[0]*28
        for i,val in zip(self.basis,small): vec[i]=val
        if any(sum(row[j]*vec[j] for j in self.basis)!=d*(self.c+self.b*(i in col)) for i,row in enumerate(self.K)):
            return None
        offset=self.c*(d-sum(small))
        norm=d*self.diag+offset-self.b*sum(vec[i] for i in col)
        if norm<0: return None
        return vec,offset,norm

    def off(self,prop,col,x):
        vec,offset,norm=prop
        return offset+self.b*(self.den*x-sum(vec[i] for i in col))


def samples(d):
    h=mat_h(d)
    hmask=[sum(bit<<j for j,bit in enumerate(row)) for row in h]
    forms=[Form(h,neg) for neg in (True,False)]
    (left,right),_,_=instanz(d)
    common={i for i in range(28) if h[0][i] and h[1][i]}
    rem={(i,j):2-h[i][j]-(hmask[i]&hmask[j]).bit_count() for i,j in combinations(range(28),2)}
    singles=[]
    stages=Counter()
    for a in map(frozenset,left):
        for b in map(frozenset,right):
            if a&common!=b&common: continue
            stages['roh_spalten']+=1
            col=tuple(sorted(a|b))
            mask=sum(1<<i for i in col)
            internal=[(hmask[i]&mask).bit_count() for i in range(28)]
            if any(not rem[i,j] for i,j in combinations(col,2)) or any(k>2-((mask>>i)&1) for i,k in enumerate(internal)): continue
            stages['lokal_spalten']+=1
            sat=sum(1<<i for i,t in enumerate(internal) if t==2-((mask>>i)&1))
            used=sum(1<<(28*i+j) for i,j in combinations(col,2) if rem[i,j]==1)
            props=[f.project(col) for f in forms]
            if any(t is None for t in props): continue
            stages['gram_spalten']+=1
            singles.append((a,b,col,mask,sat,used,props))
    pairtable=Counter()
    examples={}
    for i,one in enumerate(singles):
        a,b,_,mask,sat,used,pr=one
        for j in range(i):
            e,f,col2,mask2,sat2,used2,pr2=singles[j]
            if a==e or b==f or used&used2: continue
            shared=(mask&mask2).bit_count()
            if shared>2: continue
            before=1 if shared==2 or sat&mask2 or sat2&mask else 3  # bitmaske: 1=Null, 2=Eins
            after=before
            for index,form in enumerate(forms):
                off=form.off(pr[index],col2,0)
                bound=pr[index][2]*pr2[index][2]
                if off*off>bound: after &= ~1
                edge=off+form.b*form.den
                if edge*edge>bound: after &= ~2
            key=f'{before}->{after}'
            pairtable[key]+=1
            if after!=before and key not in examples:
                examples[key]=dict(spalte_u=list(one[2]),spalte_v=list(col2))
    return dict(spalten=dict(stages),paare=dict(pairtable),beispiele=examples)


if __name__=='__main__':
    import sys
    key=sys.argv[1]
    d=data() if key=='root1' else json.loads((CAT/'ordnung4_belege.json').read_text())[int(key)-1]
    result=samples(d)
    (HERE/('spaltentypen_'+key+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(key,result)
