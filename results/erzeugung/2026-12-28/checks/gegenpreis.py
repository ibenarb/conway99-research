"""Independent check of the four short menus. No imported project data."""
from fractions import Fraction as R
from functools import lru_cache
from time import process_time

start=process_time()
profiles=[("6",8,9,1063645),("15",9,6,1007567),("24",9,6,980363),
          ("33",9,5,959956),("114",10,4,929248),("123",10,3,922547)]
menus={22:((0,0,0),),21:((1,0,0),),20:((1,1,0),),19:((2,1,1),(0,2,0))}
@lru_cache(None)
def cut(e,t,b):
    # Repeated subtraction of a guaranteed largest cyclic valuation
    i=0
    while e>b:
        e-=(e+t-1)//t
        t-=1
        i+=1
    return i

@lru_cache(None)
def price(t,N):
    costs={}
    for e in range(20 if t else 1):
        for f in range(13):
            for g in range(9):
                m=(2**e)*(3**f)*(5**g)
                if m>1063645:break
                cnt=min(cut(e,t,b)+max(0,f-c)+max(0,g-d) for b,c,d in menus[N])
                costs[cnt]=min(costs.get(cnt,m),m)
    return costs
@lru_cache(None)
def possible(j,t,N,h):
    if not j:
        a=min([1063646]+[m*7**max(0,N+1-h-i) for i,m in price(t,N).items()])
        return R(1,a*a)
    odd=possible(j-1,t,N,h)
    even=possible(j-1,t+1,N,h)
    assert odd<=even
    support=[0,18,21,23,24,25,27,31,36,40,45][j]
    cnt=[0,8,12,15,17,18,19,20,21,22,23][j]
    top=R(84*j,19)
    z=0
    for active in range(cnt,61):
        bound=top/(active/odd+max(0,support-active)/even)
        if j<=3 and active==cnt:
            bound=min(bound,odd*[0,R(11,3),7,R(49,4)][j]*R(12,19*active))
        z=max(z,min(odd,bound))
    return z
for N in menus:
    for label,h,t,U in profiles:
        w=possible(h,t,N,h)*U**2
        print(N,label,'scaled reciprocal upper bound',float(w),w<1)
        assert w<1
print('CPU',process_time()-start)
