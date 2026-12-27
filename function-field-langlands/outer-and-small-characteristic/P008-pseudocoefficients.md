# P008　任意局部群与固定中央字的离散伪系数

本条将 R233 (233.2) 推到包括任意野分歧外型和内型的一般局部群。改用约化楼的有限投射分解及温表示的 \(\operatorname{Ext}\) 定理，不要求近域比较。P009、P010 再证几何尖性和椭圆正交。

设 \(k\) 为局部非阿基米德域，\(G=\mathbf G(k)\)，\(\mathbf G\) 为连通约化群，\(C=Z(\mathbf G)(k)\)。取 \(C\) 的幺正光滑字 \(\omega\)。记 \(\mathcal R_\omega(G)\) 为中心按 \(\omega\) 标量作用的光滑复表示范畴。固定 \(G/C\) 的 Haar，\(\mathcal H_\omega(G)\) 为沿 \(C\) 按 \(\omega^{-1}\) 变换的模中心紧支光滑函数，卷积亦在 \(G/C\) 进行。以 \(\operatorname{Ext}_{G,\omega}\) 及 \(\operatorname{EP}_{G,\omega}\) 分别表示该范畴的扩张和交替维数。

**定理。** 对每份有限长容许 \(V\in\mathcal R_\omega(G)\)，有 \(f_V\in\mathcal H_\omega(G)\) 支在紧模中心元素上，满足
\[
           \operatorname{tr}W(f_V)=\operatorname{EP}_{G,\omega}(V,W)
                                                                   \tag{P8.1}
\]
对每份同中央字有限长容许 \(W\) 成立。若 \(\delta\) 不可约平方可积模中心，中央字 \(\omega\)，则
\[
              \operatorname{tr}\pi(f_\delta)
                   =\mathbf 1_{\pi\simeq\delta},\qquad
                        f_\delta(1)>0                              \tag{P8.2}
\]
对所有同中央字的不可约温表示 \(\pi\) 成立。此处 \(f_\delta(1)\) 实际等于 \(G/C\) 上的形式度。

## 1　约化楼的公式

沿 [P002](P002-building-trace.md)，取固定 \(e\) 充分大，以 \(V_\sigma=V^{U_\sigma^{(e)}}\) 为系数。记 \(G_\sigma\) 为胞腔的集合稳定子，\(\epsilon_\sigma\) 为定向字，\(\tau_\sigma=V_\sigma\otimes\epsilon_\sigma\)。以 \(\mathscr S_i\) 为 \(i\) 维胞腔的 \(G\) 轨代表。用全楼的 [Meyer–Solleveld 定理 5.6](https://www.math.ru.nl/~solleveld/traces.pdf#page=17)，得到 \(V\) 的一份有限长分解，项为
\[
              P_i=\bigoplus_{\sigma\in\mathscr S_i}
                     {\rm c\!-\!Ind}_{G_\sigma}^G\tau_\sigma .
\]
每个 \(P_i\) 在 \(\mathcal R_\omega(G)\) 内投射且有限生成。确 \(G_\sigma/C\) 紧，每个 \(\tau_\sigma\) 有限维，等变 \(\operatorname{Hom}\) 可在 \(G_\sigma/C\) 上平均得到，故为正合函子。紧诱导互反给断言。每个 \(\mathscr S_i\) 有限。

取
\[
 f_V(g)=
 \sum_i(-1)^i\sum_{\sigma\in\mathscr S_i}
      \frac{\mathbf1_{G_\sigma}(g)}
           {\operatorname{vol}(G_\sigma/C)}
         \operatorname{tr}\tau_\sigma(g^{-1}).                    \tag{P8.3}
\]
在指示函数外按零理解。每项在 \(W\) 上的迹即相应 \(\operatorname{Hom}_{G_\sigma}(\tau_\sigma,W)\) 的维数，可先在有限维的共同层不变量上作紧群平均，再用紧诱导互反，得 (P8.1)。

## 2　从全范畴去掉所有分裂中心方向

记 \(\nu:G\to\Lambda\) 为有理字的赋值像格，\(G^1=\ker\nu\)，\(\Lambda_C=\nu(C)\)。后者有限指数，秩为最大分裂中心的维数 \(a\)。\(C^1=C\cap G^1\) 紧。取 \(C\) 内素元格 \(\Xi\) 同构地映到 \(\Lambda_C\)，于是正规有限指数子群
\(B=G^1 C=G^1\times\Xi\)。
对于所有题设 \(V,W\) 有
\[
 \operatorname{Ext}^n_G(V,W)
   \simeq\bigoplus_{i+j=n}
      \operatorname{Ext}^i_{G,\omega}(V,W)\otimes
           \bigwedge\nolimits^j\operatorname{Hom}(\Xi,\mathbf C). \tag{P8.4}
\]

给出范畴验证。对 \(G\) 的全范畴和固定字范畴，将扩张限制到 \(B\) 并取 \(G/B\) 不动均给同构。确限制保投射，因为其右伴随有限指标诱导正合，而有限群不动在特征零正合。对 \(B\)，固定字范畴等于 \(G^1\) 上固定 \(C^1\) 字的范畴。其扩张等于 \(G^1\) 全范畴的扩张，因为投到紧中央字的等型为正合直因子。另一方面在 \(B\) 全范畴，可将 \(G^1\) 的投射分解与 \(\mathbf C[\Xi]\) 中 \(\omega|_\Xi\) 的 Koszul 分解外张量。前者可直接用 §1 的分解限制到 \(G^1\)，每个原稳定子模 \(C\) 紧，限制后分成有限多个紧开群的紧诱导，故在 \(G^1\) 全范畴投射。后者为有限秩自由模的有限复形。向 \(W\) 取 \(\operatorname{Hom}\) 后，Koszul 方向微分全零，因为两端 \(\Xi\) 字相同。分解与 \(G/B\) 作用相容，后者在 \(\Xi\) 上共轭平凡，故取不动即得 (P8.4)。

## 3　温表示的计算

对不可约离散系列 \(\delta\) 和不可约温表 \(\pi\)，有
\[
 \dim\operatorname{Ext}^n_G(\delta,\pi)
               =\mathbf 1_{\pi\simeq\delta}\binom{a}{n}.
\]
这里用 [Opdam–Solleveld 的温扩张定理，§7，特别 (83)、(86) 及定理 3](https://arxiv.org/pdf/1105.3802#page=37)。说明所需范围。该节的全域指全表示范畴，适用于任意特征局部域，先把普通扩张换成 Schwartz 代数上的扩张。不同 Plancherel 诱导资料的直因子上扩张为零。在 \(\delta\) 自身的幺正未歧扭轨中，母群就是 \(G\)，相对 Weyl 群及分析 \(R\) 群均平凡，有限自扭群只作自由平移。不同点由中心分开，点自身的扩张为该 \(a\) 维光滑轨切空间的外幂。这里未引用该文限于特征零的定理 7.3。

以维数生成多项式写 (P8.4)，即乘以 \((1+X)^a\)。除去这个因子后，得
\[
       \operatorname{Ext}^{>0}_{G,\omega}(\delta,\pi)=0,\qquad
       \dim\operatorname{Hom}_{G}(\delta,\pi)=\mathbf1_{\pi\simeq\delta}.
\]
配合 (P8.1) 得 (P8.2) 的迹等式。特别不需要把一般中心的点群强行分裂成全群的直因子。

## 4　幺元值的测度核对

令 \(A\) 为最大分裂中心的点群，\(\Lambda_A=\nu(A)\)。取 \(C^1\)、\(A\cap G^1\) 体积一，以及与商测度相容的 \(G\) 上 Haar。令
\[
           F_0(g)=\mathbf1_{\nu(g)=0}f_\delta(g).
\]
其支撑紧，因 \(G^1\cap C=C^1\) 紧且 \(G^1\to G/C\) 的像为开闭有限指标子群。任一不可约温 \(\pi\) 的 \(\operatorname{tr}\pi(F_0)\) 在 \(C^1\) 字不符时为零。符合时，将 \(\pi\) 在所有使中央字调为 \(\omega\) 的幺正未歧扭 \(\chi\) 上取平均，它们成 \((\Lambda/\Lambda_C)^\vee\) 的挠集。则
\[
  \operatorname{tr}\pi(F_0)
   =\frac1{[\Lambda:\Lambda_C]}
            \sum_{\chi}\operatorname{tr}(\pi\otimes\chi)(f_\delta).
\]
确在 \(G/C\) 的积分中平均消去所有非零次数余类，零类可用 \(G^1/C^1\) 计算。由 §3，该迹只在 \(\delta\) 的幺正未歧扭轨上非零，那里恒为
\(
 h/[\Lambda:\Lambda_C]
\)，其中 \(h\) 为 \(\delta\) 的未歧自扭数。

用 [Waldspurger 的普通 Plancherel 公式，§§I、VI.3、VIII](https://doi.org/10.1017/S1474748003000082)。幺正未歧字群按向 \(A\) 的限制局部保测度，目标质量一，因此源的质量为 \([\Lambda:\Lambda_A]\)。向扭轨的投影也局部保测度，故该轨质量为 \([\Lambda:\Lambda_A]/h\)。离散项密度为模 \(A\) 的形式度 \(d_{\delta,A}\)。于是
\[
  f_\delta(1)=F_0(1)
       =\frac h{[\Lambda:\Lambda_C]}
           \frac{[\Lambda:\Lambda_A]}h\,d_{\delta,A}
       =[\Lambda_C:\Lambda_A]d_{\delta,A}=d_{\delta,C}>0 .
\]
最后一步由 \(\operatorname{vol}(C/A)=[\Lambda_C:\Lambda_A]\) 和矩阵系数模方沿 \(C\) 不变。若需按原书令一个极大紧群体积一，可先作此归一，改变 Haar 时 (P8.3) 和形式度按相同倒数变化。

**用途。** (P8.2) 可直接代入 P005，中央字用 P005 §3 的扭后字，测试幺元值非零。本条只承诺在温谱上分离，不允许仅凭这个伪系数把一个未证明温的尖点全域化认成指定的离散系列。
