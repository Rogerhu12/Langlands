# T105　Aubert 等价在特殊诱导点也保持标准交织线

本条用于把 T98 从温整体推广到纯 Arthur，允许任意分歧。设 $F_v$ 非阿基米德，取分裂连通约化群 $G$，标准母 $M$ 和抛物 $P$。$D_G^+$ 表示按 Bernstein 分块取正号的 Aubert 自等价。令 $\sigma$ 为 $M$ 的温不可约，$\sigma^*=D_M^+\sigma$。只考虑 $\sigma^*$ 幺化的情形。实际来自全域离散者已有该条件；对全部温件亦可沿 L19 §3 的输入。

**命题。** 对相对 Weyl 元 $w$ 保持 $\sigma$ 至同构，通常归一交织
\[
                 R(w,\sigma)\in\operatorname{Aut}_G(i_P^G\sigma)
\]
经 $D_G^+$ 及下文的归诱同构，恰给 $R(w,\sigma^*)$ 的线，允许乘一个非零标量。特别在一整个归诱上为标量、在每份多重空间上的迹之比、扭群代数左乘正规迹是否为零，都在 Aubert 前后相同。并不要求稳定子上的射影乘子先验平凡。可比较 [Ban，The Aubert Involution and R-Groups](https://faculty.siu.edu/_common/documents/faculty/math/personnel-docs/ban/06-aubert.pdf) 对平方可积及相关额外条件的处理，本文改用函子等价和一维形变。

## 1　函子级归诱相容

用 [Bernstein–Bezrukavnikov–Kazhdan，Theorems 1.1、3.3](https://arxiv.org/pdf/1701.07329#page=2)。其中底域是任一非阿基米德局部域，系数特征零。写 $\mathcal H_G=C_c^\infty(G)$ 为左右正则双模，$r_G$ 为分裂中心秩。


BBK 在可容许对象上给
\[
       DL_G(V)=R\operatorname{Hom}_G(V^\vee,\mathcal H_G)[r_G],
       \qquad D_G^+(V)=H^{d-r_G} DL_G(V)
\]
其中 $d$ 是 Bernstein 块中心维数。后一取值为正合自等价。相容同构是
\[
                     D_G^+ i_P^G \simeq i_{\bar P}^G D_M^+ .               \tag{105.1}
\]
确对 $V=i_P^G U$，归一诱导与光滑逆否交换，用第二伴随和精确性得到
\[
 R\operatorname{Hom}_G(i_P^G U^\vee,\mathcal H_G)
      \simeq R\operatorname{Hom}_M(U^\vee,r_{\bar P}^{\,{\rm left}}\mathcal H_G)
      \simeq i_{\bar P}^G R\operatorname{Hom}_M(U^\vee,\mathcal H_M).
\]
第二步可直接核对。按 $\bar P=M\bar N$ 在左平移变量对 $\bar N$ 积分后，得到左 $\bar N$ 不变函数 $F$，紧支于 $\bar N\backslash G$。归一 Jacquet 的左 $M$ 作用为 $m:F(g)\mapsto\delta_{\bar P}(m)^{1/2}F(m^{-1}g)$。对应的归诱函数为
\[
                  g\longmapsto [\,x\mapsto
                        \delta_{\bar P}(x)^{-1/2}F(xg)\,],\qquad x\in M .
\]
此公式给双模同构，右端母系数的归诱使用 $\mathcal H_M$ 上右平移。

$\operatorname{Hom}_M$ 与此归诱可交换，因为在右紧开群不变量上归诱按有限个双陪集为系数若干紧开不变量的直和。取有限生成投射分解逐项使用即可，或始终只在右紧开不变量上作导出。$G,M$ 的 $d$ 相同，因超尖支撑的非分歧扭环面相同，取各自 $d-r$ 次即得 (105.1)。

## 2　幺正点的一条形式曲线

取一般整数次数字 $c$，令 $\chi_t(m)=(1+t)^{c(m)}$，$A=\mathbf C[[t]]$。取一般使除了保持母的几何引理层之外无其它具有所选移动中心字的层，并避开一般参数的所有极点与零点。以下用 $i_P(\sigma\chi_t)$ 及靶 $i_P(\sigma\,w\chi_t)$，$w$ 搬运 $\sigma$ 的同构已选。沿 $1+t$ 的单位圆取值。通常积分经一个标量归一后在 $t=0$ 正则可逆，取值给 $R(w,\sigma)$ 的线。对于幺正诱导，这也可逐层由标准积分、幺正轴上伴随积分及 Plancherel 标量看出：在一般幺正点归诱不可约，故任一非零换旗的伴随乘积都是同一个正标量。取某个非零固定列向量的范数平方在零点的阶数，因在单位圆上为平方范数必为偶数。以一半的相反阶数同时调整全部列。全部层在零点遂无极点且归一后等距，源靶在相应紧开层的维数相同，故可逆。此论证也适用 $\sigma^*$。


在 $A_n=A/(t^n)$ 上，归诱是有限长度可容许复表示，附带 $A_n$ 作用。把上述正则可逆箭头模 $t^n$ 后逐项施 $D_G^+$。式 (105.1) 在全部 $A_n$ 上自然，且
\[
             D_M^+(\sigma\chi_t\bmod t^n)
                      \simeq (D_M^+\sigma)\chi_t\bmod t^n .
\]
此式直接由 $DL_M$ 的 Jacquet、再诱导复形与职能相容的扭转得到。每个幺根上的 $\chi_t$ 平凡，紧开层与有限维 $A_n$ 张量及复形同调交换。故取各紧开层的逆极限，得到 $i_{\bar P}(\sigma^*\chi_t)$ 到 $i_{\bar P}(\sigma^* w\chi_t)$ 上的正则可逆箭头，其特殊值正为 $D_G^+R(w,\sigma)$。

分式域上这一 Hom 一维。由伴随和几何引理，母中心移动字只允许给定的搬运层。确若有其它 Weyl 代表给同一限制，取一般 $c$，其在母中心空间的正交投影必须等于 $wc$，后者与 $c$ 等长，故原向量等于 $wc$，只能差逐点固定一般母中心向量的母 Weyl 元。剩余层的 Hom 为一维。单位圆一般点的不可约性也由同理给交换代数一维及幺正半单性得到。

因此极限箭头在分式域与通常 $R(w,\sigma^*)$ 曲线成标量比。双方在零点可逆，该比例是单位，特殊值仍成比例。最后从 $\bar P$ 换到指定 $P$，对源靶取同一归一换旗线，重复一般点一维性，特殊点即共轭，证毕。


## 3　应用到纯 Arthur

对 $X=0$ 的地方，L09 (48)、L19 §3 将该地方的普通件与交换轴后的温件由 $D_G^+$ 对应。分量群的增强相差一份固定字及搬运，维数不变；可以只用下述较弱结论：纯 Arthur 有效分量系数遍历分裂荷的 $\operatorname{Irr}S$，且同每份 Aubert 前温标号等维。第一点还可由 L19 §1 的正规 Fourier 在开轨上的描述取得，第二点由 L08 的有序公式或 L09 (48)。母、环境都如此。

因 (105.1)，若一份母件被 $w$ 固定，则其温对偶亦被固定。T98 (98.1) 的实际归一交织加权零迹，以及落在 $H$ 时全份归诱上为标量的结论，按命题逐字保留。故 T98 §3 对任意纯 Arthur 地方可用。这里的地方可与双轴混合的其它地方并存；删去一个全域元只需选到一个纯 Arthur 处的消失。

