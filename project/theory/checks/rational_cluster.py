
"""Exact certificate for the (8,8) curve and its four triple points.

Use Python 3 and SymPy 1.14. All the input is here. No search, modular
lifting or numerical approximation is needed to reproduce the certificate.
"""
from sympy import (Matrix, Poly, Rational, diff, discriminant, expand, gcd,
                   symbols)

x, y, t, u = symbols("x y t u")
coefficients = [
    -146484375, -45312500, 26312080,
    -99930, 3976200, 3024260, 33000960,
    -90900, -293104, -67000, -454000, 537600, -4998656,
    -7, -18100, 47750, -12500, 15625, 81408, -76800, 192000,
]


def basis():
    """Order by larger exponent, symmetric row then alternating row."""
    for j in range(0, 9, 2):
        for i in range(0, j + 1, 2):
            yield x**i*y**j + (x**j*y**i if i != j else 0)
        for i in range(1, j - 1, 2):
            yield x**i*y**(j-1) - x**(j-1)*y**i


P = 1 + t
Q = 3 - 2*t + Rational(15, 8)*t**2 - Rational(135, 64)*t**3


def jet(f):
    expansion = Poly(expand(f.subs({x: P, y: Q+u})), t, u)
    return [expansion.nth(i, j) for j in range(3)
            for i in range(4*(3-j))]


def check():
    B = list(basis())
    assert len(B) == len(coefficients) == 21
    F = sum(a*f for a, f in zip(coefficients, B))
    assert expand(F.subs({x: y, y: -x}, simultaneous=True)-F) == 0
    assert Poly(F, x, y).degree_list() == (8, 8)
    assert all(Poly(F, x, y).nth(i, j) for i in (0, 8) for j in (0, 8))

    # Primitivity, one irreducible fibre, and a smooth point mod 11.
    Fy = Poly(F, y)
    assert gcd(Poly(Fy.LC(), x, modulus=11),
               Poly(Fy.TC(), x, modulus=11)).degree() == 0
    g = Poly(F.subs(x, 0), y, modulus=11).monic()
    assert g == Poly(y**8+y**6+4*y**4+5*y**2-1, y, modulus=11)
    z = Poly(y, y, modulus=11)
    for i in range(4):
        z = (z**11) % g
    assert z == Poly(-y, y, modulus=11)
    assert F.subs({x: 1, y: 4}) % 11 == 0
    assert diff(F, y).subs({x: 1, y: 4}) % 11 == 9

    # The transformed equation has order 12 and meets the exceptional
    # curve of the fourth blowup transversally in three separate points.
    G = expand(F.subs({x: P, y: Q+t**4*u}))
    assert not any(G.coeff(t, i) for i in range(12))
    r = 536870912*u**3-3899392000*u**2+9424000000*u-7591796875
    assert expand(64*G.coeff(t, 12)-25*r) == 0
    assert discriminant(r, u) == -(2**59)*(5**22)
    # Riemann-Hurwitz: the remaining sixteen simple branch points.
    f4 = 35*x**4+10*x**2+147
    f12 = (1225*x**12-19150*x**10+634495*x**8-5824420*x**6
           +25791543*x**4-776750*x**2-932575)
    residual = (x**2-1)*(x**2-9)
    assert expand(discriminant(F, y) +
                  2**100 * 5**39 * residual**24 * f4*f12) == 0
    h = Poly(f4*f12*residual, x, modulus=11)
    assert h.degree() == 20 and gcd(h, h.diff()).degree() == 0

    # Fix the coefficient of x^8 y^8, and use common dilation to fix x=1.
    assert B[17] == x**8*y**8
    linear = [jet(f) for f in B]
    M = Matrix(linear).T
    assert M*Matrix(coefficients) == Matrix.zeros(24, 1)
    extra = [jet(diff(F, y)*(x-1)**j) for j in range(4)]
    J = Matrix(linear[:17]+linear[18:]+extra).T
    assert J.shape == (24, 24)
    assert J.to_DM().det() == 2**70 * 5**89
    print("OK: invariant integral (8,8), four clusters, residual "
          "branch of degree 16, determinant 2^70 * 5^89")


if __name__ == "__main__":
    check()
