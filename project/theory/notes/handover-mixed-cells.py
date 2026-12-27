"""Exact cellular check of the mixed irregularity-one family.

The cover of the punctured elliptic curve has two handles p,q and two
meridians x,y, with defining polygon [p,q]xy. Cap the two peripheral
orbits by discs of ramification index two. The product cell structure
descends to the free mixed quotient. No group library is used.
"""
from itertools import product


def subtract_multiple(target, source, factor, modulus):
    for row, value in source.items():
        z = (target.get(row, 0) - factor * value) % modulus
        if z:
            target[row] = z
        else:
            target.pop(row, None)


def image_log(columns, exponent):
    """Base-two log of the image size over Z/2^exponent by unit pivots."""
    if not exponent:
        return 0
    modulus = 1 << exponent
    basis = {}
    remaining = []

    def reduce_units(v):
        while True:
            found = next((r for r in v if r in basis), None)
            if found is None:
                return
            subtract_multiple(v, basis[found], v[found], modulus)

    for col in columns:
        v = {i: z % modulus for i, z in col.items() if z % modulus}
        reduce_units(v)
        row = next((i for i, z in v.items() if z % 2), None)
        if row is None:
            if v:
                remaining.append(v)
            continue
        u = pow(v[row], -1, modulus)
        basis[row] = {i: z * u % modulus for i, z in v.items()}
    for v in remaining:
        reduce_units(v)
    smaller = [{i: z // 2 for i, z in v.items()} for v in remaining if v]
    return exponent * len(basis) + image_log(smaller, exponent-1)


def add_entry(col, row, value):
    col[row] = col.get(row, 0) + value
    if not col[row]:
        del col[row]


def check(a):
    n = 1 << a
    zero, e, f = (0, 0), (1, 0), (0, 1)
    gamma = (n//2, 0)
    H = list(product(range(n), range(2*n)))

    def plus(u, v):
        return (u[0]+v[0]) % n, (u[1]+v[1]) % (2*n)

    def phi(u):
        return (-u[0]) % n, (u[1]+2*u[0]) % (2*n)

    def shift(c, u):
        name, v = c
        x, y = plus(v, u)
        return (name, (x % (n//2), y)) if name in 'XY' else (name, (x, y))

    dim = {'v': 0, 'p': 1, 'q': 1, 'x': 1, 'y': 1, 'F': 2, 'X': 2, 'Y': 2}
    mon = {'p': e, 'q': f, 'x': gamma, 'y': gamma}

    def boundary(c):
        name, v = c
        if name == 'v':
            return []
        if name in mon:
            return [(1, ('v', plus(v, mon[name]))), (-1, ('v', v))]
        if name in 'XY':
            return [(1, (name.lower(), v)), (1, (name.lower(), plus(v, gamma)))]
        return [(1, ('p', v)), (1, ('q', plus(v, e))),
                (-1, ('p', plus(v, f))), (-1, ('q', v)),
                (1, ('x', v)), (1, ('y', plus(v, gamma)))]

    curve = [(name, v) for name in dim for v in H
             if name not in 'XY' or v[0] < n//2]
    orbits = {}
    representatives = [[] for _ in range(5)]
    for left, right in product(curve, repeat=2):
        if (left, right) in orbits:
            continue
        i, j = dim[left[0]], dim[right[0]]
        sign = (-1)**(i*j)
        idx = len(representatives[i+j])
        representatives[i+j].append((left, right))
        for u in H:
            x, y = shift(left, u), shift(right, phi(u))
            assert (x, y) not in orbits
            orbits[x, y] = (idx, 1)
            assert (y, shift(x, f)) not in orbits
            orbits[y, shift(x, f)] = (idx, sign)
    assert len(orbits) == len(curve)**2

    chains = [len(cells) for cells in representatives]
    d, perm = [[] for _ in chains], [[] for _ in chains]
    for i, cells in enumerate(representatives):
        for left, right in cells:
            col = {}
            for coefficient, x in boundary(left):
                row, sign = orbits[x, right]
                add_entry(col, row, coefficient * sign)
            for coefficient, y in boundary(right):
                row, sign = orbits[left, y]
                add_entry(col, row, coefficient * sign * (-1)**dim[left[0]])
            d[i].append(col)
            perm[i].append(orbits[shift(left, gamma), shift(right, gamma)])

    for i in range(1, 5):
        for j, col in enumerate(d[i]):
            hc, sign = perm[i][j]
            assert perm[i][hc] == (j, sign)
            sq, comm = {}, {}
            for z, w in col.items():
                for r, u in d[i-1][z].items():
                    add_entry(sq, r, w*u)
                r, u = perm[i-1][z]
                add_entry(comm, r, w*u)
            for z, w in d[i][hc].items():
                add_entry(comm, z, -sign*w)
            assert not sq and not comm

    print("a =", a, "chain ranks", chains)
    for exponent in (1, 2, 3):
        logs = [image_log(cols, exponent) for cols in d] + [0]
        sizes, diffs = [], []
        for i in range(1, 4):
            sizes.append(exponent*chains[i] - logs[i] - logs[i+1])
            # The two projections give |im block|=|im d_i| |im d_(i+1)|
            # times the order of the image of h-1 on homology in degree i.
            offset = chains[i-1]
            cols = []
            for j, col in enumerate(d[i]):
                row, sign = perm[i][j]
                b = dict(col)
                add_entry(b, offset + row, sign)
                add_entry(b, offset + j, -1)
                cols.append(b)
            cols.extend({offset+z:w for z,w in c.items()} for c in d[i+1])
            diffs.append(image_log(cols, exponent) - logs[i] - logs[i+1])
        t = min(exponent, 2)
        assert sizes == [2*exponent+t, (4**a+2)*exponent+2*t, 2*exponent+t]
        assert diffs[0] == int(a == 1 and exponent >= 2)
        assert diffs[2] == diffs[0]
        assert (not any(diffs)) if exponent == 1 else (diffs[1] >= 1)
        print("  modulus", 2**exponent, "log sizes H1,H2,H3", sizes,
              "log images h-1", diffs)


def check_zero():
    H = list(product(range(4),range(2),range(2),range(2)))
    e, f = (0,0,0,0),(1,0,1,0)
    z=(2,0,0,0)
    def mul(u,v):
        i,j,a,b=u
        k,l,c,d=v
        return (i+(-1)**j*k)%4,j^l,a^c,b^d
    def phi(u):
        i,j,a,b=u
        return (i+2*b)%4,j,a,b^j
    mon=dict(zip('abcde',[(0,1,0,0),(0,1,1,1),(3,1,0,0),(3,1,1,0),(0,0,0,1)]))
    def shift(c,u):
        name,v=c
        w=mul(u,v)
        return (name,min(w,mul(w,mon[name.lower()]))) if name in 'ABCDE' else (name,w)
    dim={'v':0, 'F':2,**{x:1 for x in mon}, **{x.upper():2 for x in mon}}
    def boundary(c):
        name,v=c
        if name=='v': return []
        if name in mon: return [(1,('v',mul(v,mon[name]))),(-1,('v',v))]
        if name in 'ABCDE':
            return [(1,(name.lower(),v)),(1,(name.lower(),mul(v,mon[name.lower()])))]
        res=[]
        t=v
        for x in mon:
            res.append((1,(x,t)))
            t=mul(t,mon[x])
        assert t==v
        return res
    curve=[(x,v) for x in dim for v in H if shift((x,v),e)==(x,v)]
    orbits = {}
    representatives = [[] for _ in range(5)]
    for left, right in product(curve, repeat=2):
        if (left, right) in orbits:
            continue
        i, j = dim[left[0]], dim[right[0]]
        sign = (-1)**(i*j)
        idx = len(representatives[i+j])
        representatives[i+j].append((left, right))
        for u in H:
            x, y = shift(left, u), shift(right, phi(u))
            assert (x, y) not in orbits
            orbits[x, y] = (idx, 1)
            assert (y, shift(x, f)) not in orbits
            orbits[y, shift(x, f)] = (idx, sign)
    assert len(orbits) == len(curve)**2

    chains = [len(cells) for cells in representatives]
    d, perm = [[] for _ in chains], [[] for _ in chains]
    for i, cells in enumerate(representatives):
        for left, right in cells:
            col = {}
            for coefficient, x in boundary(left):
                row, sign = orbits[x, right]
                add_entry(col, row, coefficient * sign)
            for coefficient, y in boundary(right):
                row, sign = orbits[left, y]
                add_entry(col, row, coefficient * sign * (-1)**dim[left[0]])
            d[i].append(col)
            perm[i].append(orbits[shift(left, z), right])

    for i in range(1, 5):
        for j, col in enumerate(d[i]):
            hc, sign = perm[i][j]
            assert perm[i][hc] == (j, sign)
            sq, comm = {}, {}
            for z, w in col.items():
                for r, u in d[i-1][z].items():
                    add_entry(sq, r, w*u)
                r, u = perm[i-1][z]
                add_entry(comm, r, w*u)
            for z, w in d[i][hc].items():
                add_entry(comm, z, -sign*w)
            assert not sq and not comm

    print("G64 chain ranks", chains)
    for exponent in (1, 2, 3):
        logs = [image_log(cols, exponent) for cols in d] + [0]
        sizes, diffs = [], []
        for i in range(1, 4):
            sizes.append(exponent*chains[i] - logs[i] - logs[i+1])
            # The two projections give |im block|=|im d_i| |im d_(i+1)|
            # times the order of the image of h-1 on homology in degree i.
            offset = chains[i-1]
            cols = []
            for j, col in enumerate(d[i]):
                row, sign = perm[i][j]
                b = dict(col)
                add_entry(b, offset + row, sign)
                add_entry(b, offset + j, -1)
                cols.append(b)
            cols.extend({offset+z:w for z,w in c.items()} for c in d[i+1])
            diffs.append(image_log(cols, exponent) - logs[i] - logs[i+1])
        assert sizes == {1:[4,10,4], 2:[5,14,5], 3:[6,18,6]}[exponent]
        assert diffs == {1:[0,2,0], 2:[0,0,0], 3:[1,2,1]}[exponent]
        print("  modulus", 2**exponent, "log sizes H1,H2,H3", sizes,
              "log images h-1", diffs)



if __name__ == "__main__":
    for a in (1, 2):
        check(a)
    check_zero()
