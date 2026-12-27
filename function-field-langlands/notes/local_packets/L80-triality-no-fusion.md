# L80  三次试旋共轭在 \(E_6\) 内无额外融合

沿 L79。记 \(n\) 为阶三的试旋代表，\(L_x=C_K(x)\)。以下证明
\[
   g,g'\in L_x n^j\ (j=1,2),\quad g,g'\ {\rm ss},\quad g\sim_K g'
                           \ \Longrightarrow\ g\sim_{L_x}g'.          \tag{217}
\]

## 1  不动极大环面及可能的低端搬运

记 \(A=T^\rho{}^\circ\)，\(T\) 为 L79 标准极大环面。\(\mathfrak a_\mathbb R\) 由 \(\alpha_4,\alpha_2+\alpha_3+\alpha_5\) 张成，根与余根按平方二识别。先取 \(j=1\)。用 \(L_x\) 中的稳定 Borel 对将 \(g\) 搬到 \(Tn\)，再用 \((1-\rho)T\) 的扭共轭搬到
\[
                         g(q)=\exp(2\pi i q)n,\qquad
                                    q\in\mathfrak a_\mathbb C.
\]
这里用 [Steinberg 的稳定 Borel 对定理，见 Proposition 18](https://arxiv.org/pdf/math/0204275#page=6)。

在低端 \(L_x\) 共轭下，允许对 \(q\) 作以下变换。

1. \(\mathfrak a\) 内折叠 \(G_2\) 根系的有限反射群。简单反射由 \(s_4\) 和 \(s_2s_3s_5\) 给出，后者三个因子通勤。取标准根代表即可与 \(n\) 通勤。
2. \(q\) 加任一 \(E_6\) 余根格向量在 \(\mathfrak a\) 的正交投影。确可先加整周期，再用 \((1-\rho)T\) 消去其正交补。因此折叠长根 \(\alpha\) 和折叠短根 \(\beta\) 本身都可作平移，分别取一个固定根及一个三循环根的投影即可。

折叠长、短根的平方分别为 \(2,2/3\)。把反射与上列平移相合，得在所有以下实超平面的反射：
\[
                   (\alpha,q)\in\mathbb Z,\qquad
                   3(\beta,q)\in\mathbb Z .
                                                                       \tag{218}
\]
它们是一个仿射 Weyl 群的全套镜面。可直接看成根系 \(\{\alpha,3\beta\}\) 的仿射反射，故各点可搬到一份闭 alcove。

## 2  高端无新壁

对实 \(q\) 计算 \(\operatorname{Ad}g(q)\) 的一特征空间。在 \(D_4\) 的 24 个根中，6 个固定即折叠长根，有 18 个作三元轨，投影给 6 个折叠短根各三次。固定根空间的 \(n\) 作用都是一，因阶三 Tits 号。其余三元轨给同一根值乘全部三次单位根。Cartan 不变部秩二。

在 \(E_6\) 的另 48 个根中，均为三元轨，12 个投影零，36 个投影为上述短根各六次。这些数字在 [triality_plane.py](triality_plane.py) 最后两段直接按根与 \(\alpha_4,\alpha_2+\alpha_3+\alpha_5\) 的配对枚举。投影零的四个三元轨恒各有一根不变向量。其余仍只在 (218) 的短壁增大不变维数。

因此在 (218) 补集中，\(g(q)\) 的中央化群维数正好 \(2+4=6\)，为 \(K\) 中正则半单元。可在 \(C_K(A)\) 内一次性将 \(n\) 共轭到 \(T\)，因 \(C_K(A)\) 是连通 Levi。取共轭后的 \(n=\exp(2\pi i b)\)，\(b\) 为有理余标。于是每个低开 alcove 的整片 \(q+b\) 不碰 \(E_6\) 的任何仿射根墙，故同在一个高开 alcove，闭包同在一个高闭 alcove。因 \(K\) 单连，每个紧半单共轭类在后者中只占一点。先将两份 \(q\) 用 §1 搬到同一个低闭 alcove 即证 (217) 的实情形。

复情形在 \(A\times A\) 上验证。每个高 Weyl 元所给的共轭条件是一组单项式方程，常数为单位根，解为有限多个扭点平移的子环面，紧点稠密。低端 (218) 所给的等价是有限个闭条件之并，因为有限反射群及平移群模 \(A\) 原周期均有限。于是实情形推出复情形。\(j=2\) 取逆即得。

## 3  诱导环面的正规补全

置
\[
       \widehat B_*=(K\times\mathbb G_m)/\Delta\mu_3,\qquad
        D=\operatorname{im}\mathbb G_m,\qquad
          L'=L_xD,\qquad x'=xD .
\]
可选择 \(\mu_3\) 粘合方向，使 \(X_*(x')=\mathbb Z^3\) 且由 \(n\) 循环置换。确给 \(e_i\) 赋值
\((u_i,1/3)\)，则整格由 \(u_i-u_j\) 及被动整余标加上此升生成。
再除 \(x[2]\) 所得的格是 \(\mathbb Z^3+\frac12\ker(\sum:\mathbb Z^3\to\mathbb Z)\)。乘二后为坐标和为偶的子格，有置换基
\[
                         (1,1,0),\ (0,1,1),\ (1,0,1) .
\]
因此
\[
   L'_{\rm der}=\operatorname{Spin}_8,\quad Z(L')=x',\quad
   L'/L'_{\rm der}=x'/x[2]
\]
后两个环面的余标格均为置换格。给定三次循环扩张 \(E/F\)，以 \(n\) 作截面，则 \(L'\rtimes C_3\) 是一份准裂 \(B\) 的 \(L\)-群有限图部分，其物理导群单连，中心与交换商均为指自 \(E\) 的诱导环面。这里不需要指定某个局部根号。\(L'\) 中央扭移可按商环面类域论逐份实现。注意
\[
               Z(L')^{\langle n\rangle}=D,\qquad
         Z(L')^{\langle n\rangle}\twoheadrightarrow
                                (L'/L'_{\rm der})^{\langle n\rangle}
\]
后一个满射因两端连通且等源。

在指定非幺陪集 \(L'n^j\) 内，(217) 同样适用于 \(\widehat B_*\) 共轭与 \(L'\) 共轭。先按 \(\widehat B_*/K\) 对齐 \(D\) 坐标，余项在 \(K\) 中共轭即可。因此带一份指定的试旋平面、\(\Gamma^+\) 在其上平凡且另一生成元作用为指定 \(\rho\) 的高标记，在以下条件下恰对应低端完整球弱类：

* \(\Gamma^+\) 上逐元半单值在 \(L'\) 中共轭；
* 两个非幺陪集上逐元半单值在 \(\widehat B_*\) 中共轭。

严格等价仍用 \(L'\) 共轭，故不误除图作用。取其低端参数 \(\alpha\)，设高端为 \(\gamma\)。若模中心椭圆，则
\[
 \begin{split}
   |C_{L_x}(\gamma)|&=3|\mathcal S_\alpha(B)|,\\
   \left|\operatorname{im}\bigl(\operatorname{Spin}_8^{{\rm Ad}\gamma}
                      \to {\rm PSO}_8\bigr)\right|
                          &=|\mathcal S_\alpha(B)|,
       \qquad \mathcal S_\alpha(B)= C_{L'}(\alpha)/D .
 \end{split}                                                           \tag{219}
\]
第一式因 \(L'=L_xD\)、\(L_x\cap D=Z(K)\)。第二式用上列不动满射，使每一中央化元乘 \(D\) 后落在导群；导群中心在试旋下的不动元只有一。故如 R3114 末项，此时带精细轴的加权和一旦给出，权自动相消。
