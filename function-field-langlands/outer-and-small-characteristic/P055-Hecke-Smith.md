# P055　循环 Smith 比较检出单个 Hecke 直和项

固定 [P054](P054-integral-tame-support.md) 的 \(G,s,u,I\)，取任意足大的素数 \(R\)，再要求
\[
         R\equiv1\pmod{\operatorname{lcm}(|s|,\operatorname{ord}u,
                         \operatorname{ord}\delta,|A|)}.
\]
有任意大的这种素数。写 \(E=\mathbf F_{q^R}((t)),\ J=\operatorname{Res}_{E/k}G_E\)，令 \(\Sigma=\operatorname{Gal}(E/k)\)。模系数记为 \(\mathbb F=\overline{\mathbf F}_R\)。在 \(J(k)=G(E)\) 一边的符号加撇。

## 1　两层的尖类型

\(K'_i,U'_i\) 是同一有理顶点在 \(E\) 上的连通抛物型群及 pro-\(p\) 核，
\[
   (K'_i)^\Sigma=K_i,\quad (U'_i)^\Sigma=U_i,\quad
    H'_i=K'_i/U'_i=\mathbf H_i(\mathbf F_{q^R}),\quad
    (H'_i)^\Sigma=H_i.
\]
未歧整模型及约化直接给出这些等式。\(R\) 不整除 \(|H'_i|\)，可将 \(\mathbf H_i\) 嵌入固定 \(\mathrm{GL}_n\)，用 \(q^R\equiv q\bmod R\)。同一论证用于有限多个顶点。上下两层有相同中央格 \(L_Z\)，\(\Sigma\) 在其上逐点平凡。

令 \(\tau'_i\) 为同一有限环面对及范数字给出的正号尖表示。它们恰是 \(G(E)\) 上惯性 \(s\) 的一整套 P048 类型。确 \(u^R=u\)，\(\delta^R=\delta\)，\(s^{q^R}=u^R(s)\)；仿射标签 \(b=\lambda u,\ \lambda\in L\) 给
\(b^R=b\)，因 \(u\) 在 \(L_{\mathbf Q}\) 上椭圆。有限字沿范数拉回对应同一个 \(s\)，由有限环面字格的对偶性即见。因此有限位置、交织等价关系及不动顶点都未合并。这里的中心在 \(G(E)\) 上仍取中央格平凡字。设所得为 \(\pi'_i\)。

每个 \(\tau'_i\) 为 \(\Sigma\) 不变，并且
\[
                         \operatorname{Br}(e_{\tau'_i})
                                    = e_{\tau_i}                    \tag{55.1}
\]
于模 \(R\) 有限群代数，\(\operatorname{Br}\) 即将不变元系数限到不动群。[Cotner 命题 4.3.4](https://arxiv.org/pdf/2609.17060#page=35) 给出有限 Glauberman 提升与非奇异 Deligne–Lusztig 正则字的相容。其假设在此为连通有限约化群、阶素于 \(R\)、秩有界，且 \(R\) 可任意大。范数字在原环面上的限制为原字的 \(R\) 次幂，即原字，故就是命题中的不变延拓。尖表示的正号无影响，因在两层的分裂秩相同。由 Glauberman 对应的定义，\(\tau'_i\) 的限制仅有 \(\tau_i\) 一份不可约种类的重数不被 \(R\) 整除。于是普通中心幂等公式
\(\frac{\dim \tau'_i}{|H'_i|}\operatorname{tr}\tau'_i(h^{-1})\)
模 \(R\) 限制是非零倍 \(e_{\tau_i}\)。Brauer 限制为环同态，故倍数为一。对偶类型同样成立。

## 2　Hecke 比较

在几何腿上置
\[
        V=\operatorname{Lie}\widehat G_{\rm der},\qquad
        V_{\rm all}=\bigoplus_{a\in\Sigma}V_a
                     =\operatorname{Lie}\widehat J_{\rm der},
       \qquad W_0=\mathop{\boxtimes}_{a\in\Sigma}V_a .
\]
\(V_a\) 表示只在第 \(a\) 槽取伴随表示，外积记号意为每一槽各取一份。\(V_{\rm all}\) 有自然图等变结构，\(W_0\) 也有自然图和 \(\Sigma\) 结构。定义模 \(R\) 的几何对象
\[
 \mathcal M'(W)=j'^* T^J_W j'_!\,\mathrm{c\!-\!Ind}_{U'_i}^{G(E)}\mathbb F,
 \qquad
 \mathcal M(V)=j^* T^G_V j_!\,\mathrm{c\!-\!Ind}_{U_i}^{G(k)}\mathbb F .
\]
它们有左侧目标群和右侧有限类型群的作用。写 \(e_{i,\rm in}\) 为右侧取出 \(P_i\otimes(\tau_i^{\mathcal O})^\vee\) 的等型投影，按右作用化左作用时使用对偶。写 \(e_{j,\rm out}\) 为左侧 \(e_j\)，其中包括 \(U_j\) 平均。

**引理。** 有单向蕴含
\[
 \begin{split}
       e_{j,\rm out}\,\mathcal M(V)\,e_{i,\rm in}=0
          \quad\Longrightarrow\quad
      \left(e'_{j,\rm out}\,\mathcal M'(W_0)\,e'_{i,\rm in}
                       \right)^{t\Sigma}=0 .                        \tag{55.2}
 \end{split}
\]
同一蕴含在右端先沿 \(L_Z\) 取平凡字的导出特化后仍成立。

对 \(V_{\rm all}\) 作 [Feng 定义 8.5.5](https://arxiv.org/pdf/2312.12542#page=48) 的线性化范数 \(W\)。忘 Weil 后
\(\mathcal M'(W)^{t\Sigma}\)
有过滤，每一分次为
\[
                         \mathcal M(V)^{\oplus R}[-b],
                                  \qquad b\in\mathbf Z.             \tag{55.3}
\]
确 [Feng 命题 8.6.1–2 及式 (8.6.7)–(8.6.10)](https://arxiv.org/pdf/2312.12542#page=50) 用 \(U'_i\) 层、单腿、平凡基本类；[同文命题 7.5.2](https://arxiv.org/pdf/2312.12542#page=41) 的循环对偶同态在几何群上即对角，故限制 \(V_{\rm all}\) 恰为 \(R\) 份 \(V\)。伴随整模型定义于素域，几何腿上范数的系数 Frobenius 修正不改变它。该文现行版已去掉早期的好素数要求，本证明另为有限类型及下层整谱作用选 \(R\) 充分大。

过滤与左侧 \(G(k)\) 等变，也与右侧 \(H_i\) 等变。说明后一条。\(K_i\) 中任意代表元在上层正规化 \(U'_i\)，和 \(\Sigma\) 交换，给局部 shtuka 上改变输入标架的自同构。不动子空间上的同一自同构就是下方输入改标架，在对应的局部 Satake 物件上只作典范等变识别。Feng 式 (8.6.3) 的限制、Tate 局部化、局部 Satake 物件的逐项截断及紧支推前都与此自同构相容，因而每一级保右作用。亦可在该文式 (8.6.5)–(8.6.8) 把输入紧诱导的右乘一起保留，限制到不动子群后得到同一右乘。只需这些固定代表，不需要把一般上层右平移都看成下层自同构。

过滤在每个固定上同调次数有效。确 (8.6.3) 右端是在固定有界 Schubert 支撑上对周期复形取紧支推前，\(b\) 对应逐次增加的 perverse 上截断。此支撑上普通与 perverse 幅度差有统一界，腿映射有有限上同调维数，见 [命题 8.6.1 的证明](https://arxiv.org/pdf/2312.12542#page=49)。所以固定次数下充分小的截断给零，充分大的截断给原上同调。取 \(e_{j,\rm out}\) 与 \(e_{i,\rm in}\) 均为正合直和项运算。若 (55.2) 左端成立，(55.3) 各次被这对投影杀掉，则全 Tate 上同调也被杀掉。

## 3　Tate 上的类型投影

对有 \(\Sigma\) 作用的有限群 \(H'\) 及其等变复形，模 \(R\) 的 \(\Sigma\) 不变群代数元在 Tate 上的作用等于其 Brauer 限制。非不动轨之和为一个线性映射的传递，经过 \(\operatorname{Ind}_1^\Sigma\) 复形，Tate 为零。不动元则原样作用。故右侧可用 (55.1)。

对左侧 \(K'_j\) 的 pro-\(p\) 核平均，取共尾的 \(\Sigma\) 稳定正规开子群 \(D\subset U'_j\)，先在 \(D\) 不变量上对 \(K'_j/D\) 应用刚才的有限群计算。稳定陪集有不动代表，因 \(D\) 为 pro-\(p\) 且 \(R\ne p\)。故 \(U'_j/D\) 的概率平均限制为 \(U_j/D^\Sigma\) 的概率平均，分母模 \(R\) 相同。再用 (55.1)，上层等型投影恰给下层等型投影。取遍 \(D\) 合法，因为原 Hecke 对象普通上同调有界，由 [FS 命题 VII.7.4](https://arxiv.org/pdf/2102.13459#page=273) 与定理 IX.0.1 的紧性即见。对一致有界的复形 Tate 上同调与滤过余极限交换，可用周期完全分解或有限行上同调谱序列。因此前节已给
\((e'_{j,\rm out}\mathcal M'(W)e'_{i,\rm in})^{t\Sigma}=0\)。

最后在几何腿上展开范数的各因子。先在 \(V_{\rm all}\) 中选固定一槽 \(a_0\)，在其第 \(h\) 个 \(\Sigma\) 搬运中选对应的 \(h a_0\) 槽。这一张量项是 \(\Sigma\) 稳定直和项，余下各项之和也稳定，因范数等变结构循环搬运各因子。它正是 \(W_0\)。无需单槽本身有 Weil 等变结构，取几何腿后已够。故得到 (55.2)。\(L_Z\) 的各基元均为 \(\Sigma\) 不变，对其减一逐个取锥即平凡字导出特化，和 Tate 交换，得最后断言。

## 4　模 \(R\) Euler 检出

记
\[
  \mathcal D'_{ji}
    = \left(e'_{j,\rm out}\,\mathcal M'_{\mathcal O}(W_0)\,
                e'_{i,\rm in}\right)
                     \otimes_{\mathcal O[L_Z]}^{\mathbf L}\mathcal O
\]
为整模型在目标中央格上的平凡字特化。它是 \(\mathcal O\) 上完美的，确由 FS 紧性和 P054 §1，特化前是 \(\mathcal O[L_Z]\) 上完美复形。此处 \(J\) 图阶含 \(R\) 无碍，只使用整几何 Hecke 紧性，对 \(J\) 无需整谱作用。Hecke 与约化相容，且各投影整定义。若
\[
            \chi(\mathcal D'_{ji}\otimes\overline{\mathbf Q}_R)
                                 \not\equiv 0\pmod R,                \tag{55.4}
\]
则 (55.2) 左端不能为零。否则 \(\mathcal D'_{ji}\) 模 \(R\) 后 Tate 消失。有限维有界上同调的 \(\mathbb F[\Sigma]\) 复形若 Tate 消失即为完美复形。可取有界上方的有限自由分解，在上同调以下截断，模掉完美项后只剩一个移位模。该模的 Jordan 块小于 \(R\) 者均给非零 Tate，故只能有自由块。于是模 \(R\) 的 Euler 数是 \(R\) 的倍数，和整完美性下的 (55.4) 矛盾。

结合 P054，(55.4) 已推出下层特征零的 \(e_j j^* T_V j_! \pi_i\ne0\)。此推论使用一次单向消失比较，未要求周期过滤退化或分裂。


