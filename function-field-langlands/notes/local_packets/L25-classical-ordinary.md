# L25  由非分歧扭转比较得到 C 型全部和 B、D 型正交荷的正规符号

本节只证明复几何 (72)，所以可在另一个辅助域 \(\mathbb Q_p\) 上做计算。结论适用于任意 \(R^\circ\) 里相应的简单因子，不要求原参数 Weil 部非分歧。本节采用几份近年预印本的定理，并将所需假设逐项缩到其明确覆盖的部分。没有独立证明这些预印本。

令 \(R\) 为 \({\rm Sp}_{2n}(\mathbb C)\) 或 \({\rm SO}_m(\mathbb C)\)。对任意双轴和任意 \(C_R(H)\)-等变简单 \({\rm IC}_\pi\)，有
\[
                     t_A|_{\mathcal M_{\psi,\pi}}
                           =(-1)^{d_\pi-d_X}{\rm Id}.        \tag{79}
\]
因此 C 型任意荷都已处理，B、D 型在荷对 \(\ker({\rm Spin}_m\to {\rm SO}_m)\) 平凡时也已处理。最后一句由连通中心化群的单连覆盖及其有限核下降得到。对两个轴的 \({\rm SL}_2\) 取唯一抬升，\(H\) 的中央化群的全逆像仍是抬升后的 \(H\) 的中央化群，因为二者的差给从连通环面到有限核的同态。

## 1  正规 Morse 与归一消没循环

在 [Cunningham–Hazeltine–Liu–Lo–Ray–Xu 预印本，简称 CH，Definition 11.2、Proposition 18.1](https://arxiv.org/pdf/2611.03342) 的约定下，
\[
                   {\rm NEvs}_{z_\psi}({\rm IC}_\pi)
                                  \simeq \mathcal M_{\psi,\pi}
                                                       \tag{80}
\]
作为 \(S\) 的表示。确其 \({\rm Evs}\) 先在 \(V\times CY\) 上取 \(\langle z,y\rangle\) 的移位消没循环，再移 \(-\operatorname{codim}CY\)。在 \(Y\) 附近选 \(y=g_yY\) 的解析局部截面，变坐标 \(z=g_y w\) 后，函数成 \(l_Y(w)\)，等变层来自 \(w\) 变量，\(y\) 变量不再参与。为比较各有限阶元素作用，截面可取等变的，具体在商映射微分上取不变补空间并指数化。再按 L19 §1 分成 \(C_YX\) 的平凡变量、秩 \(r\) 的 Hessian 方向和正规截面。二次部分贡献行列式字 \(d\)。净移位为 \(d_X-r-\operatorname{codim}CY=0\)。故未归一的纤维为 \(d\otimes\mathcal M_{\psi,\pi}\)。对 \({\rm IC}(1_{CX})\) 它是 \(d\)。按 CH 的定义对偶相乘消去 \(d\)，即得 (80)。

## 2  所用 p 进结论的范围

先取辅助群为分裂 \(G={\rm SO}_{2n+1}\) 或 \(G={\rm Sp}_{2n}\)，在辅助域 \(\mathbb Q_p\) 上只取拟分裂实际群 \(\delta=1\)，参数 Weil 部非分歧，Frobenius 取对合或单位。此时 CH Theorem 18.5、Proposition 18.10 及 Remark 18.11 的 (18.7) 给出 (79)，其中 CH 的 \(s_\psi=\iota_A(-1)\)。涉及该预印本的条件如下。

* CH Conjecture 17.1 的 (1)–(4) 中，需完整正性的是 \(\delta=1\)，只用其 Theorem 17.3 所列 Arthur 结论。内型的温输入按该定理。并不调用一般内型非温正性或 (5) 的幺性。几何转移还会涉及 \({\rm O}_{2m}\)，按 CH §§17–18 对整个正交群处理，避免把偶特殊正交群的外自同构轨拆开。
* 对通常群，CH Remark 18.4 采用 [Solleveld Theorem 5.4(b)](https://arxiv.org/pdf/2106.03196) 的经典群及非分歧幺幂型情形。CH §§17.5–6 给出所需温标号及标准。
* 对 \({\rm GL}_N\rtimes\langle\theta\rangle\)，只需 CH Hypothesis 10.13 在非分歧无穷小参数上的情形。[Chai Theorems 5.4、6.17](https://arxiv.org/pdf/2604.21731) 在 \(\mathbb Q_p\) 上证明该部分扭转 KL 与 Whittaker 延拓相容，如 CH Remarks 10.14、18.4 采用。Chai 用局部对偶茎的总维数。遗忘外作用后，普通 GL 的 IC 茎有单一奇偶，对偶保持该奇偶。外稳定子为二阶或平凡，两字自对偶，故与 CH 的有号茎配对一致。
* 具体核实只须这一小部分 KL 的原因。CH §18 Step 1 用 GL 的 Arthur 参数与其两种延拓，Step 2 的 Proposition 18.8 仅在固定的 \(\lambda\) 上比较标准基与其扭转提升。Step 3 对需要的内窥群作同样的固定无穷小参数计算。甚至只需 Step 3 的 \(s=s_\psi\)，此时内窥分块是 \(\iota_A(-1)\) 的正负本征块。Weil 惯性在两块依旧平凡。偶正交块的判别式字也非分歧，因为是该块 Weil 行列式。因此嵌入、GL 提升和 Levi 旗上的所有惯性均可取平凡。CH Theorem 15.3、Proposition 15.22 与 Theorem 16.3 在此只作用于这些块上的配对。即使把 Hypothesis 10.13 在陈述中读作所有无穷小参数，以上证明仅使用 Chai 已覆盖的部分。

为说明最后一条只需两个位置，对某单纯标签取实际的非负增强 \(A_\pi\)，取 \(\mathcal M=\mathcal M_{\psi,\pi}\) 和 \(b=(-1)^{d_\pi-d_X}\)。步骤 2、3 在 \(1,t_A\) 的两式是
\[
                {\rm tr}(t_A,A_\pi)=b\dim\mathcal M,\qquad
                  \dim A_\pi=b\,{\rm tr}(t_A,\mathcal M).
\]
分别应用对合的迹不等式，得到
\(\dim\mathcal M\le\dim A_\pi\le\dim\mathcal M\)。
故 \(\mathcal M\) 上 \(t_A=b\)。这里普通 IC 标签可取所有对偶群中心荷在 \(\delta=1\) 上相关的标签。

## 3  加一个非分歧块吸收任意中央荷

首先 \(R={\rm SO}_{2n+1}\) 中心平凡，以 \(G={\rm Sp}_{2n}\) 直接用第 2 节。若 \(R={\rm SO}_{2n}\)，嵌入 \(\widehat G={\rm SO}_{2n+1}\)，令额外一维上两轴均平凡，取非分歧 Frobenius
\[
                             u=(-1_{2n},1).
\]
其中央化群同构 \({\rm O}_{2n}\)。相应二、负二空间完全不变，等变群由 \(C_R(H)\) 扩大至 \(C_{{\rm O}_{2n}}(H)\)。原简单层沿有限指数子群诱导再取简单组成，所得某个简单层的限制必含原层。确诱导限制为有限共轭直和，等变化的半单性可由有限群平均得到。各共轭支撑维数相同，扩大轨道的维数也相同。故 (79) 在限制到原直和项时仍成立。此法覆盖整个 \(C_{{\rm SO}_{2n}}(H)\) 的等变范畴，不要求中心在该层上平凡。

若 \(R={\rm Sp}_{2n}\)，原简单层在 \(-1\) 上的荷为 \(\chi=\pm1\)。取
\[
                   \widehat G={\rm Sp}_{2n+2},\qquad
                       u=(1_{2n},-1_2).
\]
\(C_{\widehat G}(u)={\rm Sp}_{2n}\times{\rm Sp}_{2}\)。在后一因子加一根 \(D\) 轴为恒等同构，\(A\) 轴平凡。辅助分次空间一维，正则轨道 \(\mathbb C^\times\)，其等变稳定子为 \(\mu_2\)。取该开轨上荷为 \(\chi\) 的秩一局部系统并作 IC。则外积层在 \(\widehat G\) 的中心上荷为 \(\chi^2=1\)，正好属于第 2 节的拟分裂标签。辅助正规截面为零，Morse 模是该辅助秩一纤维，\(t_A\) 在此作用平凡，辅助维数差零。故所得 (79) 就是原层的 (79)。

本节解决的是纯几何有效性。仍须另证 \({\rm Spin}_m\) 的真荷，即 \(\ker({\rm Spin}_m\to{\rm SO}_m)\) 的非平凡字；也没有由辅助域的幺性推出原函数域中一般表示的幺性。
