# Integral cohomology at irregularity two

Independent audit and alternative proof, 27 December 2026, Shanghai. The topological proof below uses only ordinary relative cohomology of a double cover. The group calculation was checked directly against the two orbifold presentations. Its input is the classification of the possible rational kernel. It does not require enumerating the finite groups.

## 1. Scope and status in the literature

* [Cai, Liu and Zhang, Theorems 1.1 and 1.3](https://arxiv.org/pdf/1209.6447#page=2) reduce the rationally invisible automorphisms of the relevant unmixed surfaces to [Example 4.6 and Remark 4.7](https://arxiv.org/pdf/1209.6447#page=12). Their remark asks about integral cohomological rigidity. In the arXiv text consulted, Theorem 4.9 appears to omit a negation. Its proof starts with nontrivial rational kernel. Theorem 1.3 gives the intended hypothesis explicitly. The [journal abstract](https://doi.org/10.1112/S0010437X13007264) also describes the nontrivial rational case.
* [Wenfei Liu, Theorem 0.1](https://arxiv.org/pdf/1505.03929#page=2) proves that a minimal general type surface of irregularity two with a nontrivial rationally invisible automorphism is necessarily isogenous to a product of unmixed type. The isotopy conclusion of that paper is a different issue.
* [Catanese and Frapporti, Question 18, arXiv:2601.18389v1](https://arxiv.org/pdf/2601.18389v1#page=12) specifically ask about integral cohomology in this general type setting. They report earlier work with Gromadzki on first homology, including examples where that action is trivial. Their text isolates \(H^2\) as the outstanding issue. Translations of an abelian surface already answer the literal question affirmatively if one drops general type.
* Searches for work on integral cohomological rigidity of these irregular surfaces and on involutions of four-manifolds found no paper settling this particular question. This does not establish priority. Related topological work includes [Hambleton and Pamuk, Theorem A and Example 7.2](https://math.mcmaster.ca/ian/papers/Hambleton_Pamuk_2021.pdf#page=3). Their example disproves a proposed general collapse assertion for homologically trivial actions even when first homology is torsion-free. No collapse assertion is used below.

**Result checked.** For smooth complex projective surfaces of general type with \(q\ge2\) the action of the automorphism group on integral singular cohomology is faithful. When a minimal such surface has rational kernel of order two, the difference from the identity of its nontrivial element on integral \(H^2\) has image the whole torsion subgroup. This gives a candidate answer to the indicated question. Peer review and a broader literature check remain appropriate.

## 2. The topological rank formula without equivariant spectral sequences

Let \(M\) be a closed connected oriented smooth four-manifold and \(h\) an orientation-preserving smooth involution whose fixed locus is nonempty and finite. Put \(Y=M/\langle h\rangle\). Define
\[
 t=\dim_{\mathbb F_2} H_1(M,\mathbb Z)[2],\qquad
 t'=\dim_{\mathbb F_2} H_1(Y,\mathbb Z)[2],\qquad
 v=\dim_{\mathbb Q} H^2(M,\mathbb Q)^- .
\]
Write \(r\) for the rank of \(h^*-1\) on \(H^2(M,\mathbb F_2)\). All undecorated cohomology groups in this section have coefficients in \(\mathbb F_2\).

**Proposition.** There is a natural alternating pairing \(Q\) on \(H^1(Y)\) such that
\[
        r=v+2(t-t')+\operatorname{rank} Q,\qquad
        0\le \operatorname{rank} Q\le 2t'.
\]
In particular \(v+2(t-t')\le r\le v+2t\) and \(r\equiv v\pmod 2\). If \(t'=0\), then \((h^*-1)H^2(M,\mathbb Z)\) contains all the two-primary torsion of \(H^2(M,\mathbb Z)\).

**Proof.** Average a metric. Small invariant balls about the fixed points are linear with action \(-I\), since the fixed locus is discrete. Delete their interiors, obtaining a double cover
\[
       p:(M_0,\partial M_0)\longrightarrow(Y_0,\partial Y_0).
\]
Each quotient boundary component is \(\mathbb{RP}^3\) and \(Y\) is recovered by coning these components separately. Let \(w\in H^1(Y_0)\) classify the cover. Write
\[
 A=H^2(Y_0,\partial Y_0)=H^2(Y),\qquad
 B=H^2(M_0,\partial M_0)=H^2(M).
\]
These identifications follow from excision for the pair with the finite set of cone points. Relative cohomology in degrees at least two agrees with the ordinary cohomology of the filled space.

The relative double-cover sequence is
\[
 H^1(Y_0,\partial Y_0)\xrightarrow{w} A
    \xrightarrow{p^*} B \xrightarrow{\mathrm{tr}} A
    \xrightarrow{w}H^3(Y_0,\partial Y_0).
\]
Indeed the two-sheeted permutation local system sits in an exact sequence whose inclusion is diagonal and quotient is summation. The extension class is \(w\), since the two possible choices of a sheet for a splitting differ by the diagonal element. Thus the connecting morphism is cup product with \(w\), also on relative cochains. The composite \(p^*\mathrm{tr}\) is \(1+h^*\).

Set \(P=\ker p^*\subset A\). By exactness,
\[
\begin{aligned}
 r
 &= \dim B-\dim A+\dim P-\dim(P\cap\ker(w:A\to H^3(Y_0,\partial Y_0)))\\
 &= \dim B-\dim A+
   \operatorname{rank}\left(w^2:H^1(Y_0,\partial Y_0)\to H^3(Y_0,\partial Y_0)\right).
\end{aligned}
\]
Let \(K=\ker[H^1(Y_0)\to H^1(\partial Y_0)]\). Mayer–Vietoris identifies \(K\) with \(H^1(Y)\). Equivalently it is the image of relative degree one. In the relative group the kernel of this last map is \(\delta H^0(\partial Y_0)\), with \(\delta\) denoting the boundary in the pair sequence.

The image under \(w^2\) of \(\delta H^0(\partial Y_0)\) is exactly \(\delta H^2(\partial Y_0)\). Indeed \(w\) is the generator on each boundary component and its square generates the second cohomology of that component. Poincaré–Lefschetz duality identifies \(\delta H^2(\partial Y_0)\) with the annihilator of \(K\) in \(H^1(Y_0)^\vee\), since the boundary map is adjoint to restriction. Its dimension is \(d=h^1(Y_0)-h^1(Y)\). The remaining rank is that of the pairing
\[
       Q(\alpha,\beta)
        =\langle \widetilde\alpha\smile w^2\smile\beta,
                            [Y_0,\partial Y_0]\rangle,\qquad
          \alpha,\beta\in K,
\]
where \(\widetilde\alpha\) lifts \(\alpha\) to relative cohomology. The annihilator description proves independence of the lift and the rank decomposition. One may also lift the second entry, which proves symmetry. For a degree-one class its square is the reduction of its integral Bockstein, including for relative cohomology by collapsing the boundary. Thus \(Q(\alpha,\alpha)=0\), since the product of the two Bocksteins of \(\widetilde\alpha,w\) is torsion in \(H^4(Y_0,\partial Y_0;\mathbb Z)=\mathbb Z\). The mod-two reductions of integral degree-one classes of \(Y\) form a totally isotropic subspace of codimension \(t'\), by the same argument using the integral lift of \(w^2\) and an integral relative lift of the first factor. This proves \(\operatorname{rank}Q\le 2t'\).

Put \(b'=b_1(Y;\mathbb Q)\) and \(b_2=b_2(M;\mathbb Q)\). Rationally the quotient has the invariant cohomology of the cover, for example by invariant cellular cochains after equivariant subdivision. The degree-one and degree-three invariant dimensions agree by duality. Thus
\[
 \chi(Y)=2-2b'+b_2-v .
\]
On the other hand, \(h^4(Y)=1,\ h^3(Y)=h^1(Y_0)\) by the relative description and duality, while \(h^1(Y)=b'+t'\). Consequently
\[
 \dim A=b_2-v+2t'+d,\qquad
 \dim B=b_2+2t .
\]
For the second equality use integral duality and the universal coefficient theorem. Substitution gives the formula.

For the last assertion let \(L=H^2(M,\mathbb Z)\), \(J=(h^*-1)L\), \(T=L[2^\infty]\). In the coefficient sequence \(L/2L\hookrightarrow H^2(M)\) the quotient \(H^3(M,\mathbb Z)[2]\) has dimension \(t\). The image on \(L/2L\) has dimension at most \(v+\dim(((J\cap T)+2T)/2T)\), as \(J\) has free rank \(v\). Thus \(r=v+2t\) implies \((J\cap T)+2T=T\). Iteration gives \(T\subset J\). This proves the proposition.

**Check against the earlier Borel calculation.** Write \(b=b_1(M;\mathbb Q)\), \(u=\operatorname{rank}(h^*-1)\) in mod-two degree one. A fixed point supplies a section, so all invariant degree-one classes lift. Their images on the fixed points, after removing the constant class, have dimension \(b+t-u-b'-t'\). The kernel of the full restriction on equivariant degree one consists of the characters killing fixed-point stabilizers, hence is \(H^1(Y)\). In a sufficiently high column the degree-one filtration piece is generated by these lifts multiplied by base powers. After localization its dimension is exactly the displayed number. Duality on \(E_2\) makes the ranks of the two middle \(d_2\) maps equal. With \(a\) this common rank and \(c\) the rank of \(d_3\) from row three to row one one gets \(a+c=b'+t'-u\). Counting total losses \(4a+2c\) gives \(r=v+2(t-t')+c\), in agreement with the elementary relative calculation.

## 3. The quotient in the irregular family

Take the generating vectors of Example 4.6. Write \(G=C_{2m}\oplus C_{2mn}\) or \(C_2\oplus C_{2m}\oplus C_{2mn}\), and \(\gamma_1,\gamma_2\) for the distinct order-two inertia elements. Let \(n_1=2k,\ n_2=2\ell\), both positive. The two orbifold groups of elliptic curves have presentations
\[
  \Gamma_i=\left\langle A_i,B_i,X_{i1},\ldots,X_{in_i}\
    \middle|\
      X_{ij}^2=1,\ [A_i,B_i]\prod_j X_{ij}=1\right\rangle .
\]
The epimorphisms \(\rho_i:\Gamma_i\to G\) send all \(X_{ij}\) on the \(i\)-th side to \(\gamma_i\). Then
\[
 \Pi=\pi_1(S)=\Gamma_1\times_G\Gamma_2,\qquad
 \Pi'=\{(u,v):\rho_1(u)-\rho_2(v)\in\langle\gamma_1+\gamma_2\rangle\}.
\]
Here \(\Pi'\) acts on the bidisc with orbit space \(Y=S/h\), for \(h\) induced by \((\gamma_1,\gamma_2)\).

The only possible stabilizers in either disc are conjugates of the order-two meridian subgroups. In \(\Pi'\) both entries of a nontrivial stabilizer must be nonidentity meridians up to conjugation, because neither individual \(\gamma_i\) belongs to the subgroup generated by their sum. Conversely any such pair belongs to \(\Pi'\) and has a fixed point. Thus the fixed set downstairs is finite, nonempty and consists only of isolated points. The group \(\pi_1(Y)\) is \(\Pi'\) modulo the normal subgroup generated by all such pairs. Indeed deleting the locally finite set of fixed lifts in the bidisc leaves a simply connected manifold by general position in real dimension four. The free quotient has group \(\Pi'\), and attaching the cones on the \(\mathbb{RP}^3\) links kills exactly the stabilizer loops by van Kampen.

Project to the two pairs of handle coordinates in \(\mathbb Z^4\). The image is the lattice where their \(G\)-images agree modulo \(\langle\gamma_1,\gamma_2\rangle\), a finite-index subgroup of \(\mathbb Z^4\). Necessity is immediate, and arbitrary meridian powers give sufficiency. In the kernel each coordinate is a word in conjugates of meridians, because setting all meridians equal to one gives \(\mathbb Z^2\) on each side. The two word lengths have the same parity by the defining condition of \(\Pi'\) and independence of the two distinct order-two elements. Insert pairs of identical involutions to make the lengths equal. Pair corresponding letters. Each pair has a fixed point as just shown. Thus the kernel is precisely the subgroup killed on filling the quotient. In particular
\[
                      \pi_1(Y)\simeq\mathbb Z^4,\qquad t'=0 .
\]
The displayed isomorphism is abstract. In general the handle projection does not surject onto the original full lattice.

## 4. Integral first homology, including its torsion and action

Set \(V=G/2G,\ d=\dim_{\mathbb F_2} V\in\{2,3\}\), \(W=\bigwedge^2_{\mathbb F_2}V\), \(K_i=\ker\rho_i\), \(D_i=\Gamma_i/[K_i,\Gamma_i]\). The commutator subgroup of each \(D_i\) is central. The meridians commute with one another since they have the same image and their ratios are central. Commutators involving a meridian have order dividing two, as do \([A_i,B_i]\) by the product relation. Hence the commutator pairing is a quotient of \(W\).

To prove equality take any independent pair of linear functionals on \(V\) with values in \(\mathbb F_2\). After changing the basis of their joint quotient, the image of \(\gamma_i\) is zero or a coordinate vector. This basis change preserves the determinant over \(\mathbb F_2\). Use \(D_4\to C_2^2\) with the two reflection generators \(s,sr\) lifting the coordinate vectors and kernel generated by \(r^2\). Lift the handles arbitrarily. Lift the meridians by involutions or the identity. The remaining central error in the product relation can be removed by multiplying one meridian lift by \(r^2\), which preserves the square relation. This homomorphism factors through \(D_i\) because \(K_i\) maps into the centre. Its commutator pairing is the chosen determinant. Taking all pairs separates \(W\). Thus \([D_i,D_i]\simeq W\), canonically by the commutator.

The common-image condition on the two abelianizations defines a subgroup \(P\subset (\Gamma_1)_{\rm ab}\times(\Gamma_2)_{\rm ab}\). The map \(\Pi_{\rm ab}\to P\) is surjective because \(G\) is abelian. Its kernel is \(W\). Indeed \([K_i,\Gamma_i]\) in the individual factors lie in \([\Pi,\Pi]\), by surjectivity of the opposite projection to \(G\). The two remaining commutator groups give \(W\oplus W\), and commutators of pairs give the diagonal copy of \(W\), since every pair of elements of \(G\) has simultaneous lifts. Quotient by this diagonal.

The orbifold abelianizations are \(\mathbb Z^2\oplus (\mathbb Z/2)^{n_i-1}\). A torsion pair belongs to \(P\) precisely when the two meridian parities are both zero. Each even-parity part has dimension \(n_i-2\), including zero for \(n_i=2\). Generators \(X_{i1}X_{ij}\) paired with the identity on the other side lift to elements of order dividing two in \(\Pi_{\rm ab}\), because the meridians commute in \(D_i\). Consequently
\[
   H_1(S,\mathbb Z)\simeq\mathbb Z^4\oplus(\mathbb Z/2)^t,\qquad
   t=\binom d2+2k+2\ell-4\ge1 .
\]
For a pair in \(\Pi\) with common image \(g\in G\), conjugation by a lift of \((\gamma_1,\gamma_2)\) changes its class by
\[
                    (\overline\gamma_1+\overline\gamma_2)\wedge\overline g
                           \quad\text{in } W .
\]
This proves the first-homology assertion, including the cases where \(\gamma_1,\gamma_2\) have equal images modulo two. Its rank is zero in that case and \(d-1\) otherwise. The class is unaffected by lift choices, as changes by elements of \(K_i\) have trivial commutator in \(D_i\).

## 5. Consequences and checks on quantifiers

On these examples \(h\) acts rationally trivially by the classification, so \(v=0\). Since \(t'=0\), the proposition gives \(r=2t\) and \((h^*-1)H^2(S,\mathbb Z)=H^2(S,\mathbb Z)_{\rm tors}\). The reverse inclusion follows from rational triviality, and there is no odd torsion by the calculation of \(H_1\). The smallest case \(d=2,\ k=\ell=1\) still gives \(t=1\). Even when the action on \(H_1\) is trivial, that on \(H^2\) therefore is not. The image on \(H^3\) is the Poincaré dual of the wedge image just computed. This is exactly the additional degree-three test required when comparing \(f\) and \(h\circ f\) by integral pullbacks. Rational and integral pullbacks in degree one coincide as tests of this involution, since integral degree one is torsion-free.

The classification starts with minimal surfaces. Any automorphism of a smooth general type surface descends to the unique minimal model, and pullback from the minimal model injects on cohomology by degree one and duality. An automorphism covering the identity on that model is the identity on a dense open set. Thus integral faithfulness passes to arbitrary smooth models. For \(q\ge3\) rational faithfulness already suffices.
