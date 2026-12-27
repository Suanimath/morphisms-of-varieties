# 曲面路线研究稿修订记录

本次范围按 `theory/Pullback-Fibres.tex` 的正文输入确定。共 45 个文件，含 56 个有编号节和 134 个小节。原有标题、次序及交叉引用标签保留。所有试编译与比对使用独立的临时工作目录。

## 已核的论证与改写

- **低权、图像、标记与 Albanese**（weights-infinite 至 maximal-albanese）。补写低权比较中的例外曲线、先固定逆除子再限制、连通分支与个别映射的区别、商掉相交配对根的必要性、有限分量的图像比较。强调重合平移的非约化特纤维保留一个切方向，有限点的指示函数无需附带重数。核对 Zarhin 关于超椭圆 Jacobian 的 Theorem 2.1 和 Examples 2.2、Boucksom–Favre–Jonsson 的 Theorem D、Villadsen 的 Theorem A 及 Lombardi–Popa–Schnell 的 Lemma 2.2。
- **分歧配置与群实现**（branch-entropy 至 branch-realization）。展开固定单张分支时的轨道指标、保留有限投影参数的熵估计和矩阵系数次数开销。分别解释几何点与带幂零元的测试环、任意源上的轨道参数、Bertini 光滑性与不可约性的适用前提、奇异乘积商的纯权同构。Bennett–Carbery–Christ–Tao Theorem 2.4 用于说明归纳来源，其有限生成假设没有直接移用到全体复点。
- **相对恢复**（transport 至 relative-variance）。梳理满支撑与所有支撑的区别，区分常值层、总空间的交叉复形及其基变换。补明曲线上的 Euler 数和局部不变子空间、在奇异纤维处的谱投影、Schnell 跳跃轨迹由半单几何来源分量推广到直和、有限共细化上的共轭平均与乘法方差。核对 de Cataldo–Migliorini 的 Theorems 2.1.1、1.6.1 与 1.6.3，Liu–Maxim–Wang Proposition 5.4 及 Schnell Theorem 7.3。
- **无次数限制与标记**（degree-free 至 flag-recovery）。补明有限复合域的扩张次数下界、群作用的分块与稠密提升、有限局部单值因子的中心幂等元、椭圆商的零平移关系、边长在吹起下保持、Kummer 类未分歧部分、按块平均与算术计数第二项。旗标恢复需区分已知逆除子的全部重数与只需比较映射的约化支撑。Lvovski 有限指数结论改引直接给出结论的 Corollary 4.5。核对 Deligne Hodge II (4.4.7)、Derickx 学位论文第 1 章 2.2.1 节及 Milne 讲义。
- **正特征的相对像、分解、分歧与有理曲面**（abelian-positive 至 smooth-radicial）。补明单个几何分量的下降、非约化几何纤维的普通 étale 上同调、孤立分解和概形长度的区别、行列式零点集的支撑与约化性、有限域相交的有界重数、Artin–Schreier 的矩阵秩与极点处理。复核 Weissauer 主定理的有限生成定义域、Kerz–Schmidt Theorem 4.4、Esnault–Shusterman–Srinivas Proposition 3.1、Okada 正特征临界点方法。明确特征二中的可分对合，特征三的相容点吹起在相邻锥上逐坐标验证。
- **正特征的一般型、叶丛与形变**（characteristic 至 ample-two）。分别处理固定几何点、幂零方向及全部局部长度。明确双侧行列式比较中共同数值拉回的作用，解释商塔在整个群概形上的下降、在允许更换光滑有限覆盖时的逆向提升和可分次数与纯不可分阈值的独立使用。核对 Ekedahl 主定理、Bartsch–Javanpeykar Theorem 5.4、Ji–Waldron Lemma 2.17 与 Proposition 2.18、Hara–Watanabe Theorem 3.3、Hacon–Kovács Theorem 2、Tanaka Theorem 1.2。乘法型孤立零点的体积上界未延伸到没有控制商奇点的加法型。
- **复曲面与带标记曲线**（kodaira 至 generaltype）。分清随源变化的无界性和单一源出现无限多映射，解释共同点除子的重数如何进入局部迹，补全 Puiseux 阶数到例外 Cartier 除子的逆向恢复。修订 `srf:idealdata` 的适用范围，明确要求正规整源，因有理可逆系数矩阵消去 Cartier 除子之间的扭关系需要单射至 Weil 除子群。正文两次使用都是正规或光滑源。核对 Hwang–Kebekus–Peternell Corollary 1.6、Cossec–Dolgachev–Liedtke Corollary 2.3.4、Catanese 等 Lemma 1.1、Pardini Theorems 2.1–2.2、Catanese–Dettweiler 的 Fujita 分解、Cai–Liu–Zhang 与 Liu 关于不规则曲面的分类。强调 `q=0,p_g=0,1` 时典范比值不可用。
- **增长、联合次数与二重覆盖**（degree-free-app 至 double）。区分纤维支撑不可约与纤维有重数，补明局部单值秩和行列式的作用。规则曲面 `p_g=2,3` 的最优系数为 16，`p_g≥4` 为 8。必要条件列表中的三个非等平凡情形不作存在性断言。384 张覆盖以靶未取自同构商的实际映射计数。核对 Liu 的光滑纤维化不等式、Cai–Liu Theorem 0.1、Catanese–Frapporti Theorem 15 与该文的群上界及实际映射数的区别。
- **原稿中的有限作用及其商**（methods 至 mac-full）。把一般陪集迹公式、拟 étale 与 Du Val 的必要表格、数值整除和真正 Picard 根分开。补明无不动点推论所需的非零 Euler 数。补全 Enriques 构形中有效代表先减两端、后减中间曲线的两步、分支点不动点权的选择、四阶或八阶候选类和真覆盖的区别、双陪集的提升选择与局部单值核。核对 Chen–Shin Theorem 1.1、Chen–Shin–Zhang Theorem 1.3(1),(5),(6)、Chen Theorems 1.1–1.2、Calabri–Mendes Lopes–Pardini 的 Campedelli 商判据、Beauville Corollary 5.6、Mendes Lopes–Pardini–Reid Corollary 1.2。原稿中的假设与另行核查的依赖详见 `surfaces/audit.md`。

## 两卷共用的 Torelli 章

另写入 `surfaces/torelli-surfaces.tex`（6 节、20 小节、34 个标签）和 `surfaces/st-bib.tex`（11 条参考文献）。此章仅引用两卷共有的通用章节和书目。两份曲面手稿的书目条目已删除本地文件名和说明提供途径的字样。第一份首页未列作者，故沿用题名起首。第二份保留原列三位作者。

1. **已知倍数与遗忘倍数**。`st:extend` 要求同一正整数 $m\ge 4$ 且 $m>\min H_i^2$，允许两边嵌入次数起初不同。证明以截去两个一般点的铅笔改进整数估计。除掉环境的 $\operatorname{Pic}^0$ 后，用 Abel 像的切空间恢复这两个点。`st:forget` 允许两边未知且不同的 $m_i$，相应地对每边要求 $m_i>4(H_i^2)^2$。此处保留残余基点到最后再消去。$m=d\ge4$ 的等度完全交铅笔说明前一个严格阈值的意义。阿贝尔曲面表明保留 $m$ 时根的歧义可以达到上界。这些是对带曲线的对象的断言。
2. **全部光滑极小一般型曲面**。`st:canonical` 取 $k=K^2$，$k=1,2,\ge3$ 时依次取 $a=5,4,3$，采用 $r_0=a(ak+2)$。在这个选择规则下，单条光滑 $r_0K$ 曲线的主极化 Jacobian 决定曲面对，属数严格分开不同 $k$。没有 $p_g,q$ 限制，不要求 $K$ 丰沛。与第一节的论证相比，需要同时处理两张曲面的公共曲线次数、例外格上的有理修正和向上取整消失。`st:commoncurve` 中的线性一般位置只分别用于两组点，不能直接作用于并集。$r_0$ 为充分值，未主张最优。
3. **任意维**。`st:onecurve`、`st:arrow`、`st:intrinsic` 先在末端曲线识别有限箭头，再恢复环境簇及旗标。固定维数按源上递推规则选取倍数时，可以不另给倍数和映射次数。使用源曲线 Jacobian 内标定的拉回子空间可恢复箭头的同构类，使用算子才可区分固定端点的实际映射。要求逆旗标匹配。`st:formal` 比较已存在的带标记 Artin 形变，不保证存在性或无阻碍。
4. **局部 Torelli 的缺口**。`st:kernel` 另有有效要求 $r>a^3k$。在光滑真形变范畴内，曲线周期微分的核逐项等于被收缩的各条 $(-2)$ 曲线的法丛障碍空间。`st:residues` 在解析层面只用 de Rham 谱序列中的 $(1,1)$ 项、真基变换和负定交矩阵，不假定全谱序列退化。`st:globalres` 通过平滑一般点处的低次方程处理余法层的泛生成，奇点处的余核支撑有限。标记所有例外曲线恢复形式唯一性。`st:polarized` 区分要求某丰沛丛可提升与标记具体提升这两个不同问题。`st:node` 给出实际的射影一阶反例。`st:etalearrow` 将局部结论转为源曲线的周期对整张有限 étale 箭头的检验。
5. **只知拉回子空间**。独立复核 `tor:metric-two` 与 `tor:holsymp`，用它们代替重复推导。`st:galois` 需要典范系无基点且一般型，用典范比值的超越次数保证公共域的有限性，再沿 Cayley 图用 étale 纤维积实现 Galois 闭包。`st:eight` 由全纯与拓扑 Lefschetz 数消去 $q$，若 $K^2<8\chi$，仅给固定源上的有理二次拉回像便识别未知曲面靶与箭头。`st:threshold` 在等号处给出有同一源的两张 étale 双覆盖，靶的 Albanese 不等源，且同一靶还有对合与恒等具有相同二次算子。`st:fixedtarget` 中自同构的两种比值、阶数是 Peters 和 W. Chen 的已知结论。章中提供平均法重证及其对不同靶、一般满射和 Stein 次数至多二的推论。没有把该数值阈值用于典范系有基点的曲面。

### 主要文献与试验

- [Lazarsfeld](https://arxiv.org/abs/alg-geom/9408011) Theorem 2.1、Corollary 2.8、Theorem 4.2、Exercise 4.12、Theorem 6.2，[Serrano](https://doi.org/10.1007/BF01458322) 的除子上态射延拓，[Kadets](https://arxiv.org/abs/1809.07293) Proposition 1.1，[Beltrametti–Ionescu](https://arxiv.org/abs/0907.2338) Theorem 2.2。使用这些材料中的标准工具，自行论证标记曲线和旗标的恢复。
- [Bauer–Catanese](https://arxiv.org/abs/math/0310153) Theorem 3.8 是二次周期正维纤维。[Cheng–Li–Wu](https://arxiv.org/abs/2208.07226) Theorem 1.1 讨论 Picard 数一的 K3 非本原曲线的 Mukai 重建。[Macrì–Stellari](https://arxiv.org/abs/math/0702848) Theorem 2.11 述 K3 强 Torelli。[Burns–Wahl](https://doi.org/10.1007/BF01406846) 及 [Catanese](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/128.pdf#page=27) Theorem 3.8 说明极小模型形变与有理双点周围的局部贡献。文中另证曲线周期的核与丰沛丛提升的秩公式。
- [Atiyah–Bott](https://doi.org/10.2307/1970721) 采用论文题页署名。[Peters](https://www-fourier.univ-grenoble-alpes.fr/~peters/Articles/pub7.pdf) 第 144 页定理与 [W. Chen](https://arxiv.org/abs/math/0412022) 第 2 页定理 (a) 各自的结论已在正文区分。
- 临时独立目录对两版分别选编书目并以 Tectonic 试排。原有节标题、环境次序、交叉引用标签逐一比对通过。新章的例子另外枚举四维二元向量空间中 15 个非平凡特征，验证单值、自由作用、混合项与典范系无基点。取整估计抽验双方次数至 800，典范倍数与属数比较抽验 $k\le10^4$。这些核算用于查错，不替代理论证明。该章是供数学外审的研究推导，不作优先权声明。

## 教材第 11–13 章和 Torelli 章的独立复审

本轮仅改教材三章与本记录。保留 12 个 topic 的次序、所有原标签、13 道习题、提示和选解对应关系，逐题比较时只归一了 fibre 的拼写。每个 topic 都先交代要解决的问题和具体步骤。隔离副本用 Tectonic 严格编译，Poppler 与 pypdf 验证了页面边界、引用目标、目录和 39 对习题与解答链接。此检查仅针对当时的副本。

- **第 11 章** 从吹起两点、直纹面截面的法丛和射影丛公式证明保底自同构的表示判据。K3 的固定点计数与未知靶恢复分别交代。分开说明一条纤维、所有纤维与总空间的测试。
- **第 12 章** 补足 Noether 不等式的两个分支、先在整个源确定常平移再切面消去它、相对迹的延拓、投影算子的谱插值和源的一般纤维不连通的情形。重新核对 [Pardini 定理 2.1](https://arxiv.org/pdf/math/0403170#page=2) 的极大 Albanese 维假设，以及 [Catanese–Dettweiler 定理 1](https://arxiv.org/pdf/1311.3232#page=2) 中所述 Fujita 定理。课文解释 `st:eight`、`st:canonical`、`st:kernel` 的区别，并给出三次式定义的光滑曲面族，其中选定曲线驻留到一阶，曲面却有非平凡形变。
- **第 13 章** 区分保数值类、保全部有理上同调与保整上同调。核对 [Chen–Shin–Zhang 定理 1.3](https://arxiv.org/pdf/2507.01405#page=3) 的 (1)、(5)、(6)。固定曲线可约时排除的是所有自交为零分量之和，不能预设每条单独不动。独立重算四阶作用的格、迹和四个特征重数，两个存活情形按 $1,-1,i,-i$ 顺序分别为 $(3,2,2,2)$、$(3,2,1,2)$。在 $k=7,t=5$ 时没有非负整数解。最后给出任意曲面上的椭圆乘积构造、共源次数与逆命题的适用范围。

### 曲线和 Prym

审读 `core/torelli-curves.tex` 未见需修改结论的漏洞。`tor:curve-class` 中的 $[d]$ 消除来自有限核的常平移，不能仅从有理 Hodge 子结构断言未乘 $d$ 的映射已下降。`tor:field` 的微分比值在特征零有意义，双曲线例子说明它对最小域的重要性。`tor:gap` 比较的是 $[K_1K_2:K_1]$，这个整数整除 Stein 次数 $d$ 且不超过 $N/d$，不要求 $N/d$ 整除 $d$。边界构造在 $h=1$ 时依靠惯性正规闭包传递，故到椭圆底的整同调映射满，连通核确由给定的一条线决定。核对了 [Milne 定理 12.1](https://jmilne.org/math/xnotes/JVs.pdf#page=38)、[Riemann 存在定理的覆盖表述](https://adebray.github.io/lecture_notes/m392c_RSnotes.pdf#page=24)、[Krishnamoorthy 推论 8.12](https://arxiv.org/pdf/1704.00335#page=25)、[Naranjo–Ortega 定理 1.1](https://arxiv.org/pdf/2005.11108#page=2) 与 [Borówka–Shatsila 预印本定理 1](https://arxiv.org/pdf/2611.40838#page=1)。最后一项只主张一般点单射。两种 Prym 断言保留了源的主极化 Jacobian，未混用抽象 Prym 映射的结论。数值抽查 $2\le g,d\le250$ 的分歧量和两种阈值均相容。

### 曲面反面测试和两个可选加强

再次核对 `surfaces/torelli-surfaces.tex`。需注意一个纯编辑细节，K3 比较段把 `st:subspace` 的类型称为 Corollary，实际是 Proposition。未改该文件。试取次数等于标记倍数的完全交铅笔、三次平面曲线、非平凡扭根、$K^2=8\chi$ 时不同的 étale 双商、共同 K3 靶的两种八次映射，均落在各自要排除的边界。复算 `st:threshold` 的全部二元特征和 `st:odd` 所用本原根平均。对 `st:node` 还可独立检验射影条件的秩。若 $Z=(A=B=F=0)$ 为 $(l,l,l)$ 完全交，$h_Z(j)$ 表示次数 $j$ 的限制秩，则 $h_Z(l)+h_Z(2l-4)=l^3$，由 Koszul 分解直接计算。令构造中的 $D$ 遍历所有 $l$ 次式，任一节点处 $D$ 不为零便阻碍相应例外线提升。所以这族的切像维数至少是 $h_Z(l)$。射影丛 $\mathcal O(1,1)$ 可提升，由 `st:polarized` 又至多是 $l^3-h_Z(2l-4)=h_Z(l)$。故这一族实际给出所有允许该丰沛丛提升的不可见方向。$l=3$ 时维数是 $17$，未加射影条件时是 $27$。

以下两项是本轮压力测试所得的加强证明，尚未加入排印稿，供主编复核。两者合用时，对所有光滑极小一般型曲面可以统一取一条光滑 $35K$ 曲线。这个数只是充分值。

#### 一阶判据可统一为 $r\ge22$

在 `st:globalres` 中令 $H=aB$、$V=H^0(W,H)$。在 $W$ 的光滑处取一阶主部映射
\[
        V\otimes\mathcal O\longrightarrow \mathcal P^1(H).
\]
它一般处秩为三，行列式丛为 $B+3H$。由 Euler 列及微分的定义，核恰为该引理中的 $\mathcal I(H)$ 在光滑处的限制。任选四个截面，其一阶喷射的带符号三阶子式给出一条关系。这些关系一般处生成全部核，因为可以固定三个独立列，再一次加入任意一列。故得到 $\mathcal I(B+4H)$ 的泛生成截面。为避免穿过有理双点时误用主部丛，先把各系数视为 $V\otimes\mathcal O_W(B+3H)$ 的截面，利用正规性延拓。Euler 映射及到 $\pi_*\Omega^1_S$ 的映射在稠密开集上都为零，靶无挠，故延拓后仍落在上述核内。于是
\[
       \operatorname{Hom}(\mathcal I,\mathcal O_W(-rB))=0
                       \quad\text{只需}\quad r>4a+1 .
\]
此时 $r+1-3a\ge2$，其余 Koszul 消失仍成立。曲线的非超椭圆性只需 $|(r+1)K|$ 在避开例外曲线之处给嵌入，由 Reider 即得。对 $2C$ 的同一估计也成立。因此 `st:kernel` 及 `st:polarized` 可用 $r\ge4a+2$。最大的 $a$ 为 $5$。

#### 整体延拓可统一为 $r\ge35$

只要求比较的两条曲线有同一 $r$。由伴随两边的 $k=K^2$ 相等。$k=1$ 已由 `st:canonical` 处理。设 $k\ge2$，在两边均使用 $|4K|$，由 Reider 在例外配置外给出嵌入。第二张曲面的像次数为 $d=16k$，环境维数为 $R+2$，其中 $R=\chi-3+6k\ge6k-2$。标记曲线在其中次数为 $c=4rk$。

在第一张曲面上直接对 $A=4K'|_{C'}$ 取无基点铅笔，此次不扣除任何点。沿用 `st:canonical` 的不稳定丛，$M+N=C$ 且 $A\hookrightarrow N|_C$，写 $t=NK$。有
\[
 4k\le t<rk/2,\qquad rt-t^2/k\le rt-N^2\le4rk .
\]
令 $\tau=(r-\sqrt{r^2-16r})/2$。则 $t\le\tau k$，并且
\[
    M^2\ge r^2k-r(t+4k)\ge(r-\tau)^2 k,\qquad MK>0 .
\]
所以 $M$ 大。取有理 Zariski 分解 $M=P+Z$，$P$ 为 nef，$Z$ 有效、支撑负定，且 $PZ=0$。可先对 $M$ 的一个有效倍数用 [Bauer 的分解定理](https://arxiv.org/pdf/0712.1576#page=1)，再令 $P=M-Z$ 取得实际除子等式。由指数定理 $KP\ge(r-\tau)k$。因此即使 $Z$ 含有与 $C$ 相交的曲线，其对剩余可动系统的影响仍有统一估计。

具体地，令 $\mu:\widetilde S\to S$ 解消 $Z$ 的支撑，取
\[
 \widetilde L=\mu^*N+\lfloor\mu^*Z\rfloor
              =\mu^*C-\lceil\mu^*P\rceil .
\]
由 Kawamata–Viehweg 消失与对偶，$H^1(-\lceil\mu^*P\rceil)=0$。所以截面可从**全逆像除子** $\mu^*C$ 提升。先将 $A\hookrightarrow N|_C$ 给出的截面拉到这个概形，再乘 $\lfloor\mu^*Z\rfloor$ 的典范截面。即使此乘积在某些例外分量上恒为零，在 $C$ 的严变换上仍为一般点处的原嵌入，因为 $C^2>0$ 排除了 $C$ 是 $Z$ 的分量。此处若只在严变换上用限制列会漏掉吹起的重数。提升所得子系统并去掉固定部分，记可动类为 $L$，$J=\mu^*K$。有
\[
            JL\le rk-KP\le\tau k,\qquad L^2\le \tau^2k .
\]
像不能是一条曲线，否则一般超平面给出 $4rk$ 个不同的纤维分量，每个均穿过 $C$ 上避开所有收缩曲线的一般点，$J$ 次数至少为一，与上式矛盾。故像为非退化整曲面，次数 $u\le L^2$。

函数 $\tau$ 随 $r$ 递减，且 $\tau(35)=(35-\sqrt{665})/2<8/\sqrt3$。从而 $u<64k/3<2d$。当 $k\ge3$，$4R\ge24k-8\ge64k/3$。当 $k=2$，$JL$ 是不超过 $9$ 的整数，故 $u\le\lfloor81/2\rfloor=40\le4R$。若这张曲面与第二张像不同，在 `st:commoncurve` 的证明中将第一组点取为 $u$ 个，第二组为 $d$ 个。$u=4R$ 的等号仍允许五次分离式，因前三步各去掉 $R$ 点，末组至多 $R$ 点可用两个超平面覆盖。该证明的未合并估计给出
\[
 \begin{aligned}
 c-1&\le5d+\sum_{j\ge1}(u-1-jR)_+
            +\sum_{j\ge1}(d-1-jR)_+\\
 &\le5d+\tfrac32(u+d)<136k .
 \end{aligned}
\]
这与 $c\ge140k$ 矛盾。因此两像相同。由 $L^2<2d$ 得诱导有理映射次数一，光滑极小一般型曲面的双有理映射为同构。它在 $C$ 上的限制已在一般点指定，唯一性仍按原稿的二阶子式论证。数值估计另用整算术逐一检查至 $k=10^4$，包括 $k=2$ 的取整边界。

若两项加强经外审核准，`st:etalearrow` 的公共倍数同样可直接固定为 $35$。曲线的主极化 Jacobian 依旧决定带曲线的对象。形式唯一性仍需在存在 $(-2)$ 曲线时标记它们，也仍须保留 `st:arrow` 所要求的拉回子空间才能从全局数据识别有限箭头。
