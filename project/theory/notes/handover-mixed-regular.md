# Regular mixed surfaces beyond geometric genus zero

Research candidate, 27 December 2026, Chinese local time. The companion mathematical file is handover-mixed-regular.tex. It compiles in isolation against the current book preamble. It uses the labels ia:prime, st:mixed, ia:dolg. The first two refer to results in this project. The third is Dolgachev's realization theorem for invariant line-bundle obstructions.

## What is proved in the draft

For every smooth complex mixed free quotient with q=0 and arbitrary positive or zero geometric genus, the integral cohomology action is faithful when the factor-preserving group H is abelian or the cover of the sphere has at least six branch points. For five points only a 2-group can occur in the kernel and all its involutions have trivial base action. The five-point analysis of moving involutions and moving elements of order three is complete in this version. The separate genus-zero theorem is used only to rule out very small orders in those two moving cases.

The proof combines the cyclic torsion formula, the characters of the orbifold group evaluated at the lifts of fixed points, the freeness condition on the two inertia sets and a character construction of explicit projective linearizations. In the moving case, a permutation of a branch pair forces a character supported exactly on the pair. A sum of such characters with support at least three occurs in cohomology on both factors. Its complete tensor square survives, forcing scalar action. In the residual case, a match of local inertia generators is constrained to a single affine line of vectors and there are at most p−1 matches for each ordered pair. The bound comes from the normalizer of an elementary abelian subgroup of rank two.

## Scope of the search

The classification of geometric-genus-zero mixed surfaces and its missing fifth family were checked for handover-mixed-review.md. Searches for positive geometric genus mixed isogenous surfaces, mixed Beauville groups and cohomologically trivial actions have so far returned constructions and classifications. These searches are not a priority determination. The theorem and proof remain independent research candidates. All statements for three or four branch points and for the residual five-point involution require separate arguments.

## Update following the analysis of five and four branch points

The two continuations must be read in order, first handover-mixed-five.tex, then handover-mixed-four.tex. The first settles all the remaining five-point cases. The second excludes moving-base actions and odd prime orders for four branch points, then eliminates signatures with fewer than three even orders. The combined candidate theorem now gives faithfulness for every regular mixed surface whose factor-preserving subgroup H is abelian or whose covering of the sphere has at least five branch points, with no bound on geometric genus. The earlier partial status above records the provenance of this argument.

The final five-point obstruction is useful beyond this calculation. A central active branch gives a pair of fixed points for a residual cover automorphism. Under integral triviality their fibre weights must coincide for every descended torsion bundle. For a spherical tuple of involutions, the square of the product of involutive lifts defines one scalar test for realizing an obstruction by an invariant flat line bundle. A projective representation on the generalized dihedral subgroup corrects this scalar without changing the commutator being measured. The construction with a character to Z/4 includes order-four lifts and the possibility of large additional odd translation subgroups.

No claim of completeness is made for three or four branch points. The four-point involution calculation currently requires Glauberman's Z-star theorem only in the auxiliary conjugacy class argument. The rest uses elementary permutation and class-size estimates. The geometric-genus-zero classification is used to assume |H| μ² ≥ 16. The arguments are conditional on a free, minimal complex mixed realization and do not extend verbatim to resolutions of quasi-étale quotients.

The finite-group reference for the isolated involution is G. Glauberman, [Central elements in core-free groups](https://doi.org/10.1016/0021-8693(66)90030-5), Journal of Algebra 4 (1966), 403–420.

## Reduction of the four-point signature

The continuation in handover-mixed-four.tex now proves that only signatures (2,2,2,m) need to be checked. The finite rational calculation is in handover-mixed-four-count.py. It enumerates the nine relevant rows with counts 4, 32, 1, 22, 6, 2, 2, 2, 1. It was run under Python 3 and all predicates passed. In the row (2,2,4,4) a bilinear commutator on an elementary abelian subgroup of rank four, made invariant under the cyclic action, rules out the final case.

The investigation of the signatures (2,2,2,m) is in progress. A promising finite reduction acts on the conjugacy class of a low inertia generator, realizes its label permutations using the GAP transitive group library and uses the universal group generated by the labelled involutions subject to their conjugation rules. This normal closure has dihedral quotient of order dividing 2m. Preliminary finite checks are exploratory. Only the mathematical manuscript states the current theorem.

## Final four-point candidate

Read handover-mixed-four-end.tex after the preceding files. The result now covers *every regular mixed surface with at least four branch points*, with the three-point Beauville cases still separate. The residual signature (2,2,2,m) is settled by a computer-assisted argument. Its independent verification requires two scripts in addition to handover-mixed-four-count.py.

- [The GAP TransGrp library manual](https://docs.gap-system.org/pkg/transgrp/doc/manual.pdf) gives the completeness input up to degree 27 and references for the separate ranges.
- Use the bibliography key st:transgrp for A. Hulpke, [Constructing transitive permutation groups](https://www.sciencedirect.com/science/article/pii/S0747717104001130), J. Symbolic Comput. 39 (2005), 1–30 and the TransGrp library manual.
- The check was developed with GAP 4.12.1, TransGrp 3.6.5 and Python 3. The packages were extracted privately into a temporary directory. No system software was installed and no group tables have been added to the project.
- To reproduce, run python3 theory/notes/handover-mixed-four-count.py and python3 theory/notes/handover-mixed-four-final.py --gap with GAP and TransGrp available. The latter starts GAP in a temporary directory and reads only the resulting multiplication data. The file handover-mixed-four-final.g gives the entire GAP stage. The script does not download data, depend on a credential, or silently omit a large group.
- The proof uses the transitive permutation group classification as mathematical input. It does not attempt to rederive that classification. The extension computations yield 104, 32, 8, 96 and 48 passing presentations before identifying equal labelled Cayley graphs. The Python stage retains 87 ordered presentations before quotienting and recognizes 115 ordered groups after the quotient stage. Orders and class sizes leave 26 candidates. On these the necessary central, inertia and pair-order conditions already contradict one another, without a full automorphism enumeration.

The statement should explicitly say computer-assisted. The classification of cases with geometric genus zero and the cyclic quotient formula are project dependencies. No priority claim has been made.

The combined Python launcher completed its own clean temporary-directory run. The four mathematical fragments together compiled as a 27-page isolated chapter using the current book preamble, with no overfull boxes. References to the rest of the book still require the integrated build.

## Mixed Beauville surfaces

The new file handover-mixed-triangle.tex treats arbitrary geometric genus when the sphere covering has three branch points. It proves that the integral kernel is a 2-group and excludes a residual involution when only one branch order is even. Together with the preceding cases this gives the 2-group assertion for all regular mixed surfaces. The exact matching count now uses order-p elementary abelian planes containing the central element. A product over Galois conjugates of the holomorphic Lefschetz identity yields a rationality contradiction for the remaining odd primes.

Use key st:kazarin for L. S. Kazarin, [Burnside’s p^α-lemma](https://doi.org/10.1007/BF01262606), Mathematical Notes 48 (1990), 749–751. The precise input is that the normal closure of an element with prime-power class size is solvable. The author also describes it in his [group factorizations lectures](https://g2a2.imm.uran.ru/slides/plenary_talks/Kazarin.pdf).

Use key st:primgrp for the [PrimGrp library and classification credits](https://docs.gap-system.org/pkg/primgrp/doc/chap1_mj.html). The computer-assisted subcase (2,3,7) uses GAP 4.12.1 and PrimGrp 3.4.4. The full script handover-mixed-hurwitz.g checks all relevant primitive actions, retaining only the two simple groups of orders 168 and 504. It also verifies each has one involution class and the two required Sylow 2-subgroups. The script ran successfully with gap -A -q -T -r handover-mixed-hurwitz.g. The proof as written explicitly uses Schreier's theorem on solvability of outer automorphism groups and therefore uses the classification of finite simple groups.

Remaining for the three-point case are the moving-base involutions and residual involutions with two or three even branch orders. These partial conclusions do not yet constitute a proof of universal faithfulness in the three-point case.

## Handover index and scope, 27 December 2026

The stable candidate runs in the order below. Each row presupposes all earlier rows unless the fragment states otherwise.

| File in this directory | Scope | Additional scripts |
| --- | --- | --- |
| handover-mixed.tex | Five families with geometric genus zero | The companion handover-mixed-review.md explains the group checks |
| handover-mixed-regular.tex | Regular, abelian H or at least six points, preliminary bounds at five | None |
| handover-mixed-five.tex | Five points, residual involution and torsion weights | None |
| handover-mixed-four.tex | Four points except the final signature family | handover-mixed-four-count.py |
| handover-mixed-four-end.tex | Remaining four-point signatures | handover-mixed-four-final.py and handover-mixed-four-final.g |
| handover-mixed-triangle.tex | Three points, odd primes and residual involution with one even order | handover-mixed-hurwitz.g |

The project inputs are the cyclic quotient formula ia:prime and the mixed genus-zero classification. The table in the four-point argument and the Hurwitz case of the three-point argument are computer-assisted. Their packages, scripts and bibliographic data appear above. For mixed surfaces of positive irregularity, see the separate handover-mixed-q1-review.md, handover-mixed-q1-extra.tex and handover-mixed-cells.py. The manuscripts edited by the principal author may use different labels.

The following work is exploratory and excluded from every theorem above. There are two remaining three-point cases. For a nontrivial base involution the orders must be (m,m,n). A character of order m with values (1,-1,0) maps H onto the cyclic group of order m. Its kernel K has quotient curve of genus zero and m branch points of order n. The extension B by the moving involution has signature (2,m,2n). Conjugation in B preserves K. The quotient B/K is dihedral. In particular a coset involution has class size divisible by m/gcd(m,2). Write k and l for the sizes of the classes arising over the order-two and order-2n points. The second involution lies outside H only for odd n. The candidate normalized fixed counts are 1/k, 1/(n²l), 2/(nk) when l=k, 1/k+1/(n²l), and (1+1/n)²/k for a single coincident class. Compare them with (1−2/m−1/n)². A promising approach uses the action of both involutions on chief factors of K. No exhaustive group exclusion has been verified.

For a residual involution with at least two even orders use the triangle-plane lemma with p=2. The contributions are 1/(m_i m_j k_i) for each matching ordered pair, with k_i the conjugacy class size of the inertia involution. Matching vectors in the order-two lattice still satisfy the affine-line condition. Killing one or two small classes reduces many cases to spherical or Euclidean triangle groups. A preliminary enumeration is unsuitable for theorem statements until independently checked. The undecided cases include triples starting with order two and cannot be omitted.

Accordingly the currently supported assertion for arbitrary mixed Beauville surfaces is that the integral kernel is a 2-group, with the extra single-even-order exclusion under trivial base action. The work does not prove that every mixed Beauville surface has faithful integral cohomology.
