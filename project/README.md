# Morphisms of Varieties

**态射的上同调重构，研究生教材与研究稿**

给定一个反变不变量 \(I\) 与一条作用 \(u:I(Y)\to I(X)\)，研究所有诱导这条作用的态射 \(f:X\to Y\)。即使两个态射有相同的有理上同调拉回，几何上的可恢复性也随源、靶、像、实现和次数而变。教材按知识依赖编排，研究稿给出带完整假设的论证、反例和待解问题。所有内容均为供独立数学审阅的工作稿。编排参考研究生教材惯例，尚未经出版社或同行审定，不宣称文献优先权。

## 从哪里开始

| 文件 | 用途与范围 |
|---|---|
| [中文研究导读](output/pdf/Research-Guide.pdf) · [带页码链接的 Markdown](output/研究导读.md) | 可按各页列出的研究稿编号核对条件和证明。Markdown 链接按完整英文研究稿的 PDF 物理页跳转。 |
| [Morphisms of Varieties](output/pdf/Morphisms-of-Varieties.pdf) | 英文教材，十一编、三十六章、三个附录，含 194 道练习及 59 道精选解答、提示、进一步阅读、记号表与主题索引。[独立教材源码](output/Morphisms-of-Varieties-Textbook.zip)可以直接编译。 |
| [General Theory](output/pdf/General-Theory.pdf) | 一般理论独立阅读版，六编、六十一章，不依赖两份特定曲面原稿。 |
| [Pullback Fibres](output/pdf/Pullback-Fibres.pdf) | 完整研究稿，七编、六十八章，包含复曲面应用及全局与局部 Torelli 专题。文中的母题、构造和计算应按书目及各章说明追溯来源。 |
| [教材目录](output/pdf/Morphisms-Contents.pdf) | 教材目录与各编问题。十一编、三十六章及正文 166 节的标题由同一份源文件生成。 |

教材中的 *Supplement* 指完整研究稿。两册独立编号。中文导读和教材中的手册页码均由编译结果自动生成。PDF 页码与印刷页码相差前置页数。一般版和完整版共享相同的一般理论正文，阅读时任选其一即可。

## 版本说明

本次快照包含两份原稿、全部研究卷与教材源文件，以及[尚未并入正文的稿件和审查记录](theory/notes/README.md)。未合并稿、早期文本和工作笔记不属于已编排的定理正文。中文导读保留此前选题，跳转页码随本次编译更新。

## 研究地图

- **先固定一个作用。** 研究稿第 1 至 6 章从图、下降与实现出发，区分任意态射、满态射、常值映射和有理映射。等拉回满态射通常可先放到同一 Stein 空间上。是否只差一个自同构还要比较像子域。仅凭相同的上同调作用无法推出一般的唯一性。[指定有限群](theory/core/rigid-actions.tex)的构造同时控制整个自同构群和来自任意整射影源的等拉回满态射。
- **再讨论族与模空间。** 第 7 至 15 章涉及联合覆盖、平移、连通分支、Hodge 结构与周期、导出核、相对重构。几何 Torelli 和范畴 Torelli 主要比较对象，这里同时研究箭头的实现及其纤维。给定核是否来自一张图有额外条件。普通态射概形的有界性也不保证整个导出切复形有界。
- **不依赖特征的估计。** 第 16 至 18 章研究极化模型、导出形变以及映射空间的大小。固定嵌入靶，令 \(b\) 为有限 Stein 部分上超平面拉回的顶次自交数。在任意代数闭域上，任意整射影源的同数值拉回纤维满足 \(\mu,b_c\le\exp(O_Y(b\log(b+2)))\)。[约化部分](theory/core/jet-betti.tex)与[带无穷小结构的部分](theory/general/norm-jets.tex)使用不同的曲线截面。这个结论不把整个导出切复形一起界住。
- **特征零。** 第 19 至 30 章给出更强的计数估计、无限阶自态射及标记除子的结果。共同数值极化下，从正规射影源出发的态射可以开嵌入到一条曲线的态射概形，给出按次数的指数上界。[证明](theory/core/exponential.tex)区分切片消失和曲线计数。结合[共同纤维](theory/core/counting.tex)及[全纯形式](theory/core/forms.tex)，对光滑极小一般型复曲面和三维簇得到只依赖维数和有限 Stein 次数的等拉回点数界。高维全体一般型靶的无条件统一估计仍需研究。[联合次数](theory/surfaces/degree-free.tex)在成对有界时最终按固定整数增长。[分支除子](theory/surfaces/branch-entropy.tex)的相互作用可以给出连通分支计数的非整数对数幂次。在一类[光滑射影族](theory/surfaces/branch-realization.tex)上，幂指数恒为二，精确到常数倍的平方对数估计却只在代数参数成立。
- **正特征。** 第 31 至 37 章讨论 étale、刚性、晶体、平坦上同调、Frobenius 和合成。第 38 至 48 章处理几何，包括野分歧、可分与总次数、态射空间的切向和局部长度。可比较[可分与不可分贡献](theory/core/joint-rank.tex)、[连通性与逐层最大值](theory/general/joint-submodular.tex)及[置换作用反例](theory/core/weighted-permutations.tex)。教材第 31 章另述正特征和混合特征比较，第 32 章回到复几何。不得将特征零的消失定理或解消步骤直接用于任意正特征。孤立点也可能有非零切空间，应区分[一阶邻域的子概形](theory/core/tangent-length.tex)和[整个局部环的上界](theory/core/tangent-ample.tex)。
- **回到曲面。** 第 49 至 55 章先按 Kodaira 维数与 Albanese 几何分层，不固定 \(K^2,p_g,q\)，再研究有限作用和两份原稿的覆盖图、分支与形变。具体来源和可复算范围见[曲面证据表](theory/surfaces/audit.md)。[次数无关的判据](theory/surfaces/degree-free-app.tex)和[低几何亏格的估计](theory/surfaces/small-degree-cases.tex)给出 \(q\ge1\) 或 \(p_g\ge2\) 的光滑极小一般型复曲面上，随有限 Stein 次数上限改变的计数。未解决所有数值类型下所有群的最优分类。

## 编辑与复核

- [教材入口](monograph/graduate/Morphisms-of-Varieties.tex) · [章节编写说明](monograph/graduate/authoring.md) · [目录来源](monograph/proposal/Contents.tex) · [中文导读正文](monograph/guide/chapters.md)
- [一般版入口](theory/General-Theory.tex) · [完整版入口](theory/Pullback-Fibres.tex) · [研究稿导言](theory/opening.tex)
- [量词与次数估计抽查](theory/notes/quantifiers-review.md) · [曲面及野分歧抽查](theory/notes/surface-audit.md)。这些笔记记录特定阶段的检查，个别章节位置可能随排版移动，查阅时优先用源文件标签。

以 UTF-8 保存文件，先编辑正文和书目源文件。每个 generated 目录均由脚本重建。工作目录中如有早期草稿，它们不参与当前版本的编译。两份原始 PDF 不随源码包分发。完整源码含以原稿为对象的研究和计算，需与一般版源码区别保管。

### 编译

建议使用 Python 3.10 或更高版本、Tectonic、Poppler 的 pdfinfo 和 pdftotext。中文导读另用 Noto Serif CJK SC 和 Noto Sans CJK SC 的常规与粗体字形。脚本只在当前项目下生成书稿与临时文件，无需原始 PDF 即可重建全部书稿。

    python3 -m venv .venv
    .venv/bin/python -m pip install -r tools/requirements.txt
    .venv/bin/python -B tools/edition.py --build --verify --pack

已缓存 TeX 资源后可加 --cached 离线编译。仅编译时可省略 --verify 与 --pack，无需安装 Python 附件包。--pack 会先复查 PDF，另生成独立英文教材、完整项目和一般研究稿三份源码包。要在临时目录从三个压缩包分别重建，运行下面的命令。该步骤会去除临时副本中的生成目录，比较每一页的版面文字与导读链接，并运行基础计算。

    .venv/bin/python -B tools/edition.py --cached --rebuild-test

外部命令如需逐项执行，可依序使用

    python3 -B monograph/graduate/tools/build.py --strict --publish
    python3 -B monograph/guide/build.py --strict --publish
    .venv/bin/python -B monograph/graduate/tools/verify_pdf.py --guide

结果位于 output/pdf 及 output/研究导读.md。独立英文教材源码包为 output/Morphisms-of-Varieties-Textbook.zip，解压后可进入同名目录运行 python3 -B tools/build.py。完整源码压缩包与一般版压缩包分别为 output/Morphisms-of-Varieties-Sources.zip、output/General-Theory-Sources.zip。打包后的 output/SHA256SUMS 可在 output 下用 sha256sum -c SHA256SUMS 复核。不同 TeX 版本或字体可能改变断页，修改后请整套编译。

### 有限计算

    .venv/bin/python -B theory/checks/run_checks.py
    K7_PDF=/absolute/path/to/revised-manuscript.pdf .venv/bin/python -B theory/surfaces/run_checks.py

第一组包含 Frobenius 次数、复合剖面、Todd 系数、野分歧有限域计算、曲面构造和[下降与联合次数的有限复算](theory/checks/descent_and_growth.py)。仅运行不需要第三方模块的一般部分，可给第一条脚本加 --general。第二组有一项要与作者提供的 K7 修订稿第 49、50 页原式逐项核对，因而需要 K7_PDF 或在项目根目录放置同名文件。不要使用 Python 的 -O 开关。通过有限计算和排版校验只表明这些检查通过，几何论证仍需逐条独立验证。
