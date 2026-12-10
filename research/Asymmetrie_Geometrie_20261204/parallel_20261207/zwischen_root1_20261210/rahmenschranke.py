"""Rigorous fixed-frame upper bound using row and column permanent bounds."""
from analyse import *
from fractions import Fraction


def upper(degrees):
    # Rational outward rounding of (d!)^(1/d) to 0.001.
    value=Fraction(1)
    for d in degrees:
        if not d:
            return 0
        n=factorial(d)*1000**d
        lo,hi=0,1000*d
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**d>=n:
                hi=mid
            else:
                lo=mid
        value*=Fraction(hi,1000)
    return value.numerator//value.denominator


def bound():
    l,r=load(3101)
    ordinary=[i for i in range(len(l)) if not l[i]&r[i]]
    common=bits([2,4])
    def allowed(side,color):
        return {v for a in side if a&color for v in entries(a&~common)}
    overlap=[len(allowed(side,1<<2)&allowed(side,1<<4)) for side in [l,r]]
    cycles=min(overlap)//2
    m=matrix(l,r)
    target={(a,b):2-m[a][b]-sum(m[a][k]*m[b][k] for k in range(28))
            for a in set(x for i in ordinary for x in entries(l[i]))
            for b in set(x for i in ordinary for x in entries(r[i]))}
    permitted={(i,j) for i in ordinary for j in ordinary
               if all(target[a,b]>0 for a in entries(l[i]) for b in entries(r[j]))}
    rows=[sum((i,j) in permitted for j in ordinary) for i in ordinary]
    cols=[sum((i,j) in permitted for i in ordinary) for j in ordinary]
    report=dict(overlap=overlap,max_layers=2**cycles,margin_histogram=dict(Counter(target.values())),
                allowed=len(permitted),rows=rows,cols=cols,ordinary_bound=min(upper(rows),upper(cols)))
    report['C_bound']=report['ordinary_bound']*2**cycles
    print(report)
    (HERE/'schranke.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    bound()
