# Independent review of the prescribed-locus series

I reviewed the six manuscripts named below, the bounded-source
norm argument, the graph and degree reductions, and the Stein
factorization used in the final corollary. I found no
counterexample to the main algebraically closed field statements.
The qualifications below are important for readers reconstructing
the proofs. A sharper exponent is proved at the end of this note.

## Changes worth making before integration

1. In prescribed-marked.tex take D to be a positive integer,
   or use its integral part in the definition of m. The
   expression for the power of L currently accepts an
   unspecified positive D. The bound remains valid with
   D replaced by its integral part, also for D less than one.
2. In the same file retain the exact open and closed degree
   condition after replacing S by W. If the finite map
   p from S to W has degree e, impose
   \(eP^{k-1}g^*\mathcal O(1)\le m^{k-1}D\).
   The weaker upper bound in the text suffices for counting,
   but does not by itself identify the exact scheme claimed
   in the bounded-family assertion. There are finitely many
   possibilities since \(eP^k=m^k b\). One may take the
   appropriate union of loci with specified mixed degree
   in the relative graph schemes before taking affine charts.
3. In prescribed-maps.tex read smooth projective curves as
   connected, and families of nonconstant maps as families
   with every geometric fibre nonconstant. These follow from
   the stated integral-source convention. Without connectedness
   one can have a constant component taking values outside Z.
4. In prescribed-lengths.tex the bound \(2s^2 M\) proved in
   pl:powers is a bound on generators of the homogeneous
   equations as an ideal *sheaf*. Chart generation and exclusion
   of the locus with all X-coordinates zero prove exactly this.
   They do not assert a bound on the generators of the saturated
   homogeneous ideal as a graded module. The proof of pl:main
   only needs the ideal sheaf version. It would help to make
   that convention explicit at the choice of g in
   prescribed-locus.tex. On the two recursion charts in
   pl:powers one takes only \(h=0,1\).
5. For the finite type verification at the end of pl:marked,
   the charts used in the marked case need only cover the
   fixed open of projected maps with \(X_0(g(w))\ne0\).
   The whole solution lies there. The Jacobian determinant
   inverted on this open in the marked construction is a
   nonzero scalar because the value is fixed. Thus the chart
   equations really are uniformly bounded polynomials in the
   projected chart variables. The stratum of the source
   parameter may be reduced throughout. The schemes of maps
   and of solutions must retain their nilpotents, as in the text.

## Checks on the six arguments

### prescribed-locus.tex

The two rank counts work when the characteristic divides
\(\delta\) or \(e+\delta\). In the first count the independent
linear data are the values of the coefficients and their
directional derivatives, with nonzero diagonal factors \(x_j\).
The vector being tested is a tangent vector of the target.
It need not be the derivative of the curve map. In the conormal
count one tests all functionals on the ambient ideal fibre
first and imposes the r equations for descent afterwards.
The dimension of this fibre really is \(\mu+N-m\) even on a
nonreduced stratum, by adjoining the independent transverse
variables to the local ideal. Frame changes add multiples of
rows already selected. The common denominator vector has no
base point on the whole normalizing curve, including points
mapping to Z. This proves positivity on all line quotients,
including those from inseparable maps. Nefness on the
projectivization of the coherent conormal sheaf uses the
normalization of integral curves and is unaffected by reduction.

For comparison, [Xie, Theorem 1.3](https://arxiv.org/pdf/1510.06323#page=4)
explicitly treats infinite fields. The prescribed scheme and
its conormal inequality are separate requirements here.

### prescribed-maps.tex and prescribed-fibres.tex

The small-extension defect is a morphism out of the actual
conormal module, even when the embedding into V fails to be
regular. Vanishing is checked on a general reduced integral
curve and its normalization. Characteristic p does not affect
the small-extension induction. A nonconstant finite map of
smooth curves factors through relative Frobenius on the source,
so the genus comparison survives inseparability. In the
degree argument the reduced general linear section has the
original degree because intersection multiplicities at its
generic points are one. Embedded points do not change that
degree.

[Poonen, Theorem 1](https://math.mit.edu/~poonen/papers/curveaut.pdf#page=1)
applies in every genus at least three over an algebraically
closed field of arbitrary characteristic. The additional fact
needed for the scheme of endomorphisms is the separate
vanishing of \(H^0(T_B)\). Constant families to arbitrary P are
controlled by direct image of the structure sheaf, so an
infinitesimal change of P is retained. The Witt ring lift of
the complete intersection works since the Jacobian minors
on the special fibre give smoothness on a neighbourhood and
properness excludes any remaining closed bad locus.
Weak Lefschetz in degree two and the trace isomorphism on
the curve give exactly the integral degree test.

### prescribed-jets.tex

The coefficient algebra need not be flat over the marked
divisor. No step requires it to be flat. At an input occurring
at indices \(i(0),\ldots,i(a-1)\), multiplication by the
local parameter uses the given homomorphism from one
coefficient algebra to the next. Associativity also holds if
a homomorphism has a kernel. The map to the truncated
coefficient algebra is surjective as a map of sheaves because
the other map in the fibre product is surjective. This
suffices for the coefficient test on arbitrary schemes.

On a punctured family, a local section of the final finite
algebra has poles of order bounded by D, since multiplying
by the ideal of D puts it in the kernel part of the
fibre product. This part need not inject after pullback to
the test scheme. Its original sections still have regular
images under the family homomorphism, and schematic density
of the complement of D gives uniqueness. Thus
\(h^0(\mathcal O_B(D))=1\) gives descent over nonreduced bases.
In the reverse direction the dual-number fibre forces the
entire tangent space to be one-dimensional because the
cohomological fibre is open and closed. The multiplication
test really is injective even if the map is inseparable.

The assertion is about factorizations through the prescribed
finite arrows. Scheme-theoretic images require the additional
schematic dominance already noted. As a stress test, when
the first arrow kills a component of the target, vertical
pieces can appear over the marked divisor in the pushout
scheme. Degree-d maps are sections over B, so these pieces
cannot contribute a new degree-d component.

### prescribed-lengths.tex

In pl:upper the ambient projective bundle is smooth and the
number of equations is immaterial. Taking general linear
combinations drops the local dimension at each isolated
point until a system of parameters is obtained. Its quotient
length equals the local intersection multiplicity since the
ambient local ring is regular. At positive-dimensional
components of the base locus one can stop tracking the
corresponding cycles. Such components do not meet any
isolated point of the base locus. The projective bundle
formula gives the stated polynomial dependence on N.

For pl:jetupper, write \(C=c(\Delta-1)\). A product of h
old jet entries at total order j has numerator degree at most
\((2j-h)C+h\). The Taylor coefficient, denominator clearing
and adjugate contribute at most
\((\Delta-h)+(h-2)C+(c-1)(\Delta-1)\), giving
\((2j-1)C+1\). The linear term in the new free entries has
an equally good bound. Only coefficients of ordinary powers
are extracted. This includes the cases where the
characteristic is at most d. The case \(c=0\) has no
elimination step. On the divisor parameter space all
restriction injections are injections of vector bundles with
locally free cokernel by the degree test. The inverse on the
chosen open is defined over every test scheme. Hence the
recovered intersection is scheme-theoretic at all the
isolated maps simultaneously.

### prescribed-marked.tex

The relative integrality argument uses reducedness of
the special fibre of the source times a trait. It applies
to a nonnormal integral source over an algebraically closed
ground field, since that source is geometrically integral.
The marked postcomposition is a monomorphism because its
lifts agree in an open neighbourhood of the marked section
and that open is schematically dense on the source product.
For arbitrary bases it suffices to take the locally Noetherian
universal pair of lifts.

The order-\(ja\) test for \(P^j\) does not require a smooth
marked source point. A general hyperplane through it can
avoid containing any positive-dimensional component of the
successive intersections or of the zero divisor. The pullback
of its maximal ideal to a normalized branch has positive order.
The injection of spaces of sections over the ground field
persists over nilpotent coefficient rings. The variable
line bundle is handled by multiplying by the generators
\(\eta_\alpha\) and checking their relations in the two
fixed twists with base change. Thus one never has to assume
base change for the potentially jumping space of sections
of the variable bundle itself.

The cofactors in the jet recovery have degree at most
\(c\Delta\) in the target value. At each of the boundedly
many nilpotent filtration steps, only products of boundedly
many increments occur. Thus the degree in that value stays
linear in \((c+1)\Delta\) before imposing the target
equations, and the degree in the projected chart variables
is bounded independently of both parameters. The additional
finite restriction contributes only linear equations in the
recovered coordinates, regardless of its length. This last
claim uses that all the tuples with the factors
\(\eta_\alpha\) are tested. It would fail for just one such
factor that vanishes at the restriction point.

The proof of the Stein corollary uses only parts one and two
of gen:stein in arbitrary characteristic. Its ordinary
cohomology assertion is separate and is over the complex
numbers. The graph-degree and cut-down arguments here do
not require resolution of singularities.

## Candidate strengthening of pl:jetupper

For the hypotheses of pl:jetupper set
\[
                  p=n(d-g),\qquad m=d+p.
\]
One can replace the exponent \(2n+(n+1)d\) by
\(2n+m=2n+(n+1)d-ng\). After imposing any fixed nonempty
restriction on a finite subscheme of B, the bound becomes
\(C(B,d,n)\Delta^m\), with no ambient dimension or target
degree factor. Both estimates also bound the number of
irreducible components of the reduced scheme. This is an
adaptation of the recovery argument in the manuscript,
pending independent review. No priority claim is intended.

### Proof

Use the notation of pl:jetupper. In the unmarked case take
one closed point on each component and all the isolated maps.
In the marked case perform the same selection after imposing
the restriction, choosing x in its support and z equal to
the prescribed value. Choose the same affine coordinates,
projection, transverse equations and determinant as in the
manuscript, simultaneously for these finitely many data.

Retain the divisor parameter \(S=B^{(d)}\) with universal
section \(s_0\) of \(\mathcal L\). Over S the bundle
\[
           E_x^-=\operatorname{pr}_{S*}
                         (\mathcal L(-x))
\]
has rank \(d-g\) and commutes with all base changes, by
\(d-1\ge2g\). Take a sufficiently positive fixed M on S.
Choose \(d-g\) sections \(e_\alpha\) of \(E_x^-\otimes M\)
forming a frame at the selected divisor parameters and one
section \(\rho\) of M nonzero there. This simultaneous choice
works for a finite set by global generation. On the open
where these conditions hold, a map with value z at x has its
first n remaining homogeneous sections uniquely of the form
\[
        s_i=z_i s_0+\sum_{\alpha=1}^{d-g}
                 v_{i\alpha} e_\alpha/\rho,\qquad 1\le i\le n .
\]
Indeed the difference vanishes at x. This representation is
functorial and uses exactly p affine variables. The positive
coefficients of the first n coordinate jets of \(s_i/s_0\)
are linear in these variables and independent of z.

For precision about degree on S, multiplication by \(s_0\)
on the jet gives a map from the constant bundle of rank
\(d+1\) to \(J_d\). Its determinant is invertible wherever
the divisor avoids x. Apply the adjugate to the restrictions
of the \(e_\alpha\) and divide by \(\rho\) times this
determinant. Thus the positive jet coefficients have a
common denominator on S and the same numerator twist
\(M\otimes\det J_d\). Multiplying numerator and denominator
by a common section of a sufficiently positive
\(M^j\otimes(M\otimes\det J_d)^{-1}\) nonzero at the
selected divisors puts the twist in a fixed power of M.
These choices are uniform in x, since the bundles and their
determinants vary in bounded families on \(S\times B\).

Substitute the resulting linear forms in the old jet
variables. Their degree there was at most d, so after
clearing a fixed power of the new denominator on S one
still has z-degree at most
\(R=(2d-1)c(\Delta-1)+1\), degree at most d in v, and a
fixed additional twist on S. In particular no factor
depending on the target degree or ambient dimension has
entered on S. Apply the original left inverse \(P/\gamma\)
to recover all sections, impose jet consistency and then
the target equations. On the first n sections the inverse
recovers the existing expressions by its defining identity.

Extra prescribed values on a finite subscheme T can be
imposed by taking the minors with its fixed homogeneous
tuple. Its own line bundle is trivializable over T. Before
the common twist these are sections with values in
\(J_T=\operatorname{pr}_{S*}(\mathcal L|_{T\times S})\).
There is one integer h such that \(J_T^\vee\otimes M^h\)
is globally generated for every T. Indeed a finite
subscheme of a smooth curve is an effective divisor. Filter
it by adding one point at a time. The resulting bundle has
a filtration with factors \(\mathcal L_y\) tensored by
fixed one-dimensional vector spaces. This follows from the
exact sequence for consecutive effective divisors. Take h
so that all \(\mathcal L_y^{-1}\otimes M^h\) are generated
and have vanishing first cohomology, uniformly for y in B.
Induction on extensions proves both properties for the
twisted dual of \(J_T\). Thus the additional equations
also have a fixed twist on S independent of the entire
restriction condition. Alternatively, once a solution is
known, agreement with it on a divisor of length greater
than \(2d\) identifies the full map scheme-theoretically by
vanishing of the minors in degree \(2d\).

As in pl:jetupper all equations can now be put in a common
multidegree
\[
                (\Delta R,\ \Delta d,\ M^{C_0\Delta})
\]
on \(Y\times\mathbb P^{p}\times S\), for fixed \(C_0\).
In the marked case omit the first factor, since z is
fixed and the Jacobian denominator at z is a unit of the
ground field. The same recovery identities give an
isomorphism on an open containing the selected points.
The top intersection is bounded by
\[
              C(B,d,n)\deg(Y)(c+1)^n\Delta^{2n+p+d}
\]
in the unmarked case and by \(C(B,d,n)\Delta^{p+d}\)
in the marked case. The component and isolated-length
estimates follow as in pl:marked. This proves the claims.

For smooth complete intersection threefolds the upper
bound on the exponent in pl:asymptotic accordingly improves
to \(N+3+4d-3g\). The leading coefficient is unchanged.
The saving of \(ng\) is the exact difference between freely
specifying nd positive projected jet coefficients and
specifying n sections of \(\mathcal L\) with fixed value,
each of which has \(d-g\) free parameters.

### Several prescribed coefficients

For a fixed restriction of length t one may replace p in
the marked bound by
\[
          p_t=n(d+1-g-\min(t,d-2g+1)).
\]
Indeed take a sub-divisor \(T'\) of length
\(u=\min(t,d-2g+1)\) and choose \(X_0\) nonzero at all its
prescribed values. The restriction \(E\to J_{T'}\) is a
surjection of bundles of ranks \(d+1-g\) and u, since the
residual degree is at least \(2g-1\). The fixed affine target
coordinates on \(T'\), multiplied by \(s_0\), give prescribed
sections of \(J_{T'}\). On an open containing the selected
parameters one can lift them by a right inverse with fixed
denominators. Choose u sections of \(E\otimes M\) inducing a
basis on each selected quotient and use the adjugate of
the resulting square matrix. Choose a frame of the kernel
after twisting and dividing by a fixed nonvanishing section
as above. All twists are uniform since \(T'\) varies in
the finite list of symmetric powers with \(u\le d-2g+1\).
The projected jets are then affine-linear in the new variables
rather than homogeneous linear, which leaves the degree
calculation unchanged. Test the original full restriction
on the reconstructed sections. For \(t>2d\) the length bound
one follows directly from the minors test in degree \(2d\).
