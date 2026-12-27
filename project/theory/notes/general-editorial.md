# 一般理论正文审校记录

按 `theory/Pullback-Fibres.tex` 的实际引入顺序审校。以独立正文文件为单位，共 37 个文件，其中包含 36 个节和 139 个小节。总控、合编、书目生成由主编负责，新增的局部 Torelli 研究单独列在文末。以下“核对”指在给定数学假设下逐步检查推理和主要文献的适用条件，不代表外部同行评议或新颖性检索已完成。

## Realization and descent

- `foundations` 区分点集、对偶数和全参数上的恢复，用尖点的局部环解释为何还要下降正则函数。补全曲线检测收缩和权分次的等化序列。原文对无完备曲线的真靶的充分条件几乎为空，改为检查每个例外纤维的像，并给出零特征、光滑源紧化、无有理曲线射影靶的非平凡版本。后者逐次使用光滑中心吹起的射影空间纤维。
- `compactified` 区分全体紧化上的作用、普通作用和族的可延拓性。明确局部商模与有限阶邻域、压缩到一个有限态射时的点与函数两步下降、求值态射的边界排除。以仿射平移说明为何必须允许更换紧化。
- `graphs` 明确“整代表”是单个重数一的约化不可约子簇。补充导出纤维、最小自由复形、一次和二次交数分别提供原始性和定号性的理由，以及 Hilbert 多项式与平坦性排除的两类缺陷。
- `images` 先给移动直线和曲线的解释，再写 Chow 形式插值如何避免变化的重数、提升函子的相对态射方案及其与 Chow 图像的约化比较。尖点例子保留了真正的一阶提升障碍。
- 已回查 [Bhatt](https://arxiv.org/pdf/1404.7483)、[Deligne II](https://www.numdam.org/item/10.1007/BF02684692.pdf) 3.2.17、[Deligne III](https://www.numdam.org/item/10.1007/BF02685881.pdf) 8.2.4–5、[Włodarczyk](https://arxiv.org/pdf/math/0401401) 1.0.1、[Weber](https://arxiv.org/pdf/math/0302340)、[de Cataldo–Migliorini](https://arxiv.org/pdf/math/0306030) 2.2.3、[Kollár](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf) 7.49.2 和 [Milne](https://www.jmilne.org/math/xnotes/svi.pdf) 6.8。Hodge–Riemann 只用于交叉上同调中的单一 Hodge 型，不假定交叉上同调有一般乘法。
## Surjections and common quotients / Weights and the choice of a model / Open sources

- `negative-face` 接续上一节，保留一个小节。增写例外除子的首个非零系数、有限维范数比较和相对内点的理由。非 $\mathbb Q$-阶乘的例子阐明为什么下降的是加微小丰沛项后的截面。核对 [Boucksom](https://www.numdam.org/item/10.1016/j.ansens.2003.04.002.pdf) 3.11–12 与 [Lehmann–Ottem](https://arxiv.org/pdf/1707.08659) 5.1。
- `cyclic-blowups` 补上积构造中在给定两个点之后如何自由指定第三坐标、相对上同调的茎上分解、星细分终止量与重复吹起时的统一负交数。修正非零 Euler 数推论，明确假设有限循环群与维数至少二。仅凭非零 Euler 数无法排除无限阶自同构。
- `etale-affine` 明确先给丛开集再选仿射开覆盖的量词，区分一般点的可用张数和整层需要的仿射开数。将 $n+1$ 的必要下界与前节给出的 $2n+1$ 存在性上界分开。

### 连通分量、MRC 与阿贝尔覆盖

- **connected** 补明有限后复合在小 Artin 扩张上的唯一延拓、Picard 刚性和分量约化的使用位置，区分靶上平移与经有限覆盖得到的位移。非正规源使用完整局部环，无正规下降假设。核对 [Hwang–Kebekus–Peternell 定理 1.2](https://arxiv.org/pdf/math/0307220)、[Kebekus–Peternell 定理 1.7–1.8](https://arxiv.org/pdf/math/0508285)、[Brion](https://arxiv.org/pdf/math/0702518)。
- **mrc** 分离传往底空间的有理信息、仿射纤维方向和形变所得位移，明确几何泛纤维、乘积下降的约化条件及正规射影假设。Euler 数固定点推论加上有限循环群限制，有理商的极化次数在等维正则情形使用。
- **abelian-quotients** 逐步分解单值、格点、平移三个判据。说明两个正规化上延拓的依据、满射限制、非半正规源沿多分支下降的交集和自满射在无公共不动点时的同余筛选。核对 [Meng–Zhang 命题 1.6](https://arxiv.org/pdf/1606.01345)、[Nakayama–Zhang 引理 2.12](https://arxiv.org/pdf/0908.1688) 及 [Milne 定理 3.4](https://www.jmilne.org/math/CourseNotes/LEC.pdf)。
- **abelian-growth** 把固定靶的逐次数、最大值及素数幂估计分开，解释行赋值、同一拉回内组合多个分裂素数、自由作用的权空间限制和三个构造各自达到的界。独立用整数卷积和整幂比较复算所有 2≤m≤9、m<w<6m 的项，最大行均吻合。核对 [Milne 第 V 章](https://www.jmilne.org/math/CourseNotes/CFT.pdf)、[Serre 定理 3.4](https://www.college-de-france.fr/media/jean-pierre-serre/UPL9140953003901187132_14___Lectures_on_N_X.pdf) 与 [Catanese–Demleitner 定理 1.1](https://arxiv.org/pdf/1805.01835)。


### 极限、形变与周期方程

- **limits** 按混合交数、例外成分、截面比较、总空间延拓四步展开。解释为何 $r$ 从一般像读出，何时只需检验 nef，以及从约化边界取曲线怎样仍得原实现概型的投射性。两例分别给出具体图像方程和负交数。核对 [Włodarczyk 定理 1.0.1](https://arxiv.org/pdf/math/0401401) 与 [Boucksom–Favre–Jonsson 定理 D](https://arxiv.org/pdf/math/0608260v2)。
- **periods** 补入余切复形三角、固定两端小扩张、图像法丛与正合嵌入障碍到 Ext 的比较。清楚分开选择次数后的切公式与全 Artin 提升。逐项复查 [Pridham 推论 2.24、2.25 的证明及注 2.27–2.29](https://arxiv.org/pdf/1208.3111v4) 和 [Buchweitz–Flenner 命题 8.2](https://arxiv.org/pdf/math/9912245)，必须用证明中两个复合的类相等再作 Künneth 投影。明确小扩张理想如何给出规范注入，未假设 Hodge 层分裂，方程在非约化解析子空间上保留。另核 [Halpern-Leistner–Preygel 命题 5.1.10](https://arxiv.org/pdf/1402.3204v2)、[Lyu–Pan 定理 1.2](https://arxiv.org/pdf/1610.03836v4)、[Iacono 推论 4.14](https://arxiv.org/pdf/0707.2454v2)。范畴关系的两个障碍、群平均、幂次导数依次说明各自作用。


### 分歧、奇异体积、曲率和派生界

- **ramification** 区分相等分歧与无分歧。正文重新解释普通与对数初等因子的差、剩余域下的判据、未分歧处由微分作共轭的闭条件，以及两个投影同时控制开集的原因。补适配密度在解消上没有额外雅可比项及方程的正则区。已核 [Eyssidieux–Guedj–Zeriahi 引理 6.4](https://arxiv.org/pdf/math/0603431)、[Demailly–Pali 定理 6.1](https://arxiv.org/pdf/0710.5109)、[分歧纯性](https://stacks.math.columbia.edu/tag/0BMB)。
- **quasi-volume** 改用直接像生成来说明任一解消上所需的增广奇异集限制。交代可见顶形式为何可下降至纯商、[Hitchin 四次式](https://arxiv.org/pdf/math/0010054) 的函子性为何必要、两条拉回在低权上的严格比较和方案同构条件。维数一直接取密度为度量。
- **abelian-uniform** 重新区分变化源与自态射的群条件，明确有限覆盖的平移解、格子共度与非正规下降的分量计数递推。补足 torsion canonical 先于 klt 的逻辑及有限检验中扭点选择的最后一步。
- **connection** 分离同调类推极限流、由极限流推分量系数两项工作。补写水平部分闭性、支撑上沿坐标流构造平行图、有限平面族逐一分离的维数要求。不可约辛情形核对 [Beauville 命题 4](https://www.numdam.org/item/AST_1985__126__181_0.pdf)。
- **derived-bounds** 区分选定停止指数与通用指数，明确实际障碍子空间与全派生切复形之差。补奇异靶中余法方程与局部提升、有限段三角的维数递推、对角分解引起的次数损失及双覆盖维数公式。相对命题只在完美有限逼近上调用任意基变换，未对未截断的切复形作同样断言。核对 [Halpern-Leistner 定理 9.5](https://pi.math.cornell.edu/~danielhl/modern_moduli_theory.pdf)、[0B91](https://stacks.math.columbia.edu/tag/0B91)、[09DA](https://stacks.math.columbia.edu/tag/09DA)、[09DL](https://stacks.math.columbia.edu/tag/09DL)。


### 任意特征的坐标、下降与计数

- **trace-curve** 明示紧支上同调为何不能任删边界、非自由层为何需要两个张量因子、奇曲线对偶与特殊层维数估计如何使用整性。核对 [Feng–Hase-Liu 定义 1.4.5、引理 1.4.6](https://arxiv.org/pdf/2608.28465) 与 [Wan–Zhang 推论 1.1.4](https://arxiv.org/pdf/2501.12623)，前者作为已知方法背景，后者是仿射界的实际输入。
- **norm-jets** 说明为何必须先在参数域使用整性，不能擅自预设几何整、几何约化或常数域无扩张。补泛直线避开非平坦集、范数正规化与行的两步满列秩恢复、所选代表点上的完备局部环比较怎样控制所有泛点长度。改以此前曲线界处理一维。核对 [Hilbert 方案](https://stacks.math.columbia.edu/tag/0B9A) 及 [相对 Cartier 判据](https://stacks.math.columbia.edu/tag/062Y)。
- **trace-cover** 将等化子下降与有限非平坦伴随矩阵下降分开，说明纯不可分时必须保留纤维积的幂零元，参数方案上用关联点检验必要性。补乘积拆分的行列式论证、割线映射混合度和有限缺陷截断的适用量词。核对 [Endo–Goto](https://arxiv.org/pdf/2006.02892) 和 [Eisenbud–Schreyer 命题 2.1](https://arxiv.org/pdf/math/0111040)。
- **trace-bounded** 详细说明逐纤维取 nef 扭、先固定统一阈值再应用逐个 Serre 消失，以及正特征下秩随特征增长时如何拆分求值核。绝对 Frobenius 的域自同构只改变标量作用。核对 [Fujino 步骤 9](https://www.math.kyoto-u.ac.jp/~fujino/fujita-vani6.pdf)、[Keeler 定理 1.5](https://arxiv.org/pdf/math/0108068) 与 Stacks 的 [051Q](https://stacks.math.columbia.edu/tag/051Q)、[0553](https://stacks.math.columbia.edu/tag/0553)、[0574](https://stacks.math.columbia.edu/tag/0574)、[08A2](https://stacks.math.columbia.edu/tag/08A2)。
- **trace-projection** 补插值从一般次数控制特殊纤维的原因、低次生成证书的变量代价、局部 Artin 检验推方案同构的论证。解释为何固定投影次数仍能包含任意大亏格。
- **trace-base** 补落在基底上的范数、变动实类的积分格点间距、没有线丛同构时用乘积消去变动、相对插值及有界铅笔取整。数值比较用 [Cutkosky 推论 6.3 及定理 6.13](https://arxiv.org/pdf/1304.1218)，不将伪有效性误用作 nef。


### 混合覆盖、点中心及局部系统

- **mixed** 将有限 étale 对应、整条拉回纤维、变动正规源及非正规下降四个范围分开。补纯张量相消和导子高阶条件，明确给定源与给定次数两种量词。分解输入核对 [Beauville 命题 4](https://www.numdam.org/item/AST_1985__126__181_0.pdf)。
- **point-open** 强调最终开集与对应无关。对每个整对应先去除第二投影可能离开良好开集的点，再由等距芽限制垂直导数，通过 Betti 坐标及其单值性处理例外纤维。复查 [Milne 命题 9.1](https://www.jmilne.org/math/CourseNotes/AV.pdf)、[Cossec–Dolgachev–Liedtke 命题 0.9.18](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf)、[Betti 坐标](https://arxiv.org/pdf/1802.03204) 和 [0C0Q](https://stacks.math.columbia.edu/tag/0C0Q)。
- **support** 补字符上半连续性及限制不必满射、Albanese 覆盖平凡的群论理由、消失循环移位和 Morse–Bott 的维数限制。将零截面和真子簇分列。核对 [Bhatt–Schnell–Scholze 定理 1.1](https://arxiv.org/pdf/1702.06395)、[Dutta–Hao–Liu 命题 3.2](https://arxiv.org/pdf/2104.07074)、[Maxim–Schürmann 定理 3.56](https://arxiv.org/pdf/2105.13069)、[Jiang–Liu–Zhao 命题 2.6](https://arxiv.org/pdf/2103.15626) 与 [Corrêa–Kollár–Schreieder–Wang 问题 28–29](https://arxiv.org/pdf/2608.10973v2)。高维一般型全支持仍未在此证明。


### 正特征的实现比较、标记和变动源

- **realizations-positive** 分开同一实现内的特化、跨实现的迹、依赖循环核比较的秩。补两个实现系数相异时的原始类消项、零边缘映射、三角面系统的两项例和秩差递推。正规靶逆向归约保留不可分度，仅对同时满足条件的两个实现比较有限模型。复核 [Di Proietto–Tonini–Zhang 定理 1.23、2.14](https://arxiv.org/pdf/1812.05153v3)、[van Dobben de Bruyn 定理 4.6 与推论 7.5](https://epiga.episciences.org/6931/pdf)、[Nakkajima 定理 5.6 及注 10.15](https://www.numdam.org/item/10.24033/msmf.441.pdf) 和 [Kloosterman 勘误命题 2.1](https://www.math.unipd.it/~klooster/ANT_erratum.pdf)。
- **joint-submodular** 补记号回顾、全轨道覆盖全部提升、扩大基域的线性张成、轮廓的最小值与最大值为何可同时实现。嵌套分配有边际单调性，不同长度的最优分配可以不兼容。与 core/joint-rank、surfaces/degree-free 的固定第一标记及开性约定一致。
- **wild-affine** 明示有限置换集的定义域、定义在底域与成为平凡覆盖的区别、连通分支的下降、独立喷射及 Artin–Schreier 野分歧检验。核对 [Brion 命题 2.2、3.1](https://arxiv.org/pdf/0710.5211v3)、[04KV](https://stacks.math.columbia.edu/tag/04KV)、[0A49](https://stacks.math.columbia.edu/tag/0A49)、[0BRM](https://stacks.math.columbia.edu/tag/0BRM)。
- **generic-positive** 补任意秩计数定义、同一开集解释、多影像下的域嵌入、零循环的单根移动与不完全靶边界、扭点平移及泛纤维的定义域、开底上投影迹、不可分次数与正特征插值。有限组实现与无限组的条件分开。复核 [Kedlaya 定理 1.2.1–4](https://arxiv.org/pdf/math/0208027v6)、[Petrequin 命题 2.2.2](https://arxiv.org/pdf/math/0103127)、[Suslin–Voevodsky](https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/singular_homology_published.pdf)、[Chow Fourier 变换定理 13.23](https://www.math.ru.nl/~bmoonen/BookAV/FourChow.pdf) 和 [Nagata 紧化](https://stacks.math.columbia.edu/tag/0F3T)。


### 长度估计、野分歧和相对核

- **exponential-positive** 明确有限型条件与总长度、泛长度的不同作用。补 Koszul 消失到切丛及 Artin 提升、泛纤维约化后归一化怎样保留域嵌入、移动极化和固定中间域的系数下降。嵌入逆的固定部分允许含非例外分量，导数校正必须在带重数的交方案上检验。最后的子域相等不要求嵌入逐元相等，按域分组仅先分解支撑。核对 [Deligne–Illusie 推论 2.8](https://www.math.uchicago.edu/~emerton/prismatic/Deligne-Illusie.pdf)、[Nakkajima 定理 10.18](https://www.numdam.org/item/10.24033/msmf.441.pdf)、[0G4F](https://stacks.math.columbia.edu/tag/0G4F)、[089X](https://stacks.math.columbia.edu/tag/089X)。
- **wild-ramification** 与 core/minimal-wild、core/wild-quotients、surfaces/ample-two 逐步核对所用局部参数和根的高度。补 $\mathbb F_p$ 线性独立、两塔取根的次数、不同理想指数与单点判别。高维乘积的根只取曲面因子。
- **wild-kernels** 解释给定子空间多项式如何同时固定切向中心、改变可提升平移。补共同源、交换子根基、核跳跃的线性方程及 Artin 基上系数检验。核的约化不推出平坦，Kodaira–Spencer 的结论也未转移至粗模空间。核对 [Nitsure 定理 6.6](https://arxiv.org/pdf/math/0504590)。


### 复曲面覆盖、图表形变和周期

- **diagram-lifts** 扩写穿孔邻域上有限 étale 不变性到 Hartogs 延拓、均匀化点反推局部平凡、局部平凡形变和光滑化参数的差别。平方根部分记录奇特征值在 Artin 基上仍为 $-1$ 的理由，以及相对收缩与平坦性的推论。核对 [0BQB](https://stacks.math.columbia.edu/tag/0BQB)、core/maclane、core/surface-category、surfaces/special 和 surfaces/fake-orders 的输入假设。
- **irregular** 逐个核算 $48=4\cdot8+8\cdot2$、Euler 特征的模四约束、外平方迹、拉格朗日正合列和八次覆盖的量词。直接核对用户提供的 FQ-automorphisms-Main.pdf 第 21–23 页式 (5.5)、第 5.4 节和命题 6.1 的证明。仅与 [Beauville](https://arxiv.org/pdf/1303.1910) 作比较，未推断属于其中的族。
- **local-periods** 将符号特征数、保持结点的线性化、轨道代表上 16 个方程、形式切片到光滑胚及群不动空间的论证串联。周期均在带标记的解析胚上。核对 [Catanese 定理 8](https://arxiv.org/pdf/1106.1368) 和 [Rito–Roulleau–Sarti 命题 11](https://arxiv.org/pdf/1609.02235)，不把数值相符误作 Schoen 曲面族归属的证明。


## 新增的带标记局部 Torelli 章

新稿为 `theory/general/torelli-relative.tex`，参考文献新增部分为 `theory/general/gt-bib.tex`，合计 7 节、19 小节。章节标号由合编入口决定。均为复数上带标记的解析形变与 Artin 形变问题，不使用粗模空间上的局部单射替代切空间结论。

- **gt:deformations** 对有共同源、各靶独立变化的星形图表，区分沿箭头的向量场与源周期核中仍能提升的方向。前者对公共源只能作一次坐标变换，后者的方程在曲线上由二次微分的迹核给出。单个箭头的切序列引用本稿 tor:kernel。
- **gt:curves、gt:quotient** 不固定分歧型，逐个计算正亏格靶和有理靶。源超椭圆且靶亏格 $h\ge1$ 时核维数为 $h-2+\deg R/2$，靶有理时为 $2d-4$。正亏格多靶的带标记周期局部商来自 Oort–Steenbrink 定理 3.1，核对 [Ricolfi 定理 2.4、引理 2.5](https://arxiv.org/pdf/1804.08481)、[Landesman 定理 4.3](https://arxiv.org/pdf/1911.02187) 和[命题 3.1](https://arxiv.org/pdf/1911.02084)。从符号商限制到可能非约化的闭形变胚，中心纤维的极大理想平方为零。局部二次坐标公式另假定该胚光滑。
- **gt:etale、gt:testing** 从同一个双曲曲线出发的有限 étale 映射，公共万有覆盖上的不变二次微分给出第一阶交。生成群不离散时用零点稳定子的导数排除非零切向。离散时取公共有限覆盖，由两个商曲线上的分歧点数计算周期秩。用双曲面积得到保留整个变形胚的对数上界，初等阿贝尔覆盖达到首项系数。用循环同源和双覆盖构造检验周期微分单射性必须保留任意多条箭头的例子。公共商对照 [Krishnamoorthy 引理 4.2](https://arxiv.org/pdf/1704.00335)，分歧抵消对照 [Bogomolov–Tschinkel 推论 2.5 的证明](https://arxiv.org/pdf/math/0202223)。后者在有限特征上讨论不同结论，本章在复数上独立证明所需构造。
- **gt:index** 任意维的有限 étale 图表，证明交域满维等价于甲板群的有限指标条件。有限指标 $D$ 下，至多 $\lfloor\log_2 D\rfloor+\dim E$ 条箭头能保留整套 Artin 形变群胚。关键是有限群平均逐阶修正关系，修正空间只取实际自同构合同滤过的像，无需假设一切向量场都可升阶。重复的阿贝尔曲面商检验了 $E$ 项。一般型时 $E=0$，对照 [Hacon–McKernan 定理 1.1](https://arxiv.org/pdf/math/0504327) 与 [Hacon–McKernan–Xu 定理 1.1](https://arxiv.org/pdf/1011.1464) 得 $D\le c_n\operatorname{vol}K_X$。利用陪集上多重典范坐标的乘积，在单一次数 $m_n D$ 的相交线性系内恢复公共函数域。额外张量观测不自动由通常上同调给出。
- **gt:products** 用 Künneth、Artin 提升唯一性和有限群商计算乘积及自由商的周期纤维环。八次覆盖的曲面和分支标记来自 [Bauer–Catanese 第 3.1 节及注 3.2](https://arxiv.org/pdf/math/0310150)，重新比较箭头与两个端点的周期核。在所有至少二维的维数上，两个端点各自都有所有权重一起看不见的形变，箭头则由源的权重一周期得到带标记局部嵌入。

### 合编与数学复核范围

- 对原有 37 个文件逐一比较原始副本，节、小节及交叉引用标签的顺序和内容均保留。加入新章后共 38 个实际引入文件，43 个节首问题和方法，158 个小节。复核每个小节起首的段落。
- 在个人临时目录用全稿副本重新生成两个版本的参考书目，分别以 Tectonic 编译完整研究稿与一般论版，检查未解析标签和文献、重复定义、字体缺失及版心溢出。两次编译均通过，未改总控和合编生成目录。
- 新命题仍需同行独立审查，尤其非约化带标记图表上的符号商、向量场存在时逐阶恢复遗漏作用、满维交域的有界次数检测。对数估计的首项尖锐性专指保留整个形变胚。单独保持周期核的最佳增长阶尚未给出。

