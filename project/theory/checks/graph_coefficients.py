"""Integral graph tests for surfaces. This file uses the standard library only.

Build cellular chains for free product quotients of curves from the
monodromy vectors in the integral cohomology chapter. The CW complex is the
quotient of a product, with a freely acting diagonal group. Cone faces
are represented by left cosets of the inertia subgroups. No division by the group order is used on chains.
"""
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


def diagonal(columns, kernel=False):
    """Integral diagonalization by unimodular row and column operations.

    Find a pivot dividing its row and column, taking Euclidean remainders
    until this holds. Clearing that row makes the column disposable. Optionally
    track changes of basis in the source to produce a full Z-basis of the
    kernel. No saturation step or rational approximation is involved.
    """
    data = [dict(col) for col in columns]
    change = [{i:1} for i in range(len(data))] if kernel else None
    entries = []
    while any(data):
        # Prefer a sparse column at a unit pivot. This keeps the product
        # complexes small until the Euclidean steps in the final block.
        unit = [j for j,c in enumerate(data) if 1 in c.values() or -1 in c.values()]
        if unit:
            j = min(unit, key=lambda j: len(data[j]))
            row = next(i for i,v in data[j].items() if abs(v)==1)
        else:
            _,j,row = min((abs(v),j,i)
                          for j,c in enumerate(data) for i,v in c.items())
        pivot = data[j][row]
        wrong = next((i for i,v in data[j].items() if v%pivot), None)
        if wrong is not None:
            q = data[j][wrong]//pivot
            for c in data:
                add(c,wrong,-q*c.get(row,0))
            continue
        done = True
        for k,c in enumerate(data):
            if k == j or row not in c:
                continue
            q,r = divmod(c[row],pivot)
            for i,v in data[j].items():
                add(c,i,-q*v)
            if kernel:
                for i,v in change[j].items():
                    add(change[k],i,-q*v)
            if r:
                done = False
                break
        if done:
            entries.append(abs(pivot))
            data.pop(j)
            if kernel:
                change.pop(j)
    assert all(not combine(columns,v) for v in (change or []))
    rank = len(entries)
    ds = [d for d in entries if d!=1]
    for i in range(len(ds)):
        for j in range(i+1,len(ds)):
            a,b = ds[i],ds[j]
            ds[i] = gcd(a,b)
            ds[j] = a*b//ds[i]
    assert all(b%a == 0 for a,b in zip(ds,ds[1:]))
    return rank, tuple(d for d in ds if d!=1), change


class Group:
    def __init__(self, elements, multiply):
        self.G = tuple(elements)
        self.e = self.G[0]
        self.mul = multiply
        self.inv = {g:next(h for h in self.G if multiply(g,h)==self.e)
                    for g in self.G}
        assert all(multiply(g,self.e)==multiply(self.e,g)==g
                   and multiply(self.inv[g],g)==self.e for g in self.G)
        assert all(multiply(multiply(g,h),k)==multiply(g,multiply(h,k))
                   for g,h,k in product(self.G,repeat=3))

    def cyclic(self,x):
        H = [self.e]
        while self.mul(H[-1],x) != self.e:
            H.append(self.mul(H[-1],x))
        return H


class Curve:
    """Lift one polygon and one cone disc per branch point.

    For a genus-one base v begins with the handle pair. In general it
    begins with all handle pairs. A cell has (dimension,label,vertex).
    """
    def __init__(self,group,v,base=0):
        self.group = group
        G,e,mul = group.G, group.e,group.mul
        self.coset = {}
        self.cells = [[],[],[]]
        self.boundary = {}
        for g in G:
            self.put((0,0,g), {})
        for i,x in enumerate(v):
            for g in G:
                edge = {}
                add(edge,(0,0,mul(g,x)),1)
                add(edge,(0,0,g),-1)
                self.put((1,i,g),edge)
                if i < 2*base:
                    continue
                assert x != e
                side = [mul(g,h) for h in group.cyclic(x)]
                self.coset[i,g] = min(side)
                if g == min(side):
                    self.put((2,i,g), {(1,i,t):1 for t in side})
        rel = []
        for a in range(0,2*base,2):
            rel.extend([(a,1),(a+1,1),(a,-1),(a+1,-1)])
        rel.extend((i,1) for i in range(2*base,len(v)))
        for g in G:
            boundary = {}
            t = g
            for i,sign in rel:
                if sign<0:
                    t = mul(t,group.inv[v[i]])
                add(boundary,(1,i,t),sign)
                if sign>0:
                    t = mul(t,v[i])
            assert t == g
            self.put((2,-1,g),boundary)
        assert all(not combine(self.boundary,b) for b in self.boundary.values())
        vertices = {e}
        while True:
            new = vertices.union(mul(g,x) for x in v for g in vertices)
            if new == vertices:
                break
            vertices = new
        assert len(vertices) == len(G)
        self.euler = sum((-1)**j*len(cells) for j,cells in enumerate(self.cells))

    def put(self,cell,boundary):
        self.cells[cell[0]].append(cell)
        self.boundary[cell] = boundary

    def act(self,g,cell):
        d,i,t = cell
        b = self.group.mul(g,t)
        if d == 2 and i >= 0:
            b = self.coset[i,b]
        return d,i,b


class Surface:
    def __init__(self,A,B):
        assert A.group is B.group
        self.group = A.group
        G = self.group.G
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
        self.counts = list(map(len,self.cells))
        self.euler = sum((-1)**i*n for i,n in enumerate(self.counts))
        assert self.euler*len(G) == A.euler*B.euler

    def translate(self,h):
        mul = self.group.mul
        assert all(mul(g,h)==mul(h,g) for g in self.group.G)
        tr = []
        for n,cells in enumerate(self.cells):
            perm = [self.lookup[self.curves[0].act(h,x),y] for x,y in cells]
            assert sorted(perm) == list(range(len(perm)))
            tr.append(perm)
            if n:
                assert all({tr[n-1][i]:c for i,c in col.items()} ==
                           self.boundary[n][perm[j]]
                           for j,col in enumerate(self.boundary[n]))
        return tr

    def action(self,h,n,b,prime=2):
        """log_p image of h-1 on H_n modulo p^b, with intermediate data."""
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
        u,v,w = [log_image(A,prime,b) for A in (left,right,block)]
        return (u,v,w), b*len(perm)-u-v, w-u-v

    def integral(self,h,n):
        """Free ranks and torsion orders of H_n and H_n/(h-1)H_n."""
        perm = self.translate(h)[n]
        _,_,basis = diagonal(self.boundary[n],kernel=True)
        extra = []
        for v in basis:
            delta = {perm[i]:x for i,x in v.items()}
            for i,x in v.items():
                add(delta,i,-x)
            assert not combine(self.boundary[n],delta)
            extra.append(delta)
        B = self.boundary[n+1]
        def answer(cols):
            rank, ds,_ = diagonal(cols)
            return len(basis)-rank, ds
        return answer(B),answer(B+extra)


def dihedral():
    """D4 times C2, using normal form r^i s^j a^k."""
    def mul(x,y):
        i,j,k = x
        i1,j1,k1 = y
        return ((i+(-1)**j*i1)%4,j^j1,k^k1)
    group = Group(product(range(4),range(2),range(2)),mul)
    z,a = (2,0,0),(0,0,1)
    v1 = (a,(0,1,1),(1,1,0),(1,0,0))
    v2 = ((0,1,0),(3,1,1),(2,1,0),(3,1,1),(2,0,1),(2,0,1))
    S = Surface(Curve(group,v1),Curve(group,v2))
    assert S.counts == [16,160,492,520,176]
    return S,z


def order_three(branch):
    """C3 times S3, with h^i t^j s^k and one elliptic base."""
    def mul(x,y):
        i,j,k = x
        i1,j1,k1 = y
        return ((i+i1)%3,(j+(-1)**k*j1)%3,k^k1)
    group = Group(product(range(3),range(3),range(2)),mul)
    v1 = ((1,1,0),(2,2,0),(0,0,1),(0,0,1))
    v2 = ((1,0,1),(0,1,0))+tuple((0,j,0) for j in branch)
    S = Surface(Curve(group,v1),Curve(group,v2,1))
    assert S.euler == 4*len(branch)
    return S,(1,0,0)


def irregular(orders,branch1,branch2):
    def mul(x,y):
        return tuple((a+b)%d for a,b,d in zip(x,y,orders))
    group = Group(product(*map(range,orders)),mul)
    es = [tuple(int(i==j) for j in range(len(orders))) for i in range(len(orders))]
    def curve(g):
        return Curve(group,(es[-2],es[-1],g,g),1)
    return Surface(curve(branch1),curve(branch2)),mul(branch1,branch2)

def verify_coefficients():
    """The test divisor l^(a-1) D x D can be seen only at b=a."""
    cases = 0
    for p,limit in ((2,9),(3,6),(5,4),(7,3)):
        for a,b in product(range(1,limit+1),repeat=2):
            d,m = p**a,p**b
            values = [x for x in range(m) if d*x%m == 0]
            assert len(values) == gcd(m,d)
            images = {(p**(a-1)*x)%gcd(m,d) for x in values}
            assert (len(images)==p if a==b else images=={0})
            # A Bockstein lift of order d maps to the generator of the
            # subgroup killed by m via reduction or coefficient inclusion.
            gen = max(1,d//m)
            assert d//gcd(d,gen)==gcd(d,m)
            cases += 1
    # Enumerate every skew tensor for small finite T, then impose the
    # stronger diagonal equation from the even Pontryagin square.
    for orders in ((2,),(4,),(8,),(2,4),(4,4),(2,2,2),(2,4,8),(3,9),(4,6,2)):
        expected = weak = 1
        for i,d in enumerate(orders):
            for e in orders[:i]:
                expected *= gcd(e,d)
            weak *= gcd(d,2)
        pairs = [(i,j) for i in range(len(orders)) for j in range(i+1)]
        diag = [k for k,(i,j) in enumerate(pairs) if i==j]
        total = refined = 0
        for xs in product(*(range(gcd(orders[i],orders[j])) for i,j in pairs)):
            if any(2*xs[k]%orders[pairs[k][0]] for k in diag):
                continue
            total += 1
            if all(2*xs[k]%(2*orders[pairs[k][0]])==0 for k in diag):
                refined += 1
        assert total == expected*weak and refined == expected
    print("Coefficient orders:",cases,"prime-power pairs and 9 exterior squares")


def verify_integral_actions():
    S,h = dihedral()
    old = (2,2,2,4,4)
    assert S.integral(h,1) == ((0,old),(0,old))
    assert S.integral(h,2) == ((2,old),(2,(2,2,2,2,4)))
    assert S.action(h,2,1) == ((140,340,482),12,2)
    assert S.action(h,2,2) == ((283,683,968),18,2)
    print("D4 x C2: H1 fixed, order 2 difference on H2(Z), rank 2 on H2(F2)")
    cases = [
        ((2,2),(1,0),(0,1),1,1),
        ((4,4),(2,0),(0,2),1,0),
        ((2,4),(1,0),(1,2),1,0),
        ((2,4),(1,0),(0,2),1,1),
        ((2,2,2),(1,0,0),(1,1,0),3,2),
        ((2,2,4),(1,0,0),(1,0,2),3,0),
    ]
    for orders,g1,g2,t,w in cases:
        S,h = irregular(orders,g1,g2)
        assert S.integral(h,1) == ((4,(2,)*t),(4,(2,)*(t-w)))
        b = S.euler+6
        assert S.integral(h,2) == ((b,(2,)*t),(b,()))
        assert S.action(h,2,1)[1:] == (b+2*t,2*t)
    print("q=2:",len(cases),"products, both group ranks, zero and nonzero H1 differences")
    for branches in ((2,),(1,1),(1,2,2),(1,1,1,2),(1,1,1,1,1),(2,1,1,1,1,2)):
        S,h = order_three(branches)
        t = len(branches)-1
        b = S.euler+2
        assert S.integral(h,1) == ((2,(3,)*t),(2,(3,)*t))
        assert S.integral(h,2) == ((b,(3,)*t),(b,()))
        assert S.action(h,2,1,3)[1:] == (b+2*t,2*t)
    print("C3 x S3: 1 to 6 branch points, full integral H2 difference subgroup")


if __name__ == "__main__":
    verify_coefficients()
    verify_integral_actions()
