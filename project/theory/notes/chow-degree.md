# 一个普适图同余的最小次数

本文补充 `ch:universal`、`ch:posalter`、`ch:mindeg`。$X$ 是代数闭域上 $n$ 维光滑射影连通簇，$x_0$ 是指定点，$a:T\to X$ 是光滑射影连通改造。记
\[
 \delta_X(m)=\min\{\deg a:\ [\Gamma_a]-[T\times\{x_0\}]
                      \in m\mathrm{CH}^{n}(T\times X)\}.
\]
因 $\mathrm{CH}_0(X)^0$ 可除，常值点的选择无关紧要。下界适用于每个允许的改造次数，并非宣称最小值总整除所有次数。

## 1. 每个特征下的 Albanese 下界

将 Albanese 映射 $\alpha:X\to A$ 基点化，令 $B=\alpha(X)$，$q=\dim A$，$r=\dim B$。分别写 $D_X(m),D_B(m)$ 为
\[
        (X\times_{A,[m]}A)_{\mathrm{red}}\to X,\qquad
        (B\times_{A,[m]}A)_{\mathrm{red}}\to B
\]
的总次数。以下证明这两簇不可约。令 $\gamma$ 为所有整数 $d_{L_1,\ldots,L_{n-r}}$ 的正最大公约数，其中
\[
  \alpha_*\big(c_1(L_1)\cdots c_1(L_{n-r})\cap[X]\big)
               = d_{L_1,\ldots,L_{n-r}}[B]
                  \quad\text{于 }\mathrm{CH}_r(B).
\]
取足够充足的 $L_i$ 给出正值。若 $r=n$，取空乘积，$\gamma$ 是 $X\to B$ 的泛次数。若 $r=0$，则为 $X$ 上顶维除子混合交数之最大公约数。

**一般整除式。** 对每个满足图同余的 $a$，
\[
 D_X(m)\mid\deg a,\qquad
                  D_B(m)\,m^{n-r}\mid\gamma\deg a.
\]
特征零或 $m$ 与特征互素时 $D_X=D_B=m^{2q}$，因此
\[
  m^{2q}\frac{m^{n-r}}{\gcd(m^{n-r},\gamma)}\mid\deg a,\qquad
  \deg a\ge\gamma^{-1}m^{2q+n-r}.
\]

**证明。** 令 $\widehat A$ 为对偶阿贝尔簇，$\mathcal P$ 是 $A\times\widehat A$ 上归一化 Poincaré 丛。以 $Y=\widehat A$，$z=(\alpha\times1)^*\mathcal P$ 代入 `ch:universal` 的对应计算。得 $(\alpha a\times1)^*\mathcal P$ 在 $\operatorname{Pic}(T\times\widehat A)$ 中可被 $m$ 整除。取除得的线丛，其限制在各 $\widehat A$ 上代数平凡，因为 Néron–Severi 群 $\operatorname{NS}(\widehat A)$ 无扭（嵌入 $\operatorname{Hom}(\widehat A,A)$）。故它给出 $b:T\to\operatorname{Pic}^0(\widehat A)=A$，且 $[m]b=\alpha a$。这一证明完全在光滑簇的 Chow 群中进行，避免在非完美函数域上引入零循环的迹。

完全逆像的不可约性见下段。给定不可约性，$T$ 支配约化逆像并经其正规化，故 $D_X(m)\mid\deg a$。在 $B_m=(B\times_{A,[m]}A)_{\mathrm{red}}$ 上，记 $b:T\to B_m$ 为提升、$v:B_m\to B$ 为有限映射。由图同余，$a^*L_i$ 在 $\operatorname{Pic}(T)$ 中均为 $m$ 倍。把这些类的乘积先沿 $b$ 再沿 $v$ 推前，所得为 $m^{n-r}D_B(m)$ 的倍数乘 $[B]$。改沿 $\alpha a$ 推前得 $\deg(a)d_{L_1,\ldots,L_{n-r}}[B]$。取最大公约数即证，无须假定 $B$ 光滑，也不要求 $\alpha$ 可分。

## 2. 正特征的不可分次数

设 $p>0$，$m=p^a u$ 且 $p\nmid u$。$q>0$ 时记 $f$ 为 $A$ 的 $p$-秩，$h_a$ 为 $A[p^a]^0$ 的 Frobenius 高度，与 `ch:mindeg` 约定相同。则
\[
 D_X=u^{2q}p^{af+e_X},\qquad D_B=u^{2q}p^{af+e_B},\qquad
 h_a\le e_X\le e_B\le\min(rh_a,(2q-f)a).
\]
本节 $a$ 仅表示模数的指数。$p^{e_X},p^{e_B}$ 正好是相应的不可分次数，两者的纯不可分部分的高度均为 $h_a$。特别地：

- $q>0,\ p\mid m$ 时，普适图同余绝不可能由可分改造实现。
- $r=1$ 时 $e_X=e_B=h_a$，与曲线计算吻合。
- $q=0$ 时约定两次覆盖均为恒等。$p=0$ 或 $p\nmid m$ 时直接取纯可分部分即可。

**证明。** 将 $[m]$ 先除连通核，再取有限 étale 同源 $e:A_e\to A$。$X\times_A A_e$ 是连通的，否则基点处的单值群落在真子群内。除去该子群会给出 $\alpha$ 到一个非平凡 étale 同源的提升，变成基点提升后由 Albanese 泛性质得到该同源的截面。这与同源次数大于一矛盾。再拉回有限普遍同胚，约化后仍然不可约。因 $X\to B$ 满射，$B_m$ 是该不可约逆像的像，也不可约。

同时考虑另一顺序，先除约化核，得到纯不可分同源 $w:A_i=A/A[m]_{\rm red}\to A$。两种中间同源之纤维积为原 $A$，因为两种核互补，整个 $[m]$ 核为其直积。对 $X$ 或 $B$ 拉回 $w$ 的约化泛点给出纯不可分域扩张，该扩张与 étale 层线性无交。$e_X,e_B$ 分别为这两次纯不可分扩张的次数的以 $p$ 为底的对数。$X$ 的扩张是 $B$ 的扩张与 $k(X)$ 的合成，故 $e_X\le e_B$。

对 $X$ 的纯不可分扩张，高度是使 $\alpha F_X^j:X^{(-j)}\to A$ 通过 $w$ 提升的最小 $j$，直接查看泛点并用正规性即可。Albanese 泛性质将此化为 $F_A^j:A^{(-j)}\to A$ 是否经 $w$ 提升。`ch:mindeg` 中的证明逐字适用，最小 $j$ 恰为 $h_a$。$B$ 的扩张高度不小于 $X$ 的，且 $F_A^{h_a}$ 已有提升，故其高度也是 $h_a$。高度不超过纯不可分次数的对数，故 $h_a\le e_X$。另一方面 $B$ 的扩张包含于 $k(B)^{1/p^{h_a}}$，给出 $e_B\le r h_a$。纯不可分同源本身的次数给出另一个上界。


## 3. 复数域上统一多项式上界

取 $n\ge1$。当 $n\ge2$ 时，在 $X_{\mathbb C(X)}$ 上固定一条经过 $\eta,x_0$ 的光滑几何整射影曲线，记亏格为 $h$。它可由充分高次很充足系统过这两个不同有理点作一般完全交获得。基域无限，先在代数闭包上借 Bertini 和按一阶喷射取横截，再由参数条件为非空开取得基域点。曲线只须选一次。$n=1$ 取 $h=g(X)$。

仅依赖 $n$ 取一个正整数 $C_n$。可取矩阵 $A_{ji}=j^{i-1}$，$1\le i,j\le n$，所有正阶方子式绝对值的最小公倍数。任意方子式非零，因为有 $s$ 个单项式的非零实多项式不可能有 $s$ 个不同的正根（除去最低幂后对导数用 Rolle 定理归纳）。记 $c_n(m)$ 为 $C_n$ 中仅保留整除 $m$ 的素数所得的最大因子。则
\[
     \delta_X(m)\le c_n(m)^n m^{2h+n}\le C_n^n m^{2h+n}.
\]
这个估计对每个 $m$ 都成立。$m$ 与 $C_n$ 互素时常数因子为一。$n=1$ 时应优先使用已有的曲线精确公式。

**第一步。** 在上述固定曲线的 Jacobian 上取 $\eta-x_0$ 的一个 $m$ 分点，需要的扩域次数至多 $m^{2h}$。曲线有有理基点，故这个分点真对应一个线丛，得到 $X$ 的泛点差的零循环除法。取扩域下的正规化并解消、铺开有理等价、解消边界，均不增加函数域次数。至此如同 `ch:universal`，需要消去的误差支撑在一组 SNC 除子上。这组除子的数目和几何可随 $m$ 改变。

**第二步。** 把 SNC 支撑分组。按交叉分支数从大到小，依次爆破相交的最大重数层、次大重数层的严格变换，直到二重层，使用所有非空交的光滑不可约分支作为中心。同等重数的严格变换在此前步骤后已互不相交。最终的约化边界仍是 SNC，且分成 $D_1,\dots,D_n$，每个 $D_i$ 光滑但可不连通，组号由原中心余维决定，原有素除子记作第一组。验证可在局部坐标超平面排列上做。一次沿坐标交的爆破给对应面作星形细分，按面维数从大到小操作后，整套细分是重心细分。相邻的边界分支因而对应一条严格嵌套的原坐标交链，其余维各不相同。也可直接检查局部，若原交叉数为 $t$，先爆破所有 $t$ 个坐标的公共零点，一个标准图中保留新例外坐标和余下 $t-1$ 个除子坐标。所有较小的严格交在此图中正是后 $t-1$ 个坐标的各交，按归纳处理。拉回原来的支持误差仍只支撑在这个约化边界上。

**第三步。** 设 $M=c_n(m)m$。对每个 $j$，选择有理函数 $u_j$ 使
\[
   \operatorname{div}(u_j)=\sum_i A_{ji}D_i+P_j-Q_j ,
\]
其中 $P_j$ 为充分高次很充足系统中的一般元，$Q_j$ 为一般的线性等价于 $P_j+\sum_i A_{ji}D_i$ 的有效除子，这一系统也可取很充足。所有 $P_j,Q_j$ 同边界一起处于普通交叉位置。添入这 $n$ 个函数的 $M$ 次根，并正规化、解消，次数至多 $M^n$。

取任一新模型上的素赋值 $v$，若其中心落在 $s$ 个 $D_i$ 上，则至多 $n-s$ 对辅助除子有成员含中心。选出 $s$ 个两辅助项均不含中心的行。对相应 $s\times s$ 子矩阵 $A'$，有
\[
       A'\big(v(D_i)\big)_{i\ \mathrm{active}}\in M\mathbb Z^s.
\]
这里计的是新模型上的实际赋值，包含解消例外素因子，$v(D_i)$ 表示局部方程的赋值。乘伴随矩阵后，由 $v_\ell(\det A')\le v_\ell(c_n(m))$ 对每个 $\ell\mid m$ 成立，推出每个 $v(D_i)$ 都被 $m$ 整除。同一组内各素除子互不相交，故每个旧素除子分别得到所需的倍数。按 `ch:support` 的精细交计算，全部误差被 $m$ 整除，证明完毕。

## 4. 零循环简单时的精确增长

设 $[\eta]-[x_0]$ 在 $\mathrm{CH}_0(X_{\mathbb C(X)})$ 中被某个固定 $N>0$ 杀掉。这等价于存在带系数 $N$ 的对角分解，常值端固定为 $x_0$。例如若 $X$ 光滑射影有理链连通，则在 $\overline{\mathbb C(X)}$ 上 $\eta$ 可与 $x_0$ 用有理曲线链连接，等式下降到一个固定有限扩域，再用范数得到 $N$。

此时 $q=0$，因为在几何泛点上 Albanese 映射被 $[N]$ 消去。到 $\overline{\mathbb C(X)}$ 后由 Roitman 零循环扭定理，泛点差已为零，故在某个固定次数 $b$ 的有限扩域上为零。第一步可固定该扩域。因此
\[
     \frac{m^n}{\gcd(m^n,\gamma)}
        \ \mid\ \delta_X(m),\qquad
     \delta_X(m)\le b c_n(m)^n m^n.
\]
当 $m$ 与 $N\gamma C_n$ 互素，不用任何泛点扩域，直接由 Bézout 得 $[\eta]-[x_0]$ 是 $m$ 倍。上界为 $m^n$，而下界整除式强制相等。故**每个此类 $X$ 都有 $\delta_X(m)=\Theta_X(m^n)$，并且除有限素数外的所有模数完全精确。** 若对角分解本身是整的（$N=1$），泛点上已有零等式，不需要任何零循环扭定理。


## 5. 任意特征的分裂射影丛塔

从正亏格曲线乘积 $B_0=\prod C_i$ 开始，允许空积。逐次取
\[
        B_j=\mathbb P_{B_{j-1}}\Big(\bigoplus_{\ell=0}^{s_j}
              L_{j\ell}\Big),\qquad s_j\ge1.
\]
令 $X=B_t$、$s=\sum s_j$。则对每个 $m$，
\[
                 \delta_X(m)=m^s\prod_i d_i(m),
\]
其中 $d_i$ 为 `ch:mindeg` 的次数（特征零取 $m^{2g_i}$）。右侧整除每个允许次数，并由有限映射达到。

**下界。** 每层的 Albanese 不变，因为阿贝尔簇不含有理曲线且每层射影丛有截面。$B_0$ 由各 Abel 嵌入之积识别为 Albanese 像。$D_B(m)$ 是各曲线次数的积，$\gamma=1$ 由各相对超平面类的适当次幂依次推前得到。适用第 1 节。

**上界。** 对 $B_0$ 采用 `ch:proddeg` 的曲线乘积映射。假设已得 $a:B'\to B_{j-1}$ 的图同余。于是 $a^*L_{j\ell}\simeq M_\ell^{\otimes m}$。采用参数化直线的约定，在 $\mathbb P_{B'}(\bigoplus M_\ell)$ 上作齐次坐标逐项 $m$ 次幂映射到 $\mathbb P_{B'}(\bigoplus a^*L_{j\ell})$，再投射到 $B_j$。这是次数 $m^{s_j}\deg a$ 的有限映射，目标相对超平面类拉回为源相对超平面类的 $m$ 倍，包含 $p\mid m$ 的情形。对任意光滑射影 $Y$，按射影丛公式将 $\mathrm{CH}^*(B_j\times Y)$ 展成相对超平面类的多项式。正次项拉回后都是 $m$ 倍，常数项依归纳假设同余于旧基点的取值，正等于原类在新基点的取值。取 $Y=B_j$ 和对角类即得图同余。

## 6. 阿贝尔簇本身及经 Albanese 分裂的对角

以下只讨论复数域，理由是在变量改造的纤维积上要用次数一的解消。设 $A$ 为 $q$ 维阿贝尔簇，$q>0$。对 $j\ge1$ 写
\[
   U_j=\sum_{l=0}^j(-1)^{j-l}\binom jl[\Gamma_{[l]}]
      \in\mathrm{CH}^q(A\times A).
\]
存在一个正整数 $e$ 使 $eU_j=0$ 对一切 $j>2q$ 成立。这里有两种证明思路，以下给出所需的一种，不用假设整系数 Chow–Künneth 分解。

取 $A\times\widehat A$ 上 Poincaré 丛的一阶类 $c$。在有理系数下，$p_*\exp(c)$ 是非零常数倍的原点类，其中 $p$ 是到 $A$ 的投影。这是 Fourier 反演的基本计算。直接地，非平凡的代数平凡线丛无上同调，故 $Rp_*\mathcal P$ 支撑于零点。由 Grothendieck–Riemann–Roch 和切丛平凡性得到支持结论。其次数为 $\int c^{2q}/(2q)!$，由 Poincaré 类给出第一整同调的幺模配对而非零。在 $A\times A\times\widehat A$ 上有
\[
       p_{12*}\exp(lc_{13}-c_{23})
                   =c_0[\Gamma_{[l]}],\qquad c_0\in\mathbb Q^\times ,
\]
这是沿 $(x,y)\mapsto lx-y$ 作平坦基变换。左端为 $l$ 的次数至多 $2q$ 的多项式。因此 $U_{2q+1}$ 是扭元。取其扭指数 $e$。用第二变元的相对 Pontryagin 乘法，$U_j=U_1^{*j}$，所以同一 $e$ 杀掉整条尾项。也可直接用作用 $(x,y)\mapsto(x,y+x)$ 减去恒等的推前递推，无须引入乘法。

令 $c_*=\operatorname{lcm}(1,\ldots,2q)$。由整数有限差分恒等式，
\[
       [\Gamma_{[b]}]-[\Gamma_{0}]
                      =\sum_{j=1}^b\binom bj U_j .
\]
当 $m$ 与 $e c_*$ 互素时，取 $b=m$。$j\le2q$ 的系数均被 $m$ 整除，$j>2q$ 的项被 $e$ 杀掉，故也在 $m$ 倍子群内。因此 $\delta_A(m)=m^{2q}$。对所有 $m$，先依 `ch:universal` 对 $A,0,e$ 固定一次改造 $\phi:\widehat T\to A$，同时杀掉全部高次项，因为每个 $U_j$ 在零点限制为零。取 $b=c_*m$，仍有 $m\mid\binom bj$ 对 $1\le j\le2q$ 成立。故 $[c_*m]\phi$ 满足图同余，$\delta_A(m)=\Theta_A(m^{2q})$。

更一般地，若 $X$ 的对角在有理系数下经 $\alpha$ 分裂，即存在 $z\in\mathrm{CH}^n(A\times X)_{\mathbb Q}$ 满足
\[
                [\Delta_X]=(\alpha\times1)^*z ,
\]
则 $\delta_X(m)=\Theta_X(m^{2q})$，且与某固定整数互素时精确等于 $m^{2q}$。这个条件自动迫使 $\alpha$ 有限到其像，因为每个除子类在有理系数下可由 $A$ 拉回。例子包含满足 `ch:kim` 的有限 Albanese 纯上同调同构，以及曲线乘积。为严谨处理带扭的系数，证明如下。

清分母并去掉残余扭，取 $N>0$ 和整对应 $Z$，使
\[
    N([\Delta_X]-[\Gamma_{x_0}])
       =([\Gamma_\alpha]-[\Gamma_0])\star Z .
\]
与 $N e c_*$ 互素的 $m$ 直接用 Albanese 的 $[m]$ 逆像。其次数 $m^{2q}$ 且连通，由 $[m]$ 图同余和 Bézout 得结论。

对于一般 $m$，先只做与 $m$ 无关的操作。取 $\alpha$ 的 $[c_*N]$ 逆像 $X'$，记 $u:X'\to X$ 和 $b:X'\to A$，并选 $(x_0,0)$ 为基点。在 $X'$ 上用 `ch:universal` 对 $e$ 做固定改造，杀掉 $b$ 拉回的全部高次项。保持 $u,b$ 的记号。此时
\[
 [\Gamma_{\alpha u}]-[\Gamma_0]
          =N[\Gamma_b]\star W,\qquad
 W=\sum_{j=1}^{2q}\frac1N\binom{c_*N}{j}U_j .
\]
代入上式后得到
\[
  N\Big([\Gamma_u]-[\Gamma_{x_0}]
                   -[\Gamma_b]\star W\star Z\Big)=0 .
\]
括号项在基点限制为零。再做一次固定改造杀掉括号项本身。至此保持 $u,b$ 记号，已有**整系数**的分解，且 $W$ 在零点限制为零。

最后把 $b$ 沿 $[c_*m]$ 拉回，取连通分支 $T$，得 $v:T\to X'$，$b v=[c_*m]w$，$\deg v\le(c_*m)^{2q}$。这里 $X'$ 记上一步的固定最终模型。为使 $w$ 拉回的全部高次项为零，允许先平移 $w$。取 $t\in A$ 使 $w+t$ 的像遇到 $\phi$ 有限 étale 的稠密开。沿 $\phi$ 拉回并选择支配 $T$ 的分支，解消后记其映射为 $\beta$，那么 $\deg\beta\le\deg\phi$。此时 $[c_*m](w\beta+t)$ 的图同余于常值。把目标平移回来，并用任意两点之差在 $\mathrm{CH}_0(A)$ 中可除，得 $[c_*m]w\beta$ 的图模 $m$ 同余于零点常值。代入整系数分解得 $uv\beta$ 具有所需图同余。所有固定次数都与 $m$ 无关。

**文献范围。** 基本输入与 `ch:shift`、`ch:criterion`、`ch:universal`、`ch:mindeg` 相同，另外用了 SNC 的逐层坐标爆破、阿贝尔簇上 Poincaré 丛和 Grothendieck–Riemann–Roch。上述计算是推导，不就定量界的最先发表作断言。补检 Kawamata 覆盖及整系数 Fourier 相关文献时检索服务连续不可用，故目前未核清相关定量变体的发表优先权。
