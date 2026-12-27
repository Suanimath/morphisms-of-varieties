# 同一个上同调拉回能对应多少张有限满态射？

研究笔记 · 2026-12-25 · 复数域

文献进度见第 1 节。第 2 至 4 节为本次推导，尚未作独立同行核验，也未完成优先权调查。另一份[有界性证明草稿](equal-pullbacks-bounds.md)处理固定任意次数的情形。

设 $X,Y$ 是同维连通光滑射影簇，记

$$
A_V=\ker\bigl(\operatorname{Aut}(V)\to\operatorname{GL}(H^*(V,\mathbb Q))\bigr),
\qquad
R_d(X,Y;\varphi)=
\{f:X\to Y\text{ 有限满射}\mid\deg f=d,\ f^*=\varphi\}.
$$

这里固定所有次数的有理上同调拉回。最高次拉回已经确定 $d$。当 $X,Y$ 在光滑射影极小一般型 $n$ 维簇中变化时，记这些集合基数的上确界为 $B_{n,d}$。未取任何自同构商。下文的 $A_V$ 在一些文献中叫做 numerically trivial automorphisms，其他作者也用 cohomologically trivial 指整系数版本，须先看系数。

## 1　文献进度

### 直接研究相同拉回的结果

[Naranjo–Pirola，Amer. J. Math. 129 (2007), 1689–1709](https://doi.org/10.1353/ajm.2007.0040) 的第 6 节直接研究任意维数下的拉回等价类。下文将原文的靶 $Z$ 改记为 $Y$。

按[定义 2.1](https://arxiv.org/pdf/math/0511463#page=6)和[定义 6.2](https://arxiv.org/pdf/math/0511463#page=18)，令 $T_Y\subset H^n(Y,\mathbb Q)$ 为复化后包含 $H^{n,0}(Y)$ 的最小有理 Hodge 子结构。将两张占优有理映射归入同一类的条件是 $f^*|_{T_Y}=g^*|_{T_Y}$。所以固定全部有理上同调拉回得到的有限满态射集合，包含在他们的一个等价类中。

设 $X,Y$ 为光滑射影一般型 $n$ 维簇，$n\ge2$，$K_X,K_Y$ 均 nef，且 $\dim\Phi_{|K_Y|}(Y)\ge n-1$。由[命题 6.4，发表版第 1708 页](https://diposit.ub.edu/server/api/core/bitstreams/1bec3248-e81c-475f-b8ec-a789696020e9/content#page=20)，对 $f\in R_d(X,Y;\varphi)$ 有

$$
\#R_d(X,Y;\varphi)\le \#[f]_{T_Y}\le 2n\,K_X^n K_Y^n .
$$

证明中，顶次形式的拉回相同使各映射在复合靶的典范映射后相同。将典范像一般投影到 $\mathbb P^{n-1}$，便可在共同的曲线纤维上计数。这里控制的是单个等价类，文中定理 1.5 另行估计所有映射的总数。若 $p_g(Y)=0$，则 $T_Y=0$，典范像维数的假设不成立。

### 相关的有限性与有界性定理

- **固定典范体积。** [Bandman–Markushevich（1994），定理 1](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms010208.pdf#page=2) 给出所有占优有理映射的总数上界。对光滑、典范丛大且 nef 的两端，此界只依赖于 $n$ 和 $K_X^n$，不要求典范像维数。允许有典范奇点时还依赖于两端指数之积。
- **固定两端。** [Kobayashi–Ochiai（1975）](https://doi.org/10.1007/BF01389863)证明到一般型靶的占优有理映射只有有限个。[Hwang–Kebekus–Peternell，定理 1.2、推论 1.3](https://arxiv.org/pdf/math/0307220#page=2)给出非单直纹光滑靶的满射所在 Hom 连通分支的结构及维数上界 $\dim Y-\kappa(Y)$。一般型时每个这样的分支都是一个约化点。不同映射即使图像的有理上同调类一样，也无法在固定两端的同一连通族中变形到彼此。
- **允许靶变化。** [Bartsch–Javanpeykar–Rousseau，2026 年预印本，定理 A](https://arxiv.org/pdf/2602.02314#page=3)将 Maehara–Severi 型有限性推广到轨形基底为一般型的映射。这里固定源，按靶的双有理等价计数。$B_{n,d}$ 还允许源变化，并且计入每张不同的态射。
- **直接估计拉回纤维。** [Naranjo–Pirola，Amer. J. Math. 129 (2007), §4.1，命题 4.3](https://arxiv.org/pdf/math/0511463#page=11)在一般型极小曲面之间取靶上两个线性无关的全纯二形式 $\alpha,\beta$，按这两个形式拉回相等分组。其[命题 4.3](https://arxiv.org/pdf/math/0511463#page=13)给出 $\#[f]\le 4K_Y^2 K_X^2$。全部有理拉回相等蕴含复化后各 Hodge 分量上相等，因而 $p_g(Y)\ge2$ 时这个界适用于我们的纤维。若 $p_g(Y)\le1$，就取不到这对形式。
- **次数一。** 有限双有理态射到正规靶是同构，非空纤维是 $A_Y$ 的挠子。[Catanese–Frapporti，2026 年预印本，定理 2、问题 3、定理 4](https://arxiv.org/pdf/2601.18389#page=2)回顾 Cai 的曲面统一界，在 $p_g=q=0$、非混合型、与曲线乘积等源的曲面中得到锐界 $192$，并询问它是否是所有极小一般型曲面的最优界。[Jiang–Liu–Zhao，问题 1.1、定理 1.2](https://arxiv.org/pdf/2103.15626#page=2)讨论任意维数，对有 Gorenstein 极小模型或 $q\ge3$ 的光滑一般型三维簇证明统一有界。
- **确定映射的容易情形。** 若 $p_g(Y)\ge2$，顶次全纯形式的比值给出 $\Phi_{K_Y}\circ f=\Phi_{K_Y}\circ g$。若典范映射一般有限，给定拉回至多有 $\deg\Phi_{K_Y}$ 个实现，在避开所有两两相等轨迹的一般点取值即可看出。若典范映射双有理，映射唯一。对于亏格至少二的曲线靶，$H^1$ 拉回已足够。把两张映射复合到 Jacobian，差映射的微分为零，故相差平移。该平移保持 Abel–Jacobi 曲线，诱导在 $H^1$ 上平凡的曲线自同构，只能是恒等。最后一步也可由 Riemann–Hurwitz 应用于其生成的有限群之商得到。

这次检索未找到直接以 $B_{n,d}$ 的量词给出任意 $n,d$ 的统一界的论文。文献中的固定源、固定典范体积、固定部分 Hodge 数据和按靶双有理等价计数分别解决不同问题。

### 共同中间商和覆盖同构的区别

下面是一个标准的函数域归约，适用于任意维数。设 $f^*=g^*$，$d=\deg f=\deg g$。取 $(f,g):X\to Y\times Y$ 的像的正规化 $Z$。自然分解为 $h:X\to Z$ 和两个投影 $p,q:Z\to Y$，其中 $f=ph,\ g=qh$。这些映射都射影且纤维有限，故有限。令 $E_f,E_g\subset\mathbb C(X)$ 为两张映射的函数域拉回像。由[函数域与占优有理映射的对应](https://stacks.math.columbia.edu/tag/0BXN)，有

$$
\mathbb C(Z)=E_fE_g,\qquad e=\deg h=[\mathbb C(X):E_fE_g],\qquad e\mid d .
$$

任何共同有限因子 $X\to W$ 的函数域都包含这个复合域，因此其次数整除 $e$。当 $e=1$ 时，没有次数大于一的共同因子。当 $1<e<d$ 时，两张映射有真正的中间商。当 $e=d$ 时，两投影均为[到正规靶的有限双有理态射](https://stacks.math.columbia.edu/tag/0AB1)，因而都是同构，此时且仅此时有 $g=\alpha\circ f$。进一步由 $f^*$ 单射可得 $\alpha\in A_Y$。

若问的是两张覆盖能否在固定靶上同构，即 $g=f\circ u$，则应比较分支支集及单值表示。此时拉回相同只能直接推出 $u^*$ 逐点固定 $f^*H^*(Y,\mathbb Q)$。参见[任意维数的结构问题，第 2 节](pullback-fibres.md)。

## 2　二重覆盖的一般结论

令 $f:X\to Y$ 是有限二重覆盖，允许有分支。由二次函数域扩张及正规化，存在唯一非平凡覆盖对合 $\sigma_f$。在 $V=H^*(X,\mathbb Q)$ 上有

$$
f^*H^*(Y,\mathbb Q)=V^{\sigma_f},\qquad f^*f_* = 1+\sigma_f^* .
$$

第一式来自[有限群商的有理上同调](https://people.math.wisc.edu/~lmaxim/equiv.pdf#page=7)。第二式也可从第一式推出。Poincaré 对偶下 $f_*$ 是 $f^*$ 的伴随，$f_*f^*=2$，正负特征空间正交，故 $\tfrac12f^*f_*$ 是到不变部分的投影。

因此 $f^*=g^*$ 蕴含 $\sigma_f^*=\sigma_g^*$。若只给出拉回像子空间相等，仍然能恢复相同的对合作用，因为负特征空间就是正特征空间的正交补。若 $\sigma_f=\sigma_g$，两张映射都是同一商，存在唯一 $\alpha\in\operatorname{Aut}(Y)$ 使 $g=\alpha\circ f$。这时再用 $f^*=g^*$ 和 $f^*$ 单射，得到 $\alpha\in A_Y$。

固定一个非空纤维及其中的 $f$，所有可能的对合都在 $\sigma_f A_X$ 中。按对合分组，每个非空组恰有 $|A_Y|$ 张映射。由此得到

$$
\#R_2(X,Y;\varphi)\le |A_X|\,|A_Y|,\qquad
B_{n,2}\le B_{n,1}^2.
$$

尤其当 $A_X=1$ 时，所有差异都来自靶的后复合。若两端的核都平凡，二重覆盖唯一。

## 3　一个精确算例，同一拉回恰有 384 张二重覆盖

下面以 [Catanese–Frapporti，定理 15 的 $(\mathbb Z/2)^3$ 情形](https://arxiv.org/pdf/2601.18389#page=8)为出发点。该文提供曲面和自同构的构造。中间商 $X$、两张映射和拉回纤维的计数是这里要检验的推导。

### 3.1　两张曲面和两张覆盖

令 $G=(\mathbb Z/2)^3=\langle a,b,c\rangle$，用加法记群运算，令 $p=a+b$，$e=p+c$，$H=\langle p,c\rangle$。取两个 $G$-Galois 覆盖 $C,D\to\mathbb P^1$，分支点的局部单值如下。

| 曲线 | 分支点 | 局部单值 |
|---|---|---|
| $C$ | $\infty,0,1$ | 依次为 $p,a+c,b+c$ |
| $C$ | $t^2-t+1=0$ 的两根 | 都为 $e$ |
| $D$ | $\{1,-1\},\{i,-i\},\{0,\infty\}$ | 每一对上依次为 $a,b,c$ |

两组单值各自生成 $G$ 且和为零，故连通覆盖存在。两组非零惯性元素互不相交，故对角作用自由。Riemann–Hurwitz 给出 $g(C)=3,\ g(D)=5$。取

$$
X=(C\times D)/\Delta H,\qquad
Y=(C\times D)/\Delta G,\qquad f:X\to Y.
$$

两面光滑，典范丛充沛。因为 $\chi(\mathcal O_{C\times D})=8$ 且 $K^2_{C\times D}=64$，而 $q(Y)=0$，可得 $p_g(Y)=q(Y)=0,\ K_Y^2=8$。又 $C/H$ 与 $D/H$ 是分支点数分别为 2、4 的二重覆叠，故 $q(X)=1,\ p_g(X)=2,\ K_X^2=16$。

在 $D$ 的基底上 $z\mapsto iz$ 交换前两对分支点，保持第三对。它提升为 $u\in\operatorname{Aut}(D)$，共轭作用交换 $a,b$ 并固定 $c$。例如可取函数域生成元 $w_1^2=z^2-1,\ w_2^2=z^2+1,\ w_3^2=z$，相应地令 $(w_1,w_2,w_3)\mapsto(iw_2,iw_1,\sqrt i\,w_3)$。此共轭作用逐点固定 $H$，故 $(1,u)$ 下降为 $U\in\operatorname{Aut}(X)$。令 $g=f\circ U$。

两张映射都是二次 étale 覆盖。以方括号表示在 $X$ 上诱导的变换，有

$$
\sigma_f=[(a,a)],\qquad \sigma_g=[(a,b)].
$$

它们的差由 $(0,p)$ 表示，不属于 $\Delta H$。所以即便允许任意靶自同构，也没有 $g=\alpha\circ f$。两张映射也不能共享一个从 $X$ 出发、次数大于一的有限正规中间商。因为总次数为素数，这样的分解会迫使它们具有同一覆盖对合。

### 3.2　为何拉回完全相同

由 $e_{\rm top}(Y)=4,\ q(Y)=0$ 得 $b_2(Y)=2$。两条投影到 $C/G,D/G$ 的纤维类自交为零、互交为正，构成 $H^2(Y,\mathbb Q)$ 的一组基。其拉回到 $C\times D$ 是两个因子方向的类，均被 $(1,u)$ 固定。由于 $H^*(X,\mathbb Q)\to H^*(C\times D,\mathbb Q)$ 单射，$U^*$ 固定 $f^*H^2(Y,\mathbb Q)$。靶的奇数次上同调为零，零次和最高次由连通性及次数决定。因此 $f^*=g^*$。

### 3.3　源上的上同调平凡自同构也不能互换这两张映射

先求 $A_X$。记 $P=\langle p\rangle$。Riemann–Hurwitz 给出 $g(C/P)=1,\ g(D/P)=3$。取 $H/P$ 对这两条曲线的 $H^1$ 的负特征空间，分别记为 $V_C,V_D$，维数为 $2,4$。拉回到乘积后，$V_C\otimes V_D$ 落在 $\Delta H$ 的不变部分。它和两条纤维类给出整个 $H^2(X,\mathbb Q)$，因为 $e_{\rm top}(X)=8,\ b_1(X)=2,\ b_2(X)=10$。

$a$ 在椭圆曲线 $C/P$ 上没有不动点，否则 $a$ 或 $b=a+p$ 在 $C$ 上有不动点，与分支表矛盾。故其在 $C/P$ 上是平移，$b$ 诱导同一平移。因此所有 $[(h,0)]$，$h\in\langle a,b\rangle$，都固定上述二次上同调。一次上同调来自 $D/H$，三次由对偶得到。由 [Cai–Liu，定理 0.1](https://arxiv.org/pdf/1308.3952#page=2) 对 $q=1$ 的界，这四个元素已经给出整个 $A_X$。

它们全部与 $\sigma_f$ 交换。若有 $g=\alpha\circ f\circ\beta$，其中 $\alpha\in\operatorname{Aut}(Y)$ 且 $\beta\in A_X$，则 $\sigma_g=\beta^{-1}\sigma_f\beta=\sigma_f$，矛盾。这里 $g=f\circ U$ 依旧成立，关键是 $U\notin A_X$。允许源上任意自同构时，两张覆盖等价。

### 3.4　为什么恰好是 384

**靶的核。** 两因子亏格不同，由[极小乘积实现的提升及正规化子公式，Remark 6 与 §1.2](https://arxiv.org/pdf/2601.18389#page=3)，$Y$ 的自同构都来自保持两因子的正规化子。它们固定两条纤维类，所以 $A_Y=\operatorname{Aut}(Y)$。

在 $C$ 的基底上，允许的射影变换恰有 6 个。它们置换 $0,1,\infty$，并保留 $t^2-t+1=0$ 的根对。后一点由生成元 $t\mapsto1-t,1/t$ 直接看出。它们诱导 $a,b,c$ 的全部置换，因为三个单次出现的单值就是 $e+a,e+b,e+c$，重复单值 $e$ 固定。

在 $D$ 的基底上允许的变换恰有 24 个。$z\mapsto iz$ 与 $z\mapsto(z+1)/(z-1)$ 在三对点上生成 $S_3$。逐对保持的核为 $z,-z,1/z,-1/z$，因为保持 $\{0,\infty\}$ 的变换只有 $\lambda z,\lambda/z$ 两种形式。两边须诱导同一 $G$ 自同构，所以有 24 对相容基底变换。单值相容保证提升，每边各有 8 种提升，最后除以 $\Delta G$，得到 $|A_Y|=24\cdot8^2/8=192$。

**可能的覆盖对合。** 任何有限二次态射 $v:X\to Y$ 都是 étale。若 $K_X=v^*K_Y+R$，则

$$
R\cdot(K_X+v^*K_Y)=K_X^2-2K_Y^2=0.
$$

括号内充沛，故有效分歧除子 $R=0$。同拉回时覆盖对合位于 $\sigma_f A_X$，四个候选分别由 $(a,a),(b,a),(0,a),(p,a)$ 表示。后两个在乘积上已有不动点，因为 $a$ 在 $D$ 上、$p$ 在 $C$ 上均有不动点。前两个正是 $\sigma_f,\sigma_g$，其中 $(b,a)$ 与 $(a,b)$ 差一个 $(p,p)\in\Delta H$。

每个对合贡献恰好 $192$ 张态射，故

$$
\boxed{\#R_2(X,Y;f^*)=384,\qquad B_{2,2}\ge384.}
$$

按靶的 $A_Y$ 后复合有两个轨道，再允许 $A_X$ 前复合仍有两个轨道。这一计算未给出全体曲面的锐界。

## 4　次数变化时，连固定假二次曲面作为靶也没有统一常数

沿用上面的 $C,D,Y$。把 $m$ 份 $C\to\mathbb P^1$ 分别后复合一般的射影变换，使分支集合两两不相交，取纤维积的光滑正规模型 $T_m$。这些 Galois 扩张逐个线性无交，因为新扩张与已有复合域的交在 $\mathbb P^1$ 上处处不分歧，只能是平凡扩张。于是 $T_m$ 连通，每个投影 $p_i:T_m\to C$ 次数均为 $8^{m-1}$。

由 $p_i\times 1_D$ 再复合商映射得到 $m$ 张从 $T_m\times D$ 到 $Y$ 的有限满态射，次数皆为 $8^m$。它们互异，因为在 $D$ 的一般点上稳定子平凡，且不同投影的函数域不同。两个纤维类的拉回只取决于两因子上的次数，故全部有理上同调拉回相同。因此 $B_{2,8^m}\ge m$。固定 $d$ 是统一有界问题中有实质内容的条件。
