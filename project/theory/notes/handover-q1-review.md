# Irregularity one, the sharp bound and its equality case

Independent check, 27 December 2026 in Shanghai. Audited `surfaces/integral-elliptic.tex` and Lemma `ia:twotests` in `surfaces/integral-products.tex` as available during the handover. I found no obstruction to the proposed proof of the sharp bound of three, including its order 64 extension. The separate candidate manuscript `handover-q1-order3.tex` goes further by describing equality among all surfaces isogenous to a product. Its restrictions to product quotients are essential to the classification as proved here. The sharp upper bound itself applies to arbitrary smooth projective complex surfaces of general type with irregularity one.

## Sources and historical scope

* [Cai and Liu, Theorem 0.1](https://arxiv.org/pdf/1308.3952#page=2) supplies the bound four for the rational cohomology kernel and the product quotient reduction at equality. Their paper also supplies the possible Albanese genera in the rational equality case. [Example 4.8](https://arxiv.org/pdf/1308.3952#page=30) gives rational order three on a family with \(G=C_3^2\), all elliptic inertia on one line and the acting automorphism on a different line. The first test of the present manuscript, pairing the two lines, actually excludes integral triviality there. The example with \(G=C_3\times S_3\) uses a different mechanism.
* [Catanese and Frapporti, §3.2](https://arxiv.org/pdf/2601.18389v1#page=12) ask explicitly about order four for the integral kernel. They already reduce to a central element and discuss a possible permutation of two spherical meridians. The proof under audit combines a representation-theoretic restriction on all four automorphisms with a test on the elliptic multiple fibres and two finite central extensions.
* [Carnovale and Polizzi, Main Theorem](https://arxiv.org/pdf/0704.0446#page=3) and [Proposition 3.3](https://arxiv.org/pdf/0704.0446#page=9) contain this group, the genera and the signatures. In their notation \(C\) and \(F\) have the roles of \(D\) and \(C\) here. The four-point signature has **two** connected components in that table. No inference about all surfaces with group \(G(18,3)\) follows from a single generating vector. The separate criterion below selects the component by the absence of central order-three inertia in the spherical vector.
* [Cai, Liu and Zhang, Theorem 1.1](https://arxiv.org/pdf/1209.6447#page=2) gives the rational bound of two used by the mixed reduction in the accompanying classification. [Hambleton and Pamuk](https://arxiv.org/abs/1911.10933) provide background on the periodic equivariant spectral sequence and warn against unqualified collapse assumptions. The argument here counts ranks and makes no assumption of collapse.
* Searches included the group identifier, the pair of signatures, rational and integral cohomological triviality, and the classifications with \(p_g=q=1\). I did not find a published assertion that this central automorphism acts trivially on integral cohomology, or a sharp integral bound of three in general type. The sharp statements for [properly elliptic surfaces](https://arxiv.org/abs/2412.17033) concern a different Kodaira dimension. This search establishes neither originality nor priority.

## Audit of the rational equality argument

**Albanese and restriction to the fibre.** Connected fibres identify the displayed elliptic base with the Albanese curve. A rationally invisible automorphism acts by a translation and has a fixed point by Lefschetz, so the translation is zero. The trivialization over the unramified Galois cover sends an automorphism over the base to a map from a connected open curve to the finite discrete group of automorphisms of \(C\). Its constant value commutes with \(G\) by the deck transformation rule. This map from the rational kernel to \(\operatorname{Aut}(C)\) is faithful by density. No global assertion on the automorphism group of a nontrivial family of singular fibres is required.

**Künneth and the inertia representation.** For the elliptic quotient the Euler formula for an equivariant triangulation of \(D\) gives the character
\[
 [H^1(D,\mathbb C)]=2[1]+\sum_j\big([\mathbb C[G]]-[\mathbb C[G/I_j]]\big).
\]
On an irreducible representation \(V\) the contribution of a branch is \(\dim V-\dim V^{I_j}\), the same for \(V^\vee\). This is nonnegative and positive when the inertia acts nontrivially. Since \(A\) commutes with \(G\), every nontrivial \(A\)-eigenspace is a \(G\)-submodule. A constituent meeting such an inertia would pair with its dual inside \((H^1(C)\otimes H^1(D))^G\) with a nontrivial \(A\)-character. Thus all the inertia fixes \(W\). In the converse the positive \(t\)-space on \(D\) is a trivial \(G\)-module, since the quotient cover after removing \(t\) is étale over an elliptic curve. Hence only the negative \(t\)-space on \(C\) contributes to the mixed invariants. It equals the \(A\)-invariants by disjointness and dimensions. This checks the full mixed term, including transcendental classes. Degree one and degree three are also fixed, either directly or by duality.

**Genera and stabilizers.** The inequality in the draft forces \(g\le5\). For \(g=3,5\) the integer lower and upper bounds both give \(g-b=2,3\), respectively, and \(m=2\). For \(g=4\) the forced \(m=3\) gives an upper bound of two and lower bound of three. In the two possible genera a fixed-point-free inertia involution acts as \(+1\) on \(W\) and as \(-1\) on its orthogonal complement, so it is uniquely determined on the curve. This uses the faithful action on \(H^1\) in genus at least two. It is independent of every conjugate of every meridian. Joint invariants of \(A\) and \(t\) vanish, and their intersection as groups is trivial. The trace of \((1-x^*)(1-t^*)=0\) gives exactly \(F_{xt}=2g-2+F_x\). In genus three a cyclic \(A\) has \(F_z=4,F_u=0\). The four fixed points of \(ut\) account for all fixed points of its square \(z\), so there is no extra branch labelled only by \(z\). In genus five any generator of cyclic order four would make its nontrivial square have a fixed point, contradicting freeness of \(A\).

**Action of the larger group.** Every element of \(J\) commutes with both \(G\) and \(A\), so \(G^+=GA\) preserves each inertia subgroup. The kernel of its action on \(C/J\) is precisely \(J\) by the deck group of the function field extension. The first row has three singleton labels. In the second, two distinguished pairs give a faithful permutation into \(C_2^2\). In the third, three pairs give exponent two and preserve a fixed pair, so after moving that pair to zero and infinity all mappings are scalings or reciprocal scalings. The subgroup of scalings preserving another pair has order at most two, hence the total order is at most four. In each of the last two rows one obtains \([G^+:J]\le4\), with quotient of exponent dividing two.

## Integral reduction and the extension tests

The projection of the fibre product onto the spherical orbifold group is surjective, with compatible lifted action by \((a,1)\). Thus triviality on \(H_1(S,\mathbb Z)\), a consequence of integral cohomological triviality by duality, fixes each meridian class. Equality of two standard vectors of equal order in the orbifold abelianization requires the order to be two and every other order odd. There can be at most one such pair. This already forces an involution of \(A\) into \(G\) independently of \(t\). If \(G\) is abelian these two involutions force 2-rank at least two. Otherwise the nonzero commutator pairing on \(H/2H\), with \(H=G/\langle t\rangle\), forces the same bound on \(G_{\mathrm{ab}}=H\). The spherical abelianization surjects onto it, and its 2-rank is the number of even orders less one when there is at least one even order. This excludes the exceptional swap. All four automorphisms now lie in \(Z(G)\).

For the first test, the pullback \(\operatorname{Pic}^0(E)\to\operatorname{Pic}^0(S)\) is in fact injective by connected fibres and the projection formula, and it is onto by dimension. If a character line lies there, trivializing the pullback from \(E\) to \(D\) makes the character trivial on a stabilizer of \(D\). The fact that this stabilizer acts freely on \(C\) causes no issue. The two trivializations on the whole compact connected product differ by a constant. The sign of the commutator is immaterial for detecting nontriviality. For the second test the ratio of the two lifts on the fibre product is a homomorphism because it lies in the central kernel. Conjugating one coordinate changes it by the commutator character, nonzero when nonzero on the common monodromy group. Surjectivity of the latter is critical and holds here.

* In the elementary abelian genus-three row \(J=G\), so the indicated alternating form gives a nonzero value at \(z,t\).
* In the cyclic genus-three row the faithful \(H\)-action on the genus-two curve has order at most sixteen, exponent dividing eight and rational quotient. Order sixteen indeed forces signature \((2,4,8)\). The reciprocal sum for three branch points is \(7/8\), whereas four or more give defect zero or at least \(1/4\). Such a spherical abelian vector with exactly one entry of maximal order is impossible. If \(G\) were nonabelian the alternating commutator pairing on \(H/2H\) would be nondegenerate in dimension two, putting the order-four image of \(u\) in \(2H\). This contradicts the exponent bound for a noncyclic abelian group of order at most eight. In the remaining abelian cases the only one in which \(u\wedge t\) can vanish is \(C_8\times C_2\). For that group \(t\) is outside the cyclic order-eight factor since \(u^2\) is its unique involution. If \(u=x^{2j}\), every element outside \(J\) has square \(u^{\pm1}\), hence lacks fixed points. This prevents spherical generation. If \(u=x^{2j}t\), the pullback of the dihedral extension works because every order-two entry has residue zero or the residue of \(t\), both admitting involutory lifts. Every higher order is divisible by four. The central sign preserves the orders of all nontrivial meridians, so both product relations can be imposed without changing orders.
* In genus five nonabelianity makes the commutator form nondegenerate as above. In the abelian case the image of \(t\) in \(G/2G\) cannot be zero, since killing a divisible element would preserve the rank of at least three. Triviality of every alternating test then puts the image of \(A\) into \(2H\) in both cases. Two independent involutions in \(2H\) and \(|H|\le16\) force \(H=C_4^2\). For the resulting Klein action every branch pair is precisely a short orbit, since point stabilizers in a finite Möbius group are cyclic. The three squares of the order-four inertia elements multiply to \(t\), impossible in the abelian case. In the nonabelian case the proposed presentation has at most \(4^2\cdot2\) normal words, and the target has that order. For the extension by a sign, the square of the stated action sends \(Y\) to \(cY\) and fixes \(T,c\), hence the action has order four. The norm of each generator over the four translates is one. The element \(g\lambda^2(g)\) has square one for every \(g\) in the abelian normal subgroup. These facts show exponent four of the entire extension. The lifts of the elliptic meridians are \(T,cT\), both involutions. Finally \([X,X^2T]=c\), which is the required obstruction. All product relations can be corrected independently by a central sign.

## The order-three example and its exact range

For \(G=C_3\times S_3\) as in the draft, \([hs,t]=t^{-2}=t\). Thus the elliptic relation holds with meridian \(t^{-1}\). The elements \(ht\) and \(ht^{-1}\) generate the two independent three-parts, and the reflection completes the spherical generation. The inertia powers up to conjugation are disjoint. The genera are four and seven, and \(C/\langle h,t\rangle\to\mathbb P^1\) is the double cover branched at exactly the two involutory meridians. This gives the complementary invariant subspaces of dimension four and the asserted trivial action over \(\mathbb Q\).

In the quotient by \([\Pi_C,N]\) the two products \(xy,ab\) are central, so the indicated pairs commute. Their equal inverse products have coprime orders and are trivial. The commutator of \(x\) and \(axa\) is central, inverted by \(a\), and killed by three. Hence the extension has at most eighteen elements. Alternatively \(H_2(C_3\times S_3,\mathbb Z)=0\) by transfer on the Sylow subgroups of \(S_3\) and the product formula. The spherical orbifold group has abelianization of order six, mapping onto \(G_{\mathrm{ab}}\) of the same order. Its five-term homology sequence gives \(N/[\Pi_C,N]=0\) for *all* vectors with these orders. The fibre product therefore has first homology \(\mathbb Z^2\), and every degree of integral cohomology is torsion-free.

The separate classification proof addresses all surfaces isogenous to a product, with no requirement on \(p_g\). In the unmixed case, order three forces \(g(C)=4\) and common elliptic inertia of order three. The quotient by the automorphism has first homology \(\mathbb Z^2\) by van Kampen. The odd prime obstruction in the accompanying proof forces exactly one elliptic branch point. The four distinct signed inertia labels of the central rank-two three-subgroup on \(C\) then force \(G=C_3\times S_3\). In the mixed case the canonical double cover would have irregularity two and a rationally cohomologically trivial automorphism of order three, excluded by Cai, Liu and Zhang.

Both connected components in the Carnovale–Polizzi four-point entry can be distinguished explicitly. The vector of the draft has no central order-three branch subgroup. A vector with one central order-three branch subgroup is
\[
       (h,\ h^{-1}t,\ s,\ st^{-1}).
\]
It generates and is disjoint from the elliptic inertia. The number of central inertia subgroups is invariant under Hurwitz moves and group automorphisms, so these two choices account for different components. With the component count of the classification the criterion selects one of the two components. This does not classify equality on surfaces outside the product-quotient hypothesis.

## Reproducible finite tests

The following standard-library Python check verifies the two central extensions used in the exceptional rows and the generating vectors. It supplements the independent reasoning above.

```python
from itertools import product
def normprod(a,b):
    i,j,k=a
    x,y,z=b
    return (i+x)%4,j^y,k^z
def twist(x,n):
    for _ in range(n%4):
        i,j,k=x
        x=i,j^(i%2),k^j
    return x
def mult(a,b):
    x,i=a
    y,j=b
    return normprod(x,twist(y,i)),(i+j)%4
e=((0,0,0),0)
X,Y,T,c=((0,0,0),1),((1,0,0),0),((0,1,0),0),((0,0,1),0)
def prod(*ls):
    a=e
    for x in ls:
        a=mult(a,x)
    return a
def com(a,b):
    return prod(a,b,a,a,a,b,b,b)
elts=list(product(product(range(4),range(2),range(2)),range(4)))
assert len(elts)==64 and all(prod(x,x,x,x)==e for x in elts)
assert all(com(x,c)==e for x in elts)
assert com(X,Y)==T and com(X,T)==com(X,prod(X,X,T))==c
assert all(mult(x,x)==e for x in (T,prod(T,c)))
print('Order 64 extension and the central sign verified')
def dprod(a,b):
    i,j=a
    u,v=b
    return (i+(-1)**j*u)%4,j^v
def ok(i,j,a,b):
    if (i%2,j) != ((a%2)^b,b):
        return True
    n=next(n for n in (1,2,4,8) if (i*n)%8==j*n%2==0)
    if n==1: return True
    x=(0,0)
    for _ in range(n):
        x=dprod(x,(a,b))
    return x==(0,0)
assert all(ok(i,j,a,b) for i,j,a,b in product(range(8),range(2),range(4),range(2)))
print('All nontrivial orders preserved by the dihedral pullback')
def gm(a,b):
    i,j,k=a
    x,y,z=b
    return (i+x)%3,(j+(-1)**k*y)%3,k^z
h,t,s=(1,0,0),(0,1,0),(0,0,1)
id3=(0,0,0)
def gp(*ls):
    r=id3
    for x in ls:
        r=gm(r,x)
    return r
def gi(a):
    return gp(*([a]*5))
def generated(ls):
    g={id3}
    while True:
        o=len(g)
        g.update(gm(i,j) for i in list(g) for j in ls)
        if o==len(g): return g
cv=(gm(h,t),gi(gm(h,t)),s,s)
dv=(gm(h,s),t,gi(t))
assert gp(*cv)==gp(dv[0],dv[1],gi(dv[0]),gi(dv[1]),dv[2])==id3
assert len(generated(cv))==len(generated(dv))==18
sph={gp(g,x,gi(g)) for g in generated(cv) for a in cv for x in generated([a])}
assert sph.isdisjoint({h,t,gi(h),gi(t)})
print('Both order 18 generating vectors verified')

other=(h,gm(gi(h),t),s,gm(s,gi(t)))
assert gp(*other)==id3 and len(generated(other))==18
assert all(t not in generated([x]) for x in other)
print('Second component vector verified')
```
