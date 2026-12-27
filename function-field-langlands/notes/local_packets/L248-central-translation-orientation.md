# L248　固定目标盘的编号，从中央余标直接读商线的实指数

本条处理 R172–174 中最容易改变结论的符号。办法是把几何约定写在点的定义上，右侧只算实际中央平移，连 Levi 上任意半单参数的标签约定都可省去。记 \(k=\mathbf f_q((z))\)，\(q\) 为此地方的剩余基数，\(\Phi\) 为几何 Frobenius，\(|z|=q^{-1}\)。取 HHS 的 \(P=MN\)，\(\xi_P=\det(\operatorname{Ad}|\mathfrak n)\)。写
\[
  \mu:\mathbf G_m\longrightarrow Z(M),\quad
  \mu=\sum_{\beta\in\Phi(\widehat N)}\beta,\qquad
  d=\langle \xi_P,\mu\rangle=\langle2\rho_G,\mu\rangle.
\]
第一式将对偶根看作物理余根。分裂模板的内型不改变这个有理中央余标，因为 \(P\) 定义在 \(k\) 上，\(M\) 的内差在中心上作用平凡。\(d\) 偶，因 \(\mu\) 属余根格。下文不依赖 \(N\) 本身分裂。

## 1　定义核及正负

约定 \(p_1\) 为源，\(p_2\) 为靶。给盘上两个框 \(\alpha_i:\mathcal E_i\to{\bf1}\)，用
\[
           \alpha_2 f\alpha_1^{-1},\qquad
                    f:\mathcal E_1\dashrightarrow\mathcal E_2
\]
在 \(L^+G\backslash LG/L^+G\) 的类编号。固定**目标**盘框所见为源格。正的 \(\mu\) 代表 \(\mu(\xi)\)，\(\xi\) 为腿处局部方程。这是 FS VI.1.6–9、VI.2 的局部双陪集与 [LH](https://math.mit.edu/~sdlh/papers/gl_fs.pdf) §1.2 末盘固定约定。

秩一正单位修改是 \(\mathcal O\hookrightarrow\mathcal O(x)\)。目标的 Kottwitz 指标较源减少一，因 [HHS](https://arxiv.org/abs/2409.07363) 396–400 明定 \(\kappa(\mathcal O(1))=-1\)。FS.txt 17460–17465 的标准表示测试也将 \(\mathcal O(-1/n)\hookrightarrow\mathcal O^n\) 视作正单位修改。须留意 FS.txt 16616 附近 IX.3.1 开头用 \(b\in B(G,\mu)\) 的字面写法，与所引 [Scholze–Weinstein, Berkeley Lectures, Def. 24.1.1 及 Prop. 24.1.2](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf) 明写的 \(b\in B(G,\mu^{-1}),\ \kappa(b)=-\mu^\natural\) 有符号差别。以下均按点的定义验算。若某一谱编号预先按另一端读盘，用 FS VI.12.1 的协变张量自同构交换两框。它只对整套输出作统一 Chevalley 重编号及一次内共轭。

让 \(V\) 是此编号下对应 Schubert 顶 \(\mu\) 的单位化 Satake 核的表示。其中心荷为零，因 \(\mu\) 属余根格。令 \(l\) 是 \(M\) 上中央修改 \(\mu\) 的一维 Satake 表示。在合腿和取矩阵小式中，若整体改过编号，使用一起重编号的 \(V,l\) 及全部张量态射。R172 纯性只需左侧表示在中心上平凡，右侧指数在 §3 直接计算。

## 2　商的方向与两个移位

在源束给定 \(P\) 约化时，按目标格的 \(P\) 度数分层。FS VI.3.1 给下闭段，故最低层是普通闭限制 \(i^*\) 的**商**。源格用目标框看时它的度数为 \(d\)，反向目标格用源框看时为 \(-d\)。前一说法可由权凸包直接判别，\(\xi_P\) 对不在 \(M\) 的每条简单余根严格正，故 \(\mu\) 的限制表示中该极端权层为一条线。后一说法亦可用 \(\xi_P\) 所给最高权线的格指数取负。固定终端 \(P\) 框后积分源的幺根，是 FS VI.7.13 的 \(Rp_!q^*\) 在前一度上，因而
\[
              (Rp_!q^*\mathcal S_V)[d]
                        =\mathcal S_l\otimes L_d
              \quad\text{在这一个指标上}.
\]
若源指标为 \(\alpha\)，靶指标为 \(\alpha-\mu\)。HHS 2.1.2、2.1.4–7 规定移位 \([\langle \xi_P,\alpha\rangle]\)，加上上式的未规范化 \([-d]\) 正得 \([\langle \xi_P,\alpha-\mu\rangle]\)。在此约定下不需再对 \(l\) 取逆。下面核算 \(L_d\) 和模字。

## 3　中央线的具体 Weil 作用

在 \(M\) 上，\(T_l\) 所用的点支撑是中央平移。若目标固定，源为
\[
                      \mathcal E_2\otimes\mu_*\mathcal O(-x).
\]
记 \(u:W_k\to k^\times\) 为右挠子
\[
          \mathrm{BC}(\mathcal O(1))\setminus\{0\}
               \longrightarrow \mathrm{Div}^1,\qquad f\longmapsto (f=0)
\]
的单值字。按 [FS](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) II.2.4 及 IV.7 开头（FS.txt 2849–2899、7870–7885），几何 Frobenius 下
\[
                 \operatorname{val}(u(\Phi))=+1,\qquad
                 \operatorname{val}(u(I_k))=0.                    \tag{506}
\]
验算如下。令 \(C\) 为完备代数闭包，取几何点的右作用。对 \(\Phi\) 在剩余常数域为 \(q^{-1}\) 次幂的域自同构，覆盖 \(\operatorname{Spd}C\) 上补偿常数域变化的环自同构为 \(a\mapsto(\Phi a)^q\)。取截面
\[
                    f=\sum_{i\in\mathbf Z} z^i y^{q^{-i}},
\]
\(z\) 是曲线变量，在作用系数时固定。右移后
\[
                f_{\Phi}=\sum_i z^i(\Phi y)^{q^{1-i}}
                         =z\,\Phi(f).
\]

在由 \(k\hookrightarrow C\) 给出的点，\(\Phi\) 单独作用于系数保持零除子，故 \(\Phi(f)/f\in k^\times\)，且为单位。确各环域的 Gauss 范数不变，而 \(k^\times\) 中非单位的 Gauss 范数不为一。惯性无需补偿常数，也得单位。这说明了 (506)，不借用抽象约定中 reciprocity 一词的方向。

现在固定靶为 \(\mu_*\mathcal O(1)\)，源的平凡框是同构 \({\bf1}\to\mu_*(\mathcal O(1)(-x))\)，由 \(f\) 给出。换 \(f\) 为 \(fu\) 即把此框右乘 \(\mu(u)\)。若 \(Y\) 为普通 \(M(k)\) 左表示，其相伴层以右框挠子定义，
\[
      [i\circ a,y]=[i,Y(a)y].
\]
故 \(T_l j_{M,!}Y\) 在该靶上的 Weil 作用是 \(Y(\mu(u(w)))\)。对角锚腿取 \(l^{-1}\) 和恒等 Weil 元，闭合 \(l\) 的一次移动，得到 \(Y\) 上**正向**中央平移。它在每个 \(\mathcal O/\varpi^n\) 上相同，在整 \(Y\) 上也有同一个真实算子。单位化 \(l\) 本身无 Tate 类，因为 \(M\) 内的点轨道维数零且 \(\mu\) 中央。

特别，对 R174 中的 \(\eta=\tau|\cdot|^x\)，由第二伴随预合这个算子后在 \(\eta^{K_M}\) 上是字
\[
                  \chi_{\rm geom}(w)=\omega_\eta(\mu(u(w))),
       \qquad |\chi_{\rm geom}(\Phi)|=q^{-\langle\mu,x\rangle}.
                                                               \tag{507}
\]
最后一个绝对值按固定复嵌入。它只用 \(\tau\) 的幺正中心字。(507) 已足够 R172，故可将 R172–174 中所有 \(l\circ m\) 换成这个字，也无需以 FS 与 Genestier–Lafforgue 在非平凡参数的相容校准此处。

## 4　消去剩余 Tate 类

有两种核算。第一种沿 R173 §5，只在分裂的单位主系用兼容性。DHKM [2203.04929](https://arxiv.org/abs/2203.04929) §3.1 首段明确解释 FS IX.7.3 的非正规化与 cyclotomic 修正换到归一诱导后相消。单位参数在统一 Chevalley 约定下仍为单位。(173.1) 的单元组满小式是左右两个封闭算子构成的标量，施于这个诱导并在球线上用各整约化判零即可。这里只需单位参数的中心作用，亦可在固定层的投射项上取 L245 的中心乘子消除模层。

第二种直接在 Satake 纤维函子上算。以 \(s(a)\) 记 cohomological grading 在通常第 \(m\) 次上作用 \(a^m\) 的余标。FS VI.11.1（11894–11923、12012–12024、12240–12253）未去除 Tate 类时，保次数递增滤过的 Borel 的每一简单根作用由 \(H^2(\mathbf P^1)\to H^0(\mathbf P^1)\) 的秩一模型给出，次数 \(-2\)，Weil 作用为 \(\mathcal O(1)\)。故 \(\Phi\) 的该内作用为 \(\operatorname{Ad}s(q^{1/2})\)，因每个简单根上的倍数为 \(q^{-1}\)。解除此内作用的群映射在半直积上为
\[
           (g,w)\longmapsto
           (g s(q^{\deg(w)/2}),w).
\]
故对平凡钉 Weil 部的 \(V\)，未去 Tate 的纤维函子在第 \(m\) 次上为几何 Frobenius 特征 \(q^{m/2}\)，惯性平凡。即使以另一个中心提升写该内作用，中心在本 \(V\) 上平凡。取 Borel 常数项，次数 \(d\) 是 \(CT_B[d]\) 在最高指标上贡献的普通第 \(d\) 次上同调，见 FS VI.7.13、VI.11 开头的 \(F\) 与常数项认同。通过 \(P\) 分解该项，\(l\) 自身在 \(M\) 内为第零次，故 §2 的 \(L_d\) 正是 \(\mathcal O(-d/2)\)，几何 Frobenius 特征 \(q^{d/2}\)。

源端 HHS 的 \(\Delta_P^{1/2}\) 与靶端同名层的比由中央修改给出，按 §3 的框算为 \(\delta_P^{1/2}(\mu(u(w)))\)，在 \(\Phi\) 上为 \(q^{-d/2}\)，惯性平凡。正好消掉 \(L_d\)。该计算在 \(M^{\rm ab}\) 上作，适用于每个连通分支，因 HHS 2.1.4 在各分支上都用同一个字。内型无附加标量，FS VI.11.1 内差不改变钉作用，实际的中央余标、\(\xi_P\) 及相伴层与分裂模板的计算相同。上面两种方法均得 \(c=1\)。直接计算的优点是同时核对位移、Tate 类和 (507) 的正指数。

## 5　局部与全域的两端

LH 2174–2208、2300–2348 明定近 \(z=0\) 层框 \(\psi:\mathcal G\to{\bf1}\)，远端拟等源 \(\delta:\mathcal G\dashrightarrow{\bf1}\)。由于 \({\rm rad}\circ\tau=q{\rm rad}\)（1250），在未与别腿同 Frobenius 轨道的代表盘上，近端无修改区间延续到源，远端无修改区间延续到靶，修改是 \(\mathcal G\to\tau^*\mathcal G\)。若 FS IX.3.2 按穿孔盘的 \(\mathcal E_b\to{\bf1}\) 写出同构，则采用其逆来写 §1 的 \(f\)，而 \(p_1\) 的 \(K\) 及 \(p_2\) 的完整框仍在原处。这与 LH §§1.2、5.2、6.1 固定末盘的 Grassmannian 相同。

空修改的相对坐标为
\[
                           g=\delta\psi^{-1}\bmod K.
\]
完整框变 \(\delta\mapsto h\delta\) 给左平移；层框变 \(\psi\mapsto a\psi\) 给 \(g\mapsto ga^{-1}\)，在基点函数的推前上为 \(R(a)f(g)=f(ga)\)。因此左等变的 \(d_k(1_K)=k\) 作为右卷积是 \(R(\check k)\)。真空粘合在全域给 \(\Gamma gK K^v\)，因为近端格在补集平凡化中的向量正是 \(\delta\psi^{-1}\)。对普通有限层在 \(\pi^\vee\) 上转置后出 \(\pi(k)\)。没有在 (507) 上多取一次逆，亦没有对 \(\gamma\) 作逐元取逆。

多腿合并处只用卷积相容的相对同调比较，不能将两个不同的碰撞模空间逐点相等作为理由。LH §6.6 的比较在末端框上做，FS IX.3.2 的证明将异 Frobenius 轨比较沿融合延拓。框交换若采用，需在每个张量对象和每个系数态射上一起做。整套重编号后全域的共同标记可为 \(\pi^\vee\) 的通常标记或其统一 Chevalley 像，R172 的纯性和全域闭轨提取不因这一选择改变。
