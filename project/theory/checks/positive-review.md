# Positive characteristic and related bounds

This review follows the sections used in *Pullback Fibres*. It distinguishes the hypotheses needed for the proofs from the hypotheses of the external results they use. Unless explicitly stated otherwise, geometric points are taken over an algebraically closed field and statements about isomorphisms of schemes include their nilpotent structure.

## Fields, markings and selection of points

### `fields.tex`

Kummer tests at every level recover orders of vanishing as integers inside the ℓ-adic integers. The numerical bound with finite coefficients uses the actual degrees of pullback divisors. A perfect closure fixes the purely inseparable ambiguity in stabilizer calculations. For finite fibres the index counts embeddings and therefore separable degree. All unbounded indices in the counting formula mean infinity in the extended natural numbers.

### `mark-positive.tex`

The linear hypersurface test uses total degree. Taking the maximal separable subextension of the field of projective directions and normalizing each conjugate before taking trace avoids division by a multiple of the characteristic. The argument gives a nonempty open of hypersurfaces even over the algebraic closure of a finite field. The cited characteristic-zero curve arguments require only separability of a chosen plane projection, which follows from tangent separation.

### Very general points

For a projective target without a covering family of rational curves, including inseparable families, a surface cut gives rigidity at a value on no rational curve. The only elimination of indeterminacy needed here is [Stacks, Tag 0C5H](https://stacks.math.columbia.edu/tag/0C5H). For strata of dimension at most \(d\) this gives \(d+2\) values in every characteristic. One value suffices for \(d=0\), two for \(d=1\). At \(d+1\) values the common parameter field gives a necessary obstruction. The geometric generic evaluation image must contain, after extension, a subvariety of dimension at least two passing through its original generic point and admitting no nonconstant rational map to any abelian variety. The Albanese base change used in the proof is [Achter, Casalaina-Martin and Vial, Theorem 4.1](https://arxiv.org/abs/2210.05017) over a perfect field. The argument gives \(d+1\) if that image maps to an abelian variety with generic fibre dimension at most one. A separate lifting argument gives two values for all rational maps to a target with a finite étale abelian cover, even for maps with nondense image. The general \(d+1\) statement in characteristic \(p\) is left open here. A countable list need not admit a finite separating tuple over \(\overline{\mathbb F}_p\), as shown by powers of Frobenius on an elliptic curve.

## Inseparability and Artinian families

### `witt-symbols.tex`

The base field is perfect, all function fields are finitely generated, and the generic multiplicity includes positive relative dimension. [Aravire, Jacob and O’Ryan, Lemma 1.2](https://doi.org/10.2140/pjm.2020.306.385) is used only after a filtered extension of degree prime to \(p\) makes every unit a \((p-1)\)st power. The argument explicitly iterates the modulo-\(p\) expansion before descending integral divisibility by [transfer](https://www.math.nagoya-u.ac.jp/~larsh/teaching/F2005_917/norm.pdf). Cancellation uses [Geisser and Levine](https://www2.rikkyo.ac.jp/web/geisser/p-part.pdf). For a bound \(B\) on geometric multiplicity, the logarithmic coordinate tests require length \(\lfloor\log_p B\rfloor+1\) in the worst case. If image dimension is known, one fewer length suffices and is optimal for those tests.

### `flat-tests.tex`

The local Artinian rings have residue field \(k\). The power condition is imposed on every element of their maximal ideal. [Flat Kummer theory](https://stacks.math.columbia.edu/tag/03PK) then identifies the active ratios, even at singular image points. The optimal count extends to pairwise comparison where only common active ratios are tested. Such compatibility need not be transitive. On the finite boundary \(q=2n-r>n\) a triple argument still gives cost two, with degree \(6q+2\) sufficient. The lower bounds concern unrestricted sources and Artinian bases.

### `frobenius-families.tex` and `frobenius-orbits.tex`

Relative Frobenius is used on a fibrewise dense smooth open of a flat family with geometrically integral fibres. For maps taking generic values in one fixed affine chart, \(\dim S+1\) general ordered lists of linear forms suffice over a quasi-compact base, with the successful list allowed to depend on the fibre. For the explicit additive polynomial family the reduced strata are smooth and irreducible. The stabilizer dimension is \(\sum d_i^2\) but its tangent dimension is \(Nd_0\). Codimensions and closure through every point refer to this family, while existence of specializations refers to the full projective map space.

## Composition and factorization

### `composition.tex`

The three finite field profiles use decreasing entries as column heights. Conjugating all partitions together preserves the coefficient. [Schmidmeier, Theorems 4.1 and 4.2](https://arxiv.org/abs/0709.2920) are applied to finite primary modules over the integers or \(\mathbb F_p[\pi]\). Necessity is proved directly for field towers. The reduced generic fibre is studied over a perfect closure for its profile and over an algebraic closure for its component count. Writing \(U,V,W,Z_*\) for the counts of the first, second, composite and induced geometric generic-fibre maps, the complete extra conditions are \(V\mid W\) and \(UV=WZ_*\), with the indicated zero-dimensional conventions. Separable maps of lines, with their branch values moved into the torus, allow these counts to be prescribed independently of an admissible profile sequence. In this construction the smooth projective models may vary. The prescribed projective-space degrees use the separate simultaneous frame argument.

### `composition-flags.tex` and `composition-interval.tex`

On the reduced base, Frobenius pullback makes the semilinear kernel flags honest subbundles. The selected loci admit generically finite purely inseparable rational parametrizations. For a fixed composite and a finite intermediate step, equality in all prefix inequalities forces a single interval of embedded fields. The bottom endpoint is recovered by the field of definition of a row space. A lift to a fixed target additionally remembers an embedding of the separable part.

### `composition-sharpness.tex`

The general count uses a probability on chains, and the prime-power comparison uses [Guerra, Mastrogiacomo and Spiga](https://arxiv.org/abs/2505.00413). [Sweedler’s theorem](https://doi.org/10.2307/1970711) with its [correction](https://doi.org/10.2307/1970818) is used for finite purely inseparable extensions. On a modular composite, strict prefix slack yields families of embedded fields with arbitrarily many independent scalar parameters if the degrees of the generators are unrestricted. This is a statement about explicit parametrizations, not a claim of representability. On a nonmodular composite a strict inequality can coexist with a unique field.

### `composition-geometry.tex` and `composition-scheme.tex`

Translation invariance refers to the full affine equivalence relation as a scheme. The subgroup calculation includes nilpotents, compare [Poguntke, Theorem 3.13](https://doi.org/10.24033/bsmf.2740). For two positive exponents and at least one projective factorization, finiteness without fixing the factor profiles is equivalent to at most one positive entry of the composite profile. This holds for special as well as general composites. Existence itself can fail. If the nilpotent part has several chains, only an empty or full nilpotent subspace gives an isolated point in the full additive factorization fibre. The two local lengths are \(1\) and \(p^{A|c|}\). A stratum with fixed profiles may still have dimension zero at a nonisolated point of this full fibre.

The finite checks in `check_positive.py` cover 145,109 active-set triples through dimension four and 4,989 nonzero proper stable subspaces in multichain nilpotent types through dimension six over \(\mathbb F_2\). The existing scripts `frobenius_profiles.py` and `composition_profiles.py` also pass, including 15,861 Littlewood–Richardson triples, 2,636 rectangular tests and 2,454 Gaussian length sums. These tests check finite combinatorics only.

## Degree one and comparison of realizations

### `positive-albanese.tex` and `positive-counts.tex`

The semiabelian variety records the image on the normalization, with the residue lattice for open varieties and the connected subgroup generated by the two projections of an alteration relation. [Milne, Chapter I, Proposition 9.2](https://www.jmilne.org/math/CourseNotes/AV.pdf) supplies the pullback of algebraically trivial line bundles. The descent of a morphism uses both a finite multiplication and a relative Frobenius. For dominant maps from a normal source equality on first cohomology is now an algebraic translation test, independent of the realization in its stated range. For image rank at least \(r\) the lower bound is \(1+\lfloor(n-r)/(q-n)\rfloor\) if the visible semiabelian dimension \(q\) exceeds \(n\), and infinity otherwise. Integration on a curve uses total degree, even for an inseparable map. The comparison of degree-two partitions uses an explicit spanning hypothesis on the normalization. No general comparison of homological equivalence of one-cycles is assumed.

### `positive-twists.tex` and `companion-twists.tex`

[Roy Choudhury and Shuddhodan, Corollary 5.4](https://arxiv.org/abs/2609.35404) bounds the exceptional characters. The positivity argument uses [Weissauer](https://arxiv.org/abs/1407.0844) on a strict support with finite translation stabilizer, after the indicated descent. For the common set of characters we checked the normalization of [Abe and Caro, Theorem 4.3.11](https://arxiv.org/abs/1303.0662), [Abe and Esnault, Theorem 4.2](https://arxiv.org/abs/1607.07112) and the pullback comparison in [Lazda](https://arxiv.org/abs/2304.07181). The traces use an iterate of Frobenius linear over the finite-field coefficient field. Rational rigid cohomology uses the entire isocrystal. For a block matrix of pullbacks and a good character, the fibre rank is at most the total character rank times the dimension of the indicated cohomology of the target fibre. This follows by counting simple factors of the perverse image and specializing containment of powers of determinantal ideals. The implication is within each theory, with the same good characters in all theories.

## Joint fields, covers and individual quotients

### `positive-joints.tex`

The inseparability result requires only a uniform exponent for pairs. The profile of the least purely inseparable cover dominates every joint profile entrywise and is attained by a list of length between \(\lceil n/(n-t)\rceil\) and \(1+t\), where \(t\) counts its positive entries. The key field is the compositum of the translates before perfection. For the separable part the indices in [Bergman and Lenstra, manuscript Theorem 4](https://hdl.handle.net/1887/3827) have different roles. One bounds the separable degree of the quotient and the other bounds the deck group of the cover. Transfer between rational realizations assumes a simultaneous image projector and a bound on the subgroup generated by the markings. A bound for one isolated field extension does not suffice.

### `positive-pair-quotients.tex`

With bounded total degrees of pairs, quotients for all finite lists correspond to torsion in the indicated reduced algebraic group. A bound at each fixed length corresponds to unipotence of the identity component. The structural inputs are [Brion, Theorem 4.3.2](https://arxiv.org/abs/1509.03059) and [Milne, Proposition 14.1](https://www.jmilne.org/math/Books/iAG2022.pdf). For a nontrivial unipotent identity component of class \(c\), the logarithm of the maximal minimum degree for length \(s\) grows as \(\Theta(s^c)\). The upper estimate uses the lower central series. For the lower one can choose finitely many points in independent blocks to make all top commutators independent after raising them to the appropriate power. This works even over the algebraic closure of a finite field.

### `positive-branches.tex`

The fixed pair diagram is needed, including linear disjointness. Each coset in the partition contributes uniformly many connected components at most. The radicial lifting test uses the quotient vector space by the subfield of powers, with a finite universal homeomorphism on the lift scheme. No regular choice of roots is assumed. The product arguments use [the proper homotopy sequence](https://stacks.math.columbia.edu/tag/0C0J), [purity](https://stacks.math.columbia.edu/tag/0BMB) and [de Jong, Theorem A.1](https://arxiv.org/abs/2510.27031). In a tower of primitive extensions, only drops of the connected stabilizer after fixing the branch primes can require a polynomial cost. There are at most \(\lfloor\log_p e_s\rfloor\) such steps, also bounded by the dimension drop of the stabilizer. A curve-tame step has no such cost.

## Reductions and infinitesimal orders

### `positive-family-table.tex`

Reduced fibres form a bounded family precisely for bounded all-length joint degrees. A nonreduced tensor product is required even to test the underlying point of a descended map. Under purely inseparable changes of source, the least target cover giving stability on reductions is \(Y^\sharp\). Testing uniform stabilization on inverse Frobenius twists of finite separable sources recovers the least uniform exponent. In the other direction a radicial postcomposition can give only a universal homeomorphism.

### `positive-formal-table.tex`

The lengths at associated points include embedded components. The bounded-family argument uses [prime filtrations](https://stacks.math.columbia.edu/tag/00L0), [generic flatness](https://stacks.math.columbia.edu/tag/051Q) and spreading out [geometric reducedness](https://stacks.math.columbia.edu/tag/0578) and [geometric irreducibility](https://stacks.math.columbia.edu/tag/0553). For order \(j\), the least field for radicial stability is the purely inseparable part of the coefficient field \(E_j\), provided this part is finite. After perfection the extension from first order to order \(j\ge1\) is pro-\(p\), with nilpotency class at most \(j-1\) and exponent dividing \(p^{\lceil\log_p j\rceil}\). These assertions follow from the maximal-ideal filtration on the local rings. With finitely many markings and a finite first-order field, each fixed order has a finite coefficient field. Uniform boundedness as the order increases is a separate condition.

## Wild covers, blowups and radicial models

### `wild-joints.tex`

In the rational Artin–Schreier example the local Hom rings are reduced in odd characteristic and have length two in characteristic two. Constancy of the negative pullbacks reduces a deformation to one scalar. Regularity of \(u^{p-1}/x\) at the generic pole excludes its linear term in odd characteristic and its square in characteristic two. In the latter case the surviving derivation extends at all codimension-one points of the normalization. The example attains the exponent one in the tower estimate.

### `positive-centres.tex`

Rigidity at a general coincidence uses a radicial factor over the étale locus of a separable subextension. The special choice of centres on a generically separable hypersurface projection also kills nilpotents in every surjective Hom germ. Under uniform boundedness of the tangent spaces on finite covers, one fixed normal cover carries all tangent vectors. Evaluations at \(h-\rho+1\) general centres suffice for their vanishing when the common vector space has dimension \(h>0\) and generic rank \(\rho\). Recovery of the map itself still needs a separate test.

### `radicial.tex`

The surface discrepancy applies to both rational realizations. More generally, start with a smooth \(n\)-fold whose surjective pullback fibres are exactly the translates by a finite group of order \(m\). Independent first jets on a free orbit give a normal radicial model with minimum quotient degree \(m d^r\) for \(d=p^e\) and \(1\le 2r\le n\). A list of \(s\) distinct maps has degree \(d^{\min(rs,n)-r}\). This realizes both ends of the length estimate in suitable dimensions. Smoothness of the new model is not asserted.

## Tangent spaces, local lengths and changes of model

### `tangent-lines.tex`

For a line bundle \(L\) on a positive-dimensional normal projective variety, let \(I\) be the set of positive exponents admitting a nonzero section. There is a finite normal cover of total degree \(D\) carrying a section exactly when \(D\in I\). If \(\kappa(L)>0\), put \(g=\gcd I\). For every sufficiently large \(D\) and every \(p^b\mid D\), a cover of total degree \(D\) and inseparable degree \(p^b\) carrying a nonzero section exists exactly when \(g\mid D\) and \(b\ge v_p(g)\). In these cases the largest dimension grows linearly in \(D\), with constants uniform in \(b\). The proof uses adjacent effective powers of \(L^g\) with a common simple zero. It uses a separable equation when the prescribed separable degree is large and a single purely inseparable root otherwise. For higher-rank tangents, the absence of generically decomposable sections of \(\bigwedge^{r+1} T_Y\) on every finite normal cover puts the \(r\)-dimensional generic span inside a proper foliation. In the case where the span itself does not descend the construction gives a larger rank. It does not establish that this case occurs. The quotient uses [Patakfalvi and Waldron, Proposition 2.9](https://arxiv.org/abs/1708.04268).

### `tangent-length.tex`

On the canonical subscheme \(N_f\) the square of the ideal of differences vanishes on the source. The maximal ideal of its local algebra need not have square zero. For tangent dimension \(h>0\), generic evaluation rank \(r\), and \(m=h-r+1\), the best upper bound for its length is \(r-1+2^m\) in characteristic two and \(r-1+F_{m+2}\) otherwise, where \(F_i\) denotes a Fibonacci number. The cut uses [Bertini irreducibility](https://stacks.math.columbia.edu/tag/0G4C). The polynomial square calculation over the complex numbers has a precedent in [Feigin and Feigin, Proposition 1.1](https://arxiv.org/abs/math/0407372). The argument by symmetric polynomials avoids division by factorials. The attaining examples are smooth and work for every \(h\ge r\ge1\). The trichotomy on surfaces and the bounds at specified inseparable degree concern \(N_f\). An upper bound for the entire Hom germ requires additional input.

### `tangent-ample.tex`

The formal rigidity criterion for a reducible effective Cartier divisor concerns the restriction of its line bundle to each normalized component. The stronger numerical hypothesis gives uniqueness among effective numerically equivalent divisors. It persists on finite normal covers by the [norm](https://stacks.math.columbia.edu/tag/0BCX), with the inseparable factor included. These criteria extend the upper bound under relative ampleness. Also, blowing up disjoint smooth centres preserves whole pullback fibre schemes after modifying the source if each centre is cut out as a scheme by the indicated rigid divisors and the target cohomology restricts onto its cohomology. Constancy on all Artinian neighbourhoods and Krull intersection give constancy of the universal inverse ideal. The comparison uses normal projective sources and the quotient test.

### `ruled-positive.tex`

For a smooth projective curve bundle split by a connected finite étale \(G\)-torsor over a normal projective base and \(h=\pi f\), one has \(\deg_{\rm St}h\le D\) and \(\mu(\mathcal R_f)\le A^D\mu(\mathcal R_h)\), where \(D=\deg_{\rm St}f\) and \(A\) depends on the fibre curve and action. For the projective line one can use \(2^{4D+7}\) for the first factor. [Proper homotopy](https://stacks.math.columbia.edu/tag/0C0J) makes the torsor constant in the parameter after a finite étale change. The comparison uses one lift of each generic point and retains all component multiplicities. The base fibre may itself be nonreduced or positive-dimensional.

### `tangent-raynaud.tex`

For the fixed smooth target of the ruled construction the moving self-map families are smooth. The last isolated step for \(p=2\) has coordinate squares zero by the order-two computation at infinity. A separate argument for any smooth projective target of general type uses a line in the tangent bundle of positive Iitaka dimension and index \(g\) prime to \(p\). At every sufficiently large multiple of \(g\), separable maps with normal finite source attain exponential local length from below. In dimension two one may [resolve the source](https://stacks.math.columbia.edu/tag/0BGP), retaining the field and the tangent dimension. For surfaces this line criterion is necessary and sufficient for unbounded tangent dimension or unbounded length of \(N_f\) along separable covers. It does not classify the possible full lengths when tangents stay bounded.

## Minimal targets and wild lists

### `minimal-wild.tex`

The interpolation argument on the ordinary elliptic curve works for \(q=p^e\) and \(t\ge2\) with subtraction by full \(q\)-th powers. For the height-one surface, the rational curves left by normalization have squares \(-p\) and \(-t\), giving the exact ampleness threshold. At independent separable and inseparable degrees \(d_s,p^j\), the maximum cardinality is \(pP^2 p^{v_p(d_s)}\), and smooth projective sources suffice. For an integral source, equality of existing maps on the prescribed coordinates gives equality of rational pullbacks through Frobenius powers of invertible ideals. Normality is needed for constructing the lifts.

### `wild-quotients.tex`

For the group on the curve compare [Bouw and collaborators, Theorem 1.5.3](https://arxiv.org/abs/1410.7031) and [van der Geer and van der Vlugt, Theorem 4.1](https://www.numdam.org/item/CM_1992__84_3_333_0/). Extension to the surface and the calculation of the least quotient use its prescribed centres and the actual marked fields. When the translation span \(U\) lies in the kernel of the additive displacement map, the smaller separable quotient degree \(|U|\) occurs for exactly \(|U|\) choices of the remaining lifts if the commutator pairing vanishes on \(U\) in odd characteristic, or if the square form vanishes there in characteristic two. Otherwise the degree is always \(p|U|\). The maximum dimensions of such subspaces are \(r\) and \(r-1\) respectively.

### `wild-reduced.tex`

A common numerical functional negative on every line factor of a tangent filtration rules out sections of every positive tensor power after arbitrary projective surjections. This also covers nonnormal integral sources. For higher height \(e\ge2,\ r\ge e\), the cases \(t=2\) and \(t=1\) complete the range of \(t=(p-1)p^{r-e}\). At two the target is minimal with big and nef canonical class. At one, necessarily \(p=2\), choose two base points exchanged by an involution and [contract two exceptional curves](https://stacks.math.columbia.edu/tag/0C2I). Each contraction point is recovered as a transverse intersection of negative curves. The coefficient identity \(N+1=q\) makes the tangent ideals invertible even after contraction. It permits comparison of ordinary pullbacks on a nonnormal integral source without assuming injectivity under modification. The contracted surface has ample canonical bundle, and the smallest member \(P=q=4\) has \(K^2=42,\ c_2=6\).

## Verification and remaining scope

The scope consists of 32 source files, with 34 numbered sections and 73 subsections. The checks are local to the indicated files and statements. The strict-support comparison for arithmetic coefficients and the use of geometric generic fibres require the normalizations and base changes in the proof. The result gives no unconditional comparison of all correspondences between different coefficient theories. The sharp bounds for diagonal ideals do not settle upper bounds for all isolated local rings, and the point-selection obstruction is not a classification of coincidence families.

The additional finite tests in `check_positive.py` check 112 graded ranks, 6,750 degree intervals, 4,352 pairs of translations with all choices of central lifts over two small binary fields, and 24 boundary intersection tables. The existing `joint_and_wild.py` and `paired_lines.py` checks also pass. Finite tests verify the indicated calculations only. Smoothness, descent, and existence in arbitrary dimensions depend on the proofs.

