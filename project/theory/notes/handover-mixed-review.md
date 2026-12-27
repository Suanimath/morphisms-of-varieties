# Integral automorphisms for the five mixed fake quadric components

Internal research candidate, 27 December 2026 in Shanghai. The complete proof is in `handover-mixed.tex`. It was compiled as an isolated excerpt with the research volume preamble in a temporary directory, with no overfull box. The bibliography keys below are proposed keys, pending integration.

## Claim and proof audit

Every mixed surface isogenous to a product with \(p_g=q=0\) has faithful action of \(\operatorname{Aut}(S)\) on \(H_1(S,\mathbb Z)\), equivalently on \(H^2(S,\mathbb Z)_{\mathrm{tors}}\). The optimal single test \(H^1(S,\mathbb Z/m)\) works uniformly on the four rigid components exactly when \(4\mid m\), and on all five exactly when \(8\mid m\). These statements include arbitrary branch positions in the two-dimensional family. They combine with the unmixed analysis for the weaker conclusion of faithfulness on integral cohomology. The unmixed dihedral example in the separate audit shows that the stronger test on \(H_1\) fails for that broader class.

* One has to allow all automorphisms of the covering curve that normalize its deck group. Restricting to central automorphisms without eliminating permutations of the branch points would miss a possible kernel, particularly on special branch configurations. The quotient \(\Pi\to G\) and the distinct positive branch labels in \(G_{\rm ab}\) give the elimination. The lift to a factor preserving transformation of the bidisc uses the mixed deck transformation, so the argument handles automorphisms presented initially by a swap.
* In the four rigid cases the argument with \(B\) on \(H_{\rm ab}\) deduces \(H^1(G/H,\widehat H)=0\) from freeness. The invariant central extension used to detect \(Z(H)\) is a sum of two extensions. Using just one shift representation would give \((XY)^4=Z\ne1\) and would fail to lift the orbifold group with unchanged inertia. Taking both copies and dividing by the diagonal sign cancels that obstruction. It gives a two-torsion bundle on the curve, and descent, verified by adjusting the linearization, gives a torsion bundle downstairs. This additional point is what allows a conclusion on first homology. The lifts in the extension detect both independent central involutions and their product.
* In the fifth case the argument derives its own normal form from the abstract \(D_4\times C_2^2\), the signature and freeness. It allows either of two exponents in the formula for \(t^2\). No assertion of existence of both exponents as distinct moduli data is needed. A finite character of order eight detects the remaining involution. The action on the full abelianization sends the class of a suitable lift of \(t\) to five times itself and fixes the factor preserving subgroup there. A computation only on the finite quotient witnessing the character would not prove triviality modulo four. The extra commutator argument in the corollary applies to the entire orbifold group.
* The reference to the torsion subgroup uses \(b_1=0\) and the exponential exact sequence. The product action is free and the descent of every linearized bundle used here is effective. All character lines are distinguished by constant units on the connected projective cover. The proof does not extrapolate any formula for numerical cohomology from the parity of the lattice.

## Sources and division of credit

* Use `st:bcgmixed` for I. Bauer, F. Catanese and F. Grunewald, [The classification of surfaces with \(p_g=q=0\) isogenous to a product of curves](https://arxiv.org/pdf/math/0610267#page=29), Pure Appl. Math. Q. 4 (2008), 547–586. Proposition 4.4, equations (31) and (32), gives the presentations used in the order 256 case. The four rigid components in Theorem 5.8 of this version require the subsequent addition below.
* Use `st:flmixed` for D. Frapporti and K.-S. Lee, [Divisors on surfaces isogenous to a product of mixed type with \(p_g=0\)](https://arxiv.org/pdf/1908.09330#page=7), Pacific J. Math. 318 (2022), 233–247. References to Theorems 2.4 and 2.7 and Table 1 use the arXiv numbering. This source records the action in minimal coordinates, all five components, their first homology groups and the attribution of the additional family to Frapporti.
* Use `st:dolginv` for I. Dolgachev, [Invariant stable bundles over modular curves \(X(p)\)](https://arxiv.org/pdf/alg-geom/9710012#page=5), Proposition 2.2. This is the classical surjectivity for invariant line bundles on a curve used in the general descent criterion. The specific application constructs the two-torsion bundle explicitly.
* D. G. Kim, [Parity of fake quadrics isogenous to a product of mixed type](https://arxiv.org/pdf/2612.24628#page=9), submitted on 15 December 2026. Lemma 3.1 gives an explicit instance of the order 64 data with \(t^2=ra\), from the [mixed tables, §1.13](https://pignatelli.maths.unitn.it/papers/TablesMixed.pdf). The lifting criterion is related to Kim's Corollary 2.11 and Proposition 4.1. The vanishing of \(H^1(G/H,\widehat H)\) for the four rigid components is already in that work by computation. The proof from freeness here is an alternative. Kim's aim is the parity of the lattice.
* F. Catanese and D. Frapporti, [Cohomologically or numerically trivial automorphisms of surfaces of general type](https://arxiv.org/pdf/2601.18389v1#page=11), Theorem 16, concerns unmixed quotients. The mixed statement here extends the range of the project independently of the dihedral correction. Searches for the above faithfulness or optimal modulus assertions did not locate a competing proof. This gives no assurance of priority.

## Finite consistency check

The following standard-library Python check verifies the order-eight character and both choices of the exponent allowed by the proof. It exhausts the 256 possible coordinate pairs in the lift computation for a single shift representation. The second copy interchanges the roles of the generators. This check supplements the proof, and uses no group identification database.

```python
from itertools import product
from functools import reduce
def mulD(x,y):
    i,j,a,b,q=x
    u,v,c,d,t=y
    return (i+(-1)**j*u)%4,j^v,a^c,b^d,q^t^(b*(u%2))
one=(0,)*5
R,S,A,B,Q=[tuple(int(i==j) for i in range(5)) for j in range(5)]
def D(*ls):
    return reduce(mulD,ls,one)
def mulP(x,y):
    u,v,e=x
    a,b,f=y
    if e:
        a,b=b,a
    return D(u,a),D(v,b),e^f
def P(*ls):
    return reduce(mulP,ls,(one,one,0))
vector=[S,D(S,A,B),D(S,R),D(S,R,A),B]
assert D(*vector)==one and all(D(x,x)==one for x in vector)
for j in (0,1):
    gens=[((R,R,0),2), ((S,D(S,B),0),0), ((A,A,0),0),
          ((B,D(R,R,B),0),0), ((Q,one,0),4), ((one,Q,0),4),
          ((one,D(R,A if j else one),1),1)]
    char={P():0}
    while True:
        length=len(char)
        for g in list(char):
            for x,t in gens:
                y=P(g,x)
                z=(char[g]+t)%8
                assert char.setdefault(y,z)==z
        if len(char)==length:
            break
    assert len(char)==256
    z=(D(R,R),one,0)
    tau=gens[-1][0]
    assert char[P(z,tau,z)]==5 and all(P(z,g,z) in char for g in char)
    for (u,v,f),a in char.items():
        if f:
            continue
        i,s,k,b,q=u
        assert v[:4]==((i+2*b)%4,s,k,b^s)
        assert a==(2*i+4*(q^v[4]))%8
    print('G64 j',j,'finite quotient',len(char),'character value on tau',
          char[tau], 'after conjugation',char[P(z,tau,z)])
def T(x,n):
    for j in range(n%4):
        x^=(x<<1)&15
    return x
def step(x,y):
    a,i=x
    b,j=y
    return a^T(b,i),(i+j)%4
def prod(*ls):
    return reduce(step,ls,(0,0))
def inv(x):
    return T(x[0],-x[1]),(-x[1])%4
def comm(x,y):
    return prod(x,y,inv(x),inv(y))
zero=(0,0)
sign=(8,0)
pairs=0
for a,b,p,q in product(range(0,16,2),range(1,16,2),(1,3),(0,2)):
    X,Y=(a,p),(b,q)
    C=comm(X,Y)
    U,V=comm(X,C),comm(Y,C)
    assert prod(X,X,X,X)==prod(Y,Y,Y,Y)==zero
    assert all(prod(w,w)==zero for w in (C,U,V))
    assert comm(X,U)==sign
    assert all(comm(x,y)==zero for x,y in
               ((X,V),(Y,U),(Y,V),(C,U),(C,V),(U,V)))
    pairs+=1
print('G256 lift tests for',pairs,'pairs')
X,Y=(0,1),(1,0)
assert prod(*([prod(X,Y)]*4))==prod(*([prod(Y,X)]*4))==sign
print('Both fourth powers give the diagonal sign')
```
