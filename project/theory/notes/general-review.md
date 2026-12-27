# 一般态射路线的来源、证明依赖与外审要点

这份核查记录对应 `general/` 下的研究稿，以及 `core/diagonal.tex` 中由纯商推广的配对判据。标签用于跨版本定位。正文中的每次引用都应能由总稿文献表复查。下文把已有定理、稿内推导与需要独立外审的步骤分开。“稿内推导”只表示本文给出了论证，未作首创性判定。全书暂不应把这些推导称为已发表定理。

下文使用“非单有理”时专指不能被有理曲线覆盖（non-uniruled）。

## 1. 研究对象和无损恢复

| 主稿位置 | 直接来源 | 本稿推导与边界 |
|---|---|---|
| `gen:foundations`、`gen:kernel` | [Bhatt, Theorem 1.5](https://arxiv.org/abs/1404.7483)，[Huybrechts, Chapter 5](https://academic.oup.com/book/11573/chapter-abstract/160416794) | 第一处用稳定无穷范畴的正合对称幺半拉回。另一处给定一个支撑相对真、逐几何导出纤维为长度一层的核，有限推前和零化子直接恢复图像与一个线丛。忘记幺半结构的三角范畴等价没有此结论。 |
| `gen:descent`、`gen:closed-descent`、`gen:stein` | [Stacks Project, 03GX](https://stacks.math.columbia.edu/tag/03GX) 的 Stein 分解 | 收缩的完备曲线决定连通分解。完备源到拟射影靶，固定一个丰沛类的数值拉回即固定该分解。源和参数可含非正规及幂零现象，参数变换是固定复数域上的乘积。一般有限下降须对准凝聚代数作函数下降检验。 |
| `gen:pure`、`gen:open` | [Deligne, Hodge III, 8.2.4–8.2.5](https://www.numdam.org/item/10.1007/BF02685881.pdf)，[Hodge II, 3.2.17](https://www.numdam.org/item/10.1007/BF02684692.pdf) | 完备源靶的 \(P^j=H^j/W_{j-1}\) 在真满射下单射，任一端逐次纯时两态射的普通拉回比较可用纯商。若两端都可能有低权，混合 Hodge 严格性允许比较所有分次，通常不能只留最高分次。 |
| `gen:finitetype` | [Stacks, 0D1A](https://stacks.math.columbia.edu/tag/0D1A) 和 [0D1B](https://stacks.math.columbia.edu/tag/0D1B) | Stein 空间射影，在其上固定数值极化得到固定图像 Hilbert 多项式，下降给出有限型拟射影纤维。任意开源没有同样的有限型结论。 |

**外审建议。** 对任意基变换的闭下降，逐点等值要理解为把每一对闭点的等值方程按概形相交，随后用有限个局部坐标在商层中的消失构造闭条件。单单几何点值相同，不能处理尖点中的导子约束。对核的判据要检查导出纤维最高非零次数在 Tor 谱序列中的存活，以及有限支撑上推前的忠实性。

## 2. 图像、奇异配对与低维像

- `gen:intersection`、`gen:ih`、`gen:integral`、`cor:cycle` 用 [Weber, Theorems 1.7–1.8](https://arxiv.org/abs/math/0302340) 和 [de Cataldo–Migliorini, Theorem 2.2.3](https://arxiv.org/abs/math/0306030)。这里仅在交叉上同调中使用普通上同调的模作用、交叉配对及原始 \((1,1)\) 类的 Hodge–Riemann 号数。没有用 \(IH\) 的自然环乘法，也没有假设 \(IH\to P\) 的自然乘法回缩。任意整子簇若代表给定有单位分次环同态的图像类，第一投影有限双有理。正规源才可直接取其逆。其作用首先确定到顶次配对根基 \(J_X\)。
- 对角循环测试恢复纯作用时，充分条件是每次 \(J_X^j=W_{j-1}H^j(X)\)。这正是纯商顶配对无根基的条件。普通上同调纯本身不够。外审时宜分开核查交叉配对与普通积分相容性、单一 Hodge 类型上的正定号，以及 \(J_X\) 在乘法下为理想。
- `gen:resolved` 用光滑修改检验实现，正规源上的丰沛数值条件迫使候选收缩修改纤维。非正规源补验函数下降。`gen:relative-graphs` 的相对说法要求参数平坦性等原假设。
- `gen:chow`、`gen:image-strata` 的文献输入为 [Kollár, 7.5，尤其 Definition 7.49.2](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf) 和 [EGA IV.3, 12.2.4](https://www.numdam.org/articles/10.1007/BF02684343/)。按像次数和正规化族分层只在约化参数上进行。它不主张任意带幂零的族都提升到像的正规化，`gen:inf-cusp` 正是这一步的边界。
- `gen:image-fields` 将各像的正规化放入同一维数的代数闭包，只固定环境代数的限制，逐像使用同一稳定子群。一个非空轨道表示有限覆盖上的实现，只有被指定源的子群固定才表示该源上的实现。`gen:curve-image` 另用 [Milne, Theorem 6.8](https://www.jmilne.org/math/xnotes/svi.pdf) 将一次纯 Hodge 子结构转成 Jacobian 的同源商，次数及分歧值仍需另验。

## 3. 同维仿射覆盖

`gen:etale-optimal`、`gen:etale-degree` 建立在 `cor:avoid`、`cor:tracekill`、`cor:kill` 的全交和插值构造上。给定有限正规模型 \(Z\to X\) 与允许开集 \(C\subset Z_{\text{ét}}\)，对每个闭整 \(D\subset X\) 考察其一般点上落在 \(C\) 的不同几何点数。这一数目至少为 \(\dim D+1\) 是找到满射仿射开的充要条件。仿射开还可同时消去所有余维一支撑的上同调类。

外审时需检查以下三处。

1. Galois 闭包 \(T\) 中点的稳定群作用在张集合 \(G/H\)，只有单点轨道对应 étale 点。证明在完成局部环作不变量，利用正规有限型复局部环的完成仍正规、忠实群作用和有限不变量与分式域交换。
2. 若 \(C=Z_{\text{ét}}\)，上述条件等价于对每个 \(J\le G\) 有 \(\dim T^J<|(G/H)^J|\)。低维闭子簇所需的仿射开数由有限投影到射影空间、迹分裂和 Čech 复形给出。充分性把禁用闭集的理想乘进取值插值丛，因而不会把删余维二集误当作保持仿射。
3. [分歧纯性，Stacks 0BMB](https://stacks.math.columbia.edu/tag/0BMB) 用在光滑基上。最小次数 \(n+1\) 当且仅当存在该次连通有限 étale 盖。若无此盖，最低至少 \(n+2\)。对无非平凡有限 étale 盖的基，若达到 \(n+2\)，闭包群必为 \(S_{n+2}\)。没有断言所有这类基都达到这个值。

## 4. 任意正规射影靶的连通分量

**已有输入。** [Hwang–Kebekus–Peternell, Theorem 1.2](https://arxiv.org/abs/math/0307220) 给非单有理靶的满射连通分量。其最大中间层版本、原始有限映射的迹零丛正性与有理商垂直性见 [Kebekus–Peternell, Theorems 1.7–1.8, Corollary 4.2, Fact 2.15, Sections 6.C–6.D](https://arxiv.org/abs/math/0508285)。正规簇上连通代数群到 Albanese 平移的核为仿射群，见 [Brion, Theorem 2](https://arxiv.org/abs/math/0702518)。

**稿内推导。**

- `gen:finite-post`、`gen:etale-torsor` 在正规射影 Stein 空间上，把有限后复合和准 étale 层上的提升做成有限、有限 étale 及有限挠子。原始性对整个连通分量保持。关键是 DVR 上正规性给有限双有理图的唯一截面，小扩张时把代数映射延拓到余维二集合的另一侧。
- `gen:pic-affine` 用有限射影和无公共零点的截面组，把拉回极化线丛的映射做成仿射态射。`gen:pic-trace`、`gen:alb-affine`、`gen:proper-action` 结合 Picard 迹、Albanese 平移和群作用给完备子族的维数界及相对紧化。若只由微分得到因子分解，先在约化上取结论，再用幂零加厚不改变仿射性。紧化的边界没有预设的真实态射解释。
- `gen:component-norm`、`gen:degree-independent`、`gen:product-splitting` 给非单有理靶的单一有限表示。任意次数的分量维数从固定子空间读出。由共同 Galois 加细与对线性作用的核取商得到最小覆盖。对给定次数的可实现性，用在一个素除子全分歧的循环扩张与固定准 étale 盖线性无交。`gen:nonnormal-hkp` 中的非正规下降包括所有导子阶数。
- `gen:general-iteration` 处理无限阶及非可逆自满射。迭代在 Albanese 平移部件上的作用为 \(1+U+\cdots+U^{l-1}\)。该和为等源时迭代映射仿射。若靶本身非单有理，则每个分量直接由靶的连通自同构群平移，迭代问题化为等源方程。

**外审重点。** 正规源使 \(\mathcal O\) 在余维二处满足 Hartogs 延拓，非正规源不可照搬。群提升中只取与有限甲板群对易的单位分量。核有限与满射同时成立后再在 Lie 代数上取不变量。有限覆盖可能有更大的连通自同构群，不能只看靶本身。

## 5. 有理商、跨维复合和图表

[Graber–Harris–Starr, Corollary 1.4](https://arxiv.org/abs/math/0109220) 保证解消模型上最大有理连通纤维化的基非单有理。奇异端点取 [Kebekus–Peternell, Proposition 2.8 和 Remark 2.9](https://arxiv.org/abs/math/0508285) 的有理连通约定，避免与有理链连通混同。对光滑非单有理底 \(B\)，[BDPP, Theorem 2.6](https://arxiv.org/abs/math/0405285) 给 \(K_B\) 伪有效。

1. `gen:mrc-vertical` 采用前述原始有限映射的迹零方向垂直性。`gen:mrc-variation` 将其积分成约化分量上的代数态射 \(\delta_f:H_f\to D_f\)，其中 \(D_f\) 是最大准 étale 中间层的连通自同构群除以保持所有指定有理投影的子群。没有调用连通代数群扩张的代数分裂。为使分解 \(g=bh\) 可用，垂直性必须逐一用于复合投影 \(r_i b\)。
2. `gen:mrc-bound` 的微分行列式将 \(R^\#K_B\) 在很一般的阿贝尔切片上映入平凡向量丛。伪有效性迫使限制线丛平凡，切向核沿切片恒定，来自平移稳定子的 Lie 代数。阿贝尔子簇可数，故有效参数一般浸入。所得 \(D\times P\dashrightarrow B\) 占优且一般有限，且每个固定线丛 \(H\) 满足 \(h^0(B,kK_B+H)=O_H(k^{\dim B-\dim D})\)。外审应检查很一般切片、常核到闭平移子群、以及重新在横截 \(P\) 上作行列式计算这三步。
3. `gen:mrc-spectrum` 最小覆盖由所有正规准 étale 盖上连通自同构群的最大阿贝尔簇商决定。该单一覆盖同时服务任意有限组非单有理投影、所有次数及所有正规源。固定子群取单位分量后，投影参数簇本身可被识别。整个连通自同构群的阿贝尔商层面则只要求等源。
4. `gen:mrc-composition` 由光滑基变换后的积结构推出 \(\delta_f\) 忠实平坦且几何纤维约化。投影的复合仅依赖两端参数，平坦下降和阿贝尔簇刚性给出群同态。`gen:mrc-defect` 对 \(q(S_f)-q(Y)\) 给出次可加性，准 étale 层的对应强化在 \(f^{-1}(Y_{\rm sing})\) 余维至少二时成立。`gen:mrc-self` 的对象层面函子性用到了相应的亏格相等条件。
5. `gen:mrc-diagrams` 给定有限有向图上各边分量，投影路径相等是阿贝尔簇的仿射线性方程。全部投影解都能逐边实现。再附线丛作用后，相应的真正交换图表仅保证在阿贝尔方程的解集上构成闭仿射问题，没有证明任意线丛解或投影解都能提升为真正交换图表。
6. `gen:mrc-generic` 取一般点上同调的最低权部分。若靶奇异，只在从靶本身可见的子代数上消去 MRC 比较。若商正则且源端商等维，则基映射正则。充分的另一条件是其中一个基映射已正则。`gen:mrc-base-polarization` 的次数比较属 [Nakayama–Zhang, Lemma 4.1](https://arxiv.org/abs/0908.1688) 与 [Meng–Zhang, Theorem 1.3](https://arxiv.org/abs/1606.01345) 的特殊情形。

## 6. 准 étale 阿贝尔商

取 \(B=A/H\) 且覆盖准 étale。先去除甲板群中的纯平移，保证线性部分忠实。阿贝尔闭包可对照 [Nakayama–Zhang, Lemma 2.12](https://arxiv.org/abs/0908.1688)。对具有极化自满射的 klt 靶，正则等维的特殊 MRC 商为该类型，见 [Meng–Zhang, Proposition 1.6](https://arxiv.org/abs/1606.01345)。所用有限覆盖代数化为 [Riemann 存在定理](https://www.jmilne.org/math/CourseNotes/LEC.pdf) 的 Theorem 3.4。

- `gen:abq-lattice` 枚举 \(\rho:\pi_1(S_{\rm reg})\to H\) 的共轭类。核覆盖 \(W\) 上的提升写为 \(T\operatorname{alb}_W+b\)。固定极化将 \(T\) 限于正定整二次型的有限壳层。平移方程若有解，解为线性固定子群的陪集。固定 \(\rho\) 时除以 \(C_H(\operatorname{im}\rho)\)，不能再多除一次整个甲板群。`gen:abq-nonnormal` 在每个闭点以局部完成环检验导子约束，稳定子增大使需下降的不变量环变小。只对约化纤维给出陪集分解。
- `gen:abq-self` 中，每个自满射提升为同一阿贝尔盖上的等源加平移。来自阿贝尔源的拉回盖必 étale，故其甲板群仅作平移，迫使目标的线性单值像平凡。移原点后甲板平移扭点阶数整除 \(m=|H|\)。平移方程可在 \(A[m^2]\) 测试。
- `gen:abq-uniform` 的自满射判据要求正规化全部线性甲板群，且逐点固定不变外代数。非零无穷小解保正定极化，其指数的 Zariski 闭包为有理环面。分裂域范数在有限多个素数处给出靠近单位的稠密有理点，清分母时需同时满足 \(d\equiv1\bmod m\)。`gen:abq-optimal` 再按互换子格的剩余类求最优常数。“有限计算”以已知 \(A\) 的自同态格、甲板作用和有限稳定子群为输入，没有从任意方程自动求这些输入的算法。
- `gen:abq-variable`、`gen:abq-all-optimal` 把源和次数同时放开，离散比值只需输送实际的单值子群。其 Lie 判据删除正规化全部甲板群的线性方程。无界充分方向不需要任何体积假设。有界充分方向和最优公式使用 `gen:quasi-unram` 的可见体积，或 `gen:smith` 与 `gen:ramification-factor` 的不变形式共同收缩核为零。最优公式先对所有可能比值的逆像格取交，再把仿射甲板余循环投到这个共同格商上。非正规源另给不可约分量的显式上界。
- `gen:abq-polarized` 只控制极化对象上自满射的基映射数。`gen:abq-iteration` 用极化对 Albanese 一形式的 Hermitian 内积缩放来证明任意正迭代在相应分量上仿射。

**需要区分的计数。** 对所有源统计实际映射个数时，单用 \(A\to B\) 的平移已可无穷。源可变的最优公式统计连通分量。自满射若 \(q(B)=0\)，才可把零维光滑分量数读作实际映射个数。

## 7. 分歧、有限塔与双有理收缩

### 7.1 局部代数部分

`gen:smith` 和 `gen:rank-one-symbol` 是稿内计算，均逐素除子在一般光滑点取坐标。设 \(a(t,z)=(t^e,z)\)，\(\mathcal A\) 为给定全纯形式族，\(J_{\mathcal A}\) 为共同收缩矩阵。

1. 对一般秩 \(r\)，去掉饱和核再取 Smith 形。若目标共同核沿像除子切向，最后一个非零初等因子的指数为 \(e-1\)。否则为零。若提出共同因子 \(y^h\)，余下形式族满足同样的秩假设，则指数再加 \(eh\)。这里的阶数是离散赋值的阶数。
2. 法方向单位的情形需检验抵消。适配标架下目标系数由 \(y=t^e\) 代入，在 \(t^0\) 与 \(t^e\) 之间没有中间项。只取无第一协向量的分量，其 \(t^{e-1}\) 系数对应一个横截于切超平面的向量。交替性保证这些限制若全为零，则该向量在目标收缩核中，矛盾。
3. 若 \(a,b\) 联合一般一对一，且 \(a\) 分歧，则 \(b(\zeta t,z)-b(t,z)\) 有首项 \(t^k v\)。在拉回形式中插一个 \(\partial_t\)，其余插切向量，最低差项是 \(k t^{k-1}\) 乘收缩在 \(T_{b(E)}\) 上的限制。故目标点态稳定子的 Lie 代数中有以该切超平面为核的秩一元。
4. `gen:rank-one-boundary` 要求共同收缩在余维一单射，因而两个分歧指数相同。分歧时对两投影分别用上一步。非分歧时两可逆微分共轭稳定子。必须取整个含秩一元的闭集之除子支撑 \(D\)，才能在非分歧处得到双向保持。只取某一固定法向或单个切向限制会丢失这一对称性。

### 7.2 最大覆盖与最优数量

`gen:stable-open` 取 \(U=Y_{\rm reg}\setminus D\)，允许 \(D=\varnothing\)。若正规化联合像的两投影在 \(U\) 上都 étale 且逐素除子同时保持 \(D\)，则 `cor:main` 的大域稳定群保持最大未分歧于 \(U\) 的扩张 \(K_U\)。在联合像的一个投影上拉回 \(U\) 的有限 étale 盖，另一侧每个落在 \(U\) 的素除子一般点也落在前一侧的 \(U\)。先逐素点检查，再在光滑 \(U\) 上用分歧纯性。没有把两个开集原像在余维二的差异直接删掉。

`gen:finite-open` 中，若 \(\Pi=\pi_1^{\text{ét}}(U)\) 有限，则有限通用盖的正规紧化 \(p_*:V\to Y\) 计算全部纤维。\(p_*^{-1}U\cap v^{-1}U\) 只从光滑通用盖删去余维至少二的集合，所以仍无非平凡有限 étale 盖。由此得到真正提升，正规性与同次数使提升为自同构。靶非单有理时，\(q(V)=0\) 和极化固定性保证点态稳定群有限。所有真整源上的最优界为该群相对甲板群的指数。即使靶有低权，选取 \(V\) 的光滑解消作为源仍能达到普通拉回意义的同一界。此处 `gen:rank-one-boundary` 的形式假设已排除单有理性，其他应用要单独核查。

### 7.3 解析部分与例外赋值

`gen:ramification-metric`、`gen:ramification-factor`、`gen:quasi-unram`、`gen:quasi-reduction` 建议交由复几何及奇异性两方面独立审阅。依赖 [Aubin 与 Yau 的光滑方程](https://doi.org/10.1002/cpa.3160310304)、[Eyssidieux–Guedj–Zeriahi, Lemma 6.4](https://arxiv.org/abs/math/0603431)、[Demailly–Pali, Theorem 6.1](https://arxiv.org/abs/0710.5109) 及 [Bedford–Taylor 局部有界势的乘积](https://doi.org/10.1007/BF02392348)。三形式四次构造的来源是 [Hitchin, 2.1](https://arxiv.org/abs/math/0010054)。

- \(mK_Y\) 的局部无零生成元在正规共同源上的拉回比值，其除子为 \(m(R_b-R_a)\)。若该差为零，比例与逆比例都是正规源上的单位。解消后的两个雅可比因子以完全相同的幂抵消。这一步要在解消前先得到单位，不能仅在解消上忽略所有例外除子。
- 定义 \(dd^c=i\partial\bar\partial/(2\pi)\)。若 \(\gamma=c_1(K_Y,h)\)，适配测度满足 \(dd^c\log\Omega=\gamma\) 于光滑开。令 \(\psi=\log(b^*\Omega/a^*\Omega)\)。点态扭曲项相同给 \(dd^c\psi=\lambda(b^*\omega_0-a^*\omega_0)\)。\(\lambda>0\) 时把第二势换成 \(\varphi\circ b+\psi/\lambda\)，即与第一势解同一方程。\(\lambda=0\) 时用等次数得 \(\psi=0\)，另用数值等价与 \(\partial\bar\partial\) 引理统一背景。Demailly–Pali 的 \(i\partial\bar\partial\) 约定只需按正常数重标势与 \(\lambda\)。
- klt 保证适配测度对数解消中的幂次大于 \(-1\)。再次拉回的密度在一般有限映射下仍可积，须同时解消雅可比的零极点。度量拉回方程先在光滑非分歧开成立，再用有界势的测度不充填真解析集延拓。若背景仅大且半丰沛，光滑正定性只在双有理收缩 \(j:Y\to B\) 的同构良开上使用。局部等距的 ODE 消去支取自 `cor:remove`。
- 结论是 \((ja,jb)\) 的正规化联合像在 \(B\) 上准 étale。原来的 \(a,b\) 仍可在双方都被 \(j\) 收缩的除子处分歧。要恢复到 \(Y\)，在共同解消上补验 \(P(Y)/j^*P(B)\) 的任选向量空间补。此时一个丰沛类已足以迫使候选下降。任意给定多重典范截面不一定可从普通上同调读出，`gen:quasi-unram` 的可见性假设不可直接删除。

## 8. 从流到数值刚性

`gen:normal-obstruction`、`gen:finite-planes`、`gen:limit-coefficient` 是在 `cor:currents`、`cor:currentlimit` 上的推导。此处建议分析学与代数几何交叉外审，特别检查以下四个逻辑层次。

1. 有效实循环在吹起后的严格变换质量有界，极限的切平面测度切于例外除子 \(E=\mathbb P_{\rm lines}(N)\)。仅有推前支集条件还不够，正文另由 \(z\widetilde T=d\widetilde T=0\) 验证切向。配对用 \(j^*j_*(\alpha)=-c_1(\mathcal O_E(1))\alpha\)，中心的 Kähler 类不必从环境空间限制。
2. 选用线的射影化时，\(\mathcal O(1)\) 的水平曲率是法丛曲率在该线方向的负值。平均曲率半负后，水平与竖直两贡献都非负。投影秩为 \(n-1\) 的平面被严格排除，秩至多 \(n-2\) 的部分可以存在。
3. 水平流的闭性须另证。测试 \((2n-1)\) 形式，含至少两个水平零化因子的项微分后仍消去水平面。其余项含至少 \(2n-2\) 个基底微分，在实投影秩至多 \(2n-4\) 处为零。由此才能由 Cartan 公式推出平行运输并取得受限和乐不变直线。这里是受限和乐，不是任意全局单值群。
4. 只有当候选切平面族有限、两两横截，且个数至多复维 \(n\) 时，`gen:finite-planes` 中每个其他方向的成对零化测试有足够因子。法丛结论本身只排除已经在流意义下收敛到对角线的无对角分量序列。一般高维数值等价与同调等价的比较、以及候选平面识别，仍需独立假设。

## 9. 图像极限、周期、形变与模空间

| 主稿位置 | 文献输入 | 核查事项 |
|---|---|---|
| `gen:limit`、`gen:proper` | [Fulton, Chapter 19](https://link.springer.com/book/10.1007/978-1-4612-1700-8)，[Włodarczyk, Theorem 1.0.1](https://arxiv.org/abs/math/0401401)，[Boucksom–Favre–Jonsson, Theorem D](https://arxiv.org/abs/math/0608260v2)，[Matsusaka–Mumford](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1964a--2FundTh-Matsusaka-JS.pdf) | 图像主分支的最高混合数必须保留且专门化极化为 nef。在切片上比较大且 nef 的类，不能直接把低维像情形当成同维。若特殊靶不含像维数那么大的单有理子簇，主分支条件自动满足。 |
| `gen:periods`、`gen:chain` | [Halpern-Leistner–Preygel, Theorem 5.1.1 和 Proposition 5.1.10](https://arxiv.org/abs/1402.3204v2) | 导出切复形取 \(\mathbf R\operatorname{Hom}_X(\mathbf Lf^*L_{Y/k},\mathcal O_X)\)。光滑靶时局部提升差异给出串接链式法则。任意奇异靶不保证二项完美障碍理论。 |
| `gen:mu`、`gen:bloch`、`gen:hodge` | [Buchweitz–Flenner, 8.1、Proposition 8.2](https://arxiv.org/abs/math/9912245)，[Pridham, Corollaries 2.24–2.25 的证明和 Remarks 2.27–2.29](https://arxiv.org/abs/1208.3111v4) | 这是最需外审的另一处。比较的是具体障碍类的像，使用相对 de Rham 与 Chern 特征类的比较。需先在未投影的障碍类上建立相等，再取 \(J\) 指定的 Künneth 分量。Corollary 2.24 的比较图与 2.25 证明中两个相等的复合给出这一等式。仅有“全 Hodge 条件使整个半正则像消失”的蕴含，不能直接推出投影后结论。 |
| `gen:tangent-gap`、`gen:propagate` | [Lyu–Pan, Theorem 1.2 和 Corollary 1.3](https://arxiv.org/abs/1610.03836v4)，[Iacono, Corollary 4.14](https://arxiv.org/abs/0707.2454v2) | 文献分别给特定自同构和映射上的先例。本稿从已实现点向小扩张传播，形变芽在半正则单射时对带幂零的 Hodge 零空间光滑。全局传播另要求真性及原文的开闭条件。 |
| `gen:diagram`、`gen:group`、`gen:iterate` | [Baues–Wirsching](https://doi.org/10.1016/0022-4049(85)90008-8) 的自然系数系统 | 逐箭头障碍消失后，复合缺陷定义二次上同调类。有限群在特征零下平均消去关系障碍。无穷阶根的判据用 \(\Pi_l^1,\Pi_l^0\) 的单射、满射进行实际校正，只研究指定根附近的提升。 |

Hodge 零空间取解析周期方程本身的零子空间。取其约化会改变部分 Artin 环映射。图像是相对光滑投影的截面，正则嵌入保证其结构层完美。微小扩张 \(A\twoheadrightarrow B\) 的核被极大理想消灭，故比较项可在特殊纤维计算。外审需确认对象障碍到图像障碍的自然性、Hodge 滤过商的局部自由性、以及解析平行运输在幂零 Artin 基变换上确为同一水平识别。

## 10. 秩一局部系统的全支持

1. `gen:support-index` 分开每个 perverse 上同调次数使用 [Bhatt–Schnell–Scholze, Theorem 1.1](https://arxiv.org/abs/1702.06395) 和 [Dutta–Hao–Liu, Theorems 1.2、2.6 及 Proposition 3.2](https://arxiv.org/abs/2104.07074)。一般扭曲 Betti 数等于特征循环重数乘余法丛 Gauss 次数之和。按次数取有效特征循环，避免对总复形的有符号项直接下界。
2. `gen:support-transfer`、`gen:support-reduce` 由一般纤维上局部系统拉回及有限平移稳定子的像作归纳。三维输入使用 [Jiang–Liu–Zhao, Proposition 2.6](https://arxiv.org/abs/2103.15626) 配合 `cor:translationclass`。若有最小维的一般型反例，则至少四维且 Albanese 为满射。不能把对较低维的结论直接套在任意奇异特殊纤维上。
3. `gen:support-simple` 中单阿贝尔簇假设使所有非零支撑的情形可以按零截面判据处理。曲线纤维的周期提升在大开集上有界，延拓并恒定后用 [Milne, Jacobian Varieties, Theorem 12.1](https://jmilne.org/math/xnotes/JVs.pdf) 与曲线自同构对一次作用的忠实性。这一步还需要检查分量单值群、基底的有限 étale 覆盖和一般纤维连通性。
4. `gen:support-forms`、`gen:support-vanishing`、`gen:support-morse` 引用 [Schreieder, Theorem 1.4](https://arxiv.org/abs/1906.07598)、[Popa–Schnell, Theorem 2.1](https://arxiv.org/abs/1212.5714) 和 [Maxim–Schürmann, Theorem 3.56，Propositions 4.16、4.19，Remark 4.23](https://arxiv.org/abs/2105.13069)。孤立零点、移位消失循环与 Morse–Bott 情形的贡献各有附加假设，不能用“全纯一形式总有零点”代替全支持。
5. `gen:support-circle` 在圆周纤维化上直接用单值矩阵排除全支持。现行参考为 [Corrêa–Kollár–Schreieder–Wang, Theorem 25、Remark 27 及 Questions 28–29](https://arxiv.org/abs/2608.10973v2)。其中反例的 Kodaira 维数为 \(-\infty\)，不能当作一般型或典范类 nef 的反例。现稿没有解决任意高维一般型的全支持问题。

## 11. 两条路线汇合处的已有材料

`gen:quasi-diagram` 以 [Stacks Project, 0BQB](https://stacks.math.columbia.edu/tag/0BQB) 的 étale 范畴对幂零加厚不变为起点，在孤立商奇点表面用有限代数的 Hartogs 延拓恢复整个带标记图表。若要由整个图表的任意形变反推靶局部平凡，必须要求每个靶奇点在某个源上有光滑原像。不能把这一条件省成“源全部正规”。

附录路线使用两份给定 PDF，尤其第二份的式 (5.5)、Proposition 6.1 和第 22 页。`gen:mac-rigid`、`gen:k7-root`、`gen:irregular`、`gen:local-periods` 为相关推导。相邻构造分别参见 [Beauville, Sections 2–3](https://arxiv.org/abs/1303.1910)、[Catanese, Theorem 8](https://arxiv.org/abs/1106.1368)、[Rito–Roulleau–Sarti, Proposition 11](https://arxiv.org/abs/1609.02235)。尚需独立核查每个局部节点对应的角色、从等变一阶类到真实解析族的满维可积性、以及周期微分的单射。`general/schoen.tex` 是留存的独立工作笔记，没有作为本线一般定理的证明前提。

## 12. 交叉复核与建议的外审顺序

- `core/all-morphisms.tex` 中，非正规靶只取正规化上由 \(H^1(Y)\) 产生的纯 Hodge 像。由解消纤维连通下降到正规化，不需要再下降到非正规靶。由曲线和反向制造同拉回映射时，正规化覆盖族的纤维类在同一光滑开内运输，取得共同覆盖后对 \(H^2\) 的作用由同一推前类控制。
- `core/affine-cover.tex` 的全交参数采用向量而非射影化的截面组，因此全交循环没有额外的基底超平面项。有限 étale 标记分支之外的其余点落在指定稠密开上。次数下界通过 Galois 闭包的仿射覆盖数实现。
- `core/fixed.tex` 中使用同一紧化上有限个向量丛的截面，统一约束使微分掉秩的素除子。分歧与例外除子都依赖 \(f\) 真正满射以及 \(Y\) 光滑，使所选素除子能由源上一条素除子支配。即使相对维数为正，也有 \(\operatorname{ord}_E(f^*u)=\operatorname{ord}_E(f^*t_D)\operatorname{ord}_D(u)\)，故归一化后读到完整例外赋值。在同一取值列表上得到的伪同构必须再作丰沛类比较才可升级为自同构。
- 建议优先独立复核 `gen:hodge` 的部分 Künneth 障碍比较、`gen:ramification-metric` 的奇异 Monge–Ampère 唯一性应用、`gen:normal-obstruction` 的测度与平行运输、`gen:mrc-variation` 的下降，以及 `gen:abq-all-optimal` 的有限格交证明。它们分别承担把局部信息升为幂零形变、同度量、排除流集中、代数参数和跨次数最优界的关键步骤。

编译通过只确认文稿结构、公式排版、标签和交叉引用的一致性。它不替代上述独立数学审稿。
## 13. 开簇的紧化比较

`gen:boundary` 取所有紧化上的纯商余极限。普通开簇上同调丢失的无穷远信息在这里保留。应分别处理普通 \(H^*\)、其相应的权分次和紧化比较。`gen:jet-descent` 在有限满射 \(r\) 上用局部有限代数 \((r_*\mathcal O)_x/\mathfrak m_x^d(r_*\mathcal O)_x\) 中来自基底的**像**，并未假定所有基底喷射无核嵌入。有限测试基于伴随素点、Krull 交定理和 Noether 参数空间。

`gen:finite-model`、`gen:compactified-bound` 对射影靶在源正规化的某个携带原映射的正规紧化上取 Stein 空间，再将有限多个导子条件压入有限模型。约化有限型参数的逐闭点判别利用有限求值映射的局部闭浸入和图像闭包。带幂零的族保留可延拓条件。`gen:boundary-rigidity` 的拟射影靶以非完备像闭包上的一个边界点为中心，逐次比较 \(\mathfrak m_y^d\) 和 \((a)+\mathfrak m_y^d\) 的吹起。共同有限模型上的曲线正规化给出消失阶，最后用维数至少二的局部环中无限多个不同素除子恢复函数。该维数及非完备像闭包条件均未去掉。

## 14. 加权分歧和对数初等因子

`gen:log-smith` 在一般除子点处用 \(y=t^e\) 得到对数微分同构，因而对数初等因子的指数逐项乘 \(e\)。普通坐标的末指数为 \(m_D-\epsilon_D\)，其中 \(\epsilon_D\in\{0,1\}\) 在拉回前后不变。对一般单射的共同收缩，`gen:weighted-ramification` 导出有效 Weil 除子 \(F=\sum_D(m_D-1)D\) 和 \(R_a+a^*F=R_b+b^*F\)。这里使用正规簇有限主导映射在离散赋值环上定义的 Weil 拉回。只在满秩、秩一稳定子排除等附加条件下进一步排除分歧。`gen:rank-one-bounded` 单独只控制分歧指数，不能据此把分支支撑说成固定。`gen:weighted-metric` 的例外除子及解析额外假设见第 7 节的审阅顺序。

## 15. 正次切上同调

[第二轮审阅第 3 节](agent-review.md) 给出 `gen:obstruction-bound`、`gen:bounded-resolutions`、`gen:derived-test`、`gen:derived-relative`、`gen:derived-failure`、`gen:shift-optimal` 的主要论证和原始来源。应特别区分实际小扩张障碍所在有界子空间、全部一次切上同调以及更高次项。随目标界选择的有限测试不损失阶数，预先独立于目标界的普适测试最少需要额外 \(k\) 阶。后者的最优性由光滑双覆盖直接证明。

## 16. 最大增长阶及混合因子

[第二轮审阅第 1、2 节](agent-review.md) 核对了 `gen:abq-growth` 的格点公式、`gen:abq-box` 的小维计算、`gen:abq-attain` 的自由作用，以及 `gen:mixed-growth`、`gen:mixed-optimum`、`gen:mixed-pinching` 的各个最终量词。数值极限固定一个靶并对次数取运行最大值。实第一陈类为零的任意源结果只计联合像正规化两投影均有限 étale 的部分，除非另有分歧排除结论。自满射没有这项额外限制。

## 17. 指定商的双有理实现

`gen:graph-product` 将有限纯上同调同构 \(\pi:B\to Z\) 做基变换，在任意给定的辅助光滑 \(t\) 维双有理类中先用 `srf:pointmodel` 固定辅助分量，再用不同点的例外 \(\mathbb P^{t-1}\) 内的图像标记 \(\psi_i\pi\)。可总取 \(t=\dim B+1\)，用首尾两个射影投影。两个到 \(B\) 的分量的联合像 \(J\) 对两侧都有限，原源到 \(J\times T'\) 则因维数和真性满射，故能逐点读出每个图像约束。全局类在相对吹起纤维上给基，分解与权和基变换相容。`gen:group-product` 因此允许保持光滑一般型，但要求 \(F\) 已在原靶上平凡作用于有理上同调。

`gen:cyclic-ray` 的局部扇细分用 [Cox–Little–Schenck，第 3.3 节](https://doi.org/10.1090/gsm/124)。中心在首个例外纤维内，是光滑射影环面轨道闭包，群在其上同调上平凡。`gen:cyclic-birational` 和 `gen:fixed-direction` 的整性、光滑性见 [Kleiman，定理 4.1、5.3](https://arxiv.org/abs/alg-geom/9704018)。对数值负性，不断沿同一个余维二中心的截面吹起，每一步使被标记除子与固定 \(A^{n-2}\) 的自交数下降确定正量，其他严格变换不增加。循环群作用通过逐点固定除子选择各中心。一般有限群作用若有非零不变切方向，可让所有截面从同一中心出发，按截面完全一致性分组，先递归处理同组，剩余各组在老例外除子上保持原截面。此处建议独立复核不同组的截面在真闭集相交时，严格变换与旧例外除子的横截性。曲面一般型的 \(e>0\) 由 [Greb–Kebekus–Peternell–Taji，定理 1.1](https://arxiv.org/abs/1511.08822) 的光滑曲面情形及点吹起公式可得。本节保持一般型及所述双有理类，没有同时保证极小性。

## 18. 公共商与置换作用的交叉检查

`cor:main` 需要完整的同维光滑模型余极限。有限态射的第二个域嵌入先产生有理映射，再用极化类相同使之下降为有限态射。`cor:rat` 的线性无关论证用最短关系作差；在选出可数个对应后，先用每个限制环在第一投影上的无挠性保留一般点稠密性，再作域扩张，不能交换无限乘积与任意张量积。[Rovinsky](https://arxiv.org/abs/math/0507388) 研究域自同构群及其表示，[Krishnamoorthy，第 3–5 节](https://arxiv.org/abs/1704.00335) 研究曲线对应的 core 及一般图，[Bell–Ghioca–Reichstein，定理 1.2](https://arxiv.org/abs/1408.4744) 给支配有理自映射半群的有理商，[Kollár](https://arxiv.org/abs/0812.3608) 研究一般有限等价关系。检索未发现与固定有理拉回问题及其全部置换实现完全同表述的定理，此点只代表本轮检索范围。

`cor:encode` 的三类负素除子用对底切片得到同一严格负数，不要求 \(E_i\) 本身在非 \(\mathbb Q\)-析因的有限覆盖上仍为 Cartier。`cor:polynomial` 的无穷点惯性在忠实置换作用中是一个全循环，因此与任意字母稳定子相交平凡，`cor:degreeprofile` 中对应曲线在所有无穷点上对选定字母无分歧。加入额外次数时取不分歧素除子上的一次零点，并在无穷点取单位，Eisenstein 条件与光滑基变换相容。一般正规靶上，这个光滑有限源结论需要额外条件，例如相应的中间正规模型本身光滑。

