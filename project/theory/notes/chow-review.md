# Chow 图像三篇独立复核

本次核的是 `core/chow-graphs.tex` 416 行、`core/chow-change.tex` 459 行、`core/positive-chow.tex` 543 行的版本。下文中的次数均为函数域扩张的总次数，除非写明可分次数。全文按整数算 Chow 群，另有注明的地方才张量 $\mathbb Q$。

**结论。** 三篇的主要证明通过。有一处需要消除基数量词歧义，两处正特征降维细节适合写明。有两段可直接合入的英文补充，分别见同目录 `chow-growth.tex` 和 `chow-exterior.tex`。我没有改动正文。

## 一、建议明确的量词

1. `ch:index` 和 `ch:posindex` 的上确界在 $\mathbb N\cup\{\infty\}$ 中理解。证明下界只同时实现任意**有限**个陪集。若按所有基数的上确界解释，结论可能是错的。例子就在 `ch:unbounded`。令 $x$ 为 $q$ 的第一坐标，对每个 $a\in\mathbb C$ 把 $q$ 的第一坐标换成 $x(x-a)$。这是另一个有限纯上同调同构商。由 `ch:kim`，该商的各个嵌入都属于 $J_{\mathbb Q}$。具体地，先对 $\mathbb C(x,y)$ 施加 $x\mapsto a-x$，$y\mapsto y$，再延拓到 $\Omega$，在共同模型上两边复合到新商相等。不同 $a$ 给不同陪集。由于 $\operatorname{Alb}(Y)=0$，这些陪集还属于 $J_{\mathbb Z}$。因此指数不可数，然而每个固定源的每条纤维按 `ch:fibres` 都有限。原文的 “with infinity allowed” 已暗示扩展自然数，建议明确写成 “Both sides take values in the extended nonnegative integers. An infinite index means that no finite bound works.”
2. `ch:posalter` 需要的是**泛** étale，且只在 $p\nmid m$ 时保证。正特征处理边界时，应用 de Jong 的闭集版本。若原簇射影，则改造源向其射影紧化的开嵌入因真性也是闭的，故紧化本身就是所需源。对一般 $m$ 的第一步有限扩域可为不可分，后面的泛 étale 改造不会将这个扩域变为可分。
3. `ch:mindeg` 拉回 $w$ 并正规化后得到的是**函数域**纯不可分的曲线覆盖。只要加一句“$w$ is a finite universal homeomorphism, so its base change has irreducible reduction and purely inseparable generic extension”即可。其正规化的泛点仍是原约化泛点。将任何正规源提升到这个正规化时，先用源约化及其对 $C$ 的支配性。没有用到“任意到奇异簇的映射自动提升到正规化”这样的命题。

## 二、积分图、平移和有限商

- `ch:shift` 使用 [Huibregtse 定理 1](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-18/issue-1/Translation-by-torsion-points-and-rational-equivalence-of-0-cycles/10.1216/RMJ-1988-18-1-147.pdf#page=1) 时，度零循环是 $[t]-[0]$，平移点是 $s$。将 $s$ 写成 $Nu$ 时 $u$ 仍是扭点，因 $[rN]u=0$。故整数 Chow 群上的扭元全部被平移差杀掉。由 pushforward 转 pullback 要取逆平移，原文已处理。
- `ch:fibres`、`ch:self` 使用的 `gen:component-norm`、`gen:general-iteration` 的假设均满足。共同 Stein 映射拉回线丛单射来自投影公式。$p_H$ 将原点送到零，故为阿贝尔簇同态。不同分量间未把上同调相等偷换成有理图相等。自态射的第二个包含式可写成 $d\delta(a)=\delta(da)$，这里 $\delta$ 仅在扭点群上定义为同态。$[d]^{-1}K_{\rm id}$ 还要和 $\ker\ell$ 取交。只有与该有限核的阶互素时才直接得到 $K_u=K_{\rm id}$。
- `ch:aver`、`ch:order` 允许 $D$ 带负系数。惯性群生成整个循环群，轨道长度最大公约数为一，保证了整数不变除子的存在。基变换后相对对角的和在泛点无重数，有限性排除竖直除子。$\pi^*o-rD$ 的范数为零且本身不变，所以被 $r$ 杀掉。先用传递得到对角修正之和是扭，再由每个平移差是扭推出 $w$ 是扭，最后用平移差杀扭元。全程都不需要在有扭 Chow 群中消去 $r$。
- 具体循环曲线的 Riemann–Hurwitz 计算给出 $g(C)=(r-1)(3r-2)/2$，$r=2$ 时已为 2。联合像正规化为循环中间覆盖，任一 $1<d\le r$ 给出 $g(D')>(d-1)^2$，与双次数 $(d,d)$ 矛盾。分支点的一般性可由有限多排列及交比约束排除。与 [Catanese 等定理 3.6](https://arxiv.org/pdf/2408.16936#page=13) 的伪椭圆曲面比较是合适的，引用的是其上同调背景。`ch:anyabelian` 取乘积的连通自同构群由向量场分解和维数相等给出。
- `ch:kim` 中两个交的支撑分别有限于 $Y$ 及 $X$。尽管 $Q$ 可奇异，交是在光滑的 $Y^3$ 或 $X\times Y^2$ 上形成的。交维数下界和有限性使每个有贡献的分支支配第一因子，故可在 étale 开上按重数一计数。$P(Q)\to P(Y)$ 满射给出 $H^*(Q)\to H^*(Y)$ 满射，因 $Y$ 纯。幂等子 $N_q$ 的上同调作用为零即类为零。对每个支配分支 $D$ 可将图等式沿 $a_D\times1$ 推前得到 $[D]=\deg(a_D)[\Delta]$。最后用 [Kimura 命题 7.5](https://doi.org/10.1007/s00208-004-0577-3) 消去数值平凡的幂等子，亦可对照 [Ivorra 的纯动机讲义 §4.7](https://perso.univ-rennes1.fr/florian.ivorra/IHESLecture.pdf#page=26)。出版社全文未通过当前检索工具打开，命题号和使用范围按独立讲义及标准引用比对。

## 三、统一改造及无界性

- `ch:support` 需要对每个边界除子取**有限个局部方程**的共同开根扩域。只取一个线性等价的全局有理函数会漏掉例外赋值。现有取法在任一新素除子泛点的像处至少有一个适用方程，故总拉回的每个重数均为 $m$ 的倍数。在 $D_i\times Y$ 光滑的条件下支持类可写为若干操作类作用于其基本类再推前。图嵌入经限制仍正则，因为限制的环境光滑，原长的方程组切出预期余维的闭子概形，逆像 $E$ 为有效 Cartier 除子。这保证精细交得到实际 $[E\times Y]$，含其全部重数。$E$ 无需约化。
- `ch:universal` 中两指定点可用高次完全交曲线连接。对不可分函数域也可先过代数闭包检验光滑几何整的参数开集，再由无限基域稠密性得到定义于原域的选择。先在代数闭包上除零循环再下到某个有限扩域时，所需循环、有理函数、等式的有理等价证据都只用有限个代数系数。取闭包与局部化给出支持边界的误差。之后可换一次模型，图类随第一变元拉回，误差在新模型的开上仍为零。最后与 $m$ 扭的 $z$ 复合用的是双线性。仅有模 $m$ 同余而没有图的复合结构，不足以推出这个准确的消去结论。
- `ch:criterion`、`ch:limit` 的推前是乘**总**次数，点限制在每个光滑模型上分裂常值的包含，因此过滤极限仍保留常值。若 $mz$ 成为常值，先在一个共同模型上减去点值，再调用统一改造。Roitman 的输入为 [Bloch 定理 4.2](https://www.numdam.org/article/CM_1979__39_1_107_0.pdf#page=14) 的异于特征部分及 [Milne 定理 0.1](https://www.numdam.org/article/CM_1982__47_3_271_0.pdf#page=2) 的 $p$ 部分，均适用于本文的光滑射影簇。正特征的边界改造由 [de Jong 定理 4.1](https://www.numdam.org/article/PMIHES_1996__83__51_0.pdf#page=17) 直接给出。
- `ch:degree` 的上界在曲线因子上要同时检查归一化 Poincaré 丛及剩余的坐标次数，后者由 $m\mid m^{2g_i}$ 保障。下界用一阶整同调的自由部分提升 Abel 分量，并在已提升的乘积上拉回点类，故得到完整乘积而非几个次数的最小公倍数。`ch:proddeg` 是相同交数论证，提升则是以可分和不可分部分分别计算的固定正规化替代拓扑覆盖。
- `ch:index`、`ch:posindex` 的标记与 `cor:main`、`cor:perfectquot` 一致。在正特征下不能将固定源上的子域包含改成稳定子的包含。源维数大于靶时应对光滑共同模型到原源和 Stein 空间光滑改造分别使用多截面及投影公式，检验有理 Chow 图相等。代数闭包 $\Omega$ 只标记 Stein 空间的同维模型，不要求嵌入高维源的函数域。有限商的最后一个整系数检验限特征零，借助次数一的双有理消解，不应直接把任意正特征改造代入这一步。
- `ch:unbounded` 的两个分支表可对照 [Bauer–Catanese §3.1](https://arxiv.org/pdf/math/0310150#page=12)。两张表各生成 $(\mathbb Z/2)^3$，各和为零且惯性集合不相交。亏格分别为 3 和 5，故 $\chi=1$，$K^2=8$，$b_2=2$。$8N$ 个提升不同，因为在第二因子上保持恒等的群元必为单位元。有理图相同后取**有限表**的共同扭指数，再取有限 étale 乘积覆盖，原文量词正确。可选补充 `chow-growth.tex` 进一步给出固定所有但一个源因子的结论，并控制次数与剩余亏格。其关键是先把固定图 $m[\Gamma_p]$ 分成两个坐标项，再通过一次固定开根和一次扭线丛平凡化精确指定除子项的 $m$ 次根。
- `ch:asym` 曲线亏格由伴随公式为 $3b+2\deg L-2$。一般成员避开三重根以及与光滑判别式相切的一阶喷射，两个条件在相应值空间或喷射空间均为余维二。固定非平凡底自同构，若某点与其像不同，同时分支的条件给出两个独立方程，允许点变动仍是余维至少一。若有第二个三重映射，联合像次数只可能 1 或 3。双次数 $(3,3)$ 的像对两个纤维之和交为 6，平方至多 18，故 $p_a\le 6b+4$。其余情形的 $S_3$ 单值群无非平凡中心化子。乘积上每个自同构依赖一个因子的论证可再补一句，非恒定切片的映射次数在连通族中恒定，负次数的拉回切丛无截面，故全族恒定。

## 四、正特征的最小次数及周期

1. `ch:mindeg` 中，Poincaré 丛归一化后的剩余坐标项在 $D$ 上次数为 $\deg\nu$。给定提升 $b$ 后，仍须检验 $m\mid\deg\nu$，这是最后利用 $h_a\ge a$ 的目的。在完美域上 $J[m]_{\rm red}$ 是子群概形，每个几何连通分量恰有一个约化点，故其和 $J[p^a]^0$ 给整个核的直积分解。$w$ 拉回的正规化是 [Stacks 0CCZ](https://stacks.math.columbia.edu/tag/0CCZ) 的逆 Frobenius 扭曲。它的指数是最小的提升指数，因为任何另一提升从正规源出发都经该正规化。$F^r:J^{(-r)}\to J$ 提升到 $J'$ 的充要条件正是 $F^r$ 杀 $w^{(-r)}$ 的核。两边复合 $w$ 后相等可消去 $w$，理由是两个同态之差取值于有限核，而域是约化连通阿贝尔簇。这不是在 fppf 群概形中把 $w$ 当成单射。得到的 $b_r$ 纯不可分，因为同维且有有限核，复合的可分度为一。若再拉回 $v$ 后不连通，选取一个分支，其稳定子为真子群，除去此子群后曲线获得到非平凡中间 étale 同源 的提升，与 $b_r$ 的可分度冲突。正规化与 étale 基变换相容。以上同时处理 $a=0$ 和 $u=1$。
2. `ch:first` 直接原始出处可加 [Oda 推论 5.11](https://www.numdam.org/article/ASENS_1969_4_2_1_63_0.pdf#page=70) 以及 [Pries–Ulmer §5.1](https://arxiv.org/pdf/2101.07946#page=5)，后者在曲线语言中给出 $H^1_{\mathrm{dR}}(C)$、$\ker F$ 和 $J[p]$ 的精确关系。模 $p$ 后的连通 Dieudonné 模恰为最终核，商去核把最长幂零链缩短一位。普通情形 $\nu=0$ 时仍有非零连通部，所以 $h_1=1$。斜率约定与 [Li 定理 2、注记 6](https://www.math.columbia.edu/~chaoli/docs/Dieudonne.html) 的反变模一致。
3. `ch:fieldtest` 在有限生成域 $K$ 中取 $E$-线性无关系数，随子域 $K^{p^r}$ 递降，秩不减且有上界。稳定时选出的子基在每个更小子域内仍为基，因此其余系数在这组基下的展开由唯一性落在 $E$。这一步比直接称“有限个系数在高次 Frobenius 后都周期”严格，后一句在含超越参数时本身错误。
4. `ch:period` 的矩阵式把半线性扭曲放在最右变化矩阵上是正确的。采用 [Dieudonné–Manin 分类，Lurie 例 5、定理 6](https://www.math.ias.edu/~lurie/205notes/Lecture26-Isocrystals.pdf)，先减去 $nL\lambda$，再统一清分母。固定最小斜率部分的最低赋值有上下常数界，故有限级 Witt 坐标足以决定结果。Witt 坐标是有限个固定元素与另外一些固定元素的 $p^r$ 次幂的多项式，乘积单项式均归入 `ch:fieldtest`。第一次越界须在 $h_a$ 及 $h_a-1$ 同时使用，文中已做到。另外 $pM\subset FM\subset M$ 给出 $0\le v(r+1)-v(r)\le1$。同目录 `chow-exterior.tex` 给出全部初等因子的公共最终周期，以及 Newton 斜率断点误差等于两个格指数的负值。这里只主张由本证明推出，未主张该线性代数命题在文献中首次出现。
5. `ch:genusperiod` 的参数必须按 $\mathbb F_{p^2}$ 上的坐标选取。模型与式 (9) 可见 [Karemaker 讲义第 21 页](https://staff.fnwi.uva.nl/v.z.karemaker/AWS2024Karemaker.pdf#page=21)。由 $F^{2a}_{B_t}q_t=(-1)^a[p^a]q_t^{(p^{2a})}$，经 $[p^a]$ 分解等价于 $q_t^{(p^{2a})}$ 消去 $H_t$，亦即该线在 $p^{2a}$ 扭曲下不变。消去 $[p^a]$ 时用的是阿贝尔簇间同态群无扭。再一次 $F$ 必定消去这个线子群，故只有 $2a$ 和 $2a+1$ 两种值。$d>1$ 时 $h_1=3$，排除超特殊直积。不同 $d$ 可以让任意给定正长度的初始段相同，然而周期不同。
6. [Karemaker 例 3.3 之后的主极化构造](https://staff.fnwi.uva.nl/v.z.karemaker/AWS2024Karemaker.pdf#page=22) 明确限制 $p>2$。原稿为 $p=2$ 另作计算是必要的。$y^2+y=x^3$ 在 $\mathbb F_2$ 上有三个点，$\pi^2=-2$，$\widehat\pi=-\pi$。所给三角同源的次数 2，拉回极化次数 4，核恰为 $A[F]$。限制到 $\alpha_2$ 后归一化乘法余因子只有 $1+cuv$，故配对平凡。由 [van der Geer–Moonen 命题 11.25](https://www.math.ru.nl/~bmoonen/BookAV/PolWp.pdf#page=11)，极化可下降且仍为极化，次数公式给出主极化，无需另行假定 theta 群有群概形截面。主极化除子可约时两个椭圆分支交数一，故加法映射核的**概形长度**一，确为直积。不可约奇异时归一化必须是椭圆曲线，其像却只能是光滑平移，矛盾。最后的 Hodge 指数给出的是总次数一，排除了纯不可分同源。`ch:trans` 的代数参数与超越参数区别以及有限分层不可能性也成立。

