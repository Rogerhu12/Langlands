# N059　有理射线上的外根除子及固定部分的 Arthur 号

这里将 [N058](N058-unramified-outer-scattering.md) 的球计算与 R71、R81–82 的几何除子对齐。允许任意图、内型、野惯性及底特征。与实际分次交织的最后比较另列出地方输入。

## 1　完整比值

取 [N056](N056-outer-elliptic-Levi-grouping.md) 中一份有理母的头 \((\tau,\phi,\mu)\)。令 \(a=\sqrt q,\ h\) 是 \(\phi\) 的对角，\(B=h+\mu\)，
\(b(\gamma)=\tau(\gamma)B(a^{\deg\gamma})\)。有理余标在次数方向按选定常数根解释。记 \(A=A_M\)。在 \(\operatorname{Lie}D\) 的非零 \(A\) 权中选一条开射线 \(\alpha\)，取同向全部权空间之和 \(\mathfrak n^+\)，反向为 \(\mathfrak n^-\)。这两个空间由整个 \(L\)-母保持，真实图作用已经包含其中。选有限图不变的非退化不变型 \(\kappa\)，在导代数上可取 Killing 型。两空间遂互为对偶。特别不能只在拆域上对其中一组绝对根应用迹公式。

对 \(j:U\to X\) 及几何 Frobenius \(F\) 记
\[
    a_j^\pm(c)=\dim H^j(\bar X,j_*\mathfrak n_b^\pm)_{F_{\rm ss}=c},
       \qquad P=H^1(\bar X,j_*\operatorname{Lie}(D)_{B=-1,\tau})
                                               _{F_{\rm ss}=a}.
\]
\(P_{\pm\alpha}\) 沿同一射线取权，\(j_*\) 是普通直像。\(F_{\rm ss}=c\) 为广义特征空间。假设有一个辅助全裂处的半单框具有 R69 (69.3) 的条件，即 \(\mu\) 中央化一份包含 \(\operatorname{Ad}(b(F_i)_{\rm ss})\) 在 \(1,Q_i^{\pm1}\) 的全部特征空间的局部 Lie 子代数。这里 \(Q_i=q^{\deg i}\)。于是有
\[
     \mathfrak g=(\operatorname{Lie}D)^{b},\qquad
     V_q=\{x:\operatorname{Ad}(b(\gamma))x=q^{\deg\gamma}x
                                                 \ \forall\gamma\}
                     \ \subset \mathfrak z_{\operatorname{Lie}D}(\mu)
\]
其中包含关系对两者均成立。确只需用那一处的局部包含。按 \(\tau\) 的纯零性，两个空间分别为 \(\tau\) 不变部中 \(B\) 权零、二的部分。令 \(e=d\phi(E_{12})\)。在 \(\mu\) 中央化代数内用 \(\mathfrak{sl}_2\) 分解，得
\[
      0\longrightarrow \operatorname{Lie} I_G(\Psi)
        \longrightarrow \mathfrak g\xrightarrow{[-,e]} V_q
        \longrightarrow0 .                                        \tag{59.1}
\]
此处 \(I_G\) 如 N055，包含保持 \(\mu\) 的条件。中心差仅在零权。其非零正负 \(A\) 权的维数成对相等。

沿任意一般横截的额外次数扭，以零为正、极为负。由曲线迹公式和中间延拓对偶，
\[
 \operatorname{ord}\frac{L(0,\mathfrak n_b^+)}{L(1,\mathfrak n_b^+)}
    =\sum_{j=0}^2(-1)^{j+1}\big(a_j^+(1)-a_j^+(q)\big),
       \qquad a_j^+(q)=a_{2-j}^-(1).
\]
式子可在每一不同的 \(A\) 权上先算。频率成正倍数只改变局部横截坐标的非零导数，不改阶数。几何不变量上的次数作用半单，因 \(b\) 是半单参数且实扭与原像交换。零次上同调在 \(1,q\) 的两项恰为 \(\mathfrak g,V_q\) 的射线分量。故零次和二次合并为零，由 (59.1)。对一次上同调，先对 \(\tau\) 用 [Weil II 的纯性](https://www.numdam.org/item/PMIHES_1980__52__137_0/)。\(B\) 权 \(k\) 在扭后给绝对值 \(q^{(1+k)/2}\)，故取一须 \(k=-1\)，并在原系统取特征值 \(a\)。这给出完整比值的阶数
\[
                               \dim P_{\alpha}-\dim P_{-\alpha}.
\]

在 \(v\) 记 \(\xi_v\) 为 WD 化后的有限惯性，\(t_v\) 为半单 Frobenius，\(N_v\) 为降元。设
\(h_c(W)=\dim(W^{\xi_v})^{t_v=c}\)，\(h_c^{N_v}(W)=\dim(W^{\xi_v}\cap\ker\operatorname{ad}N_v)^{t_v=c}\)。
普通 \(j_*\) 在坏处正取后一种核。故由 (58.3) 在有限例外集 \(S\) 外的球因子有向总阶数
\[
        g_\alpha^S=\dim P_{\alpha}-\dim P_{-\alpha}
           +\sum_{v\in S}\big(h_1^{N_v}(\mathfrak n^+)
                                   -h_{Q_v}^{N_v}(\mathfrak n^+)\big).
                                                                    \tag{59.2}
\]
删除处的号来自删掉
\(\det(1-Q_v^{-1}t_v)/\det(1-t_v)\)。每个 \(A\) 权均由 \(\Gamma_F\) 保持，实际惯性和 Frobenius 采用含图的表示，半单特征值不要求来自单条绝对根。

## 2　例外处的有序差

在旧处取 R80 的一份保留位置，商母 \(\widehat D'\subset\widehat M\)，幺根及相反 Lie 代数为 \(\mathfrak u',\bar{\mathfrak u}'\)。将有限惯性、半单 Frobenius 和 \(A\) 同时对齐到该母框。令 \(X_+=\mathfrak n^+\cap\mathfrak u'\)，\(Y_+=\mathfrak n^+\cap\bar{\mathfrak u}'\)。则 \(\mathfrak n^+=X_+\oplus Y_+\)。两项均对半单 Weil 头稳定，不要求对 \(N_v\) 稳定。因为实际图保两旗及 \(A\)，反射线对应的两个空间依次与 \(Y_+,X_+\) 完美配对，在有限惯性不动部仍然如此。

按 R80 (80.5) 的切向定义，记 \(U_\pm\) 为 \((t_v=Q_v^{-1})\) 向量模掉 \(t_v=1\) 经 \(\operatorname{ad}N_v\) 的像，在两射线的份额，均先取有限惯性不动。正向的秩核公式和反向商的对偶给
\[
 \begin{aligned}
  \dim U_+&=h_{Q_v^{-1}}(\mathfrak n^+)-h_1(\mathfrak n^+)
                                      +h_1^{N_v}(\mathfrak n^+),\\
  \dim U_-&=h_{Q_v}^{N_v}(\mathfrak n^+).
 \end{aligned}
\]
因此
\[
 \begin{aligned}
 m_+&=h_1(Y_+)+h_{Q_v^{-1}}(X_+)-h_{Q_v^{-1}}(\mathfrak n^+)
                                                +\dim U_+,\\
 m_-&=h_1(X_+)+h_{Q_v}(Y_+)-h_{Q_v}(\mathfrak n^+)
                                                +\dim U_-,\\
 m_+-m_-&=L_{v,\alpha}+h_1^{N_v}(\mathfrak n^+)
                                      -h_{Q_v}^{N_v}(\mathfrak n^+),\\
 L_{v,\alpha}&=h_{Q_v^{-1}}(X_+)+h_{Q_v}(X_+)-2h_1(X_+).
 \end{aligned}                                                       \tag{59.3}
\]
Frobenius 若在一根轨道上只作循环且返回值为 \(u\)，求 \(h_c\) 会得到 \(\mathbf1_{u=c^r}\)，其中 \(r\) 是轨道长。故直接按绝对根条数乘 \(r\) 一般错误。相对 EP 辅助处完全分裂，直接取 R82 (82.4)–(82.5)。

按参数侧固定底的定义，(59.2)–(59.3) 合并给
\[
               \Delta_\alpha=g_\alpha^S+
                                \sum_{v\in S} L_{v,\alpha}.         \tag{59.4}
\]
在实际侧，若使用原 L122 §三 的 Plancherel–Artin 除子及联合分次格箭头，这个数也就是该射线的有序次数增量。确在各实际超尖母中心的不动实空间，沿同一局部有向射线的全部绝对权先合在一起，取 \(\xi_v\) 不动后读 \(t_v\) 的特征值 \(u\)，各个
\[
             \frac{(1-Q_v^{-1}u)(1-Q_v^{-1}u^{-1})}
                           {(1-u)(1-u^{-1})}
\]
在横截线上的阶数和即 \(L_{v,\alpha}\)。若数条局部射线落到同一全域方向，须将各条局部因子相乘。使用实际秩一公式、SG93 的位置过滤和 T77 的齐次箭头时，这些次数才是实际 Hilbert 级数的联合系数。本篇没有以单墙阶数替代联合位置过滤。

## 3　固定部分的全域符号

在 \(A\) 的零权，\(\operatorname{Lie}D\) 限制为 \(\operatorname{Lie}\widehat M\)，且 \(B\) 作用即 \(h\)，因 \(\mu\in\mathfrak a\)。故
\[
       P^A=H^1\big(\bar X,j_*(\operatorname{Lie}\widehat M)_{h=-1,\tau}\big)
                           _{F_{\rm ss}=a},
       \qquad \det(P^A)(s)=\epsilon_{\Psi_M}(s).                     \tag{59.5}
\]
\(\Psi_M=(\tau,\phi)\) 为去掉实扭后的母参数。\(s\) 在 (55.1) 中取升，右边经伴随作用读取。证明可直接用原 R23。在此给出外图所需的核对。

对偶根代数 Killing 型保所有图自同构。\(h=-1\) 上 \(\kappa(e,[\, ,\,])\) 非退化交替，因 \(\operatorname{ad}e\) 将权负一同构到权一。它还保整个 \(\tau\)，连同其图作用。故一次中间延拓的配对在广义 \(a\) 空间非退化对称。将母伴随表示按 \(I_M(\Psi_M)\)、Weil 群、轴分解为 \(\lambda\otimes\rho\otimes\operatorname{Sym}^j\) 的重数和，三者相交换。仅奇 \(j\) 有权负一，且一次。非自对偶项同其对偶项行列式抵消。自对偶项中 \(\lambda\) 辛时行列式一，\(\lambda,\rho\) 皆正交时重数空间交替、维数偶。剩下 \(\lambda\) 正交而 \(\rho\) 辛的项，函数方程根数为 \((-1)^{\dim H^1(\bar X,j_*\rho)_{F_{\rm ss}=a}}\)，因曲线 \(L\) 函数中心点的阶数正是此维数。故行列式为 R23 的符号。没有限制 \(\rho\) 的有限惯性阶或拆域分歧。中心字或共同导盖的换升均不改此式。

## 4　有限检验

另以有限环枚举检查 [N058](N058-unramified-outer-scattering.md) (58.2)。在 \(\mathbf F_{q_0^2}[\varpi]/\varpi^m\) 分别列表计算 \(Y\) 的迹及 \(X\) 的范数，比较
\(\operatorname{Tr}Y=-\varpi^{m\bmod 2}X\bar X\)，再换回 Haar 体积。\(q_0=2\) 至 \(m=7\)，\(q_0=3\) 至 \(m=4\)，\(q_0=5\) 至 \(m=3\) 共十四层的体积及分母乘回后的系数与 (58.2) 一致。特征二的前七层含零层为 \(1,2,16,32,256,512,4096,8192\)。检验另计 N054 的四次根网格，只作为低阶核对。一般证明见各条正文。

