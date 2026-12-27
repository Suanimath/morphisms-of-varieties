"""Check the finite group calculation for the MacLane correspondence.

Encode a signed permutation on the eight lines modulo the common sign.
Block scalars of the substitution P are suppressed.  This is faithful
on <G,P_0> since P^2=rho^2 projectively and P rho P^-1=rho^-1.
All calculations are over finite permutation sets. Python 3.9+.
"""
from collections import Counter
from itertools import product


def canon(sign):
    return min(sign, 255 ^ sign)


def compose(f, g):
    s, p = f
    t, q = g
    return canon(s ^ sum(1 << p[i] for i in range(8) if t >> i & 1)), tuple(p[i] for i in q)


def inverse(f):
    s, p = f
    q = tuple(p.index(i) for i in range(8))
    return compose((0, q), (s, ident[1]))


def span(*generators):
    found, todo = {ident}, [ident]
    while todo:
        f = todo.pop()
        for g in generators:
            h = compose(f, g)
            if h not in found:
                found.add(h)
                todo.append(h)
    return found


def a(i):
    return 1 << (i % 4)


def b(i):
    return a(i) << 4


def shift(i):
    return (i // 4) * 4 + (i + 1) % 4


def double(g):
    return {compose(x, compose(g, y)) for x, y in product(G, G)}


ident = 0, tuple(range(8))
delta = a(0) ^ b(0), ident[1]
E = a(0), tuple(map(shift, range(8)))
P = 0, tuple([4 + (2 - i) % 4 for i in range(4)] + [(-i) % 4 for i in range(4)])
P0 = b(3), P[1]
P1 = a(0), P[1]
G, L = span(delta, E), span(delta, E, P0)
assert P1 in L and compose(P, P) == compose((0, E[1]), (0, E[1]))
assert (len(G), len(L)) == (64, 512)
assert compose(compose(P0, P0), inverse(compose(E, E))) == (canon(a(0) ^ b(3)), ident[1])
classes = [G, double((a(0) ^ a(2), ident[1])), double(P0), double(inverse(P0))]
classes.append(L.difference(*classes))
assert double(next(iter(classes[-1]))) == classes[-1]
assert [len(c) // len(G) for c in classes] == [1, 1, 2, 2, 2]
assert len(set.union(*classes)) == len(L)
assert all(double(inverse(next(iter(classes[i])))) == classes[j]
           for i, j in enumerate([0, 1, 3, 2, 4]))
print("Subdegrees: 1, 1, 2, 2, 2. Transpose interchanges the third and fourth.")
print("Composition, with each basis element encoded by one digit in order")
table = []
for A in classes:
    row = []
    for B in classes:
        counts = Counter(compose(a, b) for a in A for b in B)
        coeffs = []
        for C in classes:
            values = {counts[c] for c in C}
            assert len(values) == 1
            value = values.pop()
            assert value % len(G) == 0
            coeffs.append(value // len(G))
        assert sum(c * len(x) for c, x in zip(coeffs, classes)) * len(G) == len(A) * len(B)
        row.append("".join(map(str, coeffs)))
    print(" ".join(row))
    table.append(row)
assert table[0] == ["10000", "01000", "00100", "00010", "00001"]
