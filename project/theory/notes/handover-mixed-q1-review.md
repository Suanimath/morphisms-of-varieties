# Mixed irregularity one, the integral and finite-coefficient actions

Independent audit of the mixed irregularity-one argument, 27 December 2026 in Shanghai. The source reviewed is `surfaces/integral-mixed-elliptic.tex`, with the cyclic quotient formula in `surfaces/integral-prime.tex`. The supplementary manuscript candidate `handover-mixed-q1-extra.tex` assumes the labels of those sources and the alternating error term formula for involutions. It compiles separately as a four-page excerpt. An independent cellular calculation is in `handover-mixed-cells.py`.

## Findings on the inherited proof

* The canonical degree-two cover is preserved by every normalizer, because the permutation type of bidisc automorphisms is a homomorphism to an abelian group. Each automorphism has precisely one factor preserving lift. Preservation of the two direct summands in first cohomology and identity on their diagonal imply identity on both. For an odd-order lift every point above the fixed locus is fixed. For an involution the factor exchanging lift has derivative interchanging two lines at each fixed point, hence has a smooth fixed curve there. There are no elliptic or rational curves on a bidisc quotient, by lifting the simply connected cover of any such curve and applying boundedness. This proves the two Lefschetz inequalities. Conversely the unique rationally trivial involution on the degree-two cover descends. The reduction is consistent with [Cai, Liu and Zhang, Theorems 1.1 and 1.3](https://arxiv.org/pdf/1209.6447#page=2), and [Cai and Liu, Theorem 0.1](https://arxiv.org/pdf/1308.3952#page=2).
* The kernel of the map from \(W\) into the coinvariants is exactly the stated sum. If a difference maps to zero in \(P\), the preimage in \(P\) is \((a,a)\) and \(\rho(a)\) is fixed by \(\varphi\). A lift using the identical word on the two sides changes by one commutator. All other lifts differ by \(W\). Changing the second coordinate's commutator to a first-coordinate commutator applies \(\bigwedge^2\varphi\), which disappears in coinvariants. The diagonal of the two spaces of even meridian vectors is exactly their kernel in the coinvariants of \(P\). To check that hidden free vectors give no larger kernel, their two handle coordinates must already coincide, so their meridian difference is a pair of opposite vectors, necessarily of even weight by the distinct inertia generators.
* The class \(d\) is fixed. If its reduction to \(J\) were a norm, the difference from a norm in \(H\) would be a fixed member of \(\langle\gamma,\varphi\gamma\rangle\), itself a norm. This would give an element interchanging the factors with square one, and thus a fixed curve on the product. The resulting translation on the elliptic sum quotient is nonzero. This makes the smooth bielliptic comparison and its integral interchange character valid. The finite map from the singular orbit space to that surface induces an isomorphism of fundamental groups, including at the isolated singularities by the identical upstairs lattices.
* On the smooth open sets the norm of the sign line is the line of the interchange character. In group terms one transfers the character of \(\langle ab,\tau\rangle\) taking \(ab\mapsto-1,\tau\mapsto1\) to the whole dihedral group. The values on \(a,ab,\tau\) are \(1,1,-1\). This transfer can also be checked topologically on the complement of the branch curves followed by injectivity in degree one for the inclusion of that complement in the smooth surface. The associated integral Bockstein is zero. Therefore \(p_*c=0\), which also gives \(p_*(w^2)=0\) modulo two. The latter statement sees classes in \(H^1(B,\mathbb F_2)\) which need not lift integrally. This is used in the supplement.
* I checked the extension of the cyclic quotient argument to arbitrary stabilizer orders. The index of the invariant lattice and the torsion correction agree with the determinant identity from the rational cellular character. In the Cartan–Leray sequence the image out of \((2,1)\) follows by multiplying the map out of \((0,1)\) by a periodicity generator. The kernel in \((2,1)\) is exactly obtained from surviving \((0,1)\) classes by the same multiplication, since the map \((2,0)\to(4,0)\) is an isomorphism. No later differential is possible at \((2,1)\). The conclusions do not require collapse of the spectral sequence. In particular the order formula used by the mixed case checks out.

## Extra conclusions

Use \(F_+=\overline{H^\varphi}\), \(F_-=\overline{\ker(1+\varphi)}\) inside \(V=H/2H\). Write
\[
 m=2k-2+\dim W_0,\qquad
 \lambda=\dim_{\mathbb F_2}(\ker(1+\varphi)/(1-\varphi)H),\qquad
 j=\dim\operatorname{im}(\bar d\wedge F_-\to W_0).
\]
Then the torsion of first homology downstairs on the orbit space is elementary abelian of rank \(\lambda\), and on the original mixed surface it is \(C_4^j\oplus C_2^{m+\lambda-2j}\). The image of the difference on first homology over \(\mathbb Z\), inside \(W_0\), is
\[
     (\bar\gamma+\overline{\varphi\gamma})\wedge V+
                     \langle\bar d\wedge\bar\gamma\rangle .
\]
On integral degree two the difference contains the doubles in the torsion subgroup. Its image modulo two has rank \(m-j\) on the reductions of integral classes, and rank \(2(m-j)\) on all cohomology in degree two. For coefficients \(\mathbb Z/n\) with \(4\mid n\) the image of the difference in degree two is elementary abelian of rank \(2m\). The proof uses the relative Gysin pairing to control the part invisible to integral lifting, then self-adjointness and coefficient comparison.

In particular the involution is invisible to all mod-two cohomology if and only if \(k=1,\ \dim V=2,\ \bar d\ne0,\ F_++F_-=V\). In this case \(T=C_4\), \(T'=C_2\). The integral degree-two difference is \(2T^\vee\). One can also describe the two-primary part of \(H\) in this exceptional case. The fixed and anti-fixed subgroups have the same subgroup of elements killed by two, the fixed line of the involution on \(H[2]\). Hence both are cyclic on their two-primary parts. Since their images span \(V\), they generate the full two-primary part of \(H\). Their intersection is the common involution, so this part is a quotient
\[
 (C_{2^u}d_0\oplus C_{2^v}x)/
             \langle 2^{u-1}d_0-2^{v-1}x\rangle,\qquad u,v\ge2,
\]
where \(\varphi\) fixes \(d_0\) and inverts \(x\). Here \(d_0\) can be chosen as the two-primary component of \(d\). Neither cyclic group can have order two, since it would then be contained in the other one. The two possible nonfixed involutions are \(2^{u-2}d_0\pm2^{v-2}x\). In this case the difference on integral first homology is nonzero exactly if \(v=2\).

The explicit family in the supplement includes the case \(a=1\) from the \(G(16,6)\) data of [Carnovale and Polizzi, Proposition 4.1](https://arxiv.org/pdf/0704.0446#page=10). For \(a\ge2\), the nonidentity automorphism fixes integral first homology and all rational and mod-two cohomology while moving an integral degree-two class by a nonzero divisible element of order two. This holds for unbounded \(p_g=4^{a-1}\). Thus in the mixed irregularity-one case a rational test together with degree two modulo four suffices uniformly, and every modulus not divisible by four fails. Searches on the group identifiers, bielliptic quotients, and numerically and cohomologically trivial automorphisms did not identify a prior theorem of this exact form. There is no priority claim.

## Independent computation on cells

Run `python3 theory/notes/handover-mixed-cells.py` from the workspace root. The implementation uses integer arithmetic in the Python standard library. It constructs a cell decomposition from a punctured elliptic curve and two caps with stabilizers of order two, takes the product, and collects oriented cells under the free mixed action. The sign of swapping two oriented cells is retained. It verifies the integral boundary-square and chain-map identities before modular elimination.

For each \(i\) let \(A_i\) be the block map with first row \((d_i,0)\) and second row \((h-1,d_{i+1})\). Projecting onto the first target shows
\[
 |\operatorname{im}(h-1:H_i\to H_i)|
     =|\operatorname{im}A_i|/
             (|\operatorname{im}d_i|\,|\operatorname{im}d_{i+1}|).
\]
The script uses unit pivots followed by division by two of the residual columns over successive rings. Results are base-two logarithms of image orders in degrees one, two, three. For \(a=1\) the output is \((0,0,0)\) modulo two and \((1,2,1)\) modulo four and eight. For \(a=2\) the output is \((0,0,0)\) modulo two and \((0,2,0)\) modulo four and eight. These are checks on full homology with these coefficients, independent of the theoretical calculation with orbit-space lattices.

## An additional coefficient phenomenon

The final part of the supplementary manuscript and the function `check_zero()` in the script handle the order 64 mixed case with zero geometric genus, the data in [Kim, Lemma 3.1](https://arxiv.org/pdf/2612.24628#page=9). An involution on this surface has a nontrivial action on degree-two cohomology modulo two, trivial action on all cohomology modulo four, and nontrivial action modulo eight. The calculation over separate coefficient rings is essential. Comparing images solely by formal reduction between them would miss the failure of monotonicity. This gives a uniform sharp graded cohomology test with coefficients modulo a multiple of eight on the union of the cases of positive irregularity and zero geometric genus. The additional cases with zero irregularity and strictly positive geometric genus are not covered by that statement.
