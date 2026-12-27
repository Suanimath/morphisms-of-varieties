# Smooth targets and exceptional loci of the differential

These are independent candidate results following pt:equal-slices.
They use the normalization of the original source only through a
smooth projective model in characteristic zero. All equality
statements in the point tests concern geometric points.

* pt:curvilinear-values proves the sharp n−1 universal bound in
  dimension at least four if one map to an abelian variety has
  differential with kernel of dimension at most one everywhere.
  It includes arbitrary smooth degree-three covers of smooth
  subvarieties of abelian varieties and also allows curve fibres.
  The determinant formula uses the full scheme equalizer with
  its multiplicities. The positivity of the canonical bundle
  means nefness, as in [Debarre, Introduction to Mori theory,
  Theorem 7.7 and its consequence](https://www.math.ens.psl.eu/~debarre/M2.pdf#page=75).
  The conormal description is [Stacks, Tag 08S2](https://stacks.math.columbia.edu/tag/08S2).
* pt:monic-values gives actual marks even over the algebraic
  numbers under a global monic presentation. Vanishing of the
  ordinary discriminant alone does not work if the entire image
  lies in the branch divisor. Subdiscriminants indexed by the
  generic number of distinct roots give the required positive
  divisor on a slice.
* pt:permutation-values permits several simultaneous higher
  collisions with no bound on the corank, for Galois covers with
  products of local symmetric and cyclic reflection groups.
  pt:young-values handles smooth intermediate covers of a
  symmetric quotient where local stabilizers are Young subgroups.
  The correction along a triple collision is shared equally by
  the two other transpositions. The correction in the non-dominant
  case of the intermediate cover requires the separate calculation
  with 4L12−L23. Smoothness implies reflection generation by the
  classical Chevalley–Shephard–Todd theorem, as recalled in
  [this journal article on quotient singularities](https://doi.org/10.1112/blms.13100).
  [Liu, Local structure of finite morphisms from smooth varieties](https://arxiv.org/abs/2612.27890)
  has a related local factorization result. Its abstract does
  not imply the required symmetric monodromy for arbitrary
  covers, and no such claim is made here.
* pt:etale-multivalue is a separate descent principle for any
  number of values. The specialization to the diagonal takes
  place in the common source cover so the resulting deck
  transformation is independent of the input.

The sharp upper bound for all smooth projective n-folds with
no rational curves remains open here. Corank at least two can
spoil both the principal diagonal ideal and the extension of the
Gauss map. No priority claim is made.

## Trace, conductor and a shorter incidence argument

Theorem pt:trace-product starts with a surjection from a product
over the base. The derivative trace lifts any base vector field.
Taylor substitution in a fixed order then gives formal triviality
even if these lifts do not commute. Compare
[Poczobut, An algebraic variant of the Fischer–Grauert Theorem,
Sections 2.3 and 6](https://arxiv.org/abs/2108.10041)
and [the published article](https://doi.org/10.1007/s00209-025-03728-4).
The passage from formal to étale local triviality for a flat
projective family is Proposition 6.3 in the published text.
The hypotheses on the main theorem there concern an already
fibrewise trivial family. In the present argument the product
domination produces the formal isomorphisms at each fibre.
The final finite étale trivialization uses a section, the
polarization class and the isogeny onto the identity component
of the automorphism group from the Albanese splitting.

Proposition pt:conductor-necessary applies to the remaining
dimension r=n−1. For adjunction on a normalization compare
[Bejleri, Lecture 24, p. 9](https://math.umd.edu/~dbejleri/teaching/math290fa20/math290_lecture24.pdf#page=9).
The calculation here uses full conductor multiplicities and
finite duality in codimension one, without a nodality assumption.
The degree comparison is valid for the universal image divisor
in the product Y times X. Normality of a single special evaluation
image is not the stated hypothesis.

Lemma pt:torsion-pair and Corollary pt:finite-pair can be moved
ahead of the proof of the arbitrary-characteristic theorem on
complete families. They simplify its dimension argument for
r≥3 and bypass the unequal parameter dimensions in pt:normal-values.
The power of a line bundle on a nonnormal P is controlled only
after normalization. Using numerical equivalence on P avoids
any unwarranted assertion on its entire Picard group.

## Higher corank

Theorem pt:finite-higher-corank now assumes codimension at least
five for the locus of differential kernel dimension ≥2. No
bound on the degree of the finite map is required. The proof
applies the classical negativity lemma twice, with an elementary
proof included. For one fixed generic input the support of a
discrepancy maps to dimension at most dim B+1. For two inputs
fixed, their own discrepancy supports map to dimension at most
dim B. Thus the two dimension inequalities have the same
threshold. The parameter used for these dimension estimates
is the original finite parameter. The line bundle argument
takes place over a smooth resolution, which may have larger
fibres than the original parameter.

For codimension four, Proposition pt:codimension-four rules out
all projected curves except those generating elliptic subgroups.
The additional restriction involving the rank image at a general
bad value is necessary. The earlier auxiliary observation
pt:elliptic-exception is recorded for possible use in that
remaining case. It is not needed in the codimension-five proof.
No claim of priority is made for these candidate extensions.

Theorem pt:triple-orbit further requires an entire elliptic
translate through the general exceptional image inside the
locus of fibres with local length at least three. The
coalescing-arc proof uses multiplication matrices with two
generators at a generic value. A free module over the ambient
completed local ring is unnecessary. The coefficient field is
chosen to fix separating coordinates on the codimension-two
centre. The midpoint is specialized at a bad input only after
taking a basis of the finite-dimensional truncated algebra.
At that input the two evaluations need only agree through their
first possible order of separation. Taylor cancellation then
suffices to impose the projected equations to twice that order.
The two dimension estimates in pt:finite-higher-corank are
recovered on individual discrepancy components. Failure of a
fibre to dominate a product of independent inputs cannot be
used in place of these two estimates.

Lemma pt:direction-moving-zero concerns the case where the
codimension-four image itself is not elliptic-translation
invariant. It rules out a transverse leading displacement at
any residual local length at least three. The proof takes the
normal form at the generic point of the common curve. A power
of the leading difference has tensor rank at most three if
the displacement is transverse. A moving zero gives at least
four independent coefficient derivatives. The resulting common
line is a restriction on the family of limiting tangent planes,
in addition to the condition on the orbit itself.

Propositions pt:cubic-contact and pt:higher-contact add a
necessary tangency condition on the common direction in the
remaining moving-zero case. At generic length three no extra
special-fibre assumption is needed. From length four onwards
the latter result assumes special corank two and a nonzero
quadratic normal vector on the limiting kernel. These hold
for a degree-four finite cover of a smooth target at every
point of corank two. The argument compares first moving
coefficients of two roots of a prepared equation and controls
poles of the implicit inverse at the bad input. At length five
one of the midpoint coefficients vanishes and the proof uses
the half-difference instead. These are candidate proofs,
pending independent review. They do not treat a bad component
whose image is already invariant by the elliptic subgroup.

## Main new simplification for codimension four

The preferred argument is now the final section starting at
pt:simple-determinant-section, with the main statement
pt:reduced-corank-two. It avoids all cubic and higher
normal-form calculations in the transverse case and removes
every hypothesis on the leading quadratic forms.

* For a finite map from a smooth projective n-fold into an
  abelian variety, assume the corank-at-least-two scheme
  defined by the minors has dimension at most n−4 and is
  generically reduced on its maximal components. Failure of
  n−1 very general values forces the image of one component
  of dimension n−4 to be invariant by an elliptic subgroup.
  In particular this suffices for n=4.
* For a finite map to an abelian n-fold, it suffices that
  the same determinantal scheme have dimension at most n−4
  and its nonsmooth part on the maximal components have
  dimension at most n−6. All transverse corank-two loci
  of the expected codimension are allowed. No restriction
  on the branch divisor, fibre lengths or cover degree is
  needed in this statement.

At a simple drop on a common curve choose a parameter
derivation moving a second coincidence and normalize one
coordinate of the displacement. The first varying lifted
coefficients satisfy a common polynomial equation with a
moving constant term. Comparing Laurent principal parts on
the parameter curve proves that their common value at the
bad input is stationary. Differentiation and the adjugate
identity yield a product of two functions vanishing at this
input. The first nonzero Jacobian determinant coefficient
vanishes since the lifted maps coincide there. One factor
of the bad minor is therefore insufficient. The normalized
moving vector would have to lie on a fixed line at a generic
other input, contradicting variation of the image planes.

For a translation-invariant component the common special
curve lies entirely in the determinantal locus. If this is
smooth along the curve and the abelian variety has dimension
n, its normal bundle computes the canonical degree with
two different signs. Zero canonical degree itself contradicts
the saturated family, by restricting an invariant top form
and differentiating the ramification component along the
kernel line.

For integration use the dimension reduction and negativity
proofs at pt:finite-higher-corank and pt:codimension-four, the
setup of the coefficient field at the beginning of
pt:coalescing-arc, the last two dimension estimates in the
proof of pt:triple-orbit, the first paragraph of the proof
of pt:direction-moving-zero, and the first bundle calculation
of pt:transverse-all. No other higher-order local computations
are needed for pt:reduced-corank-two. The earlier refinements
document the separate case of nonreduced rank loci. These
are candidate results for independent verification.

Two more consequences of the same proof are recorded in
pt:collision-multiplicity and pt:base-rank-scheme. If h
inputs of a moving discrepancy component collapse to one
fixed corank-two value, the pullback order of the ideal
of minors at that value must be at least 2h. In the
non-invariant case it suffices to assume generic reducedness
of the scheme-theoretic image of the determinantal locus
instead of generic reducedness of the locus itself.

## Reflection quotients

The new section pt:reflection-section generalizes the earlier
local permutation criterion. It assumes a concrete property
of a homogeneous system of basic invariants in every
irreducible tangent block. The property is verified directly
for real Coxeter groups, the two infinite series G(m,1,d)
and G(m,m,d), and all two-generated complex reflection groups
of rank two. These classes can be mixed with no global choice
of coordinates. The elementary checks for the local conditions
belong to classical reflection theory. The candidate extension
for the present project is the global correction of the Gauss
line on all divisorial fixed components and the resulting
value test for maps to the smooth cover.

The issue for a fixed pair of global inertia groups is that
the angles of the two local mirrors can give irrational
numbers and can depend on the choice of local representation.
Lemma pt:mirror-average replaces their squared cosines by a
rational average over mirrors generating the same subgroup
with the chosen reflection. The semi-invariant character of
each mirror orbit proves that the list of mirror inertias in
such a subgroup is intrinsic even when the chosen reflection
is a proper power in its inertia. In a dihedral subgroup
of order 2q, the resulting average equals
\((1+\mu(q)/\varphi(q))/2\) for a generating pair. Summing
the rational weights was checked exactly for dihedral rank
two of orders 6 through 200, and the local corrections for
monomial groups were checked for 2 through 20 in both
parameters p and q.

For G(m,p,d) with m=pq and p,q>1 there is a separate extension
pt:mixed-reflections. It suffices to divide the nonidentity
elements of divisorial inertia into two classes distinguishing
coordinate reflections of at most one such local block from
the remaining reflections. For odd q and otherwise real
reflection blocks this follows from orders alone. The
correction on the other coordinate primes in the Gauss line
can be chosen to be the entire inertia order. This makes it
independent of the number of phase angles at that stratum.

For context on the invariant-theoretic side see
[Bessis, Finite complex reflection arrangements are K(π,1)](https://arxiv.org/abs/math/0610777).
The abstract and bibliographic record were accessible. Requests
for the theorem text in the PDF did not return usable content
during this pass. No unverified implication from generation
by d reflections in arbitrary rank is needed in the present
proof. The exact local test and the explicit classes above
are the proved statements. No priority claim is made.
