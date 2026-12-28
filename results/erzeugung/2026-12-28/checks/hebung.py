"""Direct Schur complement test over all labelled principal blocks of size <=4."""
from itertools import product,combinations
from differenz import det,adj,dot,vec

def check():
    for k in (2,3,4):
        pairs=list(combinations(range(k),2))
        count=tests=0
        for key in product((-1,0,1),repeat=len(pairs)):
            B=[[0]*k for _ in range(k)]
            for (i,j),v in zip(pairs,key):
                B[i][j]=B[j][i]=v
            d=det(B)
            if d%7==0:
                continue
            count+=1
            J=adj(B)
            pool=[]
            for v in product((-1,0,1),repeat=k):
                x=vec(v,J)
                if dot(x,v)%7==0:
                    pool.append((v,x))
            for v,x in pool:
                for w,y in pool:
                    z=dot(x,w)
                    tests+=1
                    for a in (-1,0,1):
                        assert (d*a-z)%7!=0 or d*a==z
        print('PASS rank',k,'bases',count,'pairs',tests)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
