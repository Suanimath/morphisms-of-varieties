"""Finite checks for the chapter on Torelli with a marked curve.

Use python3 -B theory/checks/check_marked.py. All calculations are over
integers, including the rounding of the smaller quadratic root. These
tests concern the numerical steps and examples, not geometric existence
or the extension of sections in the proof.
"""
from itertools import combinations
from math import comb, isqrt


def ceiling_root(n):
    return isqrt(n - 1) + 1 if n > 0 else 0


def deficit(s, ambient):
    """The sum of max(0, s-1-jR) for j >= 1 in st:commoncurve."""
    steps = (s - 1) // ambient
    return steps * (s - 1) - ambient * steps * (steps + 1) // 2


def section_bounds():
    for ambient in range(1, 101):
        for s in range(ambient + 1, 5 * ambient + 1):
            value = deficit(s, ambient)
            assert value == sum(max(0, s - 1 - j * ambient) for j in range(1, 6))
            assert value <= 2 * s
            if s <= 4 * ambient:
                # Even if s=4R, peeling off three hyperplanes leaves R
                # independent points, coverable by two further hyperplanes.
                assert (s - 1) // ambient + 2 <= 5
                assert 2 * value <= 3 * s - 2
                assert 1 + 5 * s + 2 * value < 8 * s
    assert deficit(25, 8) == 24
    assert deficit(40, 10) == 57 and deficit(32, 10) == 33


def marked_curve(k, r):
    """Worst case at the lower estimate chi >= 1, even for large k."""
    a = {1: 5, 2: 4}.get(k, 3)
    b = 2 if k == 1 else 0
    assert r >= (35 if k == 1 else 32)
    assert (a - 1) ** 2 * k >= 10
    assert r * r * k > 4 * (r * a * k - b)
    ambient = a * (a - 1) * k // 2 - 2
    d = a * a * k
    # t=NK lies on the increasing branch of rt-t^2/k <= rak-b.
    delta = (r * k) ** 2 - 4 * k * (r * a * k - b)
    t = (r * k - ceiling_root(delta)) // 2
    assert a * k <= t < r * k // 2
    assert t * (r * k - t) <= k * (r * a * k - b)
    assert (t + 1) * (r * k - t - 1) > k * (r * a * k - b)
    m_squared = r * r * k - r * (t + a * k) + b
    assert m_squared > 0
    # From the positive part of the Zariski decomposition.
    jl = r * k - ceiling_root(k * m_squared)
    cap = jl * jl // k
    assert 0 < jl < r * a * k and cap < 2 * d
    if k == 1:
        assert t == jl == 5 and m_squared > (r - 6) ** 2
        u, v = cap, d
    elif k == 2:
        assert jl <= 9 and cap <= 40
        u, v = cap, d
    else:
        assert 5 * jl < 17 * k and 3 * cap < 35 * k
        u, v = d, cap
    assert u <= 4 * ambient and v <= 5 * ambient
    bound = 1 + 5 * v + deficit(u, ambient) + deficit(v, ambient)
    assert bound < r * a * k
    return u, v, ambient, bound


def determinant(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - b[0] * (a[1] * c[2] - a[2] * c[1])
            + c[0] * (a[1] * b[2] - a[2] * b[1]))


def jet_relations():
    """Signed maximal minors and the twists in st:globalres."""
    for a in (3, 4, 5):
        r = 4 * a + 2
        # det P^1(aK) = (3a+1)K. Passing to the conormal adds aK.
        assert (3 * a + 1) + a - r == -1
        assert r + 1 - 3 * a >= 2
    columns = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    columns += [(s * s, 2 * s, 1 - s) for s in range(-4, 6)]
    for jets in combinations(columns, 4):
        minors = [(-1) ** i * determinant(*(jets[:i] + jets[i+1:]))
                  for i in range(4)]
        for row in range(3):
            assert sum(coef * jet[row] for coef, jet in zip(minors, jets)) == 0
        if jets[:3] == tuple(columns[:3]):
            assert minors[3] == -1


def examples():
    # The complete intersection of the nodes in st:node.
    def dimension(m):
        return comb(m + 3, 3) if m >= 0 else 0

    for ell in range(3, 101):
        rank = dimension(2 * ell - 4) - 3 * dimension(ell - 4)
        assert ell ** 3 - rank == dimension(ell) - 3

    # The common rational image and canonical sections in st:threshold.
    def pairing(g, character):
        return (g & character).bit_count() % 2

    def support(inertia):
        totals = {c: sum(pairing(g, c) for g in inertia) for c in range(1, 16)}
        assert set(totals.values()) == {2, 4}  # Spanning and zero sum.
        return {c for c, total in totals.items() if total == 4}

    first, second = (1, 2, 7, 11, 15), (5, 6, 7, 11, 15)
    left, right = support(first), support(second)
    assert left == {1, 2, 7, 11, 15} and right == {1, 2, 4, 11, 12}
    assert all(pairing(g, c) for g in set(first) & set(second) for c in (1, 2))
    assert all((a ^ b) not in (1, 2) for a in left for b in right)
    for x in first:
        for y in second:
            assert any(pairing(x, c) and pairing(y, c) for c in left & right)


def run():
    if not __debug__:
        raise SystemExit("Run this check without -O.")
    section_bounds()
    assert marked_curve(1, 35) == (25, 25, 8, 174)
    assert marked_curve(2, 32) == (40, 32, 10, 251)
    for k in range(1, 10001):
        for r in {35 if k == 1 else 32, 35, 36, 100}:
            marked_curve(k, r)
    print("Common-curve estimates including u=4R and the cases k=1,2 passed.")
    print("Marked-curve bounds checked through K^2=10000.")
    jet_relations()
    examples()
    print("Signed jet minors, node counts and the threshold characters passed.")


if __name__ == "__main__":
    run()
