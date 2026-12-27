# N046　诱导中心核的下降，几何分母及低端核字

本篇补 [N045](N045-inner-pages-and-obstruction.md) 的一般导群步骤。需要保留低端核字。另一个易错点是单个中心分量群的阶在升群后可以改变。

## 1　共同扩张

取 \(G/F\) 准分裂，\(J\) 为其相干内型。沿 [S004](S004-sha-orbits.md) 取诱导中心环面核的扩张
\[
      1\to P\to G^+\to G\to1,\qquad (G^+)_{\rm der}\ \text{单连}.
\]
内型用同一伴随余圈。设 \(D=\widehat G,\ D^+=\widehat{G^+}\)，\(C=Z(D), C^+=Z(D^+)\)。给一条 [O027](O027-marked-geometric-spectral-weights.md) 的标记边，记低群的对偶为 \(L\)，共同扩张中低对偶为 \(L^+\)，即用同一存活根及上方全环面。由根格得正合列
\[
 1\to L\to L^+\xrightarrow{q}\widehat P\to1,\qquad
 1\to Z(L)\to Z(L^+)\xrightarrow{q}\widehat P\to1.                 \tag{46.1}
\]
高群、两边相配的实际对偶环面亦有同样正合列。确 \(D^+=D\,C^+\)，\(C^+\) 映满 \(\widehat P\)。其与 \(D\) 的交正是 \(C\)。同理 \(L^+=L\,C^+\)，交 \(L^+\cap D=L\)，因为在共同环面中落入 \(D\) 的正是下方全环面。中心元素投影不受低 Weyl 扭影响。故低物理群 \(H^+\to H\) 同样有核 \(P\)。低物理群本身的导群未必单连，这里不将此箭头直接称作导单连 \(z\)-对。

对任一地方分解群或全域 \(\Gamma\)，\(\widehat P^\Gamma\) 连通，因此 \(q:(C^{+,\Gamma})^\circ\to\widehat P^\Gamma\) 满。确在特征零 Lie 代数上对有限群取不动正合。特别
\[
                H^1(\Gamma,C)\longrightarrow H^1(\Gamma,C^+)
                                      \quad\text{单射}.            \tag{46.2}
\]
由 \(Z(K)\) 出发的可用交换差集合不变，其中 \(K\) 为共同的导单连对偶。可直接使用原 \(c_b\in C\)，在 \(C^+\) 内它落在连通中心中。

## 2　两个分母必须一起变

用相同的作用记
\[
 d_D=|\pi_0 C^\Gamma|,\quad d_L=|\pi_0 Z(L)^\Gamma|,\quad
 p_I=|\pi_0\widehat I^\Gamma|
\]
以及上方的 \(d_{D^+},d_{L^+},p_{I^+}\)。假设实际环面模高中心椭圆。低中心不动单位部夹于高中心和实际环面的不动单位部之间，故三者相同。上方也相同，由 (46.1) 上的不动 Lie 代数正合即可。由第一节的满射和交等式，
\[
 \frac{\widehat I^\Gamma}{C^\Gamma}
       \simeq\frac{\widehat I^{+,\Gamma}}{C^{+,\Gamma}},\qquad
 \frac{Z(L)^\Gamma}{C^\Gamma}
       \simeq\frac{Z(L^+)^\Gamma}{C^{+,\Gamma}} .
\]
故
\[
      \boxed{\quad \frac{d_D}{p_I}=\frac{d_{D^+}}{p_{I^+}},
      \qquad \frac{d_D}{d_L}=\frac{d_{D^+}}{d_{L^+}} .\quad}         \tag{46.3}
\]
例如 \(\mathrm{GL}_n\to\mathrm{PGL}_n\) 在分裂处把 \(d_D=n\) 变为 \(1\)，不可在计算中单独视为相同。

## 3　全丛、体积和实际测试

由 Hilbert 90，上述物理箭头在全域、各局部和阿代尔点均满。整数好处用诱导环面的整一次消失。\(P\) 的二次局全核为零，由诱导和 Brauer 互反。故扩张诱导全丛页号双射，且
\[
                       \ker^1(F,I^+)\simeq\ker^1(F,I).
\]
给定上方和下方匹配的有理强正则点，在同一稳定纤维内投影诱导有理轨的双射。任取下方有理元，在上方用几何搬运者共轭原基页的升。Galois 差在下方中央化环面，其上方原像仍为环面，故被搬运的升有理。可在可分闭包做此搬运，因为共轭挠子及核均光滑。升在已固定的上方稳定类中唯一，因为模伴随 Weyl 自由排除了中心平移后仍共轭的额外标架。下方有理共轭者可由 Hilbert 90 提起。同一证明适用于实际内型及相干页。

取中心满次数格 \(\Lambda\) 和 \(P\) 中满次数格 \(\Lambda_P\)，在 \(Z(G^+)(\mathbb A)\) 取 \(\Lambda\) 各自由生成元的升，与 \(\Lambda_P\) 一起生成 \(\Lambda^+\)。升存在，因为中心的全逆像是中心，核为 \(P\)。在有理次数空间上各维数由正合列相加，故是满格。令
\[
               V_P=\operatorname{vol}\big(P(F)\backslash
                                         P(\mathbb A)/\Lambda_P\big).
\]
按正合列取相容 Haar 量，则 \(I^+\) 的格商体积恰为 \(V_P\) 乘 \(I\) 的格商体积。确在有理点、阿代尔点和格上均有正合列，取商核就是上述紧群。因此 (45.7) 乘主稳定中心数后，
\[
                    d_{D^+} C_{I^+,\Lambda^+}
                                 =V_P\, d_D C_{I,\Lambda}.          \tag{46.4}
\]
低端亦同式。此处的 \(V_P\) 在沿核作谱投影时消去。

具体地，先取紧支模格的上方函数 \(f^+\)，使沿 \(P(\mathbb A)/\Lambda_P\) 以商 Haar 量积分为下方给定的 \(f\)。这种提升由小开片上紧开群与其像的体积比构造，有限个片相加。在自守算子上沿紧群 \(P(F)\backslash P(\mathbb A)/\Lambda_P\) 用 Haar **概率**作投影。实际卷积算子在核平凡部分就是下方算子，在其它部分为零。几何端合并 \(P(F)\) 平移的全域升后得到沿 \(P(\mathbb A)/\Lambda_P\) 的同一积分除 \(V_P\)，恰抵消 (46.4)。这是对每个原有理稳定点的计算，所有有理升组成 \(P(F)\) 挠子。核字非幺时在等型投影中插入相应字的逆，因自守字在 \(P(F)\) 上为一，体积计算相同。

## 4　低端的核字及严格指标

在上方用 [O025](O025-marked-finite-sections.md) 的出射
\(\iota^+(l,w)=(l n_w,w)\)。令 \(\chi_n\) 为 \(P\) 上由 \(q(n_w)\) 给出的自守字，互反约定同于 Satake 推高。高端有核字 \(\chi\) 时，低端须取
\[
                           \chi_{\rm low}=\chi\,\chi_n^{-1}.        \tag{46.5}
\]
确在参数侧将 \(l_w n_w\) 投入 \(\widehat P\) 是两个余圈的乘积。几何侧用同时中央平移的规则
\[
     \Delta(z\delta,z\gamma)=\chi_n(z)\Delta(\delta,\gamma),
                         \qquad z\in P(F_v).
\]
只在此处 \(\gamma,\delta\) 分别表示上方高低匹配元。该规则可由 [Dillery §6.3–6.4](https://arxiv.org/pdf/2008.04472#page=66) 的环面比较读取。分裂不变量和刚性比较用的搬运者不变，根值和判别式不变，唯余比较两个环面 \(L\)-映射的字。其在 \(\widehat P\) 的投影为 \(q(n_w)\)，因为根余标与 Tits 代表都在投影核中。此处取 Satake 限制的传递方向，即在环面自身的出射 \(l\mapsto l n_w\) 上测试是乘 \(\chi_n\)。以 \(f_\chi(g)=\int f(zg)\chi(z)\,dz\) 表示核字测试，则低测试取值于 \(z\delta\) 时乘 \(\chi_n(z)\chi(z)^{-1}\)，这也是 (46.5)。可先把核字的有限阶部分吸收到满格中再作紧投影。真实后继若截面在 \(K\) 内，\(\chi_n=1\)。

最后，高端原来的严格参数恰对应上方投至 \(\widehat P\) 为中性类的严格参数。取一份代表使投影逐点为幺，这可由 \(D^+\to\widehat P\) 满射做到。两份这种代表之间的共轭者投影在 \(\widehat P^\Gamma\)，由第一节可乘 \(C^{+,\Gamma}\) 元使其落入 \(D\)。同理
\[
         C_D(\alpha)/C^\Gamma
              \simeq C_{D^+}(\alpha)/C^{+,\Gamma} .                \tag{46.6}
\]
可同时要求与两条辅助 \(\mathrm{SL}_2\) 轴交换。在低端非真首边直接使用 \(L^+\) 的严格标记和 (46.5)。切勿在低端强制取平凡核字后再用 (46.6)。此时 \(\iota^+\) 反除将唯一指定的截面字同步计入，正是 [O027](O027-marked-geometric-spectral-weights.md) (27.4) 所需的上方计数。若用球外的读数来验证高端核字平凡，\(P\) 诱导，按 Shapiro 及每个返回域的 Chebotarev 可唯一检测其严格字。

这给出了从 N045 及上方强正则比较下降到一般中心所需的系数和核扇。没有假设中心的有限阶部分在底域光滑，也没有将对偶上每个正维中心都当作分裂环面。
