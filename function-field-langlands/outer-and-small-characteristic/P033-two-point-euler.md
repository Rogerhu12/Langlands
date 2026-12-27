# P033　任意超尖在 \(\mathbf P^1\) 两端的精确 Euler 迹

将 [P032](P032-closed-depth-euler.md) 的幺元提取用于两点情形。原处用超尖矩阵系数。在原处的楼上计算多项式格的余不变迹，可见另一处的谱分布在拓扑幺幂集内支于幺幂元。核心是一个同时适应两端、在任意面稳定子下不变的截断。无须在第三处另加超尖。

## 1　结论

令 \(\mathbf G/\mathbf F_q\) 分裂半单单连，\(F=\mathbf F_q(t)\)，\(k_0=\mathbf F_q((t))\)，\(k_\infty=\mathbf F_q((s))\)，\(s=t^{-1}\)。令 \(K_z\) 为标准超特殊群，任取相容的 Haar 量，令各中间位置 \(K_z\) 的体积为一。写
\[
 \mathscr H_\pi=\operatorname{Hom}_{G_0}\left(
              \pi,\mathcal A_{\rm cusp}^{\prod_{z\ne0,\infty}K_z}
                                                  \right),\qquad
        D_\pi(h)=\operatorname{tr}_{\mathscr H_\pi} h ,
\]
这里 \(\pi\) 为 \(G_0=\mathbf G(k_0)\) 的任意不可约超尖。取 \(G_\infty=\mathbf G(k_\infty)\) 楼上每轨一个闭面 \(\sigma\)，令 \(K_\sigma\) 为逐点稳定子，\(P_\sigma\) 为其 pro-\(p\) 根群核，\(\overline G_\sigma=K_\sigma/P_\sigma\)。则
\[
 \boxed{\quad
  \sum_{[\sigma]}(-1)^{\dim\sigma}
       \frac{1}{|\overline G_\sigma|}
       \sum_{u\in\overline G_\sigma\ {\rm 幺幂}}
            \operatorname{tr}\bigl(u\mid\mathscr H_\pi^{P_\sigma}\bigr)
      =e_{G_\infty}\operatorname{vol}([G])d_\pi \ne0 .
   \quad}                                                         \tag{33.1}
\]
其中 \(e_{G_\infty}\) 是 P032 (32.5) 的非零常数，\([G]=\mathbf G(F)\backslash\mathbf G(\mathbb A_F)\)。特别每个这样的 \(\pi\) 均可全域化到一份真实尖点表示，无穷处为深度零、其余中间位置均为球。

## 2　无穷处任一面上的谱迹

令 \(\mathcal V\subset G_\infty\) 如 [N032](N032-unipotent-probe.md) §1，用常值域的一份忠实闭表示。它是拓扑幺幂元的集合。确特征多项式条件给所有特征值都是主单位，故其 \(p^n\) 次幂趋一，矩阵的幺幂部分最终被杀。反向由取幂同样成立。任一这样的点被包含在某个面稳定子中，因它生成的循环群相对紧并在楼上有不动点。

**断言。** \(D_\pi|_{\mathcal V}\) 支于几何幺幂元的有理点集。

取一个 \(K_\sigma\)。用不变性，可将 \(\sigma\) 放在标准公寓中与标准超特殊点相邻的基本闭室内。记 \(I_\infty\) 为相应 Iwahori，取其有限约化为标准 Borel \(B\)。取任意 \(K_\sigma\) 正规的开子群
\[
           K_{\infty,n}\ \subset U\ \subset K_{\infty,1}
                                    \subset I_\infty\subset K_\sigma
\]
其中 \(K_{\infty,j}\) 表示标准主同余群。这样的 \(U\) 给单位邻域基，在 \(K_\sigma\) 中对足小紧开子群取正规核即可。记
\[
 \Gamma_\sigma=\{\gamma\in\mathbf G(\mathbf F_q[t,t^{-1}]):
                                    \gamma_\infty\in K_\sigma\},
 \qquad
 \Gamma_U=\{\gamma\in\Gamma_\sigma:\gamma_\infty\in U\}.
\]
令 \(\Gamma=\mathbf G(\mathbf F_q[s])\)，\(\Gamma_n=\ker(\Gamma\to
             \mathbf G(\mathbf F_q[s]/s^n))\)，于是
\(\Gamma_n\subset\Gamma_U\subset\Gamma_1\)，且
\(\Gamma_U\triangleleft\Gamma_\sigma\)。有
\[
       \Gamma_\sigma/\Gamma_U=K_\sigma/U,\qquad
       \mathscr H_\pi^U\simeq(\pi_{\Gamma_U})^\vee .                \tag{33.2}
\]
确分裂半单单连群由各根群生成，在去零处的阿代尔群中有理点稠密。对有限多个地方的根坐标用弱逼近并在其余位置保持整，直接由 Riemann–Roch 给出。故第一式成立，且零处的整个自守商模型是 \(\Gamma_U\backslash G_0\)。同 [P031](P031-two-point-obstruction.md) §1，每个 \(\Gamma_U\) 不变泛函按右平移给自守模型，实际常数项经零处 Jacquet 模而为零，固定层的尖点函数自动紧支，反向在一处求值。无穷处 \(K_\sigma/U\) 按第一式经有理搬运作用，给出第二式的对偶作用。

为计算 (33.2) 的有限群迹，用 [P030](P030-polynomial-coinvariants.md) §1 的楼系 \(V_\tau=\pi^{U_\tau^{(e)}}\)，并取 \(\Gamma_U\) 余不变。仍只在零次有同调，因为该离散群的紧稳定子交有限，且 \(\pi\) 在其上投射，证明同 P030。这个链复形自然带 \(\Gamma_\sigma/\Gamma_U\) 作用。下面证明可等变地商掉一个正合尾部，使余下复形有限。

## 3　两个公寓的共同高度

取有理点 \(y\in\sigma^\circ\)。以标准的根和原点认同两端公寓的实向量空间，记为 \(\mathcal A\)。在零端标准公寓上定义
\[
                h_y(x)=\max_{\alpha\in\Phi\cup\{0\}}\alpha(x+y).
                                                                    \tag{33.3}
\]
若 \(\gamma\in\Gamma_\sigma\)，且 \(x,x'=\gamma x\) 都在此公寓内，则 \(h_y(x')=h_y(x)\)。确在伴随表示中取 Chevalley 权基，矩阵系数 \(a_{\alpha\beta}\) 可含重数指标。按 [N034](N034-building-unipotent-identity.md) §1 的等变格值，非零项满足
\[
 \begin{split}
    v_0(a_{\alpha\beta})+\alpha(x')&\ge \beta(x),\\
    v_\infty(a_{\alpha\beta})+\alpha(y)&\ge\beta(y).
 \end{split}
\]
格值的等变性只用根群对各权空间的整作用，无须伴随表示忠实或微分无核。因 \(a_{\alpha\beta}\) 为 Laurent 多项式，两个赋值之和非正，故 \(\alpha(x'+y)\ge\beta(x+y)\)。每列有非零项，再用逆矩阵即得等式。

记 \(\Gamma_I=\Gamma\cap\Gamma_\sigma\cap I_\infty\)，最后交在无穷处取。每一零端楼点都能由 \(\Gamma_I\) 搬入标准公寓。确由 Soulé 基本域即 P030 §1，先写作 \(a x\)，\(a\in\Gamma\)，\(x\) 在标准闭优势室 \(\mathcal C\)。把 \(a\) 的常值约化按有限 Bruhat 分解写成 \(b\dot w b'\)，则 \(a=c\dot w b'\)，\(c\in\Gamma_I\)，\(b'\in B(\mathbf F_q)\) 固定 \(x\)。因而 (33.3) 在全楼延为良定义的 \(\Gamma_\sigma\) 不变函数，在整份 \(a\mathcal C\) 上有
\[
                         h_y(ax)=\max_\alpha\alpha(w x+y).
\]
用 \(y\) 分母的公倍数 \(b\) 将楼相容细分到仿射根墙取值在 \(b^{-1}\mathbf Z\)，系数取原开面上的值。这个细分在 \(\Gamma_\sigma\) 下不变，亦不改变带系数链的同调。对整数 \(D\) 足大，尾部 \(h_y\ge D\) 是子复形。商掉此子复形后，按 \(\Gamma_U\) 取的链只余有限多项，因为 \(\Gamma_U\backslash\Gamma\) 有限，而根张满公寓的对偶，(33.3) 的有界部分在每一标记室上有界。

## 4　尾部正合性

取整数 \(E>e+n+2\)。每个带标记 \(a\mathcal C\) 的尾部点满足某个简单根 \(i(x)\ge E\)。确若全部 \(i(x)\le E\)，则根值一致有界，取 \(D\) 更大即可。这里 \(i(x)\) 用 \(x\in\mathcal C\) 表示，跨室的标记识别保持 \(x\) 不变，因 \(\mathcal C\) 是 \(\Gamma\) 基本域。故只须证明尾部与任意非空若干条件 \(i(x)\ge E\) 的交是正合的。由有限子复形族的 Mayer–Vietoris 即得全尾部的正合性。

固定这些条件中的一个 \(i\)，取方向 \(v\) 使 \(i(v)=1\)，其余简单根值为零。沿
\[
                          a x\longmapsto a(x+t'v),\qquad t'\ge0 ,
\]
所有条件保持。特别若 \(h_y(ax)\ge D\)，取实现这一界的根，则 \(\alpha(w x)\ge D-\alpha(y)>0\)，故 \(w^{-1}\alpha\) 正，而 \(\alpha(w v)\ge0\)。对同一 \(x\) 的不同标记，稳定子 \(\Gamma_x\) 沿此前进只增不减。确常值抛物不变，正根上的负幂格增加。这保证投在 \(\Gamma_U\) 商后的挪动良定义。

按 \(a\) 将向量搬回标准室，写
\[
             C_{a,x}=a^{-1}\Gamma_Ua\cap\Gamma_x,\qquad
             C_x^+=\Gamma_1\cap\Gamma_x.
\]
系数即 \((V_{\tau(x)})^{C_{a,x}}\)，且
\[
       \Gamma_n\cap\Gamma_x\ \subset C_{a,x}\subset C_x^+ .
\]
此处不需要 \(\Gamma_U\) 在整个 \(\Gamma\) 内正规，只用 \(\Gamma_n,\Gamma_1\) 在其中正规。对 \(z=x+t'v\)，取前移映射 \(u\mapsto[C_{a,z}]u\)，方括号表示概率平均。到墙时按通常边界映射，离墙时新增的根群层只出现在正根 \(\beta\) 且 \(\beta(v)>0\) 的整墙 \(\beta(z)=N\) 上，所添的一层剩余参数为 \(t^{e-N}\mathbf F_q\)。因 \(N\ge E\)，它在 \(\Gamma_n\cap\Gamma_z\) 中。故离墙时的反向面映射为恒等同构，新增细分墙上更无变化。这样前移确实为上述平均，与改变标记相容。标记若相差一份 \(\Gamma_x\) 元，该元仍在 \(\Gamma_z\) 内，搬运两端平均子群恰互为共轭。

同 P030 §2 的棱柱论证，任一正整数倍的平移在同调上等于恒等。具体将挪动棱柱按像落入的各细分面再切开，在小面上取前移平均，边界两种次序的合成都等于终点边界的平均，故小面相消给链同伦。每个有限支撑循环上只用有限棱柱。

最后该平移终将每个向量杀掉。记 \(N_i\) 为根 \(\beta(v)>0\) 给出的极大抛物幺根。记 \(N_{i,z}\) 的根格为 \(\operatorname{val}\ge-\beta(z)\)，\(N_{i,nv}\) 类似。起点的向量由 \(N_{i,nv}\) 固定，因为
\(\beta(x)-n\beta(v)\ge(E-n)\beta(v)>e\)。有乘积分解
\[
 N_{i,z}=L_{i,z}N_{i,nv},\qquad
 L_{i,z}=\prod_{\beta(v)>0}
      x_\beta\left(\bigoplus_{n\beta(v)<j\le\beta(z)}
                                              \mathbf F_q t^{-j}\right)
                    \ \subset\Gamma_n\cap\Gamma_z .
\]
根格条件对交换子各项可加，故 \(L_{i,z}\) 是群。逐高度作负幂和其余项的三角分解即可，交平凡。这一步的下限要随 \(\beta(v)\) 缩放，不能在所有根上用同一个负整数代替。于是对 \(L_{i,z}\) 平均等于对 \(N_{i,z}\) 平均，后者递增穷尽 \(N_i(k_0)\)，由超尖性终为零。因 \(L_{i,z}\subset C_{a,z}\)，所用的前移平均终为零。故每个有限支撑循环都与零同调，证得尾部正合。

## 5　几何支撑与幺元提取

现在对 (33.2) 在有限商复形上取 Euler 迹。固定 \(a\in K_\sigma/U\)。若在余不变上的迹非零，则某一维中至少有一份面的 \(\Gamma_U\) 轨被 \(a\) 保持。由 \(\Gamma_\sigma\) 代表乘 \(\Gamma_U\) 元，得一份 \(\gamma\in\Gamma_\sigma\) 映至 \(a\) 且在零处稳定一张面。因此 \(\gamma\) 各处均为紧元素，其特征多项式系数为常数。在对偶表示取迹只需换 \(a\) 为逆，结论相同。

故任一支于 \(K_\sigma\) 的测试若在特征多项式为常数的元上为零，就由取足小 \(U\) 得 \(D_\pi\) 为零。各紧元素均落在某一面稳定子内，按共轭及有限开闭分割即得紧元素集上的同一断言。进一步，这些常值特征多项式只允许次数有界的有限阶元，因有限域上特征值的阶有界，Jordan 的幺幂块再由固定 \(p\) 幂杀去。在 \(\mathcal V\) 中只余特征多项式 \((T-1)^{\dim\rho}\)，即幺幂元。这证明 §2 的断言。

在零处取实际的超尖矩阵单位 \(f_\pi\)，令 \(f_\pi(1)=d_\pi\)。其余中间位置取球单位。则
\[
                        D_\pi(h)=\operatorname{tr}R(f_\pi\otimes h\otimes H)
\]
因零处已保证卷积像和伴随像在尖点空间内。这里 \(f_\pi\) 的支撑只须紧，不能直接假设其中的元素各自为紧元素。§§2–4 正是为弥补此处的差别。

按 P032 §§1–7，使用 Gille 定理和刚证得的支撑条件，
\[
             D_\pi(\mathbf1_{\mathcal V} h_0)=D_\pi(h_m)
                              \qquad(m\ \text{充分大}).
\]
对固定的 \(\pi\)，N032 §2 的截断及幺元极限对这个实际矩阵单位仍成立。确其支撑是固定紧集，所需极点次数界、有限层截断和范数界不变，尖点性已由此单位保证。因此上式右端的极限为 (33.1) 的右边，而左端恰为 (33.1) 的左边。

## 6　边界

本式在无穷处给出深度零，在零处可以是任意深的超尖。左端是交错和，不能从非零推断某个预先选定的超特殊点上已有向量，也不能推断有限 Whittaker 周期非零。后续对两端半单标记的比较还须利用几何基本群和有限约化群的表示。

