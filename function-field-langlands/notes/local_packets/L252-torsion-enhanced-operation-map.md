# L252　把 R173 整个立方体留在扭系数 étale 范畴

[FS](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) IX.2 开头（FS.txt 16475–16482）指出该文建立的 \(R!\) 不足以直接承载所有高阶相干，为此采用 solid 的 \(\natural\)。此处可明确补用后来 [Gulotta–Hansen–Weinstein, 2202.12467](https://arxiv.org/abs/2202.12467)（GHW）**Theorem 2.6** 的 enhanced operation map。仅引其 Theorem 1.4 所述同伦范畴的伪函子版本是不够的。以下说明为什么不需要相干比对两套完整 Hecke 作用，也不需一般有理六运算。

## 1　适用的对应

固定素于 \(p\) 的有限系数 \(\Lambda_n\)。GHW Definition 1.1、1.3、Theorem 2.6 在 decent v-stack 及 fine 映射上给出相干的拉回、张量、紧支推前与笛卡尔基变换。该文 Definition 1.3 前明确指出 FS 中所用 Artin v-stack 在此类内。对本题可作如下检验。

* \({\rm Bun}_G,{\rm Bun}_M\) 用 FS 图册。相对的 \({\rm Bun}_P\to{\rm Bun}_M\) 是 Artin v-stack 的上同调光滑态射（[HHS](https://arxiv.org/abs/2409.07363) Proposition 2.1.2）。其对角额外要求一个 \(G\) 同构在投影齐性空间的两份截面上相等，是分离的旗条件。亦可直接用 \({\rm Bun}_P\to{\rm Bun}_G\) 的约化空间图作检验，或参 FS IX.7.2 的证明中的 \({\rm Bun}_P\)。
* 因 \({\rm Bun}_P\to{\rm Bun}_M\to *\) 与 \({\rm Bun}_G\to *\) 上同调光滑，GHW Proposition 4.8(i),(iii) 还给 \({\rm Bun}_P\to{\rm Bun}_G\) 是 fine。各指定位移只在互不相交的开闭分支上作。
* 有界 Hecke 投影是 proper、可表、局部 \({\rm dim.trg}\) 有限，迭代修改、各闭限制及有限度分次取相应基变换、开闭限制。用 GHW Propositions 4.5、4.8(i),(ii),(iv)。在局部常数项中可直接拉到盘框、在有界 Grassmannian 及其局部闭片上计算，按框变化等变下降，不必对无界圈群作整体的紧支运算。
* 闭限制用 \(i^*\dashv i_*=i_!\) 的单位。任意嵌套闭限制的比较由合成伴随的单位给出；与基变换的交换可取 mate，因而不只是逐个态射在同伦范畴里相等。相干几何运算可在整条修改链上用 GHW，极端块的主束与迹唯一性按 L249。尚未移动的腿是对整张后续图作同一次卷积的拉回推前。

## 2　扭系数的张量及离散 Weil 作用

取 \(\mathscr C_{G,n}=D_{\acute et}({\rm Bun}_G,\Lambda_n)\)，同理取 \(M\) 端。在这些范畴之间直接用 HHS 的 \(E_n=p_!(q^\ast-\otimes IC)\)，以及 FS IX.0 开头（16273–16293）的
\[
          \mathcal T_{W,n}=Rp_{2!}(p_1^*(-)\otimes\mathcal S_{W,n}).
\]

这里 \(p_2\) 在所给支撑上 proper。迭代核的扭外积、proper 卷积和普通单腿的张量约束在 Satake 心内。用 GHW 的相干投影公式和基变换将它们施到上述函子，得到在有限腿集上相干的作用。核之间的张量及合并比较服从关联和换序约束，因为相应 Satake 对象为相对平坦的逐纤维 perverse，心内比较无负 Ext，且由 FS VI.9.3–6 在异点上唯一确定。

无需假定所有 \(\Lambda_n\)-表示都由外积直和生成。对每个腿集只取有限自由整格外积及其有限直和的满加性子范畴，取所有整等变态射，包括合腿后的态射。该系综对有限集合的并腿和点态张量封闭，反演素元后给全部 \(E\)-代数表示，见 L250 §1。

对一腿，把输出拉回 \(\operatorname{Spd} C\)。FS **Corollary V.2.3**（8241–8256）说明它来自 \(\mathscr C_{G,n}\)，且拉回是等价。对 \(I\) 腿用 \(\widetilde D=(\operatorname{Spd} C)^I\)。从 \({\rm Bun}_G\) 拉回 \({\rm Bun}_G\times\widetilde D\) 满忠实，按 FS IV.7.1 证明逐个因子使用。对外积表示，proper 卷积分解和基变换说明 \(\mathcal T_{W,n}\) 在 \(\widetilde D\) 的输出仍来自 \(\mathscr C_{G,n}\)，即每一步都只对常值输入施一腿算子。对这些输出取回原范畴的过程在范畴的本质像上是等价，故保留全部相干图。

每个腿按 FS IV.7（7870–7885）的覆盖变换赋予 \(W_k\) 作用，先只记离散群。由定义降自 \(({\rm Div}^1)^I\)，故有全套下降同构。并腿沿相应的对角映射拉回，态射及张量乘法同样从除子底拉回。于是得到 FS X.1.1 所需的有限集合相容性；只要把 \(W_k\) 限制到给定元组指定的离散自由群即可。整个步骤适用于 \(M\) 端。单腿商 \(Q\) 是在一腿除子底上作的态射，\(E_n\) 又是常值基变换的对应，故 \(Q\) 与这一腿的 Weil 作用相容。多腿立方体本身只需在几何点上，**不需各个单腿 Weil 元都保持其总度过滤**。

于是 L249–250 及 R173 的全部运算可在扭系数 \(D_{\acute et}\) 的函子范畴及其一次整体反演中完成。这里完全未调用两套 \(\infty\) 范畴 tensor action 之间的全相干比较。

## 3　只在一个有限腿公式上转回 FS

将输出小式展开后，每一项都可以按以下形式表达，合成中没有带滤过总余纤维或额外高阶同伦，
\[
  X\xrightarrow{x}\mathcal T_{W|_\Delta}X
    =\Delta^*\mathcal T_W X
    \xrightarrow{\gamma}\Delta^*\mathcal T_W X
    =\mathcal T_{W|_\Delta}X
    \xrightarrow{b}\mathcal T_U X .
\]
其中 \(x,b\) 为对角等变态射，\(W\) 选外积的有限直和，锚腿恒等。若把 \(T_l\) 的中央移动按 L248 显式读出，右侧甚至无需转回 FS。

对于 \(X=j_!R_K\)，整 FS 表达式换到每个模层，同上式相同。确 FS VII.5.2 以相对 ULA、有限 Tor 幅度的 \(\mathcal S_W\) 为核，给
\[
  p_{2,\natural}(\mathbb D(\mathcal S_W)^\vee\otimes p_1^*X_n)
         \simeq Rp_{2!}(\mathcal S_{W,n}\otimes p_1^*X_n).
\]
核的假设在局部固定框后的有界 Grassmannian 上检验，\(X_n\) 是 étale。其比较是 FS 13601–13620 的 Hom 伴随，故对系数态射、基变换、覆盖变换均自然。对一般 \(\mathcal O\) 可先沿 \(\mathbf Z_\ell\to\mathcal O\) 限制标量，或直接按 VII.5.2 证明用有限离散商 \(\mathcal O/\varpi^n\)；其中所用相对对偶与普通对偶同取一次，有限自由系数变换的对偶线在二者间相消。亦可只取 \(\mathcal O/\ell^n\mathcal O\) 这一共尾系统。合腿处的认同是同一个 Satake 层在对角上的限制，比较前后按同一限制作 \(x,b\)。FS VII.3 的 \(\natural\) 与张量按投影公式换系数，FS IX.2 从同一个整 Satake 模型出发，故此式正是整算子的导出约化。最后拉回 \(j^*\)，取 \(H^0\)，即可用 L245。只涉及普通函子逐项态射的这个比较，六运算的相干性已经全部在 §1–2 处理。
