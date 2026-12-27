# 从上同调恢复态射，任意维数的结构问题

研究笔记 · 2026-12-25 · 复数域

核心对象是拉回映射的纤维。令 $X,Y$ 是连通光滑射影簇，记

$$
\mathcal R_\varphi=\{f\in\operatorname{Hom}(X,Y)\mid f^*=\varphi:H^*(Y,\mathbb Q)\to H^*(X,\mathbb Q)\}.
$$

下面将文献已有定理与利用这些定理作出的推论分开。第一节适用于任意态射。第二节起假设纤维中有一张有限满态射。自态射的情形由第三节单独处理。全文无需假设映射有有限阶。

## 1　动手分类以前，先区分三个问题

1. **实现。** 给定 $\varphi$，是否存在一张态射实现它？
2. **形变。** 一张实现 $f$ 所在的连通分支有什么结构？
3. **分支之间的区别。** 给定 $\varphi$，还有哪些别的连通分支？何时只差自同构？当端点也变化时，能否控制分支数？

### 固定两端时的基础事实

设 $m=\dim Y$。对任意映射，图像 $\Gamma_f\subset X\times Y$ 满足

$$
\int_{X\times Y}[\Gamma_f]\smile p_X^*u\smile p_Y^*v
=\int_Xu\smile f^*v.
$$

由 Künneth 公式和 Poincaré 对偶，$\varphi$ 等价于指定 $H^{2m}(X\times Y,\mathbb Q)$ 中的图像类。指定 Hodge 类之后，仍需找到表示它且第一投影为同构的子簇。

固定很充沛丛 $L_X,L_Y$。图像的 Hilbert 多项式为

$$
P_f(t)=\chi(X,(L_X\otimes f^*L_Y)^{\otimes t}).
$$

由 Riemann–Roch，它由 $f^*c_1(L_Y)$ 决定。图像在固定 Hilbert 多项式的 Hilbert 概形中构成开子集，拉回在连通族中恒定。因此 $\mathcal R_\varphi$ 是有限型的开闭分支之并，连通分支数有限。这里允许不同的源靶维数。参见 [Stacks Project 的 Hom 空间构造](https://stacks.math.columbia.edu/download/quot.pdf)。

若纤维中有一张有限满态射，则同纤维中每张态射都有限满射，因为 $f^*L_Y$ 的数值类充沛且两端等维。次数 $d$ 已由最高次拉回确定。

### 已有的一般定理

[Hwang–Kebekus–Peternell，定理 1.2、推论 1.3](https://arxiv.org/pdf/math/0307220#page=2)对非单直纹光滑射影靶 $Y$ 证明，每张满态射 $f$ 都有一个中间有限 étale 覆盖 $Z\to Y$，使其所在的 $\operatorname{Hom}_f(X,Y)$ 由 $\operatorname{Aut}^0(Z)$ 的作用给出。该分支为光滑阿贝尔簇，维数至多为 $\dim Y-\kappa(Y)$。因而固定拉回时，分支内部的连续自由度已有解释。这里 $Z$ 随 $f$ 构造，并未保证不同分支共用同一中间覆盖。

一般型靶时各满射分支为约化点。[Kobayashi–Ochiai](https://doi.org/10.1007/BF01389863)更给出固定两端时所有占优有理映射的有限性。[Bartsch–Javanpeykar–Rousseau，2026 年预印本，定理 A](https://arxiv.org/pdf/2602.02314#page=3)允许靶变化，固定源，对轨形基底为一般型的映射按靶的双有理等价计数。

## 2　有限满态射的分类归约

以下为把标准覆盖理论用于拉回纤维的推论。令

$$
S_\varphi=\{u\in\operatorname{Aut}(X)\mid u^*\varphi=\varphi\}.
$$

它逐点固定拉回像，并包含 $\operatorname{Aut}^0(X)$。它固定一个充沛类，故只有有限多个连通分支，这也可将第一节的 Hilbert 多项式论证用于自同构而得到。

令 $R_f$ 为分歧除子，$B_f$ 为 $f_*R_f$ 的约化支集，$\varphi_!$ 为 $\varphi$ 关于 Poincaré 对偶的伴随。分歧公式及投影公式给出

$$
[R_f]=c_1(K_X)-\varphi c_1(K_Y),\qquad
[f_*R_f]=\varphi_!c_1(K_X)-d\,c_1(K_Y).
$$

右端只含已知数据。第二式固定的是带重数的分支除子的上同调类，一般不能据此确定其支集。

在 $U_f=Y\setminus B_f$ 上，$f$ 给出连通有限 étale 覆盖。取其单值表示的共轭类

$$
[\rho_f]\in
\operatorname{Hom}_{\rm trans}(\pi_1(U_f),\mathfrak S_d)/\mathfrak S_d .
$$

**同一纤维内的判据。** 对 $f,g\in\mathcal R_\varphi$ 有

$$
g=f\circ u\text{ 对某个 }u\in S_\varphi
\quad\Longleftrightarrow\quad
B_f=B_g\ \text{且}\ [\rho_f]=[\rho_g].
$$

右端中在相同开集上比较。正向是覆盖的同构不变性。反向由 [Riemann 存在定理，Milne 定理 3.4](https://www.jmilne.org/math/CourseNotes/LEC.pdf#page=28)，覆盖在该开集上代数同构。因 $X$ 正规且在 $Y$ 上有限，该同构由函数域同构唯一延拓到正规化，得到 $g=f\circ u$。再用 $g^*=f^*$ 得 $u\in S_\varphi$。

因此当分支支集固定时，给定次数只有有限多个 $S_\varphi$ 轨道，因为复拟射影簇的基本群有限生成。这是分类的归约，还须判定哪些支集和单值给出与指定 $X$ 同构的正规化，以及是否能实现 $\varphi$。

## 3　无分歧时，连通分支和离散差异都能写出来

若 $\mathcal R_\varphi$ 中有一张 étale 覆盖，则其中每张映射均 étale。事实上 $[R_f]=0$，有效除子和充沛类的交数迫使 $R_f=0$。此时只剩下 $\pi_1(Y)$ 的指数 $d$ 子群共轭类。

[Aprodu–Kebekus–Peternell，定理 5.2](https://arxiv.org/pdf/0705.4602#page=8)直接给出 étale 自态射的连通分支。其切空间证明也适用于任意有限 étale 的 $f:X\to Y$。记 $D_f=\{u\in\operatorname{Aut}(X)\mid f\circ u=f\}$，则

$$
\operatorname{Hom}_f(X,Y)\ \simeq\
(D_f\cap\operatorname{Aut}^0(X))\backslash\operatorname{Aut}^0(X).
$$

具体地，$u\mapsto f\circ u$ 的微分为

$$
H^0(X,T_X)\xrightarrow{\,df\,}H^0(X,f^*T_Y).
$$

它是同构。稳定子 $D_f$ 有限，轨道的维数等于整个 Zariski 切空间的维数，故 Hom 概形在此光滑，轨道为开集。分支中每个点都 étale，因而该分支由互不相交的开轨道分解。连通性说明恰有一个轨道。

令 $\mathscr H_\varphi$ 为实际出现的子群 $f_*\pi_1(X)\subset\pi_1(Y)$ 的共轭类集合，每类选一张代表 $f_H$。这里的 $f_*$ 指基本群同态。第二节的判据给出按覆盖同构类的分解，进而得到

$$
\mathcal R_\varphi(\mathbb C)\simeq
\coprod_{[H]\in\mathscr H_\varphi}D_{f_H}\backslash S_\varphi,
\qquad
\#\pi_0(\mathcal R_\varphi)
=\sum_{[H]\in\mathscr H_\varphi}
[S_\varphi:D_{f_H}\operatorname{Aut}^0(X)] .
$$

第一式是选定代表后的集合分解。第二式用到 $\operatorname{Aut}^0(X)$ 在 $S_\varphi$ 中正规。若 $\pi_1(Y)$ 可由 $r$ 个元素生成，则右端至多为 $(d!)^r[S_\varphi:\operatorname{Aut}^0(X)]$。这只是一条粗界，仍然依赖于端点。

### 对满自态射的结论

设 $X=Y$。光滑射影簇上的满自态射有限，因为 $f^*$ 在 $N^1(X)_\mathbb R$ 上为同构，若收缩曲线则所有除子类与该曲线的交数都为零。又 $f^*$ 在整个有理上同调上可逆，故 $S_\varphi=A_X=\ker(\operatorname{Aut}(X)\to\operatorname{GL}(H^*(X,\mathbb Q)))$。

[Nakayama–Zhang，Remark 1.1](https://arxiv.org/pdf/0903.3729#page=5)指出，任意非单直纹光滑射影簇的满自态射都 étale。特别地，上述分解涵盖 $K_X$ 为 nef 的光滑射影极小簇。对 $K_X$ 伪有效的情形，也可直接迭代

$$
K_X=(f^m)^*K_X+\sum_{j=0}^{m-1}(f^j)^*R_f.
$$

用固定整充沛类的 $(n-1)$ 次幂相交，右端第一项非负。若 $R_f\ne0$，和中每项至少贡献 1，与左端固定矛盾。

**进一步的充分条件。** 若 $\pi_1(X)$ 是无挠阿贝尔群，则 $H^1(X,\mathbb Q)$ 上的拉回已决定基本群同态，因为该群嵌入其有理化。因此在上述无分歧情形，

$$
f^*=g^*\quad\Longleftrightarrow\quad
g=f\circ u\quad(u\in A_X).
$$

对任意基本群，在 $f^*=g^*$ 的前提下，存在这样的 $u$ 当且仅当两张覆盖的基本群像共轭。对非可逆的满自态射，这里说的是源上的前复合。

## 4　由此得到的研究方向

- 固定拉回时，研究哪些基本群像能够出现，特别是有理上同调看不见的挠元和非交换信息。两个实现有相同的所有迭代拉回，因为 $(f^k)^*=(f^*)^k$，单靠增加迭代次数不会增加区分能力。
- 有分歧时，研究固定分支除子类中允许哪些支集，如何沿分支除子族追踪单值，以及何时正规化仍给出指定的源。这里自然出现 Hurwitz 空间与模空间。
- 允许 $X,Y$ 一起变化时，固定上同调标记，比较图像类的 Hodge 轨迹与实际态射的形变像。这是实现问题。固定端点时 Hom 的光滑性不能代替这个比较。
- 若追求只依赖维数和次数的统一界，还要消除基本群和自同构群的依赖。参见[一般型靶的有界性证明草稿](equal-pullbacks-bounds.md)。关于一般型曲面上唯一性的限制，另见[补充算例](equal-pullbacks.md)。
