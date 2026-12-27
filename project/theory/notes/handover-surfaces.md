# Recovering a minimal surface from a pluricanonical marking

Research audit of the smooth complex surface case, 27 December 2026 in Shanghai. The proof candidate is in `handover-surfaces.tex`. This is an integration note. The official source, generated chapters, PDF and site have not been altered by this audit.

## Starting point and result

The supplied manuscript on \(K^2=7\) works with the rational action of automorphisms, terminal involutions, quotient structure and line-bundle obstructions. The supplied fake quadric manuscript concerns the rational action for \(K^2=8\), including examples outside the bidisc class, with a nonconstant map from an elliptic curve. These two starting examples motivate distinguishing maps and automorphisms without assuming rational cohomology is faithful. Neither their numerical hypotheses nor a classification at small \(K^2\) is assumed in the proposed marked-curve theorem.

In the inherited `surfaces/torelli-surfaces.tex` the assertion labelled `st:canonical` gives a uniform sufficient exponent 17, with the sharper row values 17, 15, 14, 13, 12. The constant 20 in `st:etalearrow` is an illustrative global exponent. The infinitesimal theorem `st:kernel` assumes \(4a+2\), which is 22, 18, or 14. The global statement at 20 therefore does not by itself imply the local assertion at 20 in the \(K^2=1\) row. The inherited proof makes this distinction.

**Candidate global result.** Let \(r,s\ge11\), with no requirement of equality. For two smooth minimal complex projective surfaces of general type and smooth connected members of their \(r\)-canonical and \(s\)-canonical systems, an isomorphism of the abstract curves forces \(r=s\) and extends to a unique isomorphism of surfaces. Adjunction then recovers \(K^2\). Classical curve Torelli recovers the object from the principally polarized Jacobian. The sign ambiguity in Torelli does not provide an assertion concerning every specified isomorphism of abelian varieties. The final section of the manuscript proves the stronger assertion without recording the exponent. It uses the equal-exponent theorem for its last step.

**Candidate local result.** For every prescribed \(r\ge11\), the first-order kernel of the period map of the marked smooth proper pair is exactly the direct sum of the obstruction spaces for the individual exceptional \((-2)\)-curves. Thus the dimension equals the number of components and the tangent map is injective exactly for ample canonical bundle. The tangent result with a prescribed auxiliary polarization and the formal uniqueness assertion after marking the exceptional divisors inherit the same range by the existing proofs. The local and global proofs are logically independent except for explicit auxiliary facts about the bicanonical pencil and products of low degree.

**Sharpness.** For *each* \(1\le r\le10\) there is a smooth connected curve \(C_r\) and a one-parameter family of smooth canonically polarized surfaces with \(K^2=1\), in which the same \(C_r\) occurs in \(|rK|\). Infinitely many underlying surfaces are nonisomorphic, and a first-order deformation keeps \(C_r\) constant while moving the surface. The choices of \(C_r\) may depend on \(r\). This refutes all ten individual smaller universal exponents. It also gives the lower bound for a statement about all finite étale arrows since degree one is included. It does not settle optimality restricted to a proper subclass such as \(K^2=7,8\), to a general member of a particular system, or to arrows of degree strictly greater than one. The special obstruction in the lower bound comes from a hypersurface relation of weighted degree ten.

## Proof dependencies and checks

### Local argument

1. Replace only the vanishing part of `st:globalres` by Lemma `st:eleven` in the candidate. Keep the existing restriction and duality argument after setting \(B=K_W,t=r+1\). The proof of `st:residues` first bounds the length by the analytic de Rham spectral sequence, then uses the nonsingular intersection matrix for equality. The adjacent terms on the first page vanish by rational singularities and the projection formula. The matrix also identifies the transpose of the map to the obstruction spaces, including possible crossings of exceptional components.
2. Weighted columns \((e s,ds)\) transform by the same triangular matrix up to a scalar \(h^e\). Relations of four columns therefore have total twist \(1+\sum e_i\), including the contribution of \(K_W\). Only coefficients extend by normality across the singularities. No local freeness of \(\pi_*\Omega_S^1\) at a singularity is used. The map constructed on the resolution is defined on the kernel of the weighted evaluation, since the extra change-of-frame terms vanish there. Its target is torsion-free, which extends the vanishing of the relations. The kernel need not be locally free for the stated top-degree Serre duality.
3. The total weights of three sections with no common zero are at most ten. Twisting the Koszul complex by \(t\ge12\) gives the required multiplication, with all residual positive twists at least two. The second row at \(r=11\) needs the replacement of one independent bicanonical column by a tricanonical one. This puts the last images in \(V_1=0\), avoiding an incorrect inference from the possible constants in \(V_0\).
4. On a numerical Godeaux surface the bicanonical pencil has no fixed curve on the canonical model. Its Stein factorization after resolving base points has connected general fibre. Both facts follow from excluding a moving system of canonical degree one by the index theorem, parity, vanishing and Riemann–Roch. In the determinant calculation the function field of the pencil is therefore algebraically closed inside that of the surface. Two independent tricanonical sections in the determinant kernel would give a ratio from the pencil, so that division by a whole bicanonical fibre produces a forbidden canonical section. Thus the determinant image has dimension at least three. In weight eleven the possible constant alternating form is killed by three independent linear forms. The remaining degree-five columns are handled by the same rank-three image against a space of dimension at most two. These two separate steps are needed at the endpoint.
5. The existing argument that the marked relation stays valid to first order uses the restriction isomorphism with \(-2C\) as well as with \(-C\). Both follow from the improved vanishing. The normal bundle to \(C\) stays constant for gluing fields vanishing to order two. The injection of \(H^1(\mathcal O_S)\) into \(H^1(\mathcal O_C)\) then imposes the full divisor relation. The exceptional obstruction spaces measure smooth proper deformations. Requiring a lift of a particular ample bundle is the additional condition calculated by `st:polarized`.

### Global argument

1. Keep the inherited dual pencil evaluation sequence, the calculation of lost intersection for base points including infinitely near points, and the common-curve lemma. The proof uses the one-curve Castelnuovo bound and the bound for two curves together. In the second, the general hyperplane monodromy is the **product** of two symmetric groups, which suffices to make every choice with fixed cardinalities from each set independent. Transitivity on all points of the union is unnecessary. No use is made of later bounds using quadrics from the old proof of the exponent 17.
2. Lemma `st:threerelations` works with the full degree-two section space. This avoids a projective normality assumption on the chosen image. For \(j=3,4\) the borderline Koszul obstruction is removed by evaluating canonical forms at general points. With \(h^0(H)\ge p_g+4\) each coefficient is forced to vanish at at least \(p_g\) points. The induction then proves all homogeneous equations. Lemma `st:boundedpoles` uses a log resolution only for the fractional part in Kawamata–Viehweg vanishing. A section on the entire pulled-back divisor, including exceptional multiplicities, is used before pushing down and comparing on the original curve. Replacing that inverse divisor by its reduced part would not justify the extension.
3. For the ordinary tricanonical cases the dual pencil bundle gives a nonzero section of one of two twists by its positive Euler characteristic. At \(r=11\) the numerical coefficient \(\binom{r-6}{2}-9\) is already one. This avoids the strict instability test, which is unavailable when \(11<4\cdot3\). The resolved moving system has generic degree \(e\), image degree \(D\), canonical degree \(l=3k+u\), and loses at least \(ru\) in the sum of the base multiplicities. For \(e=1\) these same multiplicities add at least \(ru\) in adjunction. Both estimates are essential for the strict inequality controlling the second lift. The arithmetic is reproduced below. The tricanonical systems for the exceptional double-cover models \((K^2,p_g)=(1,2),(2,3)\) are deliberately excluded from this part.
4. In the small tricanonical cases and the Godeaux four-canonical case, birationality of a complete system alone would not justify its use on a specified curve. The finite birational map from the canonical model is an isomorphism at the generic point of that curve by the section-genus excess estimate, with upper bounds 5, 15, 10 in the three cases. A general section through an intersection with a curve in the singular locus is singular since the local embedding dimension drops by at most one. If the map on the marked curve instead had degree \(b\ge2\), its distinct branches already contribute at least \(rak(b-1)/b\) to the excess.
5. On the numerical Godeaux model the bicanonical base scheme is a length-four complete intersection, possibly nonreduced. The Koszul argument gives evaluation onto the whole scheme by \(4K\). Cancelling the common part of the two possible base divisors and applying duality on the marked curve forces a failure to separate a subscheme of length \(s+1\) if a residual divisor of length \(s>0\) remains. The dual extension is locally free by minimality at every socle and the curvilinear local presentation. The Bogomolov argument uses the positive square of \(T=rK-2N\) and the completed square on \(K^\perp\). It never uses nefness of \(T\). The resulting contradiction identifies the bicanonical line bundle on the marking. In the later nefness check, the exceptional numerical possibility \(KU=1,U^2=-3,LU=0\) would make \(L-U\equiv3K\), contradicting \(h^0(L)\ge7\).
6. The Godeaux exponents 11 and 12 need different end arguments. At 11 the line \(3L-C\) is \(K\) by restriction of the numerically trivial twist and vanishing. At 12 the 13-torsion root is inverted using \(4\cdot10\equiv1\bmod 13\). The polynomial-ring argument in the last case keeps the exceptional degree-eight module generator. Multiplicativity on the lower generators alone is insufficient. Multiplying by a nonzero tricanonical section after subtracting a multiple of \(x_3\) removes the coefficient of the degree-eight generator, and then cancellation in the integral section ring proves the missing identities.
7. For the double-cover models, the bicanonical lift at \((1,2)\) forces the same values of \(p_g,q\) on the source. Absence of nontrivial numerically trivial bundles there follows by applying Noether's inequality to the connected cyclic étale cover of a nontrivial torsion line bundle. At \((2,3)\) only numerical equivalence of the lifted canonical line to the actual canonical line is needed. In both cases the ring homomorphism need only reproduce the image by \(5K'\). The pullback need not be assumed globally generated in advance. Its moving degree and the target degree then force a birational map. Uniqueness uses the \(10K\)-minors, and holds once \(r>10\).

### Sharpness and degree ten

The degree-ten model of a surface with \(K^2=1,p_g=2,q=0\) in \(\mathbb P(1,1,2,5)\) is classical. The current argument uses it to vary the equation while fixing a curve. At the diagonal polynomial the Jacobian ideal is \((x^9,y^9,z^4,w)\). The monomial \(x^5y^5\) survives and admits factorizations of all prescribed positive degrees adding to ten. Openness allows smooth sections and a nonzero tangent class at the same time. Even degrees have a monomial nonzero at the single bicanonical-coordinate point with \(x=y=0\), and odd degrees have a monomial with nonzero first derivative there. Restricting the parameter to the smooth locus keeps both singular coordinate points of the ambient space off the surfaces. The free weighted coordinate changes describe all isomorphisms of the underlying surfaces, since all generator degrees are below ten. The tangent space to an orbit is the degree-ten part of the Jacobian ideal. Constancy of the Hilbert function of the complete intersection of the partial derivatives shows that transversality persists on an open line. An orbit meeting that line infinitely often would contain an open subset, which contradicts transversality. This establishes the assertion after forgetting the marking, beyond distinctness of marked pairs.

## References and integration

* `st:ml-xiao` refers to M. Mendes Lopes, [A note on a theorem of Xiao Gang](https://arxiv.org/pdf/math/0302321#page=2), Theorems 2.4 and 3.1. Theorem 3.1 as numbered here treats \(p_g=0\). For \(p_g>0\) the freeness in Theorem 2.4 and \((2K)^2>0\) already imply a two-dimensional image.
* `st:bcp` refers to I. Bauer, F. Catanese and R. Pignatelli, [Surfaces of general type with geometric genus zero, a survey](https://arxiv.org/pdf/1004.2583#page=12), Theorem 3.8. This is the summary of the classical pluricanonical mapping theorems used for the cases with \(3K\) and \(4K\) and the two exceptional double covers. In particular the theorem alone does not give the claimed freeness of \(3K\) at \((K^2,p_g)=(1,1)\). The product identity in the new proof supplies it.
* `st:horikawa` refers to G. Pearlstein and Z. Zhang, [A generic global Torelli theorem for certain Horikawa surfaces](https://api.algebraicgeometry.nl/Article/19040/2019-2-007.pdf#page=4), Algebraic Geometry 6 (2019), 132–147, Proposition 2.3 and Remark 2.4, with the classical model attributed to Horikawa. Their Torelli problem on the surface is distinct from the marked-curve problem here.
* `st:ss` refers to F.-O. Schreyer and I. Stenger, [An 8-dimensional family of simply connected Godeaux surfaces](https://arxiv.org/pdf/2009.05357#page=6), Lemmas 2.2 and 2.7. These give an alternative canonical ring argument at \(r=12\). The draft contains the separate proof using three sections and the Hilbert series.
* Existing references include [Lazarsfeld, Lectures on linear series](https://arxiv.org/abs/alg-geom/9408011) for instability and rational divisor vanishing, [Bauer on Zariski decompositions](https://arxiv.org/abs/0712.1576), [Entin on hyperplane monodromy](https://arxiv.org/abs/1805.05454), and the already cited deformation and curve Torelli results. Related reconstruction problems for ample divisors and curves on K3 surfaces have hypotheses differing from these. Searches did not identify an existing theorem with this same range and these two endpoint assertions. No priority conclusion follows from that fact.

For the research manuscript preserve the permanent labels of the earlier results. Either use the new theorem as a subsequent sharp refinement or retain `st:canonical` for the sharp statement, keeping a clear source of the separation result for \(a(k)K\), the common-curve lemma and the base-point inequality. Preserve the order of proof dependencies of the local lemma and the small canonical-pencil arguments. The example can be placed after the local theorem, before the global refinement. The old exponents in the graduate chapters 12, 34 and 35 identify explicit earlier sufficient results. They can remain as exercises or intermediate proofs, provided the sharp statement is clearly recorded. The finite étale arrow argument works unchanged for every fixed \(r\ge11\), since \(2a(k_Y)\le10\), the marking pulls back to a smooth connected marking, and the differential argument uses trace and lifting of the étale cover. Check any exposition of 20 as a joint bound carefully against the old local hypothesis.

## Arithmetic reproduction

This is a consistency check of the displayed boundary values and exact rational inequalities, independent of the estimates for the infinite tails in the proof. It uses Python 3.8 or later. The sample loops are secondary to the written proof.

```python
from fractions import Fraction as F
def delta(R,s):
    return sum(max(0,s-1-j*R) for j in range(1,s//R+1))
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
print('Boundaries and sampled degree constraints verified')
```

## Recovering an unrecorded exponent

The additional theorem `st:unknown-exponent` removes the common-exponent assumption. Assume \(11\le r<s\) and let \(k,k'\) be the respective canonical squares. Adjunction gives \(r(r+1)k=s(s+1)k'\), so \(k>k'\). The proof always lifts from the surface of smaller square to the one of larger square. With \(\gamma=(r+1)/(s+1)\) and \(\beta=s\gamma/r\), one has \(\gamma^2k=\beta k'\) and \(1<\beta<12/11\). This very small loss makes the degree estimates work even though the markings have unequal multiplicities.

* For a birational target system \(aK'\), an image of dimension one would force a section onto a curve of genus \(g(C)\), contradicting \(q(S)\le p_g(S)\le(k+4)/2\). The old simple count of fibres is insufficient when \(s/r\) is very large. The base loss \(rl-as k'\) is integral but \(u=l-a\gamma k\) can be fractional. The new numerical estimates consistently retain the rational value. The excess \(D-d\) can be positive, and the common-curve inequality is used with a separate slope bound in this case.
* For the double covers the first lift has \(Q=rl-2s\ge0\). By instability and the degree of the image \(Q\le2\). If \(Q=1\), the congruence contradicts \(r\mid 2s(s+1)\). If \(Q=2\), the improved estimate for \(l^2/k\) contradicts the loss. Thus \(L^2=d\) and the map to the rational surface is free of degree two. This argument needs only the low system on \(S'\), so it makes no assumption on the genus or irregularity of \(S\).
* The difference \(L-a\gamma K\) has negative square of absolute value less than \(d/11\). This bounds its intersection with every curve by the index theorem and adjunction. For a \((-2)\)-curve the resulting strict bound \(L\cdot U<1\) and integrality force zero, even without assuming ample canonical class. Consequently \(C-bL\) is nef and big with \(b=3\) on the cone and \(b=4\) on the plane. The anti-invariant section in degree \(b\) lifts, and the relation given by its square holds because \(2ba\gamma<r\). The normalized double covers have the same quadratic function field. All cases lead to a contradiction unless \(r=s\).
* The unknown-exponent argument concerns objects and is unaffected by the separate tangent-space analysis. One can now recover the entire marked finite étale arrow from the inherited polarized source Jacobian and differential subspace data for an unrecorded exponent in this range. The source curve first determines the exponent and its source surface, after which the previous argument applies as written. This statement still requires the chosen marking, and does not concern an unmarked surface with no curve data.

The saved TeX candidate, including this final section, compiled as an isolated 17-page excerpt using the research-volume preamble. In this isolated test the existing bibliography and cross-reference destinations outside the excerpt are absent by design.


```python
from fractions import Fraction as F
def delta(R,s):
    return sum(max(0,s-1-j*R) for j in range(1,s//R+1))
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
print('Variable exponents and double covers checked on',tested,'small target tuples')
```
