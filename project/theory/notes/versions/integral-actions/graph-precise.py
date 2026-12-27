"""Integral graph tests for surfaces. This file uses the standard library only.

Build the cellular chains for the D4 x C2 surface from the two monodromy
vectors of Catanese--Frapporti, Remark 14(vii). The CW complex is the
quotient of a product, with a freely acting diagonal group. Cone faces
are represented by right translates of their stabilizer at the vertex
(i.e. left cosets gH). No division by the group order is used on chains.
"""
from collections import defaultdict
from itertools import product
from math import gcd


def add(out, key, value):
    value += out.get(key, 0)
    if value:
        out[key] = value
    elif key in out:
        del out[key]


def combine(vectors, coeffs):
    """Return a linear combination of sparse columns."""
    out = {}
    for j, c in coeffs.items():
        for i, a in vectors[j].items():
            add(out, i, c*a)
    return out


def log_image(columns, prime, power):
    """Log base prime of the image size over Z/(prime**power).

    Eliminate at unit entries. The remaining submatrix is divisible by
    prime, so its image size equals that of the quotient at one level less.
    The deferred columns have to be cleared at all subsequent pivots too.
    """
    if power == 0:
        return 0
    m = prime**power
    pivots, deferred = {}, []
    for column in columns:
        v = {i:a%m for i,a in column.items() if a%m}
        while v:
            j = next((i for i in v if i in pivots), None)
            if j is None:
                j = next((i for i in v if v[i]%prime), None)
                if j is None:
                    deferred.append(v)
                else:
                    scale = pow(v[j], -1, m)
                    pivots[j] = {i:(a*scale)%m for i,a in v.items()}
                break
            scale = v[j]
            for i, x in pivots[j].items():
                y = (v.get(i,0) - scale*x)%m
                if y:
                    v[i] = y
                else:
                    v.pop(i, None)
    if power == 1:
        assert not deferred
        return len(pivots)
    # Pivot order is important. Later pivot columns have no earlier pivots.
    smaller = []
    for v in deferred:
        for j,col in pivots.items():
            if j not in v:
                continue
            scale = v[j]
            for i,x in col.items():
                add(v, i, -scale*x)
                if i in v:
                    v[i] %= m
                    if not v[i]:
                        del v[i]
        assert not set(v).intersection(pivots)
        assert all(x%prime == 0 for x in v.values())
        smaller.append({i:x//prime for i,x in v.items()})
    return len(pivots)*power + log_image(smaller, prime, power-1)


G = tuple(product(range(4),range(2),range(2)))
one = (0,0,0)
z = (2,0,0)
a = (0,0,1)


def mul(x,y):
    """Normal form r^i s^j a^k, with s r s = r^-1 and a central."""
    i,j,k = x
    i1,j1,k1 = y
    return ((i+(-1)**j*i1)%4, j^j1, k^k1)


def cyclic(x):
    H = [one]
    while mul(H[-1],x) != one:
        H.append(mul(H[-1],x))
    return H


v1 = (a, (0,1,1), (1,1,0), (1,0,0))
v2 = ((0,1,0), (3,1,1), (2,1,0), (3,1,1), (2,0,1), (2,0,1))


class Curve:
    """Cell notation (dimension, label, first vertex)."""

    def __init__(self, v):
        self.mon = v
        self.coset = {}
        self.cells = [[],[],[]]
        self.boundary = {}
        for g in G:
            self.put((0,0,g), {})
        for i, x in enumerate(v):
            for g in G:
                self.put((1,i,g), {(0,0,mul(g,x)):1, (0,0,g):-1})
                side = [mul(g,h) for h in cyclic(x)]
                self.coset[i,g] = min(side)
                if g == min(side):
                    self.put((2,i,g), {(1,i,t):1 for t in side})
        for g in G:
            boundary = {}
            t = g
            for i,x in enumerate(v):
                boundary[1,i,t] = 1
                t = mul(t,x)
            assert t == g
            self.put((2,-1,g),boundary)
        assert all(not combine(self.boundary,b) for b in self.boundary.values())
        vertices = set([one])
        while True:
            new = vertices.union(mul(g,x) for x in v for g in vertices)
            if new == vertices:
                break
            vertices = new
        assert len(vertices) == len(G)

    def put(self,cell,boundary):
        self.cells[cell[0]].append(cell)
        self.boundary[cell] = boundary

    def act(self,g,cell):
        d,i,t = cell
        b = mul(g,t)
        if d == 2 and i >= 0:
            b = self.coset[i,b]
        return d,i,b


class Surface:
    def __init__(self):
        A,B = Curve(v1),Curve(v2)
        self.cells, self.lookup, self.boundary = [],{},[]
        for n in range(5):
            cells,columns = [],[]
            for i in range(max(0,n-2),min(2,n)+1):
                for x,y in product(A.cells[i],B.cells[n-i]):
                    if (x,y) in self.lookup:
                        continue
                    orbit = {(A.act(g,x),B.act(g,y)) for g in G}
                    assert len(orbit) == len(G)
                    for pair in orbit:
                        self.lookup[pair] = len(cells)
                    cells.append((x,y))
                    col = {}
                    for t,coef in A.boundary[x].items():
                        add(col,self.lookup[t,y],coef)
                    for t,coef in B.boundary[y].items():
                        add(col,self.lookup[x,t],(-1)**i*coef)
                    columns.append(col)
            self.cells.append(cells)
            self.boundary.append(columns)
            if n:
                assert all(not combine(self.boundary[n-1],c) for c in columns)
        self.curves = A,B
        assert list(map(len,self.cells)) == [16,160,492,520,176]

    def translate(self,h):
        assert all(mul(g,h)==mul(h,g) for g in G)
        tr = []
        for n,cells in enumerate(self.cells):
            perm = [self.lookup[self.curves[0].act(h,x),y] for x,y in cells]
            assert sorted(perm) == list(range(len(perm)))
            assert all(perm[perm[i]] == i for i in perm)
            tr.append(perm)
            if n:
                assert all({tr[n-1][i]:c for i,c in col.items()} ==
                           self.boundary[n][perm[j]]
                           for j,col in enumerate(self.boundary[n]))
        return tr

    def action(self,h,n,b):
        """log2 image of h-1 on H_n at modulus 2^b, with intermediate data."""
        perm = self.translate(h)[n]
        left = self.boundary[n]
        right = self.boundary[n+1]
        offset = len(self.cells[n-1])
        block = []
        for j,col in enumerate(left):
            v = dict(col)
            add(v,offset+j,-1)
            add(v,offset+perm[j],1)
            block.append(v)
        block.extend({i+offset:c for i,c in col.items()} for col in right)
        u,v,w = [log_image(A,2,b) for A in (left,right,block)]
        return (u,v,w), b*len(perm)-u-v, w-u-v


if __name__ == "__main__":
    S = Surface()
    for h in (z,a,mul(z,a)):
        for n in (1,2):
            for b in (1,2):
                print(h,n,b,S.action(h,n,b),flush=True)
