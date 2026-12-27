"""Verify all Schur coefficient certificates over the rationals, Python 3.9+.

No geometry is inferred from the computation.  Each equality compares
homogeneous symmetric polynomials in the Chern roots.  The loop explicitly
checks both the Todd coefficient formula and the integral remainders.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from itertools import permutations

# (scale, volume coefficient, Miyaoka--Yau coefficient,
#  Hodge--Riemann coefficient, remaining Schur coefficients)
CERTIFICATES = {
    4: (10800, 13, 120, 0, (20, 0, 25, 0, 5)),
    5: (51840, 1, 60, 0, (24, 0, 36, 0, 84, 60, 36)),
    6: (29635200, 12, 5005, 9212,
        (1421, 4116, 0, 882, 2205, 3626, 0, 2744, 5047, 833, 0)),
}


def partitions(n, bound=None):
    if n == 0:
        yield ()
        return
    for m in range(min(bound or n, n), 0, -1):
        for tail in partitions(n - m, m):
            yield (m,) + tail


@lru_cache(None)
def todd_term(j):
    if j < 0:
        return Q(0)
    if j == 0:
        return Q(1)
    # The product with (1 - exp(-x))/x is 1.
    return sum(Q((-1)**(i + 1), factorial(i + 1)) * todd_term(j - i)
               for i in range(1, j + 1))


def coefficient_todd(shape):
    size = len(shape)
    total = Q(0)
    for p in permutations(range(size)):
        inversions = sum(p[i] > p[j] for j in range(size) for i in range(j))
        value = Q((-1)**inversions)
        for i, row in enumerate(shape):
            value *= todd_term(row - i + p[i])
        total += value
    return total


@lru_cache(None)
def skew_paths(shape, target=()):
    # Pieri multiplication by s_(1) in reverse.
    if len(target) > len(shape) or any(x > y for x, y in zip(target, shape)):
        return 0
    if target == shape:
        return 1
    result = 0
    for i, row in enumerate(shape):
        if i + 1 < len(shape) and row == shape[i + 1]:
            continue
        smaller = shape[:i] + ((row - 1,) if row > 1 else ()) + shape[i + 1:]
        result += skew_paths(smaller, target)
    return result


def verify(dimension):
    scale, volume, my, hr, remainders = CERTIFICATES[dimension]
    shapes = tuple(partitions(dimension))
    assert len(shapes) == len(remainders)
    c = Q(dimension, 2 * (dimension + 1))
    for shape, listed in zip(shapes, remainders):
        x = skew_paths(shape)
        y = skew_paths(shape, (1, 1))
        # s_(1,1)^2 = s_(2,2) + s_(2,1,1) + s_(1,1,1,1).
        z = sum(skew_paths(shape, small)
                for small in ((2, 2), (2, 1, 1), (1, 1, 1, 1)))
        correction = volume*x + my*(y-c*x) + hr*(z-2*c*y+c*c*x)
        remainder = scale*coefficient_todd(shape) - correction
        assert remainder == listed >= 0, (dimension, shape, remainder, listed)
        print(f"n={dimension}  {str(shape):20s}  remainder={listed}")


if __name__ == "__main__":
    for n in sorted(CERTIFICATES):
        verify(n)
    print("All 23 Schur coefficients agree.")
