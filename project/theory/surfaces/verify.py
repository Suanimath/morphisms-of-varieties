"""Recompute local rows, discriminants and finite counts with integer arithmetic.

Run with Python 3 and no third-party modules. Assertions concern finite data only.
The global geometric inputs are identified in chapter.tex and audit.md.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import lcm


class Roots:
    """Cyclotomic ring for m = 8 or 16. Traces carry denominator m**2."""

    def __init__(self, m):
        assert m in (8, 16)
        self.m = m
        self.n = m // 2
        self.one = self.z(0, m*m)

    def z(self, k, c=1):
        idx = k % self.n
        return tuple(c*(-1 if k % self.m >= self.n else 1) if i == idx else 0
                     for i in range(self.n))

    @staticmethod
    def add(*vectors):
        return tuple(map(sum, zip(*vectors)))

    @staticmethod
    def scale(x, c):
        return tuple(c*a for a in x)

    def mul(self, x, y):
        a = [0]*self.n
        for i, u in enumerate(x):
            for j, v in enumerate(y):
                a[(i+j) % self.n] += (1 if i+j < self.n else -1)*u*v
        return tuple(a)

    @lru_cache(None)
    def inv(self, k):
        """m times the inverse of 1-z**k."""
        assert k % self.m
        v = self.add(*(self.z(j*k, self.m-1-j) for j in range(self.m)))
        assert self.mul(v, self.add(self.z(0), self.z(k, -1))) == self.z(0, self.m)
        return v

    @lru_cache(None)
    def point(self, ab, k, m=0, on_curve=False):
        a, b = ab
        num = self.z(k*m*(a+b))
        if on_curve:
            return self.scale(self.mul(num, self.inv(k*a)), self.m)
        return self.mul(num, self.mul(self.inv(k*a), self.inv(k*b)))

    def elliptic(self, k, m):
        v = self.inv(k)
        return self.mul(self.z(k*m), self.add(self.scale(v, m*self.m),
                                               self.mul(self.z(k), self.mul(v, v))))

    def fourier(self, traces):
        assert len(traces) == self.m
        result = []
        for j in range(self.m):
            v = self.add(*(self.mul(self.z(-j*k), t) for k, t in enumerate(traces)))
            assert not any(v[1:]) and v[0] % (self.m**3) == 0
            result.append(v[0]//(self.m**3))
        for k, t in enumerate(traces):
            assert self.add(*(self.z(k*j, v*self.m**2) for j, v in enumerate(result))) == t
        return tuple(result)


def pairs(a):
    return list(combinations_with_replacement(a, 2))


def order16():
    r = Roots(16)
    tangent = [2, 6, 10, 14]
    positive = [1, 5, 9, 13]
    negative = [3, 7, 11, 15]
    triples = list(product(product(tangent, positive), product(tangent, negative),
                           pairs(positive)))
    assert len(triples) == 2560
    triples = [row for row in triples if r.add(*(r.point(x,1) for x in row)) == r.one]
    assert len(triples) == 8
    passed = {}
    failed = []
    for triple, u in product(triples, product((2,6),(3,7))):
        def trace(k, m, curve=False):
            if k == 0:
                return r.z(0, 16**2*(8 if m else 1))
            if k == 8:
                return r.z(0, 16**2*((8 if curve else 6) if m else 1))
            points = triple[:2] if curve else triple
            if k % 2 == 0:
                points = points + (u, u)
            return r.add(*(r.point(x, k, m, curve) for x in points))
        if trace(2, 0) != r.one:
            continue
        assert all(trace(k, 0) == r.one for k in range(1,16))
        src = r.fourier([trace(k,2) for k in range(16)])
        if min(src) < 0:
            failed.append((triple+(u,),src))
            continue
        tgt = r.fourier([trace(k,2,True) for k in range(16)])
        assert min(tgt) >= 0 and (src[8],tgt[8]) == (1,0)
        weights = lambda a: tuple(i for i,t in enumerate(a) for _ in range(t))
        passed[triple+(u,)] = (weights(src),weights(tgt))
    assert len(failed) == len(passed) == 4
    assert set(passed) == {
        ((6,1),(6,15),(5,13),(2,3)), ((6,9),(6,7),(5,13),(2,3)),
        ((14,5),(14,11),(1,9),(2,7)), ((14,13),(14,3),(1,9),(2,7))}
    assert passed[((6,1),(6,15),(5,13),(2,3))] == (
        (0,2,4,5,6,8,10,14),(0,2,4,6,10,10,12,14))
    print("K7 order 16: 10240 candidates, 8 local rows, 4 nonnegative, 4 weight-8 defects")


def order8():
    r = Roots(8)
    pointwise, moving = {}, {}
    for row in product(pairs((1,5)), pairs((3,7)), product((1,5),(3,7))):
        def trace(k,m):
            if not k:
                return r.z(0, 8**2*(8 if m else 1))
            if k == 4:
                return r.z(0, 8**2*(2 if m else 1))
            pts = row + (((1,3),)*2 if k%2 == 0 else ())
            return r.add(r.elliptic(k,m), *(r.point(x,k,m) for x in pts))
        if all(trace(k,0) == r.one for k in range(1,8)):
            pointwise[row] = r.fourier([trace(k,2) for k in range(8)])
    assert pointwise == {((1,5),(3,7),(1,7)):(1,0,1,1,2,1,1,1)}
    odds = (1,3,5,7)
    for (a,b), q, normal in product(pairs(odds),pairs(odds),(1,3)):
        row = ((2,a),(2,b),q)
        def trace(k,m):
            if not k:
                return r.z(0, 8**2*(8 if m else 1))
            if k == 4:
                return r.z(0, 8**2*(2 if m else 1))
            pts = row + (((2,normal),)*2 if k%2 == 0 else ())
            return r.add(*(r.point(x,k,m) for x in pts))
        if all(trace(k,0) == r.one for k in range(1,8)):
            moving[row+(2*normal,)] = r.fourier([trace(k,2) for k in range(8)])
    assert moving == {((2,1),(2,7),(3,7),2):(1,1,2,1,1,0,1,1),
                      ((2,3),(2,5),(3,7),2):(1,0,2,1,1,1,1,1)}
    print("K7 order 8: fixed elliptic 36 -> 1 row, moving elliptic 200 -> 2 rows")


def discr_check():
    """Enumerate every isotropic subgroup in each small discriminant group."""
    rows = [(2,(2,)*4),(3,(3,)*3),(4,(4,4,2)),(4,(2,)*6),(5,(5,5)),
            (6,(6,3,2)),(8,(4,4,2,2)),(9,(3,)*4)]
    for d, mod in rows:
        elements = tuple(product(*(range(n) for n in mod)))
        iso = {x for x in elements if sum(Fraction((n-1)*a*a,n)
                                          for a,n in zip(x,mod)) % 2 == 0}
        zero = (0,)*len(mod)
        groups = {frozenset((zero,))}
        queue = list(groups)
        while queue:
            H = queue.pop()
            for x in iso - H:
                generated = frozenset(tuple((a+j*b)%n for a,b,n in zip(y,x,mod))
                                      for y in H for j in range(lcm(*mod)))
                if generated <= iso and generated not in groups:
                    queue.append(generated)
                    groups.add(generated)
        def full(H):
            return all(len({x[i] for x in H}) == n for i,n in enumerate(mod))
        assert max(map(len,groups)) == d
        assert all((len(H)==d) == full(H) for H in groups)
        assert d*(12-sum(Fraction(n*n-1,n) for n in mod)) == 12
        print(f"Du Val orders {mod}, isotropic subgroups {len(groups)}, "
              f"full {sum(map(full,groups))}, each full subgroup has order {d}")


def irregular_test():
    C,D = (1,2,3,4,4),(1,7,6,5,5)
    assert set(C)&set(D) == {1}
    assert sum(x%2 for x in C)==2 and sum(x%2 for x in D)==4
    print("Irregular example: branch counts 2 and 4")


def double_characters():
    """Sign characters of J are encoded by their three binary digits."""
    C,D = (3,5,6,7,7),(1,1,2,2,4,4)
    sign = lambda a,x: (a&x).bit_count()%2
    def curve_weights(row):
        return {a:sum(sign(a,x) for x in row)-2 for a in range(1,8)}
    c,d = curve_weights(C),curve_weights(D)
    H = (0,3,4,7)
    trivial = lambda a: all(not sign(a,x) for x in H)
    assert (sum(c.values()),sum(d.values())) == (6,10)
    assert (sum(c[a] for a in c if trivial(a)),
            sum(d[a] for a in d if trivial(a))) == (0,2)
    mixed = [(a,b,c[a]*d[b]) for a,b in product(c,d)
             if c[a]*d[b] and trivial(a^b)]
    assert sum(w for a,b,w in mixed) == 8
    assert all(not sign(a,x) for a,b,w in mixed for x in range(4))
    free = [x for x in range(4)
            if all((x^h) not in set(C+(0,)) or (1^h) not in set(D+(0,)) for h in H)]
    assert free == [1,2]
    print(f"Double cover: mixed H^2 weights {mixed}, free coset pairs {[(a,1) for a in free]}")


if __name__ == "__main__":
    order16()
    order8()
    discr_check()
    irregular_test()
    double_characters()
