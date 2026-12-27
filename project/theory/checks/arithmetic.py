"""Finite checks for ec:congruence, ec:mixed and the local estimates.

This file uses only the standard library. It tests algebraic identities
in the argument, not any comparison theorem or infinite asymptotic.
"""
from functools import lru_cache
from itertools import product
from math import comb


# Dual numbers modulo pi^2 = 5, with pi recorded by the second entry.
def add(x, y):
    return (x[0]+y[0]) % 5, (x[1]+y[1]) % 5


def mul(x, y):
    return x[0]*y[0] % 5, (x[0]*y[1]+x[1]*y[0]) % 5


def scale(c, x):
    return c*x[0] % 5, c*x[1] % 5


def plus(x, y):
    return tuple(map(add, x, y))


def times(a, x):
    return tuple(mul(a, c) for c in x)


zero = (0, 0)
one = (1, 0)
pi = (0, 1)
tau = (2, 2)  # -(1 + pi)/2
basis = ("", "x", "y", "xy")
Id, X, Y, XY = [tuple(one if k == j else zero for k in range(4))
                for j in range(4)]
# Compute the table from the trace relations in 1, X, Y, XY.
rules = {
    "xx": (("x", tau), ("", (-1, 0))),
    "yy": (("y", tau), ("", (-1, 0))),
    "yx": (("x", tau), ("y", tau), ("xy", (-1, 0)),
           ("", add(tau, scale(-1, mul(tau, tau))))),
}


@lru_cache(None)
def reduce_word(w):
    if w in basis:
        return (Id, X, Y, XY)[basis.index(w)]
    for sub, rule in rules.items():
        if sub not in w:
            continue
        a, b = w.split(sub, 1)
        result = (zero,) * 4
        for term, coeff in rule:
            result = plus(result, times(coeff, reduce_word(a+term+b)))
        return result
    raise AssertionError(w)


table = [[reduce_word(a+b) for b in basis] for a in basis]


def multiply(x, y):
    result = (zero,) * 4
    for i, a in enumerate(x):
        if a == zero:
            continue
        for j, b in enumerate(y):
            if b != zero:
                result = plus(result, times(mul(a, b), table[i][j]))
    return result


def check_quaternion():
    for x, y, z in product((Id, X, Y, XY), repeat=3):
        assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
    inverse = {}
    for x in (X, Y, XY):
        z = Id
        for _ in range(4):
            z = multiply(z, x)
        inverse[x] = z
        assert multiply(z, x) == Id
    comm = multiply(multiply(XY, inverse[X]), inverse[Y])

    def conjugate(t, x):
        return multiply(multiply(t, x), inverse[t])

    # Change basis independently of the structural constants for U,V,W.
    U = plus(X, times(scale(-3, tau), Id))
    V = plus(Y, times(scale(-3, tau), Id))
    W = times((3, 0), plus(XY, times((-1, 0), multiply(Y, X))))
    a = add(mul(tau, scale(4, tau)), (-1, 0))
    b = add(scale(3, tau), scale(-4, mul(tau, tau)))
    assert a[0] == b[0] == 0 and (a[1]**2-b[1]**2) % 5 != 0
    coordinates = {}
    for c, d, e, f in product(range(5), repeat=4):
        x = plus(plus(Id, times((0, c), U)),
                 plus(times((0, d), V), times((e, f), W)))
        coordinates[x] = (c, d, e)
    assert len(coordinates) == 625
    assert coordinates[comm][2] == 2
    shifts = {X: (-2*b[1], 2*a[1]), Y: (-2*a[1], 2*b[1])}
    for x, (c, d, e) in coordinates.items():
        for t, (h, k) in shifts.items():
            assert coordinates[conjugate(t, x)] == ((c+e*h) % 5, (d+e*k) % 5, e)
    generators = [comm, conjugate(X, comm), conjugate(Y, comm)]
    found, stack = {Id}, [Id]
    while stack:
        x = stack.pop()
        for y in generators:
            z = multiply(x, y)
            assert coordinates[z] == tuple((a+b) % 5 for a, b in
                                            zip(coordinates[x], coordinates[y]))
            if z not in found:
                found.add(z)
                stack.append(z)
    assert len({coordinates[x] for x in found}) == 125
    print("Quaternion order modulo 5:", len(coordinates),
          "forms, 125 images in the additive quotient.")


def rank(rows, p):
    pivots = {}
    for row in rows:
        v = [t % p for t in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                inv = pow(v[j], -1, p)
                pivots[j] = [t*inv % p for t in v]
                break
            v = [(x-v[j]*y) % p for x, y in zip(v, pivots[j])]
    return len(pivots)


def check_coinvariants():
    # F5[A] = F5[u,v]/(u^5,v^5). Check the whole ideal, including
    # all terms above degree four, by multiplying by every monomial.
    directions = [(1, 0), (0, 1), (1, 1)]

    def theta(w):
        x, y = w
        return (x+3*y) % 5, (2*x+4*y) % 5

    def lines(vs):
        return {(t*x % 5, t*y % 5) for x, y in vs for t in range(1, 5)}

    A = list(product(range(5), repeat=2))
    active = lines(directions)
    assert active.isdisjoint(map(theta, active))
    all_lines = active | {w for w in A if theta(w) in active}
    assert all_lines == set(A) - {(0, 0)}
    rows = []
    for x, y in all_lines:
        # (a-1)^4 = sum_{t=0}^4 a^t
        norm = {(i, j): sum(comb(t*x % 5, i)*comb(t*y % 5, j)
                            for t in range(5)) % 5 for i, j in A}
        assert all(norm[w] == 0 for w in A if sum(w) < 4)
        for u, v in A:
            rows.append([norm.get((i-u, j-v), 0) for i, j in A])
    dim = sum(i+j >= 4 for i, j in A)
    assert rank(rows, 5) == dim == 15
    print("Six directions generate every one of the 15 monomials in I^4.")


def check_balls():
    for q in [3, 5, 7, 9, 11, 25, 31, 97, 101]:
        for r in range(1, 12):
            size = 1+(q+1)*sum(q**j for j in range(r))
            if r == 1:
                assert size == q+2
            assert q**r <= size and size*(q-1) <= q**r*(q+1)
            assert size*q**3 <= q**r*(q+2)*(q**2+2)
            cost = ((q**3-q)//2)*q**(3*(r-1))
            assert 2*cost == (q+1)*q*(q-1)*q**(3*r-3)
    print("Closed balls and tripod indices checked at 99 local levels.")


if __name__ == "__main__":
    check_quaternion()
    check_coinvariants()
    check_balls()
