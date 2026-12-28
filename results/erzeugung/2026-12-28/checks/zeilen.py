"""Scalar verifier for ZEILEN.md, using integer arithmetic only."""
from math import comb
def f(n,s):
    if s<0 or n==0 and s:return 10**4
    if n==0:return 0
    q,r=divmod(s,n);return n*q*q+2*r*q+r
def tests(m,g,k):
    l=2*k
    if l>=m:return []
    res=[]
    for e in range(k//2+1):
        for c in range(k+2*e if g==k else 0,min(2*k,2*e+g)+1):
            for z in range(k*(k-1)//2+1):
                for B in range(max(k*g,k*(14-l)+c),min(14*k,(m*(27+m)//9-(m-l)*g)//2)+1):
                    q=2*B-k-2*c-2*(e+z)
                    lo=k*k+f(k,c+2*e)+f(k,c+2*z)+f(m-l-1,q)
                    odd=2*k-c if g==k else c%2
                    s0=14*k-B
                    # sum n^2 <= k²+2(B-k)-odd-2e
                    se=s0+max(0,k*k-B+odd) 
                    se+=(se-s0)%2
                    if se>2*k*k-c:continue
                    if g==k and 2*k*k-c-se<2*z:continue
                    if lo<=14*l+2*l*(l-1)-2*(e+c+z)-4*se:
                        res.append((e,c,z,B,se));break
    return res

def check():
    if not __debug__:raise RuntimeError('No -O')
    pairs=set()
    for m in range(1,27):
        for g in range(1,min(3+m//9,m-1)+1):
            for k in range(1,min(g,m-1-g)+1):
                if tests(m,g,k):pairs.add((m,g,k))
    assert pairs=={(26,g,1) for g in range(1,6)}
    price=sum(comb(m-1,min((m-1)//2,3+m//9)) for m in range(1,27))
    assert price==224064
    print("PASS m <= 25 all unique, m = 26 only single exchange, bound",price)

if __name__=="__main__":
    check()
