"""Finite checks for sj:pinch, sj:hilbert and sj:lucas. Standard library only.

Rank reduction works over Q on the equations of a universal section squared.
The symbolic checks use integer polynomials. They test the formula separately
from the geometry that identifies this algebra with a local ring of maps.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb


def shifted_sum(p, q, factor=1, shift=0):
    out = list(p) + [0] * max(0, len(q) + shift - len(p))
    for i, value in enumerate(q):
        out[i + shift] += factor * value
    while len(out) > 1 and not out[-1]:
        out.pop()
    return out


def series(g, n, canonical=False):
    """Compute the root expression by the recurrence z^2=z+t."""
    assert n >= max(0, 4*g-4)
    r = n - 3*g + 3
    # U_r=(a^r-b^r)/(a-b), V_r=a^r+b^r
    prev, curr = ([0], [1]) if g % 2 == 0 else ([2], [1])
    for _ in range(r):
        prev, curr = curr, shifted_sum(curr, prev, shift=1)
    for _ in range(g//2):
        prev = shifted_sum(prev, prev, 4, 1)
    if n == 4*g-3:
        prev = shifted_sum(prev, [1], shift=g)
    elif n == 4*g-4:
        prev = shifted_sum(prev, [1], -1, g-1)
        if canonical:
            prev = shifted_sum(prev, [1], shift=g)
    return prev


def binomial(a, b):
    if b < 0:
        return 0
    if a >= 0:
        return comb(a, b)
    return (-1)**b * comb(b-a-1, b)


def riemann_roch(g, n, canonical=False):
    m = n-2*g+2
    answer = []
    for d in range(m//2 + 1):
        answer.append(sum(comb(g, j)*2**j*binomial(m-d-g, d-j)
                          for j in range(min(g, d)+1)))
    if m == 2*g-1 or (m == 2*g-2 and canonical):
        answer.append(1)
    return answer


def basis(g, n, twist):
    """Basis by pole order at infinity on y^2=x^(2g+1)-x+1.

    For twist=True replace one infinity by P=(0,1). The function
    (y+1)/x has a simple pole at P and none at (0,-1).
    """
    b = n-int(twist)
    if not g:
        assert not twist
        return [{(i, 0): 1} for i in range(n+1)]
    result = [{(i, 0): 1} for i in range(b//2+1)]
    result += [{(i, 1): 1} for i in range((b-2*g-1)//2+1)]
    if twist and b >= 2*g-1:
        result.append({(-1, 1): 1, (-1, 0): 1})
    return result


def quadratic_rows(g, functions):
    coeffs = defaultdict(lambda: defaultdict(int))
    for i, j in combinations_with_replacement(range(len(functions)), 2):
        for (a, b), v in functions[i].items():
            for (c, d), w in functions[j].items():
                n = v*w*(1 if i == j else 2)
                if b+d == 2:
                    for k, mult in ((2*g+1, 1), (1, -1), (0, 1)):
                        coeffs[a+c+k, 0][i, j] += n*mult
                else:
                    coeffs[a+c, b+d][i, j] += n
    return list(coeffs.values())


def algebra(g, n, twist=False):
    functions = basis(g, n, twist)
    h = len(functions)
    equations = quadratic_rows(g, functions)
    if not h:
        return [1]
    dims = [1, h]
    for d in range(2, h+2):
        pivots = {}
        for tail in combinations_with_replacement(range(h), d-2):
            for eq in equations:
                row = {tuple(sorted(key+tail)): Fraction(v)
                       for key, v in eq.items() if v}
                while row:
                    col = min(row)
                    a = row[col]
                    if col not in pivots:
                        pivots[col] = {k: v/a for k, v in row.items()}
                        break
                    for k, v in pivots[col].items():
                        row[k] = row.get(k, 0)-a*v
                        if not row[k]:
                            del row[k]
        q = comb(h+d-1, d) - len(pivots)
        if not q:
            return dims
        dims.append(q)
    raise AssertionError("expected the quotient to vanish above h")


def main():
    tested = 0
    for g in range(15):
        for n in range(max(0, 4*g-4), 4*g+60):
            for eps in (False, True) if n == 4*g-4 else (False,):
                assert series(g, n, eps) == riemann_roch(g, n, eps), (g, n, eps)
                tested += 1
    print("Hilbert series vs. Euler characteristics and boundary terms:", tested)
    for g, a, b in ((0, 0, 6), (1, 0, 7), (2, 4, 8), (3, 8, 10)):
        for n in range(a, b+1):
            for twist in (False, True) if g and n == 4*g-4 else (False,):
                dims = algebra(g, n, twist)
                assert dims == series(g, n, not twist), (g, n, twist, dims)
                print("  g =", g, "N =", n, "twisted" if twist else "", dims)
    # The trace of the two-state transfer matrix counts independent sets
    # on a labelled cycle. Compare with the elliptic quotient in each degree.
    for n in range(2, 16):
        counts = [0]*(n//2+1)
        for bits in product(range(2), repeat=n):
            if not any(bits[i-1]*v for i, v in enumerate(bits)):
                counts[sum(bits)] += 1
        assert counts == series(1, n)
    # Brute allocation of each coordinate to at most one of the jet sites.
    checked = 0
    for m, n in product(range(1, 6), range(1, 5)):
        allocations = set()
        for targets in product(range(4), repeat=m):
            allocations.add(tuple(targets.count(i)*n for i in range(3)))
        for orders in product(range(5), repeat=3):
            need = sum(q//n+1 for q in orders)
            exists = any(all(q < v for q, v in zip(orders, capacity))
                         for capacity in allocations)
            assert exists == (need <= m)
            checked += 1
    print("Independent-set counts up to degree 15 and jet allocations:", checked)


if __name__ == "__main__":
    main()
