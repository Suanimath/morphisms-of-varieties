# 固定维数、次数与固定靶的复核记录

本轮逐项检查了复数域上的计数、分量和分支证明。按下列假设，未发现使结论失效的反例。文献支持各项输入，几项输入合成的上界、参数表及其逆命题仍属稿内推导。

## 一、源与靶都可变时数什么

[计数](../core/counting.tex)与[微分形式](../core/forms.tex)固定靶维数 \(n>0\) 和满射的有限 Stein 部分次数 \(d\)，数一个给定有理拉回纤维中的不同态射，不除以自同构。源可为任意维正规射影簇。这里靶光滑射影，\(K_Y\) 大且 nef。任意维版本还固定常数 \(c>0\)，要求 \(K_Y^n\le c(1+\sum_{p=1}^n h^{p,0}(Y))\)。奇异靶上的纯商 \(P^i=H^i/W_{i-1}\) 要另外区别于整个上同调。

1. **次数和体积。** 坐标恢复中 \(F\) 的首项系数与参数无关，泛投影给 \(\deg_{u,W}F\le D\)，特征零保证 \(F_W(u,0,v)\ne0\)。取至多 \(1+\lambda(d)\) 个像域生成合成域，再加一坐标，图的 Segre 次数至多 \((2+\lambda(d))^k dM\)。交数比较只用同一 nef 数值类减去有效除子所得的各移动类仍 nef。限制到共同一般纤维后次数可能下降，须用 \(U_{\le}\) 中的 \(\lfloor\log_2d\rfloor\)，因为重计素因子数不单调。选一般点区分有限列表，同时避开所有分歧像。限制后只继承数值拉回相同。
2. **参数分支。** [Kobayashi–Ochiai 原文](https://link.springer.com/article/10.1007/BF01389863)本轮仅核到出版信息。另核了 [Bartsch–Javanpeykar 定理 5.4](https://doi.org/10.1017/S1474748024000094) 在边界为零时的版本。现稿直接验证所需刚性。取参数整分支以及源、靶的光滑射影模型 \(T,A,B\)，通用有理映射 \(A\times T\dashrightarrow B\) 在余维一正则。拉回 \(mK_B\) 的截面为 \(k\) 形式的 \(m\) 次张量，跨余维二延拓并投到 \(\operatorname{pr}_A^*(mK_A)\)。因 \(H^0(T,\mathcal O_T)=\mathbb C\)，结果与参数无关。一般映射泛有限可分，取给出双有理映射的 \(mK_B\) 全系，截面比即决定映射。交叉乘积闭条件将相等推广至整个占优开集，故每一分支至多贡献一个映射。
3. **典范映射满秩。** [微分形式下降](../core/descent-forms.tex)中，分歧指数 \(e\) 使阶 \(m\ge1\) 的极点仍有阶数 \(-em\) 或 \(-em+e-1<0\)。在商的光滑模型上解消典范系，记自由部分为 \(P\)，共同典范像为 \(B\)。有 \(K_Y^n\ge\deg(\phi_Y)\deg B=M_Y P^n\)，无需商靶极小。逐次一般截面至曲线，每次至多损失一个独立截面。由 \(K_Z-P\ge0\) 与伴随公式可用 Clifford 得 \(P^n\ge 2(p_g-n)\)。

[Hacon–McKernan 定理 1.1](https://arxiv.org/pdf/math/0504327)给仅依赖维数的双有理指数。[Bombieri 主定理 (i)](https://www.numdam.org/item/PMIHES_1973__42__171_0.pdf#page=4)与[陈、陈、张定理 1.1](https://arxiv.org/pdf/math/0512617)允许此处 \(m_2=m_3=5\)。[Campana–Păun 定理 1.3](https://arxiv.org/pdf/1508.02456)用于饱和像的无挠商行列式。[Greb 等定理 1.1](https://arxiv.org/pdf/1511.08822)给所用 Miyaoka–Yau 不等式。

**三维。** \(p=p_g,\ q=h^{1,0},\ t=\dim\operatorname{im}\phi_K\)，无典范截面时令 \(t=0\)。由 Miyaoka–Yau 与 Riemann–Roch 有 \(K^3\le64\chi(\omega)\)。若 \(q\le1\) 或一形式泛秩至少二，则 \(\chi(\omega)\le p\)，后一种情形靠外积无非零纯张量核给 \(h^{2,0}\ge q-1\)。设 \(D_0=\max(1,p-t)\)，则 \(t\le2\) 时 \(p/D_0\le3\)，满秩时 \(p/(2D_0)\le2\)。余下 \(q\ge2\) 且泛秩一，Albanese 的 Stein 曲线属为 \(q\)，由 Abel–Jacobi 和 Riemann–Hurwitz 得共同曲线映射。令 \(D=\max(D_0,2q-2)\)，由 \(K-\pi^*K_C\) 伪有效可取较大分母，\(\chi\le p+q-1\le3D/2+t\le3D\)，含 \(p=0\)。最终上界为 \(T(2,d,27),T(3,d,192)\)，其中 \(27,192\) 是归约输入。曲面用 \(K^2\le9(p_g+1)\)，典范像满维时直接得 \(M_Y\le18\)，其余情形的纤维体积至多 27。[Jiang–Liu–Zhao 定理 1.2](https://arxiv.org/pdf/2103.15626)已含光滑极小一般型三维簇上有理上同调作用平凡的自同构群有界情形。

## 二、Todd 常数的复算

[Todd 证明](../core/todd.tex)另需余切丛 nef。[Demailly–Peternell–Schneider 定理 1.9](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/tifr.pdf#page=5)的陈类行列式对应根变量分拆的转置。六维还需 \(E=K^2(c_2-3K^2/7)^2\ge0\)。若 \(\rho=1\)，则 \(K\) 丰沛，有理 Lefschetz 分解中次数二的原始 \((1,1)\) 类消失，次数四的原始部分由 Hodge–Riemann 给正号。

已运行[原脚本](../checks/todd_schur.py)，另作有理数独立验算。对每个 \(\mu\vdash n\)，左边直接取 Todd 幂级数系数乘积 \(\prod_i t_{\mu_i}\)，右边枚举形状 \(\lambda\)、权 \(\mu\) 的半标准 Young 表，分别从 \(c_2=\sum_{i<j}x_ix_j\) 展开其余三项。全部 \(5+7+11\) 个单项式系数吻合。四、五、六维的 \(K^n/\chi(\omega)\) 上界依次为 \(10800/13,51840,2469600\)。六维文末形式混合给 \(D=0,E=-27/490,\operatorname{td}=-1/70560\)，只检验不等式的局限。未证明所有六维或一般高维极小簇的无条件上界。

## 三、固定正规射影靶时的量词

- [联合次数](../core/bounded-joints.tex)允许整射影源，先正规化并共用 Stein 空间。\(J_2<\infty\) 允许先商再覆盖，\(J_\infty<\infty\) 才有不先取商的统一覆盖。[Bergman–Lenstra 作者稿定理 3、4](https://hdl.handle.net/1887/3827)给 \([N:N\cap H]\le r\) 和 \([H:N\cap H]\le c(r)\)。\(H\) 紧开，取 \(N\) 的闭包不增加两指数。正文的界采用作者稿定理 4 的编号。
- [分量表](../core/component-tables.tex)及以下均取正规射影源。有限 \(J_\infty\) 给约化纤维 \((B/F)^I\)。在未分歧素除子取赋值一函数再开根，能实现 \([F:I]\mid d\) 的每个子群。若靶不被有理曲线覆盖，由 [HKP 定理 1.2](https://arxiv.org/pdf/math/0307220)和 [KP 定理 1.8](https://arxiv.org/pdf/math/0508285)得到整个分量光滑。共同覆盖 \(W_*\) 的甲板群在自同构阿贝尔簇的 Lie 代数上忠实，故与平移群交平凡，这一步消去同一分量中提升的重复。
- [一次喷射](../core/first-jet-table.tex)须先取完整概形的喷射，再数不可约分量和维数。闭浸入有向系的分维向量稳定后，点与全部一阶导子一同下降。在特征零，有限阶自同构固定闭点并在该点的切空间恒等，便在每个局部 Artin 商恒等，才可由有限群固定子概形恢复幂零结构。此步不适用于野特征。此处的 \(\mathcal V_Y^{\rm der}\) 来自所有有限正规覆盖的泛点导子。
- [分支表](../core/branch-tables.tex)须先假设 \(J_2<\infty\)。由 \(H\to NH/N\) 满射得泛纤维积整。仅在 \(T_{\rm reg}\setminus D\) 用[分支纯性](https://stacks.math.columbia.edu/tag/0BMB)，通过 [SGA 1 Exposé XII 定理 5.1](https://arxiv.org/pdf/math/0206203#page=267)代数化覆盖同构后由正规化延拓。每个引入新分支素因子的子域使合成次数至少翻倍。控制的是 \(c_Y(d)\) 的对数幂上界，随次数增长的下界只对 \(\max_{l\le d}c_Y(l)\) 成立，常数可依赖靶和选定图表。

**外审优先项。** 建议逐个核查泛投影和限制后图次数的比较、一般靶下经非平坦有限商在任意参数概形上的下降，以及分支稳定子提升后对中心化子的分量计数。本轮文献核验与系数复算不判断首创性、最优常数或未经证明的跨特征推广。
