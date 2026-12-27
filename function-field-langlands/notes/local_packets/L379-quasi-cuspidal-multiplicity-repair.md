# L379　修正 KL 附录 (B.4) 的准超尖重数

L17 §四和 L366 需要 [Solleveld，分级 Hecke 代数，定理 B.2(c)](https://arxiv.org/pdf/2106.03196) 的两个特例。以下称该文为 KL。其证明前的 (B.4) 最后一步按字面不成立，因从准超尖局部系统忘到连通母时可能有多个成分或带重数。本条使用 [Lusztig，Cuspidal local systems and graded Hecke algebras III，§1.16、定理 1.17、推论 1.18](https://arxiv.org/pdf/math/0108173#page=8) 给所需特例的修正证明，保留全部精细成分和同一套扭基。下文不使用原文附录的 (B.4) 最后同构或定理 B.4(b) 中的全稳定子识别。

## 1　错误位置

在 KL 的记号中，(B.4) 第一份诱导以前后两侧均用 \(\dot{q\mathcal E}\)，只在开闭分量上作有限搬运，这一步成立。但其后一份将 \(G^\circ M\) 上的总同调换成 \(G^\circ\) 上单独选取的一个 \(\mathcal E\) 的总同调，会丢掉重数。举例，取
\[
             G=M=\mathbf G_m\times S_3,\quad
             G^\circ=L=\mathbf G_m,\quad v=y=0,\quad
             q\mathcal E=\text{二维标准表示}.
\]
\(P=G\)，准母为 \(G\)，KL 的条件 1.2 满足。旗纤维是一点。两份代数都是相同的多项式代数，但左侧在点等变环上秩二，最后的右侧秩一。此问题发生在未取稳定子等型分量的总同调上。
[AMS §4 (93)](https://arxiv.org/pdf/1607.02713) 仅使用上述第一步，其引理 4.5 则已取相应等型分量。不能把后者去掉等型条件直接套在总同调。例子也没有否定 KL B.2(c) 本身。

## 2　正确保留每个连通成分

为免字母冲突，以下用 \(H=R_*\)，准母 \(L=C_H(T)\)，\(P=L U\) 为高分级群的抛物，\(\mathcal E\) 为准超尖系统，\(\Omega=H/H^\circ L\) 取保正室代表 \(n_\omega\)。用 L365 的 (734) 识别连通相对 Weyl 群，故所需 \(n_\omega\) 可依 L17 §三 同时取。设
\[
 H_b=H^\circ L,\quad Q=C_H(v),\quad Q_b=Q^\circ L,\quad
                 v\in\operatorname{Lie}(T)_{\mathbf R}
\]
在闭正室内。由 L17 (63)，\(Q/Q_b=\Omega_v\)。取 \(Q^\circ\) 为其实际相应的标准 Levi，使 \(P^\circ\) 位于这个 Levi 给出的标准高抛物内。这里 \(v\) 是中间母方向，与 KL 中记作 \(v\) 的底幂零元不同。

记 \(\mathbb H,\mathbb H_Q\) 为高、低分级代数，连通部分为 \(\mathbb H_0,\mathbb H_{Q,0}\)。将限制后的局部系统写成
\[
            \mathcal E|_{L^\circ}=
                       \bigoplus_i E_i\otimes D_i .
\]
若需要按 \(L^\circ\) 的轨道分开，在各自轨上作相应的延零。每个 \(E_i\) 是连通超尖系数，\(D_i\) 是重数空间。对 \((y,\sigma,r')\) 用 \(E_y\) 表示 KL (3.4) 的标准模总空间。只取特化，不取分量等型。正确的两式是
\[
 \begin{split}
 E_y^H &\simeq
      \mathbb H\otimes_{\mathbb H_0}
                \Big(\bigoplus_i E_y^{H^\circ}(E_i)\otimes D_i\Big),\\
 E_y^Q &\simeq
      \mathbb H_Q\otimes_{\mathbb H_{Q,0}}
                \Big(\bigoplus_i E_y^{Q^\circ}(E_i)\otimes D_i\Big).
 \end{split}                                                        \tag{758}
\]
若采用对系数反变的同调记号，则两行的 \(D_i\) 同换成其对偶。这里只要求分级模同构，不把 \(D_i\) 取成单独的分量群真模。

验证如下。高旗在 \(H/P\) 中按 \(H/H_b\) 开闭分解。右乘 \(n_\omega^{-1}\) 保持旗条件，在系数上使用同一套超尖纤维同构。它把第一份开闭部分同构到其余各份，且与左侧同步稳定群的单位部交换。连通分级部分保持每份开闭部分。多项式显然如此，而连通反射的次数零对应在中心正则开集上只搬运连通群的相对旗，故在此保持开闭分解，取中间延拓后仍然如此。于是第一份开闭部分生成全部空间，归诱仅作 \(|\Omega|\) 个互异分量的直和。低端同理，有限群换成 \(\Omega_v\)。这是 AMS (93) 的几何实现。

第一份开闭部分的旗恰是连通群的旗，系数为上式全直和。各个连通成分的参数相同，因为它们由 \(L\) 互相搬运，\(L\) 在 \(T\) 上平凡。说明连通分级 Hecke 作用确相同。先在含中央变量的诱导复形上作。不同 \(E_i\) 间没有次数零互态射，因在中心正则开集上这种箭头须给 \(E_i\) 到某个 \(W_0\) 搬运后的 \(E_j\) 的同构，而 \(W_0\) 保每个 \(E_i\)。中间延拓保持此零性。每份等型部分的多项式作用是原作用张量 \(1_{D_i}\)，因它来自旗源的等变上同调。

对一个简单反射 \(s\)，高群给的次数零算子与连通模型的 \(N_s\otimes 1_{D_i}\) 满足同一交叉关系。两者之差 \(B\) 在
\(\mathbf C[W_0]\otimes\operatorname{End}D_i\)
内，满足 \(Bf={}^sfB\)。模 \(r\) 后的半直积先迫 \(B=N_s\otimes b\)。次数零不受模 \(r\) 影响。代回原式，取 \(f=\alpha_s\)，交叉关系给 \(2c_s r\otimes b=0\)，其中 \(c_s>0\)，故 \(b=0\)。这也按原超尖同构搬运各个 \(i\)。经标准模同调上的函子性作用并特化，得 (758)。所用为 KL 定理 1.1 的连通情形及 AMS §4 的几何准支撑代数，未假设右侧不同 \(i\) 的标准模彼此不同构。

## 3　逐分量归诱

设 \(y\in\mathfrak q\)，\([\sigma,y]=2r'y\)，\(\sigma\in\mathfrak q\) 半单。取标准高抛物、Levi 为 \(Q^\circ\) 的幺根 Lie 代数 \(\mathfrak n_Q\)。要求
\[
 \varepsilon(\sigma,r')
       =\det\big(\operatorname{ad}\sigma-2r'
                 \mid\operatorname{coker}(\operatorname{ad}y:
                                \mathfrak n_Q\to\mathfrak n_Q)\big)\ne0.
\]
在每个 \(E_i\) 上用 Lusztig III 推论 1.18，其映射是 §1.16 的闭嵌入 \(j\) 在旗同调上的直接像。这给
\[
       \mathbb H_0\otimes_{\mathbb H_{Q,0}} E^{Q^\circ}_y(E_i)
             \ \xrightarrow{\sim}\ E^{H^\circ}_y(E_i).
\]
连通群中的标准生成元和根系按同一底旗给出；向量固定子 \(Q^\circ\) 有相应的标准抛物，正是该推论的设置。把所有行张量 \(D_i\) 并作和，经 (758) 归诱，得到
\[
             \mathbb H\otimes_{\mathbb H_Q} E_y^Q
                       \ \xrightarrow{\sim}\ E_y^H .                 \tag{759}
\]
具体映射仍为 \(a\otimes v\mapsto a\,j_!v\)。对 \(\omega\in\Omega_v\)，高低两边旗上的 \(n_\omega^{-1}\) 右移与闭嵌入交换，在各纤维上采用同一同构，所以 \(j_!\) 与 \(\mathbb H_Q\) 的剩余扭基亦相容。

还需在 (759) 保留 \(S_Q=\pi_0 Z_Q(\sigma,y)\) 作用。令
\[
  D_H=Z_{H\times\mathbf C^\times}(y)^\circ,\qquad
  D_Q=Z_{Q\times\mathbf C^\times}(y)^\circ .
\]
先对 \(D_Q\) 作等变同调，\(j\) 对整个 \(Z_Q(\sigma,y)\) 等变，且后者保持环的 \((\sigma,r')\) 特化。高端由 [Lusztig I，命题 7.5 及 8.6(a)](https://www.numdam.org/article/PMIHES_1988__67__145_0.pdf#page=49) 的自然基变换，将 \(D_H\) 的等变同调沿 \(H^*_{D_H}({\rm pt})\to H^*_{D_Q}({\rm pt})\) 扩张即得 \(D_Q\) 版本。奇次消失可按 (758) 的分支逐个使用。两群都受 \(Z_Q(\sigma,y)\) 正规化，故变基和特化都保此作用；再降至含 \((\sigma,r')\) 的极大环面只为应用连通几何定理，无须要求所有分量固定选定环面。因而 (759) 的 \(S_Q\) 等变性不含额外字。

取 \(\operatorname{Hom}_{S_Q}(\xi,-)\) 并将右端按 \(S_H=\pi_0 Z_H(\sigma,y)\) 分解，有
\[
 \mathbb H\otimes_{\mathbb H_Q} E^Q_{y,\sigma,r',\xi}
       \simeq\bigoplus_{\rho}
          \operatorname{Hom}_{S_Q}(\xi,\rho|_{S_Q})
                    \otimes E^H_{y,\sigma,r',\rho}.                   \tag{760}
\]
这里 \(\rho|_{S_Q}\) 表沿自然映射限制。无关的 \(\rho\) 左右均按零标准模处理。
这是 L17 需要的 B.2(c)，同一套扭基的作用已在 (758)–(759) 核定。没有用到 KL B.2(d) 或 B.2(e)。

## 4　本文的两类应用

令 \(r=\log(q)/2>0,\ r'=-r,\ \sigma=\sigma_0-rh_y\)。若 \(v=\sigma_0\) 在闭室，或 \(\sigma_0=0\) 而 \(v\) 为任一闭室向量，所用三元组在 \(Q^\circ\)，故 \(\mathfrak n_Q\) 是其模。在每个 \({\rm Sym}^m\) 直和项中，余核是最低权线，\(\operatorname{ad}\sigma+2r\) 在其上取
\(\lambda+(m+2)r\)，其中 \(\lambda\) 是该项上 \(\operatorname{ad}\sigma_0\) 的非负实值。故 \(\varepsilon\ne0\)。取 KL (3.11) 的 \({\rm sgn}^*\)，它在母子代数上的限制就是母的同一符号，(760) 原样保持。若 \(Q=C_H(\sigma_0)\)，L366 (736) 给两分量群同构，因而 (760) 仅同标签一次。若 \(\sigma_0=0\)，所得正是 L17 (66)，再按其 (62) 有限归诱回完整分量群。
