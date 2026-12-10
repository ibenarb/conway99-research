"""Exakte Schur-Komplemente der zwei Spektralmatrizen. Freie Außenbits bleiben symbolisch."""
from math import gcd


class Infeasible(ValueError):
    pass


class Gram:
    def __init__(self, matrix, k, r, s, negative):
        n = len(matrix)
        unit, const, adjacency = (n*r,k-r,-n) if negative else (-n*s,-(k-s),n)
        divisor = gcd(gcd(unit,const),adjacency)
        unit, const, adjacency = unit//divisor, const//divisor, adjacency//divisor
        self.n = n
        self.k = k
        self.gap = (r-s)*n//divisor
        self.rank_limit = (k+r*(n-1))//(r-s) if negative else (-k-s*(n-1))//(r-s)
        self.ids = list(range(n))
        self.base = [[const + unit*(i==j) for j in range(n)] for i in range(n)]
        self.adjacency = adjacency
        self.det = 1
        self.rank = 0

    def drop(self, vertex, known):
        t = self.ids.index(vertex)
        vals = [self.base[t][j]+self.det*self.adjacency*known[v] for j,v in enumerate(self.ids)]
        assert all(known[v] in (0,1) for v in self.ids)
        pivot = vals[t]
        if pivot < 0 or (pivot == 0 and any(vals)):
            raise Infeasible('nichtpositiver Gram-Pivot oder inkonsistente Nullzeile')
        keep = [i for i in range(len(self.ids)) if i != t]
        reduced = []
        if pivot:
            if self.rank == self.rank_limit:
                raise Infeasible('Rangüberschreitung')
            for i in keep:
                old=self.base[i]
                corr=vals[i]
                reduced.append([(pivot*old[j]-corr*vals[j])//self.det for j in keep])
            self.rank += 1
            self.det=pivot
        else:
            reduced = [[self.base[i][j] for j in keep] for i in keep]
        self.ids = [self.ids[i] for i in keep]
        self.base = reduced

    def impossible(self, i, j, bit):
        diag1=self.base[i][i]
        diag2=self.base[j][j]
        if min(diag1,diag2)<0:
            return True
        value=self.base[i][j]+self.adjacency*self.det*bit
        return value*value>diag1*diag2

    def diagonal_trace(self):
        return sum(row[i] for i,row in enumerate(self.base))


def pair(k):
    return {14:(3,-4),22:(4,-5)}[k]


def from_frame(matrix, h, k):
    r,s=pair(k)
    grams=[Gram(matrix,k,r,s,neg) for neg in (True,False)]
    for g in grams:
        for i in range(h):
            g.drop(i,matrix[i])
        if g.diagonal_trace()!=g.det*g.gap*(g.rank_limit-g.rank):
            raise Infeasible('Spur der Restmatrix')
    return grams


def predict(matrix, grams):
    change=[]
    for i, u in enumerate(grams[0].ids):
        for j in range(i):
            v=grams[0].ids[j]
            existing=matrix[u][v]
            choices=[x for x in (0,1) if (existing<0 or x==existing) and
                     all(not g.impossible(i,j,x) for g in grams)]
            if not choices:
                raise Infeasible(f'Gram-Zweierminor an {u},{v}')
            if existing<0 and len(choices)==1:
                change.append((u,v,choices[0]))
    return change
