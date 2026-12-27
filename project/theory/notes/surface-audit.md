# 曲面路线复核记录

2026 年 12 月 25 日。逐项复算正特征四节，抽查复曲面两节和它们调用的关键命题。未发现需要撤回的主结论。下文标明哪些环节依赖前文，哪些可直接查到原始文献。内部审读无法代替独立同行评议，也未核定优先权。

## 一、正特征的域、几何和变形

底域代数闭，\(p>0\)。测试限于有理 \(\ell\)-进（\(\ell\ne p\)）及有理刚性上同调。有关纯不可分覆盖与有限群商的同调输入来自 [gen:rigalter](../general/realizations-positive.tex)。以下计数依赖 [两次吹起的切向理想](../surfaces/smooth-wild.tex)、[高度一模型](../core/minimal-wild.tex) 和 [高次根的正规化](../surfaces/ample-two.tex)。没有检验整系数或带挠的替代说法。

1. [wild-quotients](../core/wild-quotients.tex)。在 \(b^{P^2}=-b\) 时，\(R_b=\sum_{j<r}(-b^Px)^{p^j}\) 满足 \(\wp R_b=bx^P+b^Px\)。交换子的迹配对非退化，平方型在 \(p=2\) 时为 \(\operatorname{Tr}(b^{P+1})\)。曲线先例分别见奇特征的 [Bouw 等人，定理 1.5.3](https://arxiv.org/pdf/1410.7031) 和特征二的 [van der Geer–van der Vlugt，定理 4.1](https://www.numdam.org/item/CM_1992__84_3_333_0.pdf)。提升到吹起和根覆盖、穷尽同调核靠文中另证。
2. 对单个标记变换，若 \(\psi(b)\ne0\)，合成域次数恰为 \(pQ_0=[\sigma K_e:M]\)，故交为 \(M\)。若 \(\psi(b)=0\) 但仍需额外纯根，同样的次数比较给交为 \(K_1\)。只剩实际自同构时取其生成群的不变域。固定域给出真正有限商还依赖 [cor:posindividualfield](../core/positive-pair-quotients.tex)。联合投影的次数与最小商次数不能互换。
3. [wild-ramification](../general/wild-ramification.tex)。中心曲线处 \(\theta\) 极阶为 \(p^e\)，首项 \(\delta(0)/(l+l^{N+1})\) 非 \(p\) 次幂。外支及原极截面均为单极点。中心上先有 \(m'=\min(e,h)\) 次剩余纯不可分扩张，再有 \(h-m'\) 次全分歧。前段的 different 指数之和为 \(p^e-p^{e-m'}\)，后段每步 \(D\mapsto pD+2(p-1)\)。特别在 \(e=h=1\) 时，中心处分歧指数一仍有纯不可分剩余次数 \(p\)。总域一列使用曲面函数域的全 \(Q_0\) 次根，高维只给曲面因子开根。单个赋值的判据中需区分剩余域扩张可分和分歧指数与 \(p\) 互素。
4. [wild-reduced](../core/wild-reduced.tex)。高度一的微分基给余维一正合列。所选 nef 类满足 \(H\Delta_0=4N\)，且 \(H(K_S-\Delta_0)\) 关于 \(b\) 的一次系数为 \(N-1\)。小幅加入 ample 类后两条切丛线因子均为负度。有限正规覆盖后漏集仍至少余维二，随后才可作延拓和 Stein 约化。非正规整射影源也有切丛截面消失，其态射集合经正规化注入已知有限纤维，故仍约化且有限。精确的域提升计数要求正规源。
5. [wild-kernels](../general/wild-kernels.tex) 第 112–181、235–295、384–445 行。极部误差的逐项下界为 \(N+P+1-p^i(D_H+1)>N\)，且 \(\mathcal E_L^{1/p}=G_L-B_L^{Q_0}+s_0^{-1}\) 在极点消失。原两组切向中心和分歧表不变。坐标替换在参数上正则或 étale 局部可取，各图册中的有限自由代数在光滑参数底上相对光滑，因而正规，并可逐纤维辨认。核阶 \(p|W\cap\ker L|\) 在整个参数开集成立。共同最优计数仅在 \(\ker L\subset W\) 的顶层证明，不能向一般参数照抄。层的余维由线性化多项式的次数给出。
6. 同文第 458–548 行。原方程只含 \(a_i^q\)，但正规化时扣去的 \(B_L\) 含 \(a_i\)，故不能从原方程的一阶不变性推断正规化后的一阶变形平凡。共同源上 \(X_0=x^{1/Q_0}\) 对 \(K_L\) 的次数为 \(Q_0\)。若 Kodaira–Spencer 类为零，平凡化及切向消失迫使 \(-\dot L(x)\sum_{j=1}^{e-1}X_0^{p^{j-1}}L(x)^{p^j-2}\in K_L\)。不同幂次全落在 \(1,\ldots,Q_0-1\)，故 \(\dot L=0\)。同一映射族在局部平凡化的差又使拉回后的类为零。此处只涉及簇的变形，没有推出粗模空间切映射单射。
7. 同文第 550–656 行。相对自同构概形的存在用 [Nitsure，定理 6.6](https://arxiv.org/pdf/math/0504590)，光滑射影族满足平坦性。每个 Artin 小扩张中，两种复合之差是切丛拉回的截面，故相等。泛点代数上 \(1,X_0,\ldots,X_0^{Q_0-1}\) 成基由模极大理想后同构及两边同秩自由保证。比较 \(X_0\) 项中 \(x^{(p-2)q^{m-1}}\) 的系数得 \((p-1)L_D(b)=0\)，特征二仍有效。闭点处用 Krull 交排除额外增厚。因此每个群元素对应的参数支都是约化线性子概形。几何纤维有限 étale 与整个核在参数底上非平坦相容。

## 二、复曲面的普遍性

- [generaltype](../surfaces/generaltype.tex)。对所有光滑极小一般型复曲面，由 \(0<K_Y^2\le9\chi\) 得 \(e(Y)>0\)。重合点消除 Albanese 的平移常数。\(q\ge2\) 且 Albanese 像为曲线时用 [纤维恢复](../surfaces/transport.tex)。像为曲面时用 [有限商](../core/quotient.tex)、[微分下降](../core/descent-forms.tex) 与 [Pardini，定理 2.1](https://arxiv.org/pdf/math/0403170) 得 \(4\chi M_Y\le9\chi\)。这一步才把任意满射约化到自同构。例外分类由 [Cai–Liu–Zhang，定理 1.1、1.3 及例 4.6](https://arxiv.org/pdf/1209.6447) 和 [Liu，定理 0.1](https://arxiv.org/pdf/1505.03929) 提供。
- \(q=1\) 时 [Fujita 分解](https://arxiv.org/pdf/1311.3232) 的 ample 部分秩 \(a\ge2\) 才能直接恢复相对射影像。Galois 闭包上相对形式下降给 \(g'\ge a\)，正的相对欧拉示性数排除光滑等平凡情形，再用 [Pardini，定理 2.2](https://arxiv.org/pdf/math/0403170)。[Cai–Liu，定理 0.1](https://arxiv.org/pdf/1308.3952) 的四元界只直接控制自同构。\(a=1\) 的无标记分支由 \(K_YZ\ge(2g-2)\chi\) 得 \(g\le3\)。
- \(q=0\) 的典范铅笔须区分基点和水平负曲线。重算 \(C_2^3\) 构造中两曲线共有的非平凡特征只有 \((1,1,1)\)，次数 \(2^{N+2}\) 上至少有 \(8N\) 张。最优对数系数 8 只在 \(q=1\) 或 \(q=0,\ p_g\ge8\) 证得。\(q=0,\ p_g\le1\) 的一般上界仍调用 [Bombieri 主定理](https://www.numdam.org/item/PMIHES_1973__42__171_0.pdf) 与 [固定次数估计](../core/counting.tex)。
- [kodaira](../surfaces/kodaira.tex)。\(\kappa<2\) 时能随源实现任意大有限组。固定仿射源有两类非平凡吹起例外，证明用共同 étale 提升后有限多个被收缩素除子。固定射影源的 \(e(Y)=0\) 充要判据限于 \(0\le\kappa<2\)。核对了 [Hwang–Kebekus–Peternell，推论 1.6](https://arxiv.org/pdf/math/0307220)、[Catanese 等人，引理 1.1](https://arxiv.org/pdf/2408.16936)、[Chen–Gounelas，定理 A](https://arxiv.org/pdf/2007.01735) 和 [Cossec–Dolgachev–Liedtke，推论 2.3.4](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf)。由覆盖族到固定仿射源满射还依赖稿内的 [平移延拓](../core/elliptic-extension.tex) 与 [仿射覆盖](../core/affine-cover.tex)。

## 三、外审重点

建议独立检查三个接口。其一是从有限指数固定域构造正规射影商，并追踪普通上同调与纯商的区别。其二是正规化族中 Artin 底变换后的泛点代数计算，尤其要保留原来的有限自由图册。其三是从一般纤维上的同一微分推到任意射影源的统一计数。这里抽查了所用前提，未对整部书的上游定理重新作独立证明。
