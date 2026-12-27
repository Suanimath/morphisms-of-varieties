"""Finite checks for the Frobenius-profile chapter. No third-party dependencies.

1. Exhaust the stated small coefficient spaces over prime fields, letting
   T be the matrix giving the p-power relations in the additive kernel.
2. For low dimensions independently reduce monomials modulo the P_j and
   compute the length of the quotient by the p^i-th powers of the variables.
3. Exhaust the predicted closure inequalities in small partition boxes.
These checks have no role in the proof over an algebraic closure.
"""
from functools import lru_cache
from itertools import product, accumulate
from collections import Counter


def rank(vectors, p):
    """Gaussian elimination for row vectors over F_p."""
    pivots = {}
    for row in vectors:
        row = list(row)
        for i in range(len(row)):
            x = row[i] % p
            if x == 0:
                continue
            if i not in pivots:
                inv = pow(x, -1, p)
                pivots[i] = [(a * inv) % p for a in row]
                break
            row = [(a - x * b) % p for a, b in zip(row, pivots[i])]
    return len(pivots)


def row_map(matrix, p):
    def apply(vector):
        return tuple(sum(a * b for a, b in zip(vector, column)) % p
                     for column in zip(*matrix))
    return apply


def signature(n, b, coefficients, p):
    dimension = n * b
    eye = [tuple(int(i == j) for j in range(dimension)) for i in range(dimension)]
    # Order by generator first, then iterate. Over F_p the semilinear map is linear.
    rows = [eye[j*b + i + 1] if i + 1 < b else coefficients[j]
            for j in range(n) for i in range(b)]
    operate = row_map(rows, p)
    kernels = [0]
    power = eye
    for _ in range(dimension + 1):
        power = list(map(operate, power))
        kernels.append(dimension - rank(power, p))
        if kernels[-1] == kernels[-2]:
            break
    ds = [v - u for u, v in zip(kernels, kernels[1:])]
    assert n >= ds[0] and ds[-1] == 0 and ds == sorted(ds, reverse=True)
    profile = tuple(sum(a > n-1-j for a in ds) for j in range(n))
    assert sum(profile) == kernels[-1]
    for i, dim in enumerate(kernels):
        assert sum(min(x, i) for x in profile) == dim
    return profile, kernels


def lengths(n, b, coefficients, p, last):
    """Direct quotient-length computation using the monomial basis."""
    bound = p**b
    basis = list(product(range(bound), repeat=n))
    where = {m:i for i, m in enumerate(basis)}

    def translate(m, i, t):
        return m[:i] + (m[i]+t,) + m[i+1:]

    @lru_cache(maxsize=None)
    def reduce_monomial(m):
        if m in where:
            return tuple(int(i == where[m]) for i in range(len(basis)))
        j = next(i for i, a in enumerate(m) if a >= bound)
        reduced = translate(m, j, -bound)
        vector = [0] * len(basis)
        for ell in range(n):
            for s in range(b):
                coeff = coefficients[j][b*ell+s]
                if coeff:
                    term = reduce_monomial(translate(reduced, ell, p**s))
                    vector = [(x + coeff*y) % p for x, y in zip(vector, term)]
        return tuple(vector)

    for i in range(last + 1):
        products = (reduce_monomial(translate(m, j, p**i))
                    for m in basis for j in range(n))
        yield len(basis) - rank(products, p)


def small_matrices(n, b, p, direct):
    found = Counter()
    for coefficients in product(product(range(p), repeat=n*b), repeat=n):
        profile, kernels = signature(n, b, coefficients, p)
        if direct:
            actual = list(lengths(n, b, coefficients, p, len(kernels)-1))
            assert actual == [p**a for a in kernels], (n, b, p, coefficients)
        found[profile] += 1
    assert sum(found.values()) == p**(n*n*b)
    if n == 2 and b == 1:
        # Nilpotent Jordan types and rank-one matrices over the prime field
        # need not represent every geometric point, but their types agree.
        assert found[(1, 1)] == 1
        assert found[(0, 2)] == p*p - 1
        assert found[(0, 0)] == (p*p - 1)*(p*p - p)
    print(f"p={p} n={n} b={b}  {sum(found.values())} arrays, "
          f"{len(found)} profiles, direct lengths={direct}")


def partitions(n, total, lo=0):
    if not n:
        yield ()
        return
    for x in range(lo, total//n + 1):
        for tail in partitions(n-1, total-x, x):
            yield (x,) + tail


def transition(a, z):
    x = list(a)
    x[-1] += sum(z) - sum(x)
    while tuple(x) != z:
        i = next(i for i in range(len(x)) if x[i] != z[i])
        assert x[i] < z[i]
        j = next(j for j in range(i+1, len(x)) if x[j] > z[j])
        right = x.index(x[j])
        left = len(x) - x[::-1].index(x[i]) - 1
        assert x[left] + 2 <= x[right]
        x[left] += 1
        x[right] -= 1
        assert x == sorted(x)
        assert all(a <= b for a, b in zip(accumulate(x), accumulate(z)))


def check_poset(n, b):
    bound = n*b
    ptn = list(partitions(n, bound))
    table = {}
    for a in ptn:
        orders = tuple(accumulate(a, initial=0))
        ranks = tuple(sum(max(0,i-x) for x in a) for i in range(bound+1))
        assert ranks == tuple(max(i*j-s for j,s in enumerate(orders))
                              for i in range(bound+1))
        assert orders == tuple(max(i*j-y for i,y in enumerate(ranks))
                               for j in range(n+1))
        assert sum(sum(x > i for x in a)**2 for i in range(bound)) == sum(
            (2*(n-j)-1)*v for j,v in enumerate(a))
        for j, u in enumerate(orders):
            for h in range(1,bound+1):
                assert (u >= h) == any(ranks[i] <= i*j-h for i in range(1,h+1))
        table[a] = (orders,ranks)
    count = 0
    for a,z in product(ptn,repeat=2):
        u, v = table[a]
        w, s = table[z]
        allowed = all(i <= j for i,j in zip(u,w))
        assert allowed == all(i >= j for i,j in zip(v,s))
        if allowed:
            count += 1
            transition(a,z)
    print(f"n={n} b={b}  {len(ptn)} profiles, {count} allowed specializations")


if __name__ == "__main__":
    for data in [(2,1,2,True),(2,1,3,True),(2,2,2,True),
                 (3,1,2,True),(3,1,3,False),(4,1,2,False)]:
        small_matrices(*data)
    for data in [(1,5),(2,5),(3,4),(4,3),(5,3),(6,2)]:
        check_poset(*data)
    print("All exact Frobenius-profile checks passed.")
