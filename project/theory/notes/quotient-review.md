# 连通商、周期检验与例外曲线收缩的独立复核

检查版本为 `core/torelli-quotients.tex` 第 1–636 行、`core/torelli-contractions.tex` 第 1–724 行，包括新增 `tor:missbound`。以下意见限于普通概形的带标记 Artin 形变，特殊纤维上的同构须为恒等。除明确指出的函数提升论证外，沿用复数域及原文的光滑性假设。

## 结论摘要

没有发现推翻这两章主命题的反例。建议把 `tor:curveiff` 的“any smooth family”改为 `gen:hodge` 实际使用的光滑复代数基底上的光滑射影族，并把 `tor:missbound` 的固定靶写成“任取一条亏格为 $g$ 的超椭圆曲线，在族中保持它不动”。原文的取等分类本身正确，预先固定一条非超椭圆靶时不可能取等。

最有价值的三个可选加强是以下结果。证明见下文。

1. 在概形范畴，连通商比较可直接通过函数边界证明。只需 $p_*\mathcal O_X=\mathcal O_Z$ 和 $\operatorname{Hom}(\Omega_Z^1,R^1p_*\mathcal O_X)=0$，不另求目标无穷小自同构消失。正规源的挠子还可写成两个解消直像之间的核。
2. 对固定曲线 $C$ 和余维 $c$，$b_c(C)=1$ 等价于 $\operatorname{gon}(C)\ge c+2$。在这一区间，若 $\mu_{\min}(F)\ge2g-1$，则 $\lambda_F$ 单射恰当且仅当例外纤维按概形结构约化。对非超椭圆曲面的等号 $-C^2=2g-1$，唯一可能漏检的是 $F=K_C(p)$，核维数一。若 $b_c(C)>1$，原文达到阈值的反例本身具有约化纤维。
3. `tor:missbound` 的核中每一类都能在有限映射的任意阶小扩张上实际实现。对非超椭圆中间曲线还可应用 Re 与 Mercat 的已有加强，给出严格量化的差额。

## 一、直像、商及有限中间层

### 1. `tor:r1` 与 `tor:r1torsion`

**对偶与截面。** 对 $a:U\to V$，两端光滑，取 $K=Ra_*\omega_{U/V}[r]$，$r=\dim U-\dim V$。光滑对偶复形的移位给 $R\mathcal Hom(K,\mathcal O_V)=Ra_*\mathcal O_U$，不要求 $a$ 平坦。Kollár 挠自由性用于 $R^ia_*\omega_U$，再由投影公式扭 $\omega_V^{-1}$。高于 $r$ 的直像在一般点消失，故整体消失。光滑多截面 $T$ 可取 $r$ 个一般很充足截面之交，$r=0$ 时取 $T=U$。$b:T\to V$ 的顶形式拉回 $\omega_V\to Rb_*\omega_T$ 对偶化给 $Rb_*\mathcal O_T\to\mathcal O_V$，在有限 étale 开上为通常迹。复合为一般次数乘恒等，因为 $\operatorname{Hom}_{D(V)}(\mathcal O_V,\mathcal O_V)=H^0(V,\mathcal O_V)$。取迹除次数所得分裂排除了 $\mathcal H^0 K$ 中的任何剩余项，其余复形位于次数 $\le-1$，对偶的一次上同调恰为 $\mathcal Hom(\mathcal H^{-1}K,\mathcal O_V)$。这里甚至得到自反性。

文献定位可补 [Kollár–Kovács《Higher direct images of dualizing sheaves III》推论 5 后一段](https://arxiv.org/pdf/2508.16507#page=2)。作者在那里明确将对偶层挠自由性追溯至 1986 年 I 的 2.1，并提及一次结构层直像的 $S_2$ 性质与 I 的 7.8。平坦或等维时他们有更强定理。不能由此把本稿对 $R^1$ 的论证照搬到任意 $R^j$，也不能把奇异靶上的挠子抹去。本文的直接证明可靠。1986 年论文的出版记录见 [Annals 原刊](https://annals.math.princeton.edu/1986/123-1/p02)。

**限制到曲线。** 真正需要的是各步切割方程对前一步每个直像层都是非零因子。选取时避开有限个伴随子簇的一般成员即可，包括零维伴随点。这样推下单个超平面序列后，每个次数都得到普通限制，完全不要求高阶直像在最终曲线上处处局部自由。建议删去第 116–118 行关于脱离若干挠除子即局部自由的旁句，避免让人以为完整交曲线可以避开那些除子。拉回的系统无基点，逐次 Bertini 保证光滑和预期维数。$U_B\to B$ 的纤维仍连通，切到曲面时只需一般纤维上 $H^1$ 拉回单射，源的挠自由性去掉在坏纤维上的核。曲线上的扭数问题可用饱和解决。若 $E\hookrightarrow G$ 且 $G^\vee$ nef，则饱和 $\bar E$ 的对偶为 $G^\vee$ 的商，嵌入 $E^\vee$ 且余核有限长。映入 $E^\vee$ 任一正秩商后仍生成满秩子层，其次数非负，故该商次数非负。这里确实适用 [Catanese–Dettweiler 定理 1](https://arxiv.org/pdf/1311.3232#page=2) 所述 Fujita 分解，允许坏纤维。

**奇异底与正规源。** 取公用解消 $c:X'\to X$，使得 $pc=ba$，$a:X'\to Z'$。一般函数域中 $\mathbb C(Z)$ 相对代数闭，故 $a_*\mathcal O_{X'}=\mathcal O_{Z'}$。第一条 Leray 边缘列在任意正规源上为单射，第二条的最右项挠自由，因为 $b$ 双有理，非零局部函数拉到 $Z'$ 仍为非零。更精确地有
\[
 \operatorname{tors}R^1p_*\mathcal O_X
 \ \simeq\
 \ker\!\left(R^1 b_*\mathcal O_{Z'}
             \longrightarrow p_*R^1 c_*\mathcal O_{X'}\right).
\]
箭头是先进入 $R^1(pc)_*\mathcal O_{X'}$，再走另一条 Leray 的边缘映射。该式由两条正合列取交直接得到。对于 $R^1c_*\mathcal O_{X'}=0$ 的源，尤其有理奇点的源，原文的光滑源结论逐字成立。对一般正规源，取 $X=Z$、$p=\mathrm{id}$、$Z$ 为本章末的单椭圆奇点曲面即可看到为什么不能直接写成整个 $R^1b_*\mathcal O_{Z'}$。

在光滑源情形，上面的分裂还给出非典范直和
\[
 R^1p_*\mathcal O_X\simeq R^1b_*\mathcal O_{Z'}
       \oplus b_* R^1a_*\mathcal O_{X'} .
\]
事实上把已分裂的 $Ra_*\mathcal O_{X'}=\mathcal O_{Z'}\oplus M$ 推给 $b$，其中 $M$ 只有正次数上同调，所以 $\mathcal H^1(Rb_*M)=b_* \mathcal H^1M$。这不需要完整的高阶分解定理。解消选择无关性可通过共同解消和光滑模型间双有理态射的高次结构层直像消失说明。一般曲线在 $Z_{\rm reg}$ 内且避开 $b$ 的非同构像，因为其余维至少二。

### 2. `tor:conn` 的适用条件及不用自同构假设的直接证明

[BHPS 记号 3.2](https://arxiv.org/pdf/1206.0438#page=8) 对普通 Artin 代数确实给带标记平坦形变群胚。[命题 3.10](https://arxiv.org/pdf/1206.0438#page=11) 要求本质有限表示的 Deligne–Mumford 栈、函数直像等式、$\operatorname{Ext}^0(\Omega_Z^1,R^1p_*\mathcal O_X)=0$。它在靶无无穷小自同构时给等价。此处全部满足，包括奇异靶。可补一句，从概形的幂零加厚得到的 Deligne–Mumford 栈没有新的惯性，且概形的代数空间幂零加厚仍为概形。或者直接使用以下概形证明，以便和下一章接轨。

设 $A\twoheadrightarrow B$ 的小核为 $I$，源 $X_A$ 给定，$p_B:X_B\to Z_B$ 已有。对结构层序列推前并用 `tor:descentA` 得到
\[
 0\to\mathcal O_Z\otimes I\longrightarrow p_*\mathcal O_{X_A}
   \longrightarrow \mathcal O_{Z_B}
   \xrightarrow{\partial} R^1p_*\mathcal O_X\otimes I .
\]
这里 $p_*$ 在加厚上只表示沿固定拓扑映射的推前。$\partial$ 是相对于中心约化的导子。事实上选局部提升 $\tilde u_i,\tilde v_i$，则积的差在 $I^2=0$ 下等于 $u_0(\tilde v_i-\tilde v_j)+v_0(\tilde u_i-\tilde u_j)$，其中 $u_0,v_0$ 是中心纤维上的函数并已拉回。来自 $B$ 的常数在 $A$ 中有提升，所以 $\partial$ 杀掉 $\mathfrak m_B\mathcal O_{Z_B}$。从而它对应
\[
     \Omega^1_{Z/k}\longrightarrow R^1p_*\mathcal O_X\otimes I .
\]
当此 Hom 群为零，函数直像箭头满。按 `tor:recovertarget` 的逐仿射证明即可恢复平坦靶和映射。该证明只用函数直像等式、真性、上述满性和小核，未用双有理性。已有提升按 `tor:descentA` 唯一到唯一同构。源的带标记同构也经同一引理唯一下降到靶，给完全忠实。故这里甚至无须靶无无穷小自同构。函数导子论证本身对任意域上的局部 Artin $k$-代数成立。前面的几何消失条件仍按原文限于特征零。

该证明也说明，当 $\operatorname{Hom}$ 不消失，单步的必要充分条件是这个具体导子为零，不能把整个 Hom 空间中的每一类都未经证明地当成实际障碍。

[Peternell 定义 3.1 与定理 4.11](https://arxiv.org/pdf/1106.4241#page=8) 中的泛丰沛对全部极化成立。光滑一般型靶的应用正确，不能把同一定理直接套到末节的单椭圆奇点目标。另见 [Patakfalvi 定理 1.1–1.2](https://arxiv.org/pdf/1208.1787#page=1)。该文 1.1(1) 已含对普通 Artin 形变的结论，1.1(2) 和 1.2 才涉及稳定条件与模空间。建议比较时明确区分。


### 3. `tor:descentA`、`tor:steindeformthm`、`tor:poset` 与 `tor:steinmu`

- 小扩张推前的核由左正合性给出。商层的局部截面通过靶函数提升，故此处是层满，不是全局截面必满。固定拓扑映射和函数层的伴随确实给唯一的局部环同态。有限层 $h_A$ 真且准有限，由真性和准有限性即有限。所得相对纤维积必须是带同构的二纤维积，原文已经这样表述。相同计算给所有指定箭头与路径相等条件，无新的选择。
- 椭圆反例成立。取投影 $E\times F\to E$，源的切方向 $H^0(T_E)\otimes H^1(\mathcal O_F)$ 还原到 $H^1(p^*T_E)$ 中同一 Künneth 块，与来自 $H^1(T_E)$ 的像相交为零。它同时说明上述导子消失不应被删去。
- 对光滑有限 $h:Z\to Y$，一般完全交曲线 $B$ 的全逆像是拉回无基点丰沛系统的光滑完全交，连通性来自丰沛完全交。$dh$ 在一般点同构，在曲线上给 $h^*\Omega_Y^1\hookrightarrow\Omega_Z^1$ 的有限长余核。任一正秩商上取前者的像并比较次数，得到后者丰沛。若担心从子线性系统推广到完整系统的量词，先固定每个充分大的次数，在光滑完全交开集的通用曲线上应用相对丰沛的开性。$V=h^*\Omega_Y^1$ 的 Hom 消失按前项证明。Leray 的 $E_2^{0,1}=0$ 恰使一次同构、二次单射。对 $\mu_{h,J}$ 的比较使用 $p$ 的真拉回在普通上同调上单射，切取多截面后推拉为正常数乘恒等，可逐个 Hodge 分量应用。无需假定多截面在坏纤维上有限。
- 在指定的 $X_A,Y_A$ 之间提升已给的 $f_B$ 时，先沿 $X_A$ 提升 $p_B$，才有 $o_f=p^*o_h$。若 $Z_A$ 另有指定，链式法则还包括 $dh_*o_p$。原文第 362–368 行已保留该限定。第 319 行前的 $h$ 建议写成“smooth endpoints and $h$ finite surjective”，防止把端点光滑误读成 $h$ 光滑。

## 二、曲线障碍与取等

### 4. `tor:fullkernel`、`tor:curveiff` 和 `tor:g2miss`

经典序列的对偶是 $0\to T_C\to V^\vee\otimes\mathcal O_C\to Q_C\to0$。$H^0(X,f^*T_C)=0$ 可先由 Stein 分解化为负次数。由连接态射自然性，从 $H^0(Z,h^*Q_C)/V^\vee$ 得到的所有一次核类确实是 $Z$ 上的类拉回。二次检验在 $Z$ 上的目标是零，故完整核相同。事实上 `tor:steinmu` 给所有 $D_f^1$ 都来自 $Z$，所以二次检验在整个 $D_f^1$ 上为零。Serre 对偶的乘积使用 $h^*K_C$ 中的截面，不引入额外分歧因子。迹分裂的 $V^\vee$ 完全在 $\mathcal O_C$ 块，故核维数分拆无遗漏。

当 $C$ 超椭圆，$Q_C=A^{\oplus(g-1)}$，连通情形核维数是 $g-2$。亏格二取非平凡二扭元 $\eta$，$h^0(K_C\eta)=1$，étale 双覆盖确实给一维漏检方向。无穷小单射时援引 `gen:hodge` 的目标与源应为光滑复代数基底上的光滑射影族。该定理给相对维数零的光滑态射芽，因此在残余域相同的中心点为芽同构。建议在第 436–438 行照此限定，避免读者把一般奇异基底或任意光滑非真族一并理解进去。

### 5. `tor:cliff` 的自足证明

无零因子的双线性配对给 $\dim\operatorname{im}\ge h^0+h^1-1$，代入 Riemann–Roch 后，右边与 $2r$ 的差恰为 $(1-r)(G+1)<0$。另一分支中，$\ker(E\to K)$ 为饱和子丛，因像是曲线上的线丛。其非负 HN 部分 $P$ 非零且秩小于 $r$。在 $E/P$ 的短列中，核的 HN 斜率严格负，商是 $K$ 的子层，故 $\mu_{\max}(E/P)\le2G-2$。又由 $E$ 半稳定得 $\mu_{\min}(E/P)\ge\mu(E)$，无需把这个商误认为半稳定。递归在两个较小秩上合法。

等号时非超椭圆曲线的各个较小秩因子只能有端点斜率，分别使 $P$ 平凡、$E/P$ 为 $K$ 的直和。全部截面能提升迫使扩张矩阵各元素在 $H^1(K^{-1})$ 中消灭所有典范乘积。Max Noether 排除非分裂扩张，分裂又违反半稳定。证明通过。Xiao 论文的页码与 [Lange 等《Stable bundles of rank 2 with 4 sections》引言](https://arxiv.org/pdf/1006.1258#page=1) 所列 477 页相符。本节的证明不依赖外部等号分类。

### 6. `tor:missbound`

有限曲线态射拉回半稳定的正规闭包证明成立。关键在于先取泛纤维的 Galois 下降，再用带局部自由商的饱和子丛恢复整条曲线。无需错误地把带分歧纤维的任意等变丛直接下降。$2d=2G-2$ 当且仅当 $g=2$ 且 $h$ 无分歧。$Z$ 超椭圆时移动双除子推到 $C$ 仍线性等价且非常值，次数二铅笔的唯一性给两个底线间的态射，次数比较为 $d$。故 $h^*A_C=A_Z^d$，$d\le G-1$ 给 $h^0=d+1$。两个取等分支允许重叠。$d=1$、$g=2$ 也均符合。

达到上界的纤维积中，底线次数 $d$ 的映射可用 $z\mapsto z^d$ 后置换两个临界值，避开给定分支集。双覆盖的分支数为 $d(2g+2)>0$，从而光滑连通、亏格 $d(g+1)-1$。$dh$ 为线丛间一般同构，余核有限长，所以 $H^1(T_Z)\to H^1(h^*T_C)$ 满射。曲线的带标记局部完备形变可取光滑带 level 结构的代数基，或取高次嵌入的 Hilbert 局部族。与任意固定高维一般型因子取积后，原有切方向和所有漏检方向均保留。建议把第 572–573 行明确为“for any chosen hyperelliptic target of genus $g$, kept fixed as the source varies”。若固定的是非超椭圆曲线，原定理的两个等号分支都不成立。另应保留“切空间缺口的上界”与“整个候选障碍空间的取等分类”之别，给定任意小族的 Kodaira–Spencer 像未必达到候选空间。

**任意阶的具体实现。** 对有限映射或上述积族，每个 $\theta\in\ker\mu_f$ 选源的方向 $v$，使 $o_f(v)=\theta$。$v$ 是 Hodge 切向量。对每个 $N\ge1$ 取
\[
 k[t]/(t^{N+1})\longrightarrow k[t]/(t^N)
\]
及由双数参数 $\epsilon\mapsto t^N$ 得到的源形变。全部周期方程为零，因为 $v$ 在其线性项的核内，二次项在 $t^{N+1}$ 模下消失。低一阶有常值映射，最终障碍是 $\theta\otimes t^N$，可由局部提升差直接代入。$H^0(f^*T_C)=0$ 保证不能改用另一个低阶提升抵消它。这给出每一阶的最坏情形，所用参数是分歧重参数，不能推出有一条兼容到无限阶的非平凡弧。更一般地，给定任何已有一次可提升的低阶映射及其一个成功延拓，在光滑源参数基上把最高阶源提升平移 $v\otimes I$。Hodge 方程的变化仅看中心微分，映射的障碍变化正是 $o_f(v)\otimes I$。这也能沿已有的非恒定映射族实现漏检方向。

**严格缺口的现成加强。** 若 $Z$ 非超椭圆且不是属二靶的 étale 情形，$2\le 2d\le2G-4$。对 $E=h^*Q_C$ 的每个稳定 Jordan–Hölder 因子 $E_i$，若有截面，则相干系统 $(E_i,H^0(E_i))$ 在充分小的正 $\alpha$ 下稳定。这是因为真低秩子丛与稳定斜率至少有 $1/\operatorname{rk}(E_i)^2$ 的差，截面比率有统一上界。由 [Lange–Newstead 推论 3.3(a)](https://arxiv.org/pdf/0707.4046#page=7) 的 Re 界相加，得
\[
 \dim\ker\mu_f\le
 \left\lfloor\frac{(2d+1)(g-1)}2\right\rfloor-g
 = d(g-1)-1-\left\lceil\frac{g-1}2\right\rceil .
\]
若 $g\ge3,d\ge2$ 且 $\operatorname{Cliff}(Z)\ge2$，则 $G\ge2d+1\ge5$，从而 $2+2/(G-4)\le2d\le2G-4-2/(G-4)$。同页推论 3.4(a) 的 Mercat **已证区间**进而给 $\dim\ker\mu_f\le d(g-1)-g$。这里未用对所有斜率和所有曲线都成立的高秩 Clifford 猜想。这两条只作更强上界，不声称在这些附加条件下都可取等。


## 三、收缩的单步检验与斜率

### 7. `tor:contractstep` 的局部证明

设 $C$ 的理想为 $\mathcal I$。$\mathcal I$ 和 $\mathfrak m_y\mathcal O_X$ 两列幂在点的原像附近共尾，形式函数定理对 $\mathcal I^a$ 使用 $\mathcal I^{a+j}$ 过滤即可，$a\ge1$。$R^1\pi_*\mathcal I^a=0$，故每个 $s\in H^0(\operatorname{Sym}^a F)$ 都是某个靶函数沿 $C$ 的 $a$ 次首项，所有较低法向项都为零。这同时给原文的 $a=1$ 和下面的 $a=2$。参见 [Stacks 02OC](https://stacks.math.columbia.edu/tag/02OC)。$g\ge1$ 时 $H^1(F)=0$ 已经蕴含 $H^0(F^\vee)=0$，因为非零 $F\to\mathcal O_C$ 与非零 $\mathcal O_C\to K_C$ 复合违反 Serre 对偶。$g\ge2$ 时还只须检验 $H^1(F)=H^1(\operatorname{Sym}^2 F)=0$。每个商丛一次上同调为零，故最小斜率至少 $g-1$。特征零下 $j\ge3$ 的对称幂最小斜率大于 $2g-2$。

恢复目标的仿射局部化、核层与平坦性论证都通过。更精确的引用是 [Stacks 37.10 引理 1、3、5](https://stacks.math.columbia.edu/tag/063X)。先取得平方零理想的乘法同构，再推出平坦性和有限表示，最后由真性在这些提高下保持而得真性。没有自动给出提升的极化。嵌入曲线的局部理想提升存在，差值为 $F\to I\otimes\mathcal O_C$。对靶函数先减去其在 $C_B$ 上的常数，限制差的 Čech 类就是与其中心一次系数收缩。$R^1$ 限制的同构保证没有遗漏高阶项。注意不满足单射条件时，原单步论证须已有 $C_B$，不能在某次失败后继续无条件迭代。

### 8. `tor:qslopes`、`tor:conormalslope` 与边界

固定秩 $s$ 的生成商 $P$ 取 $s+1$ 个一般生成截面后，行列式约束成立。达到 $d_s$ 的线束 $L$ 全局生成且 $h^0(L)=s+1$，否则减一点与最小性矛盾。由 $d_s\le g-1+s$ 得 $K_C(-L)$ 有非零截面。所构造的核丛单射在每个纤维上仍为单射，故对偶后确得向量丛商。Clifford 等号和 $s=0$ 的处理正确。

还可把最小斜率的边界分成两类。将 $\gamma$ 记为曲线的 gonality。$d_{g-1-j}\le2g-3-j$ 经 Riemann–Roch 恰好等价于存在次数 $j+1$ 并至少有两个截面的线束。故 $b_c(C)=1\iff\gamma\ge c+2$。若 $b_c>1$，原文取等构造的最小斜率大于 $2g-1$，于是 $F$ 全局生成，纤维自动约化。若 $b_c=1$ 且 $\mu_{\min}(F)\ge2g-1$，则
\[
 \lambda_F\ \text{单射}\iff F\ \text{全局生成}
       \iff \mathfrak m_y\mathcal O_X=\mathcal I
       \text{ 在 } C\text{ 附近成立}.
\]
第二个等价用一次法向系数的满射与 Nakayama 引理。第一个等价的反方向可由 $H^1(F(-x))\ne0$ 得 $F\to K_C(x)$，再由非超椭圆性知 $K_C(-x)$ 生成，故 $\mathcal O_C(x)\subset Q_C$。正方向的关键是任一非零映射 $F\otimes K_C^{-1}\to Q_C$ 的像为斜率一的饱和子丛 $E$，而 $E$ 必有一条到某 $\mathcal O_C(x)$ 的非零映射。具体证明见新增正文。秩一时 $F=K_C(x)$ 是非超椭圆边界的唯一漏检型，且 $\dim\ker\lambda_F=1$，因为 $h^0(Q_C)=g$ 并且 $Q_C$ 全局生成。

### 9. `tor:rulednormal` 的实现与二阶区别

射影丛采用商约定，负截面法丛确为 $F^\vee$。水平曲线上的零次数商必须杀掉拉回的丰沛因子。高幂半丰沛和 Stein 分解给光滑截面之外的同构。以 $\epsilon e$ 改变扩张类时，若提升截面为摊平的嵌入子概形，它到原曲线的投影为同构。相应线商在平凡子丛上的复合模极大理想可逆，故整条线商分裂扩张。局部理想之差就是所求法向类。

双覆盖的分支在 $u=0$ 由很充足性和 Bertini 光滑，在其余分支点取非零 $F$ 坐标归一化，沿 $u$ 求导非零。覆盖连通。$K_W=H^{-c-1}a^*(K_C\otimes\det F)$，故 $K_X$ 的指数和符号都正确。提升 $t$ 的差落在 $\epsilon u\operatorname{Sym}^{2m-1}F$，一次上同调消失足以修正。每个中心附近 étale，法向障碍都是同一个 $e$。该构造仅给一阶反例。不能据此推出一条收缩的实际形变弧会丢失例外曲线。

事实上对 $F$ 全局生成或 $\mu_{\min}(F)\ge2g-1$ 的情形，可以证明若收缩提升到 $k[t]/(t^{2r+1})$，则嵌入曲线提升到 $k[t]/(t^{r+1})$。证明取 $C_{r-1}$ 在前者源中的理想 $J$。$E=(J/J^2)|_C$ 是 $F$ 由 $\mathcal O_C t^r$ 的扩张，二阶符号 $J^2/(J^3+tJ^2)=\operatorname{Sym}^2 E$。一、二阶靶函数的提升给 $H^0(E)\to H^0(F)$ 与 $H^0(\operatorname{Sym}^2 E)\to H^0(\operatorname{Sym}^2 F)$ 都满。由对偶，对每个 $\omega\in H^0(K_C)$ 有唯一的 $E\to K_C$ 延拓 $\phi_\omega$，并可再延拓为对称配对。于是 $s\in H^0(E)$ 所诱导的 $M_s(\omega)=\phi_\omega(s)$ 彼此交换。共同特征向量迫使扩张分裂。一般生成时直接用生成性，最小斜率版本由任一线商至少获得 $g$ 维截面像得出。全部步骤在本次获准的正文中展开。这是形式弧上的结论，非全部 Artin 点上的等价。

## 四、全局标记与五次曲面

### 10. `tor:contractglobal` 与 `tor:contracthodge`

光滑复曲面中的光滑曲线有管状邻域，故商空间约化上同调可用对的相对上同调。只断言 $\pi^*H^2(Y)$ 的像为 $[C]^\perp$ 正确。$\pi^*$ 本身可能有核。负曲线由数值射线唯一，两收缩之间沿拓扑商映射与结构层直像双向下降给唯一相容同构。

小扩张上因子线丛的障碍是嵌入障碍的边界，可由三重重叠的单位乘积检验。相对 Hodge 条件要求 $[C]$ 在 $H^2(\mathcal O)$ 中为零，指数序列在带幂零群上仍可用，$H^1(\mathcal O)$ 的基变换保证可调成指定的既有线丛。若采用代数形变，补一句在真复 Artin 纤维上由 GAGA 识别解析与代数线丛及其限制。半正则映射的单射给嵌入曲线完全提升，再由 $\lambda_F$ 单射给收缩完全提升。原论证证明的是完整形式理想，不能只看约化零点。

### 11. `tor:quintic` 与 `tor:quinticample`

两个公式定义 $z$ 的方式应在 $C$ 上明说。$g_2$ 可逆处 $\ell$ 是 $C$ 的局部方程，故 $z$ 乘局部方程给非零的 $g_2$。$f_4$ 可逆处改用 $c_3$。因此确有简单极点，且所得截面在 $C$ 无零。顶点外两式给原曲面去掉 $C$ 的概形同构，顶点处消去线性变量后剩余方程初始项为非零的光滑平面三次切锥。曲面是余维二完全交，无嵌入分量，顶点外既约且光滑。由 $R_1+S_2$ 得正规。数值还可交叉检验 $(H+C)^2=5+6-3=8=2\cdot4$ 与 $K_Y=\mathcal O_Y(1)$。

法向列得阶一障碍满射。平面三次曲线的参数维数 $12$，在五次式里施加 $15$ 个独立条件，因为其理想有 $(1,3)$ 完全交解消。相应关联簇真正在局部是射影丛的开子集。投影在给定点的切核为零，在复解析芽上为嵌入。建议把“immersion near the given pair”改为“an embedding of analytic germs”，避免将解析局部结论误作 Zariski 开集上的浸入。三个周期方程有独立微分，关联芽与这个光滑完全交同维，故所有额外方程都已在其理想里。

余切商束的度数证明通过。$B\cdot C>0$ 给相对丰沛，可用逐纤维判据，因为丰沛只依赖约化纤维。$C^2=-3$ 使 $C$ 在整格中本原。曲面单连通排除 $H^2$ 的挠，也排除 $\operatorname{Pic}^0$，故数值平凡在此确实蕴含平凡。向量场在正规靶延拓用 $\mathcal Hom(\Omega^1_Y,\mathcal O_Y)$ 自反，再用 [Hacon–McKernan–Xu 定理 1.1](https://arxiv.org/pdf/1011.1464#page=2) 对光滑双有理模型的有界性。最终限制应引用 Huybrechts–Lehn **定理 7.1.1（Flenner）**而非要求光滑的定理 7.2.1。[原书第 7 章](https://www.cambridge.org/core/books/abs/geometry-of-moduli-spaces-of-sheaves/restriction-of-sheaves-to-curves/243F6F3358E86E76B3C5EA75AB058EB1) 中前者允许正规射影簇、特征零、很充足极化。在这里 $\deg Y=8$，各 HN 因子秩至多二，充分不等式是 $(a+1)/2>8$，所以一般 $|a\mathcal O_Y(1)|$ 上 $a\ge16$ 即可。
