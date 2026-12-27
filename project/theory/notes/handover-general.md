# General theory. Point tests and jets, December 2026

## Proposed result and integration

The companion file handover-general.tex is a proof for independent review.
It is a section for the characteristic-independent part of the research
manuscript. Its labels are pt:algebraic-values, pt:picard-values,
pt:picard-pair, pt:surface-extension, pt:allchar-values and
pt:mild-infinite. It uses the existing keys cor:dejong, cor:av and
pt:mild. The reference for pt:mild should also mention Conjecture 1.11
and Corollary 5.12. The Stacks reference in the draft can be moved into
the bibliography under a new key.

* For complete families of maps on a smooth projective source with
  finite evaluations and parameter dimension at most d, the bound d+1
  holds for d at least two in all characteristics, even for targets
  containing rational curves. The same bound holds at d=1 if the
  general evaluation images have normalizations of positive genus. A
  pair of complete elliptic families shows why a qualification at d=1
  is necessary. For d=0 exclude each equalizer.
* This gives n+1 values for all rational maps from an integral
  m-dimensional variety to a projective n-dimensional variety without
  rational curves. If the models descend to an algebraically closed
  subfield K, a tuple generic over K works even against all maps over
  further algebraically closed extensions. Such a tuple exists once
  the relative transcendence degree is at least m(n+1). This covers
  countable algebraically closed fields of infinite transcendence
  degree as well as uncountable algebraically closed fields.
* Consequently the infinite-transcendence-degree case of van Bommel,
  Javanpeykar and Kamenova, Conjecture 1.11 in characteristic zero,
  follows, and there is an analogue in positive characteristic. The
  weaker n+2 bound alone yields mild boundedness once the families
  have been compactified. Thus the Picard argument is needed for the
  sharper quantitative statement. This is an independent derivation
  and a candidate contribution subject to external mathematical and
  bibliographic scrutiny. No priority claim is intended. The general
  case over the algebraic closure of a number field does not follow
  from the proof. Over an algebraic closure of a finite field there
  is already an obstruction on an elliptic curve.
* Full projectivity of the source and extension of the joint maps
  across the product enter essentially in the new proof. The proof
  does not supersede pt:gap for arbitrary non-uniruled targets
  and arbitrary rational maps with possible indeterminacy. It also
  does not replace pt:complete for families defined only over a dense
  open of the source, absent a condition ensuring extension.

## Internal stress tests

The first estimates use distinctness on a dense open of the incidence.
Its closure may contain pairs giving identical maps. The incidence
closure still has equality at the retained input, and the projections
to either parameter times the source remain finite there. Their
surjectivity and the dimension computation use no differential.

The comparison of line bundles uses the geometric generic fibre of
the joint incidence over two inputs, with its reduced components
separately altered. The parameter point p is allowed to vary over this
fibre. Triviality of both restrictions L_i,L_j implies that the
homomorphism out of the constant Albanese kills a difference of two
independent geometric generic points. Only the support of the kernel
is required to descend. Its identity component descends by density
of prime-to-characteristic power torsion, and all finite components
are torsion translates in a quotient. This avoids any assertion that
infinitesimal subgroup schemes are discrete or rigid. An individual
component gives algebraicity of the Picard value over the two inputs.
No identification of different components is needed. Comparing the
three pairs among three independent inputs eliminates dependence on
all of them. Two inputs alone would not give the same conclusion.

On the geometric generic fibre with t fixed, take a component moving in
s. It has dimension m since the generic fibre of an integral variety
over its image is integral and has pure geometric dimension after field
extension. Its finite image in X must be all of X. Intersecting with
m-1 ample classes pulled back from X gives strict positivity even for
inseparable maps. The contradiction changes N into its inverse when
the two roles are exchanged. In dimension one the term is an ordinary
positive degree.

At d=1 one can normalize both parameter curves, lifting the incidence
to a component dominating the original and keeping all dimension
equalities. For a single geometric generic input x, all components
of both coincidence curves project onto both parameters. They
therefore land generically in the smooth open of the common evaluation
image where its normalization is an isomorphism. After normalization
the two Jacobian pushforwards have opposite signs in the comparison
map. Each is nonzero because degree means total degree. Quotient by
the reduced kernel, including finite components. A single quotient
defined over the original algebraically closed field works at both
generic inputs. The argument never needs to vary the normalized
evaluation image in an algebraic family.

For extension in arbitrary characteristic, use a fixed projective
embedding of the target and coordinates made primitive in a regular
local ring. Two-dimensional slicing through a base point leaves an
isolated common zero, not a common prime factor. Point blowups suffice
on this regular surface. Exceptional fibres are trees of projective
lines, so the map would be constant on them, contrary to that isolated
zero. This argument applies on the smooth locus only. A cone over a
positive-genus curve illustrates the risk of stating extension for
a merely normal source.

## Audit of the earlier argument

I reviewed rational-points.tex, rational-sharp.tex, rational-dimension.tex,
rational-arbitrary.tex, and the common cover in point-tests.tex.
The distinctions between d and n, the fixed smooth model at a specified
source point, flatness of the original graphs before a target modification,
and the single incidence with dense image are now present. I found no
contradiction to the principal conclusions in this pass. This is a
targeted proof audit, not certification of the entire manuscript.

* The two projection ranks at a good index of pt:saturated follow from
  generic finiteness in characteristic zero. At bad indices both
  projections have proper image. At least two good indices are needed
  for the formula for the dimension of P. At least three are needed for
  pt:agreeforms and follow separately from pt:plane.
* In pt:agreeforms the transported class belongs to the fixed smooth
  parameter model. The tangent n-plane V does not travel from one
  source point to another. Checking the dimension of the bad locus on
  the total space of the Grassmann bundle ensures vanishing on all
  components of a general smooth proper fibre.
* In pt:flow the ramification normal form is d-dimensional. The n
  directions that are inverted belong to the source. Holomorphic
  uniqueness of the local flow suffices, since distinct sheets
  meet the common birational open after shrinking.
* In pt:separate the argument at an intersection contained in a
  bad locus uses a codimension-two centre and a projective normal
  line. A nonconstant irreducible curve of directions is dense
  there. Higher projective normal dimension would need a different
  argument. The required codimension follows from proper intersection
  of the two divisors on the abelian variety times the curve.
* In pt:tensorbound the slice of dimension n-s is transverse to
  the moving directions since the full source differential surjects.
  Codimension two of the indeterminacy set survives a general slice.
  The bound uses section growth with a fixed ample twist, hence
  requires no equivalence of competing numerical dimensions.
* The full parameter case of pt:complete reduces to a common finite
  quasi-étale cover by pt:lift. The equality of translated curves for
  a general orbit determines a fixed translation unless an elliptic
  subgroup intervenes. A nontrivial linear action there has fixed
  points on every general elliptic orbit and forces a fixed divisor,
  impossible for a nonidentity deck transformation. The Picard proof
  above avoids all these inputs for the no-rational-curve criterion.

## References checked

* [van Bommel, Javanpeykar and Kamenova, Boundedness in families
  with applications to arithmetic hyperbolicity, Journal of the
  London Mathematical Society](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12847),
  Definition 1.8, Conjecture 1.11, Theorems 1.12 and 1.13,
  Proposition 5.2, Proposition 5.8, Remark 5.11, Corollary 5.12.
  The conjecture asks for finite pointed sets and the original
  semiabelian result chooses source points uniformly in the
  semiabelian target. The present general point theorem fixes the
  target and gives uniqueness. See the
  [preprint](https://arxiv.org/pdf/1907.11225) as well.
* [Javanpeykar and Kamenova, Demailly's notion of algebraic
  hyperbolicity](https://link.springer.com/article/10.1007/s00209-020-02489-6),
  Section 3 for purity and its relation with projective schemes of
  morphisms. The arbitrary-characteristic proof above supplies its
  own extension step.
* [Hwang, Kebekus and Peternell, Holomorphic maps onto varieties of
  non-negative Kodaira dimension](https://arxiv.org/abs/math/0307220)
  is used in the earlier complex argument, not in the new proof.
* [Milne, Abelian Varieties](https://www.jmilne.org/math/CourseNotes/AV.pdf),
  Chapter I, Corollaries 5.17 and 5.18 on see-saw.
* [Achter, Casalaina-Martin and Vial, A complete answer to Albanese
  base change for incomplete varieties](https://arxiv.org/abs/2210.05017)
  gives the setting for Albanese base change. Only the proper
  smooth case over an algebraically closed base is used.
* [Stacks Project, Tag 0C5H](https://stacks.math.columbia.edu/tag/0C5H)
  gives elimination of indeterminacy by point blowups on a regular
  surface. [de Jong, Smoothness, semi-stability and
  alterations](https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf),
  Theorem 4.1, supplies a smooth projective alteration as needed in
  the proof. Pullback is used only for injectivity on rational maps
  and tests of constancy.

## Sharp normal-target bound and interpolation, December 27

The independent complex case starts at the second
section of [handover-general.tex](handover-general.tex), label
\(\mathtt{pt:normal\text{-}section}\). It assumes the earlier Picard
result, the established theorem on deformations of surjections as
packaged in pt:lift, and the pinched slice in sj:pinch. The normal
upper bound, its codimension-one unibranch variant, and the exact
thresholds for the two target dimensions are project deductions.
Priority has not been established.

The new bibliography entry needed for this part is

~~~tex
\bibitem{pt:im-larsen}
B.-H.~Im and M.~Larsen.
\emph{Rational curves on quotients of abelian varieties by finite groups}.
Theorem~13 in
\href{https://arxiv.org/abs/1306.4283}{arXiv:1306.4283}.
~~~

* [Im and Larsen, Theorem 13](https://arxiv.org/pdf/1306.4283#page=9)
  applies to the group automorphism of an abelian orbit with chosen
  fixed point. The age of the inverse is included explicitly. The
  two ages sum to the number of nontrivial eigenvalues with multiplicity.
* [Stacks Project, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB)
  applies over the regular locus of the second parameter times the
  smooth projective source. The branch preimage there has codimension
  at least two on account of the finite evaluations of codimension
  at most one. After normalizing the dominant pullback, purity
  supplies the finite étale cover of this smooth product.
* [SGA 1, XII, Théorème 5.1](https://arxiv.org/pdf/math/0206203#page=267)
  supplies Riemann existence. A finite-index subgroup of a product
  contains the product of its intersections with both factors.
* [Brion, Theorem 2](https://arxiv.org/abs/math/0702518) gives the
  finite kernel of the translation homomorphism to the Albanese.
  The note includes the direct polarization argument in this case.
* Specializing all inputs to the same point is used only after
  retaining the closure of the labelled incidence on projective
  covers. The specialized maps are allowed to coincide as maps.
* In the mixed case, \(\dim S=n,\ \dim R=n-1\), the independent
  inputs are generally dependent over the parameter field.
  The label equality must be proved first. The fixed translated
  Albanese images bound the locus of each nonidentity label on
  a divisor. Only after this step does the kernel argument with a
  *single* map to a curve rule out the coincidence.
* In the terminal example, the local small resolution has no
  exceptional divisors. The two possible local factors need not
  be labelled globally. Every divisor exceptional over the germ
  stays exceptional on the smooth modification, giving positive
  discrepancy. The lower bound works on one fixed elliptic source.
* For the mixed-threshold theorem the increased coordinate degrees
  do not alter the multiplicities at the prescribed slice, since
  all new zeros are simple. Outside that slice one needs independent
  interpolation of total length \(2m+1\) at the projected inputs.
  This handles all \(N\ge1\) and permits the same source \(E\)
  throughout, without needing \(m\) pairwise nonisogenous source
  factors.

## Jets for surfaces and a bound depending only on the source

The independent section beginning at line 741 of
[handover-general.tex](handover-general.tex) proves the elliptic
reduction and the exact criterion for a bound uniform over smooth
projective surfaces without rational curves. This concerns pointwise
injectivity of the test on the set of all maps. The very general
point is allowed to depend on the target. The upper bound
\(20(g-1)+1\) is an explicit estimate, with no optimality claim.

The following dependencies were checked.

* [Bombieri, Main Theorem (i), p. 173](https://www.numdam.org/item/PMIHES_1973__42__171_0.pdf#page=4)
  embeds the canonical model by \(5K\). For a smooth minimal
  surface of general type without rational curves no exceptional
  curves remain, so this embeds the target. Use cor:bomb.
* [Chen, Gounelas and Liedtke, Theorem A](https://arxiv.org/pdf/1907.01207#page=2)
  with \(g=0\) gives rational curves of unbounded degree on
  projective complex K3 surfaces. This is stronger than the
  existence of one rational curve, which could be contracted on
  a singular target.
* [Catanese, Frapporti, Gleissner, Liu and Schütt, Lemma 1.1](https://arxiv.org/pdf/2408.16936#page=3)
  gives the free product quotient for the minimal surface of
  Kodaira dimension one with \(\chi(\mathcal O)=0\). This is
  already srf:CFGLS in the applications bibliography.
* [Lu, pp. 163–164](https://archipel.uqam.ca/8601/1/Lu-2010c.pdf#page=2)
  and [the preprint, p. 2](https://arxiv.org/pdf/0808.1376#page=2)
  give the finiteness conclusion for geometric genus one curves
  on a surface of general type with irregularity at least two.
  No finiteness assertion for arbitrary surfaces of general type is
  used. The case of an elliptic source and infinitely many possible
  elliptic images remains outside the argument.
* The mixed comparison with an elliptic image first uses
  sj:wronskian on its normalization. This allows the parameter
  of the translated map to vary arbitrarily. At an exceptional
  point one compares two different bounded images via an equation
  separating them. Forgetting that exceptional-point comparison
  would leave a gap precisely at a fixed high-contact branch.
* For the bound uniform over smooth targets with no elliptic
  quotient of the source, only the bounded-family lemma and
  classification of moving maps are needed. In particular no
  number of sections of \(5K_Y\), which may increase without bound,
  enters the uniform order. The tangent calculation works with
  the reduced parameter of the incidence in the actual scheme of
  morphisms. Redundant parametrizations must first be replaced by
  their images.

Suggested new entries, with the third key replaceable by srf:CFGLS
when a single bibliography is used.

~~~tex
\bibitem{pt:k3-curves}
X.~Chen, F.~Gounelas and C.~Liedtke.
\emph{Curves on K3 surfaces}. Theorem~A in
\href{https://arxiv.org/abs/1907.01207}{arXiv:1907.01207}.

\bibitem{pt:lu}
S.~S.~Y.~Lu.
\emph{On surfaces of general type with maximal Albanese dimension}.
J. reine angew. Math. 641 (2010), 163--175.
\href{https://doi.org/10.1515/crelle.2010.032}{doi:10.1515/crelle.2010.032}.

\bibitem{pt:ell-product}
F.~Catanese, D.~Frapporti, C.~Gleissner, W.~Liu and M.~Sch\"utt.
\emph{On the cohomologically trivial automorphisms of elliptic surfaces I}.
Lemma~1.1 of
\href{https://arxiv.org/abs/2408.16936}{arXiv:2408.16936}.
~~~

## Smooth targets and the Gauss map

The independent addition at lines 1079 onward of
[handover-general.tex](handover-general.tex) gives the exact
universal number of test values for smooth projective threefolds
without rational curves, namely three. The number for arbitrary
smooth projective targets without rational curves in dimension
\(n\ge4\) is confined to \(\{n-1,n\}\). The smaller number is
optimal among smooth double covers of abelian varieties. The upper
bound extends to smooth totally ramified covers of smooth subvarieties
of abelian varieties with smooth branch divisor. No new bibliography
entries are needed for this addition.

* The lower bounds require only one fixed elliptic source, with one
  integral pullback for each target, and hold at every tuple.
  The threefold construction uses a conic of squares of a degree-two
  pencil. In the second construction two independent normal parameters
  provide smoothness along the prescribed locus for all \(d,N\).
  When \(N\ge2\), the four projective cones of possible differences
  each have dimension at most \(Nd+d-1\) in dimension \(2Nd-1\).
  A general line avoids all of them because \((N-1)d\ge2\), including
  the boundary \(N=d=2\). For \(N=1\) the direct degree estimate
  already suffices.
* The Gauss argument works because differentiation in the common
  translation parameter spans the same hyperplane at each input of
  a saturated incidence. The Plücker bundle pulls back to the
  canonical bundle of the smooth branch divisor. The external
  product argument applies as soon as the restrictions are pairwise
  isomorphic on the simultaneous incidence, without separate
  trivializations at the individual inputs.
* Three independent inputs are essential for this Picard argument.
  The smooth double cover in dimension three realizes failure at
  two inputs and verifies that this threshold cannot be lowered
  in the stated method.

## Two marked points over countable fields

The separate arithmetic section in
[handover-general.tex](handover-general.tex) starts at line 1346.
It introduces a second proof method for fields where a generic
tuple over a field of definition is unavailable. The conclusions
are deductions proposed for the project. A claim of priority would
require a more exhaustive comparison with specialization theorems.

1. Over any algebraically closed field except
   \(\overline{\mathbb F}_p\), two actual marked points on any
   integral source suffice for uniqueness of maps to every
   semiabelian variety simultaneously. They also work at every
   lift to each cover in a fixed finite list of étale covers of a
   smooth curve, or on every étale cover of bounded degree of a
   smooth projective source. A first mark on the curve may be
   prescribed. The proof uses classical Hilbert irreducibility,
   a division cover of the Jacobian, and division covers of units.
2. In characteristic zero a pair depending only on the source
   gives finite sets of lifts of each fixed base map through
   projective targets without rational curves and with generic
   fibre over that base map of dimension at most one. The pair
   works in towers, regardless of length. Mild boundedness ascends
   along projective morphisms of projective varieties with
   fibres of dimension at most one and without rational curves.
   In particular the criterion includes projective surfaces whose
   normalization has a finite étale cover with a nonconstant map
   to an abelian variety. In higher dimensions the last corollary
   gives a criterion on subvarieties, by descending through the
   loci of fibre dimension at least two.
3. In positive characteristic with positive transcendence degree,
   the relative assertion is proved here for smooth proper
   fibrations in connected curves of bounded genus. No assertion
   is made about all singular higher-genus fibrations in that
   characteristic. Towers of smooth genus-one fibrations over
   an abelian variety admit uniqueness and a scheme monomorphism
   in both characteristics.
4. These statements address particular cases of
   [van Bommel, Javanpeykar and Kamenova, Conjecture 1.11](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12847).
   Compare their [Proposition 5.8 and Remark 5.10](https://arxiv.org/pdf/1907.11225#page=21)
   for source-dependent lists of points and
   [Lemma 8.2](https://arxiv.org/pdf/1907.11225#page=29)
   for groupless fibres. The smooth genus-one argument is needed
   to allow elliptic components among projective fibres without
   letting the choice of marked points depend on the base map.
   The proofs do not settle the conjecture over
   \(\overline{\mathbb Q}\) for an arbitrary projective target
   without rational curves.

### Dependence and boundary checks

* [Poonen, Rational Points on Varieties, Appendix B.4](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=311)
  gives simultaneous Hilbert irreducibility, including infinite
  finitely generated fields of positive characteristic.
* [Milne, Abelian Varieties, I.10.15](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=55)
  supplies finite generation of the geometric endomorphism groups.
  A proper algebraic subgroup is killed by a nonzero endomorphism
  via complete reducibility after killing components. If division
  by the largest possible \(\ell\)-power leaves a torsion value,
  its \(\ell\)-th roots must already lie in the chosen auxiliary
  field. For this reason Hilbert irreducibility is applied over the
  *original* finitely generated field to the covers with enlarged
  constants. The degree bound for the input points has to remain
  over the original field.
* [Lara, Srinivas and Stix, Theorem 1.1](https://arxiv.org/pdf/2303.11161#page=1)
  recalls finite presentation in the smooth proper case, which
  implies the finiteness of connected étale covers of bounded
  degree. This is used for proper source models. In positive
  characteristic an affine source can have infinitely many étale
  covers of a given degree, so the open-curve assertion explicitly
  asks for a fixed finite list.
* [Grauert, p. 132](https://www.numdam.org/item/PMIHES_1965__25__131_0.pdf#page=3)
  gives the function-field Mordell theorem used here. His
  definition of triviality on p. 131 is isomorphism over the
  function field to a curve over the constants. The theorem
  permits function fields of finite transcendence degree.
  [Samuel, Théorème 4](https://www.numdam.org/item/PMIHES_1966__29__55_0.pdf#page=6)
  supplies the finite Galois twist in positive characteristic.
* In the genus-one case one can use any rational point as
  origin. A nonconstant map from the generic curve to a target
  without rational curves excludes bad reduction on a smooth
  complete intersection test curve. The full-fibre degree of a
  polarization is positive, whereas a fibre with rational support
  has degree zero. After trivializing the resulting constant
  \(j\)-invariant, any nonidentity inertia element would give a
  nonconstant map from a rational quotient. Thus purity gives
  an étale cover and the degree is at most six in characteristic
  zero. No section of a general torsor is assumed in advance.
  Without a rational point there are no lifts to count.
* In every constant-model comparison the map on the product
  extends by absence of rational curves and has constant positive
  degree along the source-curve factor. Prescribed values at
  singular special fibres still have finite sets of preimages.
  The positive-characteristic proof for genus at least two
  instead uses smoothness to get isomorphisms fibre by fibre.

Suggested bibliography entries follow.

~~~tex
\bibitem{pt:hilbert}
B.~Poonen. \emph{Rational Points on Varieties}.
Appendix~B.4 in the
\href{https://math.mit.edu/~poonen/papers/Qpoints.pdf}{author's version}.

\bibitem{pt:proper-pi}
M.~Lara, V.~Srinivas and J.~Stix.
\emph{Fundamental groups of proper varieties are finitely presented}.
Theorem~1.1 in
\href{https://arxiv.org/abs/2303.11161}{arXiv:2303.11161}.

\bibitem{pt:grauert}
H.~Grauert.
\emph{Mordells Vermutung \"uber rationale Punkte auf algebraischen
Kurven und Funktionenk\"orper}.
Publ. Math. IH\'ES 25 (1965), 131--149.
\href{https://www.numdam.org/item/PMIHES_1965__25__131_0/}{Numdam}.

\bibitem{pt:samuel}
P.~Samuel.
\emph{Compl\'ements \`a un article de Hans Grauert sur la conjecture de Mordell}.
Publ. Math. IH\'ES 29 (1966), 55--62.
\href{https://www.numdam.org/item/PMIHES_1966__29__55_0/}{Numdam}.
~~~

## Normal crossings addendum

Corollary pt:snc-branch-values at the end of the TeX note belongs
just after pt:smooth-branch-values. It drops the total ramification
hypothesis and allows any finite cover of a smooth subvariety of
an abelian variety with smooth total space and simple normal
crossing branch divisor, in dimension at least four. The local
calculation with the invariant monoid proves the product-of-powers
description directly. Equality of the Gauss maps survives diagonal
specialization, forcing a single irreducible branch component
even if the incidence initially uses different components.

## Arithmetic transfer for jets and values

The section beginning at pt:analytic-values is a candidate
independent argument. Keep a separate priority label from
Néron specialization, Hilbert irreducibility and classical
results about the subanalytic dimension. I checked the following
sources and have not established priority for the full statement.

* [Feng–Wibmer, Theorems 2.21 and 2.24](https://arxiv.org/pdf/2209.01581#page=19)
  treat specialization injective on a finitely generated subgroup
  under specified hypotheses and density for additive and abelian
  conditions. The group membership assertion in pt:analytic-relative
  allows finitely many arbitrary constructible sets at once,
  applies to smooth commutative groups and provides analytic opens.
  It does not claim a Hilbert subset.
* [van den Dries–Haskell–Macpherson](https://doi.org/10.1112/S0024610798006917)
  and [Cubides Kovacsics–Nguyen, pp. 1–2](https://arxiv.org/pdf/1605.00945#page=2)
  give the needed P-minimality. 
  [Cubides-Kovacsics–Darnière–Leenknegt, pp. 4–5](https://arxiv.org/pdf/1508.07536#page=4)
  give the fibre dimension formula and the finite union property.
  Theorem 3.5 supplies the closure dimension assertion.
  No claim about algebraic Zariski dimension of an arbitrary
  subanalytic set is required.
* [Stacks, Section 10.97](https://stacks.math.columbia.edu/tag/0BNH)
  gives noetherianity and completeness for the integral restricted
  series argument. Simply removing identically zero parameter
  fibres without taking account of limits would not by itself
  yield openness over the completed algebraic closure. Compact
  graphs of ratios resolve this issue.
* [Xie, Section 3.1.1](https://arxiv.org/pdf/1905.07021#page=14)
  defines the basic adelic opens used in the result. One place,
  with the union over embeddings extending the chosen one,
  suffices. The finite rank bound is over the chosen field of
  definition, including the generators, charts and base point.
  No bounded-degree assertion for all points of an adelic open
  is intended.
* [Sam, Theorem 10](https://mathweb.ucsd.edu/~ssam/notes/diffalg.pdf#page=3)
  proves the Ritt–Raudenbush basis theorem in the required
  ordinary differential ring formulation. The varying-group
  theorem uses two quite distinct finiteness arguments. The
  radical differential chain gives a target-only bound before
  considering the source. Ordinary noetherianity for a fixed
  source then expresses failure at a point by a constructible
  test, with a later cutoff allowed to depend on the source.
  Generic directional derivatives encode all jet directions
  using a single derivation with constant indeterminates.
* [Fujino, On quasi-Albanese maps](https://arxiv.org/abs/2402.04595)
  is already cited in the main project. The period matrix in
  pt:analytic-varying enters only as a finite list of fixed
  complex coefficients, with arbitrary matrices allowed on
  the target side. The last paragraph of the proof is needed
  to descend the actual marks when these coefficients are
  transcendental.

The fixed-group result retains the original explicit Wronskian
constant for mixed jets. The varying-group statement supplies
one common marked point and a non-effective order and does not
claim the original constant or the same value count. The SNC
cover result uses only first-order contact for the projections
as a necessary condition, avoiding a global algebraicity
assumption on families of lifts indexed by the integer lattice.

Suggested bibliography entries follow.

~~~tex
\bibitem{pt:subanalytic}
P.~Cubides Kovacsics and K.~H.~Nguyen.
\emph{An example of a $P$-minimal structure without definable
Skolem functions}. Section~1 in
\href{https://arxiv.org/abs/1605.00945}{arXiv:1605.00945}.
See also L.~van den Dries, D.~Haskell and D.~Macpherson.
\emph{One-dimensional $p$-adic subanalytic sets}.
\href{https://doi.org/10.1112/S0024610798006917}{J. London Math.
Soc. 59 (1999), 1--20}.

\bibitem{pt:pmin}
P.~Cubides-Kovacsics, L.~Darni\`ere and E.~Leenknegt.
\emph{Topological cell decomposition and dimension theory in
$P$-minimal fields}.
\href{https://arxiv.org/abs/1508.07536}{arXiv:1508.07536}.

\bibitem{pt:adelic}
J.~Xie.
\emph{The existence of Zariski dense orbits for endomorphisms
of projective surfaces}. Section~3.1 in
\href{https://arxiv.org/abs/1905.07021}{arXiv:1905.07021}.

\bibitem{pt:ritt}
S.~V.~Sam.
\emph{The Ritt--Raudenbush basis theorem}.
\href{https://mathweb.ucsd.edu/~ssam/notes/diffalg.pdf}{Theorem~10}.

\bibitem{pt:feng-wibmer}
R.~Feng and M.~Wibmer.
\emph{Differential Galois groups, specializations and Matzat's
conjecture}. Section~2 in
\href{https://arxiv.org/abs/2209.01581}{arXiv:2209.01581}.
~~~
