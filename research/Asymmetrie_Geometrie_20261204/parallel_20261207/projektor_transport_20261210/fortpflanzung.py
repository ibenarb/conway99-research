"""Grad und gemeinsame Nachbarzahlen mit Unter- und Obermengen, ohne D-Orakel."""
from gram import Infeasible


def bits(mask):
    while mask:
        lo = mask & -mask
        yield lo.bit_length()-1
        mask ^= lo


class State:
    def __init__(self, matrix, k):
        self.a=[row.copy() for row in matrix]
        self.k=k
        self.n=len(matrix)
        self.ones=[sum(1<<j for j,x in enumerate(row) if x==1) for row in matrix]
        self.possible=[sum(1<<j for j,x in enumerate(row) if x!=0) for row in matrix]
        self.missing=sum(row.count(-1) for row in matrix)//2

    def fix(self,i,j,x):
        if self.a[i][j]==x:
            return
        if self.a[i][j]!=-1:
            raise Infeasible(f'Widerspruch an {i},{j}')
        self.a[i][j]=self.a[j][i]=x
        if x:
            self.ones[i] |= 1<<j
            self.ones[j] |= 1<<i
        else:
            self.possible[i] &= ~(1<<j)
            self.possible[j] &= ~(1<<i)
        self.missing-=1

    def propagate(self):
        while True:
            before=self.missing
            for i in range(self.n):
                lo,hi=self.ones[i].bit_count(),self.possible[i].bit_count()
                if not lo<=self.k<=hi:
                    raise Infeasible(f'Grad an {i}')
                if lo==self.k or hi==self.k:
                    for j in bits(self.possible[i]^self.ones[i]):
                        self.fix(i,j,int(hi==self.k))
            for i in range(self.n):
                for j in range(i):
                    both=self.ones[i]&self.ones[j]
                    can=self.possible[i]&self.possible[j]
                    lo,hi=both.bit_count(),can.bit_count()
                    x=self.a[i][j]
                    if x<0:
                        if lo>2 or hi<1:
                            raise Infeasible(f'Paar {i},{j}')
                        if lo==2:
                            self.fix(i,j,0)
                        if hi==1:
                            self.fix(i,j,1)
                        x=self.a[i][j]
                    if x<0:
                        continue
                    target=2-x
                    if not lo<=target<=hi:
                        raise Infeasible(f'Paar {i},{j}')
                    if hi==target:
                        for v in bits(can^both):
                            self.fix(i,v,1)
                            self.fix(j,v,1)
                    elif lo==target:
                        for v in bits((self.possible[i]^self.ones[i])&self.ones[j]):
                            self.fix(i,v,0)
                        for v in bits((self.possible[j]^self.ones[j])&self.ones[i]):
                            self.fix(j,v,0)
            if self.missing==before:
                return
