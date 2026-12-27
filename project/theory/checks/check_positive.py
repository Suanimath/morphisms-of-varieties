"""Finite cross-checks for positive-characteristic pullback fibres.

The binary checks concern subspace combinatorics, not geometric density
or descent. Run with Python 3.10 or newer. No external dependencies.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb


def triple_tests():
    """Enumerate active-index patterns at the boundary of the flat Kummer count."""
    count = 0
    for n in range(2, 5):
        for r in range(1, n):
            q, c = 2 * n - r, n - r
            full = (1 << (q + 1)) - 1
            active = [m for m in range(full + 1) if (full ^ m).bit_count() <= c]
            for x, y, z in combinations_with_replacement(active, 3):
                total = sum(m.bit_count() for m in (x, y, z))
                zeros = 3 * (q + 1) - total
                if x & y & z:
                    used = total - (x | y | z).bit_count() - 2
                else:
                    used = sum(max(0, m.bit_count() - 1) for m in (x & y, y & z, x & z))
                    assert c >= 2
                assert 0 <= used <= 2 * q
                assert 3 * n - (zeros + used) < r
                count += 1
    return count


def partitions(n, limit):
    if n == 0:
        yield ()
    for j in range(1, min(n, limit) + 1):
        for tail in partitions(n - j, j):
            yield (j,) + tail


def planes(d, h):
    """Unique reduced row echelon bases in binary row notation."""
    for pivots in combinations(range(d), h):
        free = [(i, j) for i, a in enumerate(pivots)
                for j in range(a + 1, d) if j not in pivots]
        for bits in product((0, 1), repeat=len(free)):
            rows = [1 << i for i in pivots]
            for (i, j), bit in zip(free, bits):
                rows[i] |= bit << j
            yield rows


def span(rows):
    points = [0]
    for row in rows:
        points += [x ^ row for x in points]
    return frozenset(points)


def has_line(rows, image):
    """Find U' of codimension one with TU in U' and kernel modulo U' of rank >= 2."""
    for mask in range(1, 1 << len(rows)):
        i = (mask & -mask).bit_length() - 1
        smaller = span(row ^ (rows[i] if mask >> j & 1 else 0)
                       for j, row in enumerate(rows) if j != i)
        if all(image[row] in smaller for row in rows):
            if sum(v in smaller for v in image) >= 4 * len(smaller):
                return True
    return False


def nilpotent_lines():
    """Verify ps:lrline at every stable proper nonzero binary subspace through dimension six."""
    count = 0
    for d in range(2, 7):
        for ptn in partitions(d, d - 1):
            starts = sum(1 << sum(ptn[:j]) for j in range(len(ptn)))
            image = [(v & ~starts) >> 1 for v in range(1 << d)]
            for h in range(1, d):
                for rows in planes(d, h):
                    points = span(rows)
                    if all(image[v] in points for v in rows):
                        assert has_line(rows, image), (ptn, rows)
                        count += 1
    return count


def square_coefficients():
    """Compute the graded ranks for all coefficients of the entire polynomial square."""
    count = 0
    for m in range(1, 8):
        equations = [[] for _ in range(2 * m - 1)]
        for i, j in combinations_with_replacement(range(m), 2):
            equations[i + j].append(((i, j), 1 if i == j else 2))
        for p in (2, 3, 5, 7):
            for degree in range(2, m + 2):
                pivots = {}
                for mon in combinations_with_replacement(range(m), degree - 2):
                    for equation in equations:
                        row = {tuple(sorted(mon + pair)): c % p
                               for pair, c in equation if c % p}
                        while row:
                            i = min(row)
                            a = row[i]
                            if i not in pivots:
                                pivots[i] = {j: b * pow(a, -1, p) % p
                                             for j, b in row.items()}
                                break
                            for j, b in pivots[i].items():
                                r = (row.get(j, 0) - b * a) % p
                                if r:
                                    row[j] = r
                                else:
                                    row.pop(j, None)
                actual = comb(m + degree - 1, degree) - len(pivots)
                expected = comb(m if p == 2 else m - degree + 1, degree)
                assert actual == expected, (m, degree, p, actual, expected)
                count += 1
    return count


def section_intervals():
    """Check the two cases of cor:linethreshold, including a pure final degree."""
    count = 0
    for p, g, s in product((2, 3, 5), range(1, 7), range(1, 6)):
        for q, m in product((1, p, p*p), range(1, 26)):
            n = m*q
            if n > 2*(s+1)*q:
                left, right = Fraction(n, g*(s+1)), Fraction(n-q, g*s)
            else:
                left, right = Fraction(q, g*(s+1)), Fraction(q, g*s)
            bound = Fraction(n, 2*g*s*(s+1)**2)
            assert right-left >= bound
            assert right//1 + (-left)//1 + 1 >= bound-1
            count += 1
    return count


def lifted_pairs():
    """Enumerate central extensions from the norm-trace form in ps:centrallifts."""
    count = 0
    for r, polynomial in ((2, 0b10011), (3, 0b1000011)):
        P = 2**r
        size = P*P

        def mul(x, y):
            result = 0
            while y:
                if y & 1:
                    result ^= x
                x <<= 1
                if x >= size:
                    x ^= polynomial
                y >>= 1
            return result

        def form(x):
            norm = x
            for _ in range(r):
                norm = mul(norm, norm)
            norm = mul(norm, x)
            trace = 0
            for _ in range(r):
                trace ^= norm
                norm = mul(norm, norm)
            return trace

        W = range(size)
        assert all(len({mul(x, y) for y in W}) == size for x in W if x)
        square = [form(x) for x in W]
        assert set(square) == {0, 1} and square.count(0) == P*(P-1)//2
        assert max(h for h in range(2*r+1) if any(
            not any(square[x] for x in span(rows)) for rows in planes(2*r, h))) == r-1
        # Upper triangular bilinear form with the specified diagonal.
        basis = [1 << i for i in range(2*r)]
        rows = [x*square[x] + sum(y*(square[x ^ y] ^ square[x] ^ square[y])
                                   for y in basis if y > x) for x in basis]
        def cocycle(x, y):
            return sum((z & y).bit_count() for b, z in zip(basis, rows) if b & x) % 2

        table = [[cocycle(x, y) for y in W] for x in W]
        assert all(table[x][x] == square[x] for x in W)
        for b, c in product(W, repeat=2):
            U = span([b, c])
            small = 0
            for i, j in product((0, 1), repeat=2):
                generators = ((b, i), (c, j))
                group = {(0, 0)}
                queue = list(group)
                while queue:
                    x, s = queue.pop()
                    for y, t in generators:
                        z = (x ^ y, s ^ t ^ table[x][y])
                        if z not in group:
                            group.add(z)
                            queue.append(z)
                assert len(group) in (len(U), 2*len(U))
                small += len(group) == len(U)
            assert small == (0 if any(square[x] for x in U) else len(U))
            count += 1
    return count


def small_thresholds():
    """Check ps:smallthreshold before and after contracting the two central curves."""
    count = 0
    for (p, t), e in product(((2, 1), (2, 2), (3, 2)), range(2, 10)):
        q = p**e
        N = t*q-1
        alpha = 1-Fraction(1, q)
        c, b = 1-alpha*(N-1), 2-alpha*(N+1)
        assert min(c, b) > -(N-1)
        assert -c + N*(b-c) == t-2
        square = q*(4*alpha*(N-1)**2 - 2*c*c - 2*N*(b-c)**2)
        assert square == 2*t*((q*q-1)*N-(2*q*q-2*q+1))
        c2 = 2*(N+1)
        if t == 1:
            assert N+1 == q and 1-q <= -3
            square += 2
            c2 -= 2
            if q == 4:
                assert (square, c2) == (42, 6)
        assert square > 0 and (square+c2) % 12 == 0
        count += 1
    return count


if __name__ == "__main__":
    print("Triple patterns through dimension four:", triple_tests())
    print("Stable subspaces in multichain types through dimension six:", nilpotent_lines())
    print("Graded ranks of polynomial square ideals through seven variables:", square_coefficients())
    print("Intervals with prescribed inseparable part:", section_intervals())
    print("Pairs of translations with all central lifts:", lifted_pairs())
    print("Small threshold intersection tables:", small_thresholds())
