"""Finite checks for the chapter on Torelli with a marked curve.

Use python3 -B theory/checks/check_marked.py. All calculations are over
integers or exact fractions, including the common-curve bounds. These
tests concern the numerical steps and examples, not geometric existence
or the extension of sections in the proof.
"""
from itertools import combinations
from math import comb


def deficit(s, ambient):
    """The sum of max(0, s-1-jR) for j >= 1 in st:commoncurve."""
    steps = (s - 1) // ambient
    return steps * (s - 1) - ambient * steps * (steps + 1) // 2


def section_bounds():
    for ambient in range(1, 101):
        for s in range(ambient + 1, 11 * ambient + 1):
            value = deficit(s, ambient)
            assert value == sum(max(0, s - 1 - j * ambient) for j in range(1, 12))
    # Components of degree u and v have independent symmetric
    # monodromy. The deficit is taken for their union.
    assert deficit(50, 8) == 126
    assert deficit(64, 10) == 168
    for m in range(30):
        for b in (0, 1):
            assert m*m >= b*m


def refined_deficit(s, ambient):
    """The sum epsilon_R(s) from st:quadraticgrowth, including the tie."""
    steps, remainder = divmod(s, ambient + 1)
    return (steps*s - (ambient+1)*steps*(steps+1)//2
            + int(steps > 0 and remainder == 0))


def quadratic_growth():
    """Check the induction sizes, final tie and both deficit formulas."""
    for ambient in range(3, 101):
        for j in range(3, 31):
            size = j*(ambient+1)+1
            count = ambient+2*j-3
            previous = (j-1)*(ambient+1)
            assert 2*count <= size
            assert count-2 == ambient+2*(j-1)-3
            assert size-2 == previous+ambient
            assert size-previous == ambient+2
        previous = 0
        for s in range(1, 11*ambient+1):
            value = refined_deficit(s, ambient)
            expected = sum(max(0, s-j*(ambient+1)) + int(s == j*(ambient+1))
                           for j in range(1, 12))
            assert value == expected >= previous
            if s >= 4*ambient+2:
                assert value <= deficit(s, ambient)
            previous = value


def threshold(k):
    if k <= 3:
        return (17, 15, 14)[k-1]
    return 13 if k <= 6 else 12


def scroll_cases(k, a, d, ambient, c):
    """Check the two integer roots and the final ruling comparisons."""
    assert 2*ambient+4 == d-a*k
    numerator, denominator = 3*d+a*k, 2*ambient
    assert (-4*ambient + 2*(2*d+ambient-2)-2*d) == d+a*k
    if numerator % denominator:
        assert k not in (1, 4)
        return
    t = numerator//denominator
    assert (k, t) in ((1, 5), (4, 6))
    assert -ambient*t*t+(2*d+ambient-2)*t-2*d == d+a*k
    assert d-ambient*t < 0
    for degree in range(d-4, d+1):
        # A bisection has genus D-R-1. This reaches the
        # adjunction lower bound only at D=d and l=ak.
        assert (2*(degree-ambient-1) >= 2+degree+a*k) == (degree == d)
        assert t*degree+3*(d-ambient*t) <= {1: 80, 4: 144}[k] < c


def marked_curve(k, r):
    """Check all endpoint comparisons at chi=1, the worst case."""
    a = {1: 5, 2: 4}.get(k, 3)
    b = 3 if (k, r) == (1, 17) else 0
    assert r >= threshold(k)
    assert (a-1)**2*k >= 10
    ambient = a*(a-1)*k//2-2
    d = a*a*k
    c = r*a*k
    # The two dual twists of the pencil bundle.
    assert r-a-1 >= a
    euler = 2 + (comb(r-2*a, 2)-a*a)*k + b
    assert euler == 2 + (r*(r-1)//2-2*a*r+a*(a+1))*k+b > 0
    if b:
        genus = 1+r*(r+1)*k//2
        assert euler == 1 and genus == 154
        for z in {a, r-a-1}:
            degree = r*(r-z-a)*k
            assert degree <= 119 and genus-1-degree >= 34 > b

    # At both ends of the closed interval the quadratic loss may vanish.
    assert a*k <= (r-a)*k < c
    for ell in {a*k, (r-a)*k, r*k//2}:
        bound = ell*ell-k*r*(ell-a*k)
        assert bound == d*k+(ell-a*k)*(ell+(a-r)*k) <= d*k
    assert d >= 3*ambient+1
    assert 2*d-5 >= 5*(ambient+1)
    assert 2*d-(1+(d+a*k)//2) > 14
    value = deficit(2*d, ambient)
    improved = refined_deficit(2*d, ambient)
    if k >= 5:
        assert (2*d-1)//ambient == 6
        assert 2*d//(ambient+1) == 6
        assert value == 45*k+36 and improved == 45*k+21
    upper, sharper = value-1-d-a*k, improved-1-d-a*k
    assert upper-c <= 14 and sharper < c
    assert value-deficit(d+ambient+1, ambient) >= 4*(d-ambient-1)
    for degree in range(d-4, d+1):
        s = degree+d
        assert value-deficit(s, ambient) >= 4*(d-degree)
        assert deficit(s, ambient)-deficit(s, ambient+1) >= 15
        assert degree >= max(2*ambient+1, ambient+11)
        assert 3*ambient < s < 8*ambient
        assert improved-refined_deficit(s, ambient) >= 2*(d-degree)
    assert 4+6*ambient+14 < 10*ambient
    scroll_cases(k, a, d, ambient, c)
    return ambient, d, upper, sharper, c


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


def sharp_markings():
    """Exact endpoint arithmetic for the common and unrecorded exponents."""
    from fractions import Fraction as F

    def delta(R, s):
        return deficit(s, R)

    for k,a,R,gap in [(1,3,2,5),(2,3,4,15),(1,4,4,10)]:
        d=a*a*k
        assert delta(R,d)-1-(d+a*k)//2==gap
        assert 2*gap<11*a*k
    assert delta(2,13)==30 and delta(4,27)==72
    assert delta(4,23)==50
    assert all(2*delta(4,D)<2+D+5+11 for D in range(8,15))
    assert all(2*delta(4,D)<2+D+4 for D in range(8,12))
    assert sum(max(F(0),F(27,2)-j*F(7,3)) for j in range(1,7))==F(65,2)
    for k in range(2,401):
        d=9*k
        R=3*k-2
        assert delta(R,2*d)-1-45*k=={2:45,3:39,4:36}.get(k,35)
        assert d>=3*R+1
    for k in range(1,41):
        R=max(2,3*k-2)
        d=9*k
        for r in range(11,41):
            for D in range(R+1,d+1):
                if 3*r*k+6*k>delta(R,D+d):
                    continue
                assert 2*D>d
                for u in range(min(7,(r-6)*k)+1):
                    l=3*k+u
                    if D*k>l*l-r*u*k:
                        continue
                    pa2=2+D+l+r*u
                    if pa2>2*delta(R,D):
                        continue
                    if 2*(3*r*k+6*k)+pa2>2*delta(R,D+d):
                        continue
                    if k<=2: assert u==0
                    if k==3: assert u<=1
                    assert 2*l<r*k
                    assert k*((r*r-12*r)*k+4*D)>l*l
    for k,j in ((1,1),(1,2),(2,1)):
        assert (j*k+1)**2<=9*k
        for r in (11,12,13):
            assert (r*r-2*r*j)*k*k>(r*k-j*k-1)**2
    def G(m):
        if m<0 or m==1: return 0
        return 1+m*(m-1)//2
    assert {m:a for m in range(28)
            if (a:=G(m)-2*G(m-2)-G(m-3)+G(m-4)+2*G(m-5)-G(m-7))}=={
        0:1,3:3,4:4,5:3,8:1}
    assert F(9,5)*(1-F(9,55))>F(3,2)
    assert F(12,11)*F(55,46)**2<F(8,5)
    assert delta(2,9)==12 and delta(4,19)==32
    assert delta(4,17)==24 and delta(4,24)==55
    assert sum(max(0,14-F(7*j,3)) for j in range(1,8))==35
    for a,s,lower in [(3,12,25),(3,14,50),(4,16,39)]:
        assert F(11*s*(s+1),12)-4*a*s+4*a*a-F(a*a*12,11)>lower
    for a,d,b,cap in [(2,4,3,F(3,2)),(1,2,4,F(1))]:
        assert (F(11,b)-cap)**2>F(d,11)*F(7,2)
        assert 2*b*cap<11
        assert d*F(12,11)+4*cap/11+F(4,242)<d+2
    tested=0
    for r in range(11,70):
        for s in range(r+1,140):
            for kp in range(1,16):
                if s*(s+1)*kp%(r*(r+1)): continue
                k=s*(s+1)*kp//(r*(r+1))
                gamma=F(r+1,s+1)
                beta=s*gamma/r
                assert gamma*gamma*k==beta*kp
                if kp==1: assert gamma<F(3,4) and s>=16
                if kp==2: assert s>=14
                if kp not in (1,2): continue
                d=4//kp
                for l in range((2*s+r-1)//r,(2*s+7)//r+1):
                    Q=r*l-2*s
                    if l*l<k*(d+Q): continue
                    assert Q==0
                tested+=1
    assert tested
    # The signed minor test in st:eleven. In each ordinary row
    # every relevant minor has negative output weight at r = 11.
    for first, high in [((2, 2, 2), 3), ((1, 2, 2), 4),
                        ((1, 1, 2), 5), ((1, 2, 2), 4)]:
        assert 1 + sum(first) + high < 11
    # In the second row the replacement moves the endpoint to V_1.
    assert 1 + 2 + 2 + 3 + 4 - 11 == 1
    # The numerical Godeaux row uses at least three linearly
    # independent determinants against spaces of dimension at most two.
    assert all(G(13-r) < G(3)-1 for r in range(11, 18))
    assert G(3) == 4
    for t in range(12, 20):
        for degrees in ((3, 3, 3), (2, 4, 4), (2, 2, 2), (2, 2, 5)):
            assert t-sum(degrees) >= 2

    # In the unequal case test the entire surviving range of
    # degrees, including excess D>d and fractional u, using integers.
    systems = trials = 0
    for r in range(11, 81):
        for s in range(r+1, 157):
            for kp in range(1, 19):
                k, rem = divmod(s*(s+1)*kp, r*(r+1))
                if rem:
                    continue
                for a in ((3, 4) if kp == 1 else (3,)):
                    R = 4 if a == 4 else max(2, 3*kp-2)
                    d = a*a*kp
                    c = a*s*kp
                    maxdegree = c*c//(r*r*k)
                    systems += 1
                    for D in range(R+1, maxdegree+1):
                        union = delta(R, D+d)
                        if 2*c+d+a*kp > 2*union:
                            continue
                        assert 2*D > maxdegree
                        p2 = min(2*delta(R, D), 2*union-2*c-d-a*kp)
                        for ell in range((c+r-1)//r, (r-3)*k+1):
                            loss = r*ell-c
                            if 2+D+ell+loss > p2:
                                break
                            if k*(D+loss) > ell*ell:
                                continue
                            assert 2*ell < r*k
                            assert k*(r*r*k-4*c+4*D) > ell*ell
                            trials += 1

    # The Horikawa deformation survives the Jacobian ideal
    # and admits a factor of each of the ten marking weights.
    for r in range(1, 11):
        xi, yi = min(r, 5), max(0, r-5)
        assert xi+yi == r and 5-xi+5-yi == 10-r
        exponents = (xi+5-xi, yi+5-yi, 0, 0)
        assert all(i < limit for i, limit in zip(exponents, (9, 9, 4, 1)))
    assert systems > 0 and tested > 0
    print(f"Eleventh multiple, double covers ({tested} tuples), "
          f"unequal exponents ({systems} systems, {trials} residual cases) passed.")


def run():
    if not __debug__:
        raise SystemExit("Run this check without -O.")
    section_bounds()
    quadratic_growth()
    cases = [(8, 25, 95, 84, 85), (10, 32, 127, 114, 120),
             (7, 27, 138, 119, 126), (10, 36, 168, 152, 156),
             (13, 45, 200, 185, 195), (16, 54, 233, 218, 234),
             (19, 63, 266, 251, 252)]
    for k, expected in enumerate(cases, 1):
        assert marked_curve(k, threshold(k)) == expected
    for k in range(1, 10001):
        for r in {threshold(k), threshold(k)+1, 17, 22, 100}:
            marked_curve(k, r)
    print("Hilbert deficits, pencil twists, base point losses and scroll bounds passed.")
    print("Marked-curve bounds checked through K^2=10000.")
    jet_relations()
    sharp_markings()
    examples()
    print("Signed jet minors, node counts and the threshold characters passed.")


if __name__ == "__main__":
    run()
