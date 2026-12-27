"""Exact consistency tests for joint degrees, blowups, and wild local calculations.

These calculations test identities and small parameters. They do not establish
smoothness, existence, or boundedness theorems. Uses the standard library.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, prod


def compositions(total, n):
    if n == 1:
        yield (total,)
        return
    for j in range(total + 1):
        for part in compositions(total-j, n-1):
            yield (j,)+part


def growth():
    count = 0
    for n in range(1, 7):
        for v in range(16):
            b, u = divmod(v, n)
            answers = [prod(i+1 for i in a) for a in compositions(v, n)]
            assert max(answers) == (b+1)**(n-u) * (b+2)**u
            assert answers.count(max(answers)) == comb(n, u)
            count += 1
    return count


def chern_numbers():
    count = 0
    for p in (2, 3, 5, 7, 11, 13):
        for e in range(1, 6):
            q = p**e
            for r in range(e, e+9):
                P = p**r
                N = (p-1)*P-1
                t = (N+1)//q
                if t < (2 if e == 1 else 4):
                    continue
                alpha = 1-Fraction(1, q)
                first = 1-alpha*(N-1)
                second = 2-alpha*(N+1)
                assert min(first, second) > -(N-1)
                # Intersections in the orthogonal basis of total exceptional transforms.
                square = q*(4*alpha*(N-1)**2-2*first**2-2*N*(second-first)**2)
                assert square == 2*t*((q*q-1)*N - (2*q*q-2*q+1))
                c2 = 2*(N+1)
                assert square > 0 and (square+c2) % 12 == 0
                # Adjunction for the central and outer rational curves.
                assert -first+N*(second-first) == t-2
                assert q*(first-second) == q-2
                # Simultaneous strict slope inequalities.
                assert -2*(N-1)*N+2*N*(N+1) == 4*N
                red = -2*sum(Fraction(p-1, p**(j+1)) for j in range(e))
                assert red == -2*alpha
                for h in range(9):
                    # Product of ramification index and residue degree in all four columns.
                    if h == 0 and e == 1:
                        continue
                    eps = min(1,h)
                    m = min(e,h)
                    sep = (p**(h-m), p**m)
                    full = (p**(h-eps), p**(e-1+eps))
                    assert prod(sep) == p**h
                    assert prod(full) == p**(h+e-1)
                    assert all(big % small == 0 for small,big in zip(sep,full))
                count += 1
    return count


def plus(a,b,p):
    c = defaultdict(int,a)
    for i,j in b.items():
        c[i] += j
    return {i:j%p for i,j in c.items() if j%p}


def multiply(a,b,p):
    c = defaultdict(int)
    for r,u in a.items():
        for s,v in b.items():
            c[r+s] += u*v
    return {i:j%p for i,j in c.items() if j%p}


def times_monomial(a,i,c,p):
    return {s+i:j*c % p for s,j in a.items() if j*c%p}


def power(a,j,p):
    result = {0:1}
    while j:
        if j%2:
            result = multiply(result,a,p)
        j //= 2
        if j:
            a = multiply(a,a,p)
    return result


def derivative(a,p):
    return {s-1:s*j%p for s,j in a.items() if s*j%p}


def polar_terms():
    count = 0
    for p,e,m in product((2,3,5), (2,3), (2,3)):
        q = p**e
        P = q**m
        N = (p-1)*P-1
        # At least one lower term for every polynomial, with leading coefficient one.
        lin = {q**i:(1 if i in (0,m-1) else p-1) for i in range(m)}
        Z = power(lin, q, p)
        H = plus(Z,{P:-1},p)
        assert max(H) <= P//q
        phi, old = {}, {}
        for j in range(e):
            phi = plus(phi,times_monomial(power(Z,p**j-1,p),p**j,1,p),p)
            old = plus(old,{p**j*(P+1)-P:1},p)
        assert derivative(phi,p) == {0:1}
        # (Phi_L-x)^{1/p} has derivative L^{(q/p)(p-1)}.
        root = {i//p:c for i,c in phi.items() if i != 1}
        assert all(i%p == 0 or i == 1 for i in phi)
        assert derivative(root,p) == power(lin,(q//p)*(p-1),p)
        rhs = {}
        for d in range(1,p**(e-1)):
            i = 1
            while p**i <= d:
                i += 1
            assert p**(i-1) <= d < p**i
            assert p*P+p*(P-max(H))*d-p**i*(P+1) > N
            multiplier = times_monomial(power(H,d,p),-P*(d+1),(-1)**d,p)
            assert all(i%q == 0 for i in multiplier)
            # Substitute u^p-u=x^(P+1) into u^q-u^(p^i).
            for j in range(i,e):
                rhs = plus(rhs,times_monomial(multiplier,p**j*(P+1),1,p),p)
        assert plus(old,rhs,p) == phi
        count += 1
    return count


def tangent_profiles():
    count = 0
    for p,e,r in product((2,3,5,7), range(1,5), range(3,10)):
        d = p**e
        m = 2*d*(d-1)+1
        n = m*(r*(d-1)-2)
        assert (m-1)%d == 0 and n%m == 0
        for a in sorted(set([1,d//2,(d+1)//2,d-1,d,d+1,2*d+3]+[p**j for j in range(e+2)])):
            extra = (-a) % d
            fixed = (m*a+d-1)//d
            assert a*(m+1)-d*fixed == a-extra
            assert -a*n + d*(n//m)*fixed == (n//m)*extra
            assert (a>=extra)==(2*a>=d)
            if p==2 and 2*a==d:
                assert m%4==1 and fixed==(m+1)//2
                assert (m+2)*a-d*fixed == a < min(m,d)
                if d==2:
                    assert n//(2*m)+1 == r//2
            count += 1
        for D in (m+1,d+m,2*m+2*d,20*m, 20*m+1):
            left = (m*D+d-1)//d
            right = (m+1)*(D-1)//d
            assert right-left+1 >= Fraction(D-(m+1), d)-1
            assert left*d >= m*D
            assert right*d <= (m+1)*(D-1)
    return count


if __name__=="__main__":
    for check in (growth, chern_numbers, polar_terms, tangent_profiles):
        print(check.__name__, check(), "cases")
