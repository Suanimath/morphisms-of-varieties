"""Finite-field checks for the automorphism law and the jumping subspaces.

Requires python-flint. These are checks of the algebra over a few small
constant fields, separate from the argument that each map extends.
"""
from collections import Counter, defaultdict
from itertools import product
from flint import fq_default_ctx


def span(basis, scalars, zero):
    return [sum((c*x for c,x in zip(weights,basis)),zero)
            for weights in product(scalars,repeat=len(basis))]


def trace(x,n,p):
    out = 0*x
    for _ in range(n):
        out += x
        x = x**p
    return out


def check_group(p,r):
    P = p**r
    F = fq_default_ctx(p,4*r if p != 2 else 2*r,"u")
    z = F.gen()
    a = z**(P*P+1) if p!=2 else z
    mu = z-z**(P*P) if p!=2 else F.one()
    fp = [F(i) for i in range(p)]
    # Enumerate F_{P^2}, then its multiple W.
    elements = span([a**i for i in range(2*r)],fp,F.zero())
    assert len(set(elements)) == P*P and mu!=0
    W = [mu*t for t in elements]
    assert all(b**(P*P) == -b for b in W)
    roots = defaultdict(list)
    for x in elements:
        roots[x**p-x].append(x)
    choices = {b:roots[b**(P+1)] for b in W}
    assert {len(x) for x in choices.values()} == {p}
    assert sum(map(len,choices.values())) == p*P*P

    def rb(b,x):
        return trace(-(b**P)*x,r,p)

    def mul(g,h):
        b,s = g
        c,t = h
        return b+c, s+t+rb(b,c)

    identity = (F.zero(),F.zero())
    for b,c in product(W,W):
        g = (b,choices[b][0])
        h = (c,choices[c][-1])
        d,t = mul(g,h)
        assert t in choices[d]
        assert t-mul(h,g)[1] == trace(b*c**P-b**P*c,r,p)
        xt = z + b
        assert rb(b,xt)**p-rb(b,xt) == b*xt**P+b**P*xt
    for b in W:
        counts = Counter(rb(b,c)-rb(c,b) for c in W)
        assert len(counts) == (1 if b==0 else p)
        assert max(counts.values())*len(counts)==P*P
        for x in choices[b]:
            acc = identity
            for _ in range(p):
                acc = mul(acc,(b,x))
            if p==2:
                assert acc == (F.zero(),trace(b**(P+1),r,2))
            else:
                assert acc == identity
    print("group law and trace",p,r,p*P*P,"elements",P**4,"pairs of translations")


def check_subspaces(p,e,m):
    q = p**e
    P = q**m
    r = e*m
    F = fq_default_ctx(p,4*r if p!=2 else 2*r,"v")
    z = F.gen()
    a = z**(P*P+1) if p!=2 else z
    mu = z-z**(P*P) if p!=2 else F.one()
    basis = [mu*a**i for i in range(2*m)]
    scalar = a**((P*P-1)//(q-1))
    scalars = [F.zero()]+[scalar**i for i in range(q-1)]
    assert len(set(scalars))==q
    assert all(x**q==x for x in scalars)
    def form(b,c):
        ans = trace(b*c**P-b**P*c,m,q)
        assert ans**q==ans
        return ans

    # Construct a basis of symplectic pairs by successively orthogonalizing.
    pairs = []
    work = basis[:]
    while work:
        b = work.pop(0)
        j = next(j for j,c in enumerate(work) if form(b,c)!=0)
        c = work.pop(j)
        c = c / form(b,c)
        assert form(b,c)==1
        pairs.append((b,c))
        work = [x-form(x,c)*b+form(x,b)*c for x in work]
    for i in range((m-1)//2+1):
        selected = [x for pair in pairs[:i] for x in pair]
        selected.extend(x for x,y in pairs[i:m-1-i])
        assert len(selected)==m-1
        U = set(span(selected,scalars,F.zero()))
        assert len(U)==P//q
        radical = [x for x in U if all(form(x,b)==0 for b in selected)]
        assert len(radical)==q**(m-1-2*i)
        # Build the monic q-linearized polynomial by induction.
        coefs = [F.one()]
        def evaluate(x):
            return sum((coeff*x**(q**j) for j,coeff in enumerate(coefs)),F.zero())
        for x in selected:
            delta = evaluate(x)**(q-1)
            assert delta!=0
            coefs = [b-delta*c for b,c in zip([F.zero()]+[c**q for c in coefs],
                                             coefs+[F.zero()])]
        assert coefs[0]!=0 and coefs[-1]==1
        assert all(evaluate(x)==0 and x**(P*P)==-x for x in U)
        assert any(evaluate(x)!=0 for x in basis)

    if p==2:
        # Compare two abelian kernels of the same order and different exponents.
        fP = span([(a**(P+1))**j for j in range(m)],scalars,F.zero())
        assert len(set(fP))==P and all(x**P==x for x in fP)
        abelian = {x for x in fP if trace(x,m,q)==0}
        other = {x for x in fP if trace(a**(P+1)*x,m,q)==0}
        assert len(abelian)==len(other)==P//q and abelian!=other
        assert all(trace(x**(P+1),r,2)==0 for x in abelian)
        assert any(trace(x**(P+1),r,2)!=0 for x in other)
    print("jumping subspaces",p,e,m,"tested",1+(m-1)//2,"possible radical sizes")


if __name__=="__main__":
    for p,r in ((2,2),(2,3),(3,1),(3,2),(5,1)):
        check_group(p,r)
    for p,e,m in ((2,2,2),(2,2,3),(2,2,5),(3,2,3),(5,2,3),(2,3,3)):
        check_subspaces(p,e,m)
