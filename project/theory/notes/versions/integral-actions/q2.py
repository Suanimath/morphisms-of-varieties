import graph_coefficients as gc
from itertools import product
from time import perf_counter
import sys

def make(m=2,n=1,u=1,v=1,i=0,j=1,k=1,l=1,trip=False):
    global G, one, mul, z, v1, v2
    orders = ((2*u,) if trip else ())+(2*m,2*m*n)
    G = gc.G = list(product(*map(range,orders)))
    one = gc.one = G[0]
    def mul(x,y):
        return tuple((r+s)%d for r,s,d in zip(x,y,orders))
    gc.mul = mul
    def scale(x,i):
        return tuple(i*r%d for r,d in zip(x,orders))
    basis=[]
    for r in range(len(orders)):
        basis.append(tuple(int(t==r) for t in range(len(orders))))
    def order2(s):
        return tuple(d//2 if s>>r&1 else 0 for r,d in enumerate(orders))
    g=order2(i+1)
    h=order2(j+1)
    z = mul(g,h)
    v1,v2 = ((basis[-2],basis[-1])+ (c,)*(2*r) for c,r in ((g,k),(h,l)))
    if trip:
        assert u==1 and i%2==0 and j%2==0
    class Curve(gc.Curve):
        def __init__(self,v):
            self.mon = v
            self.coset = {}
            self.cells = [[],[],[]]
            self.boundary = {}
            for t in G:
                self.put((0,0,t), {})
            for q, x in enumerate(v):
                for t in G:
                    col={}
                    gc.add(col,(0,0,mul(t,x)),1)
                    gc.add(col,(0,0,t),-1)
                    self.put((1,q,t), col)
                    if q<2: continue
                    side = [mul(t,r) for r in gc.cyclic(x)]
                    self.coset[q,t] = min(side)
                    if t == min(side):
                        self.put((2,q,t), {(1,q,p):1 for p in side})
            for t in G:
                boundary = {}
                p = t
                for q,sg in [(0,1),(1,1),(0,-1),(1,-1)]+[(q,1) for q in range(2,len(v))]:
                    if sg<0:
                        p=mul(p,scale(v[q],-1))
                    gc.add(boundary,(1,q,p),sg)
                    if sg>0:
                        p=mul(p,v[q])
                assert p == t
                self.put((2,-1,t),boundary)
            assert all(not gc.combine(self.boundary,b) for b in self.boundary.values())
            vertices = set([one])
            while True:
                new = vertices.union(mul(g,x) for x in v for g in vertices)
                if new == vertices:
                    break
                vertices = new
            assert len(vertices) == len(G)
    gc.Curve=Curve
    gc.v1=v1
    gc.v2=v2
    return gc.Surface()

if __name__ == '__main__':
    cases = [(1,1,0,1),(2,1,0,1),(1,2,0,1),(1,2,0,2),(1,2,1,2),(2,2,0,1)]
    for m,n,i,j in cases:
        print('case',m,n,i,j,flush=True)
        S=make(m=m,n=n,i=i,j=j)
        for deg in (1,2):
            for b in (1,2,3,4,5):
                start=perf_counter()
                print(deg,b,S.action(z,deg,b),round(perf_counter()-start,2),flush=True)
