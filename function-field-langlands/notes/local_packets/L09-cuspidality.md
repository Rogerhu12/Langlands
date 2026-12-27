# L09  用有序 Fourier 式识别超尖增强、Aubert 对偶与中心号

沿 L08 的输入。另用复数域连通群广义 Springer 分类，以及 [Solleveld, Proposition 4.1 和 Theorem 4.2](https://arxiv.org/pdf/2106.03196) 在连通群、非零分次参数的情形。这是纯几何分解输入，本文不用该文 Theorem 5.4(a) 的一般局部 Langlands 对应假设。

## 1  温标签与对偶 IC 基

对给定 \(V,C\) 写 \(b_{z,\rho}\) 为单纯等变 perverse 层 \({\rm IC}(\overline{Cz},\rho)\) 的对偶基向量，\(\ell_{z,\rho}\) 为未移位茎中 \(\rho\) 的交错重数泛函。因茎矩阵按闭包关系三角，
\[
 b_{z,\rho}=(-1)^{\dim Cz}\ell_{z,\rho}
                 +\sum_{Cz\subsetneq\overline{Cz'}}
                         c_{z',\rho'}\ell_{z',\rho'} .
 \tag{42}
\]
L01 §6 表明 \(\mathcal J b_{z,\rho}\) 的首项是实际 Langlands 商，系数为 \((-1)^{\dim Cz}\)，其余具有严格较短实指数。若 \(z=X\) 为有界完成的开轨，\(d=\dim V\)，则 \(\mathcal J b_{X,\rho}=(-1)^d\Theta_{\pi_\rho}\)。这里没有假定其它 \(b_{z,\rho}\) 全都给普通不可约。

设 \(\pi_\rho\) 温，令 \(\pi_\rho^\star\) 如 L08。由 (39)，\(\mathcal D_J\mathcal J b_{X,\rho}\) 为另一份 \(\mathcal J b_{Z,\eta}\) 乘符号。具体标签由 \(\mathfrak F\) 的单纯对象置换之转置和 \(\Delta_R\) 扭给出。用到复锥 Fourier–Sato 变换经维数移位后是 perverse 等价，在当前有限轨道上所有等变层均为 monodromic。Aubert 把普通不可约送到带号不可约，故 (42) 的所有低项总和为零，而且
\[
  \boxed{\quad
     \pi_\rho^\star=J_{Z,\eta},\qquad
     \mathcal J b_{Z,\eta}=(-1)^{\dim CZ}\Theta_{J_{Z,\eta}}.
  \quad} \tag{43}
\]
这给所有温件的 Aubert 对偶逐件标签。特别 \(\pi_\rho^\star\) 温当且仅当对偶的单纯层仍有开支撑。\(V^\vee\) 的有界完成由原轴反向而来，故其唯一开轨确为温轨。

## 2  连通群中的开轨判据

令 \(\Phi=(u,\iota)\) 椭圆，\(L=R^\circ\) 为连通半单群，\(H=h_\iota\)。记 \(L_0=C_L(H)\)，\(V=\mathfrak l_2,\ V^\vee=\mathfrak l_{-2}\)。\(X=d\iota(e)\) distinguished，\(Y=d\iota(f)\)。对 \(\eta\in\operatorname{Irr}(\pi_0 C_L(X))\)，以三元组计算分量群。断言
\[
 \boxed{\quad
 \mathfrak F\,{\rm IC}(L_0X,\eta)
      \text{ 在 }V^\vee\text{ 有开支撑}
 \quad\Longleftrightarrow\quad
 (LX,\eta)\text{ 在 }L\text{ 是广义 Springer 超尖对}.
 \quad} \tag{44}
\]
可同样用逆 Fourier，因为取负由分次环面实现。

### 2.1  真母诱导的开轨不可能在对偶端仍为开轨

若 \((LX,\eta)\) 非超尖，取其真母上的广义 Springer 支撑 \(L_1,\mathcal E\)。Solleveld 上述定理取 \(\sigma=H,\ r=1,\ \sigma_0=0\)，给 \({\rm IC}(L_0X,\eta)\) 为相应分次广义 Springer 复形的直和项，差一个移位不影响支撑。这复形按 \(H\) 不动的 \(P_1\) 型旗簇各连通分支分解，每一分支是 \(L_0\) 的单轨。其一项由
\[
           \{(\mathfrak p,Z):\ H\in\mathfrak p,\ 
                                  Z\in\mathfrak p\cap V\}
\]
上物件沿 \(Z\) 推前。在每一旗上该物件从 Levi 商的权二部拉回，沿 \(\mathfrak n_{\mathfrak p}\cap V\) 常值。取其中确实含有所需直和项的一份。它的旗分支有某一 \(\mathfrak p\) 含 \(X\)。该项 Fourier 后只可能支在同一份旗中的
\[
                      W\in\mathfrak p\cap V^\vee ,
\]
因为纤维方向上先对幺根变换，得到其正交补条件。

在同一 \(L_0\) 旗轨上不能有另一 \(\mathfrak p'\) 含 \(Y\)。证明如下。用与三元组相容的紧实形，使 \(X^*=Y\)，\(H=[X,Y]\) 自伴。对 \(H\) 不动的抛物，取其与紧对合相对的 Levi，\(H\) 在该 Levi 中。取该 Levi 的自伴中央元素 \(b\)，使正幺根权严格正。若 \(X\in\mathfrak p\)，不变正定型给
\[
                 B(H,b)=B([X,Y],b)
                     =\sum_{j>0} j\,\|X_j\|^2>0 .
 \tag{45}
\]
若等号，则 \(X\) 在真 Levi 内，\(b\) 同时交换三元组，违背 distinguished。若 \(Y\in\mathfrak p\) 同理为负号。沿旗轨搬运时按同一 Levi 中心坐标取 \(b\)。两份 Levi 提升只差幺根共轭，因 \(H\) 在抛物中，配对 \(B(H,b)\) 只依 Levi 商中的两个投影。故同一 \(L_0\) 旗轨上配对恒定，矛盾。因此 Fourier 后没有 \(Y\) 处支撑。

### 2.2  真母分次诱导生成的子范畴在 Fourier 下封闭

为证明反向，记 \(\mathscr P_+\) 为由所有来自 \(L\) 的真 Levi 的分次广义 Springer 复形生成的厚三角子范畴，负分次类似。由上述分解定理，它们的单纯 perverse 成分都来自真 Levi。此处对一般 \(z\in V\) 用 \(\sigma_0=H-h_z\)。若 \(\sigma_0\ne0\)，其在 \(L\) 的中央化群为真 Levi，随后在其中取广义 Springer 支撑，仍是真 Levi。若 \(\sigma_0=0\)，则 \(z\) 已在开轨。故 \(\mathscr P_+\) 包含所有非开轨的单纯对象，而开轨上只缺超尖对。因为各分次广义 Springer 复形半单，其余单纯对象不能由这些对象经锥、移位、直和项得到。这也可按 perverse 上同调取 Jordan–Hölder 成分看出。

对每个 \(H\) 不动的真抛物分支，分次诱导与 Fourier 变换交换到对偶分次诱导，允许整体移位。逐旗验证即可。先把母的物件沿 \(\mathfrak p\cap V\to(\mathfrak p/\mathfrak n)\cap V\) 拉回，延零到 \(V\)。沿核的 Fourier 支在正交补，沿母方向作母的 Fourier，余下方向为常值。基底旗簇射影，故与沿旗推前交换。对偶母上的任意所得复形由单纯 perverse 对象生成，其中每个都是母内某一分次广义 Springer 复形的直和项。再诱到 \(L\) 时仍属 \(\mathscr P_-\)。具体，分次诱导传递性由把一份嵌套旗先忘内旗、再忘外旗得到。固定外旗分支和内旗分支，等于总旗簇 \(H\) 不动部分若干开闭分支之并。最终的超尖底群包含在原真母内。因而 \(\mathfrak F(\mathscr P_+)\subseteq\mathscr P_-\)，反向同理。若开轨超尖对象 Fourier 后非开，则其逆像属 \(\mathscr P_+\)，矛盾。这证明 (44)。

## 3  真实超尖判据

对上面椭圆 \(\Phi\)，若 \(R\) 不连通，\(\rho\) 限到 \(C_{R^\circ}(\iota)\) 的不可约成分由有限群 Clifford 理论互相共轭，超尖性同时成立或不成立。忘去额外分量与 Fourier 交换。因此 (44) 适用于 \(\rho\) 的全部这些成分。另一方面，平方可积 \(\pi_\rho\) 的 Aubert 对偶温当且仅当 \(\pi_\rho\) 超尖。必要性是 L03 的反旗 Casselman 论证，充分性是定义。由 (43) 得
\[
 \boxed{\quad
 \pi_\rho\text{ 超尖}\ \Longleftrightarrow\
      \Phi\text{ 椭圆且 }\rho|_{C_{R^\circ}(\iota)}
           \text{ 的各成分是广义 Springer 超尖增强}.
 \quad} \tag{46}
\]
这里 \(\pi_\rho\) 限温件，非椭圆头不离散。对任意不分歧实扭先去掉该扭。

## 4  超尖对的中央号

对连通半单群 \(L\) 的广义 Springer 超尖对 \((LX,\eta)\)，有
\[
                    \eta(h_X(-1))=(-1)^{\operatorname{rk}L}.
 \tag{47}
\]
等式右端作为标量。可拉至单连覆盖逐简单因子计算，超尖性由幺根与旗簇不变而保持。这里列出所用分类与奇偶计算，经典部分可对照 [Shoji §12.3](https://www.numdam.org/article/AST_1988__168__61_0.pdf)，Spin 与例外部分见 [Digne–Lehrer–Michel 附录的类表](https://intlpress.com/site/pub/files/_fulltext/journals/pamq/2014/0010/0003/PAMQ-2014-0010-0003-a003.pdf) 及其所引 Lusztig 分类。各表只取半单支持为一的幂零对。

* \({\rm SL}_n\) 取正则幂零及本原 \(\mu_n\) 字，\(h_X(-1)=(-1)^{n-1}I\)，给 \((-1)^{n-1}\)。
* \({\rm Sp}_{2n}\) 取 \(n=d(d+1)/2\) 与 \(2,4,\ldots,2d\) 阶梯。中心元同时取所有块的负号，交替超尖字的负项数为 \(\lceil d/2\rceil\)，与 \(n\) 同奇偶。
* 从 \({\rm SO}_N\) 来的 Spin 超尖对要求 \(N=d^2\)，块全奇，\(h_X(-1)\) 在正交商为一，且 \(\lfloor d^2/2\rfloor\) 偶。
* 在 Spin 覆盖核上非平凡时，\(N=k(k+1)/2\)。若 \(k=2u\)，块为 \(4i-1\)。若 \(k=2u-1\)，块为 \(4i-3\)，均取 \(1\le i\le u\)。对奇块 \(b=2m+1\)，正交余特征坐标为 \(2,4,\ldots,2m\)，在 Spin 中的 \(-1\) 像为核元的 \(m(m+1)/2=(b^2-1)/8\) 次幂。这由 Spin 余特征格是整数坐标和为偶直接得到。两种阶梯的幂和模二分别为 \(u(u+1)/2\) 与 \(u(u+3)/2\)，和相应的 \(\lfloor N/2\rfloor\) 同奇偶。
* \(G_2,F_4,E_8\) 的超尖幂零分别为 \(G_2(a_1),F_4(a_3),E_8(a_7)\)。它们为偶分次，群中心平凡，秩偶。\(E_6\) 的 \(E_6(a_3)\) 亦偶分次，三阶中心不能有非平凡二阶元。
* \(E_7\) 的超尖幂零是 \(E_7(a_5)\)，实际单连中心字非平凡。Bourbaki 编号的 \(h_X/2\) 为第 4 和第 7 基本余权之和。模余根格，非零坐标是第 2、5、7 位，可由 Cartan 矩阵模二直接解得。因此 \(h_X(-1)\) 正是非平凡中心元，给 \(-1\)。

## 5  全温件的中心号与反温有效性

按半单秩归纳证 L08 式 (41)。对超尖件由 (46)、(47)，因 \(a_\pi=\dim Z(D)^\circ\)，正得所求。对具有幺正真母超尖支撑的温件，写成从此支撑归一诱导的组成，用 L02 的 (13) 限制增强。完整参数正是母完整参数推高，因半单头的有界完成唯一。母上 \(\iota(-1)\) 的作用由归纳给出。\(a\) 是 \(C_D(u)^\circ\) 的秩，过包含 \(u\) 的 Levi 不变，实际超尖秩也不变，故取回同式。

余下温件的超尖支撑非幺正，故 Aubert 对偶非温。式 (43) 给真母的参数 \(Z,\eta\)。在等变 Fourier 变换中，中央元 \(H(-1)\) 在两侧分次空间上都作用平凡，故同一标量作用穿过变换。它在 \(\Delta_R\) 上的值为一。在 \(Z\) 端，\((-H)(-1)=H(-1)\)，剥去 \(-H-h_Z\) 的连通中央方向后就是 \(h_Z(-1)\)。因此 \(\rho(H(-1))=\eta(h_Z(-1))\)。按真母归纳，后者是 \((-1)^{a+a_{\pi^\star}}\)。Aubert 与 Hermitian 对偶不改变超尖母的分裂中心维数，得 (41)。

于是 L08 (40) 化为
\[
             M_{\psi^\dagger,J}(\pi^\star)
                   \simeq (\Delta_R d)\otimes M_{\psi,J}(\pi)
               \qquad\text{于整数虚表示群}. \tag{48}
\]
特别若原参数温，则 \(d=1\)，反温参数的所有虚增强均为有效不可约，标号为温增强扭 \(\Delta_R\) 后沿 Aubert 对偶搬运。尚未由此证明每个反温载体幺化，一般双轴同时非平凡时的有效性仍需论证。
