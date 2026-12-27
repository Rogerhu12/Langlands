# T02　对每一组根的墙项稳定化

使用 T01 记号。此处是纯对偶群和线性代数计算，不引用尚未建立的全局稳定化。动机来自 [Arthur, Endoscopic L-functions, §3–4](https://personal.math.ubc.ca/~cass/arthur/pdf/endoscopic-L.pdf)，其 Theorem 5 针对未分歧 $L$ 函数。以下把它所用的中心指数计算直接施于深平移边界的局部根。

## 一　单根组的恒等式

记 $Z_J=Z(\widehat J)^\Gamma$，允许其不连通。$L$ 是 $G$ 的 $F$-Levi。$L'$ 是 $L$ 的椭圆内窥数据，写在 $\mathcal L'\subset{}^LL$ 中。先固定它的一个代表 $s_L$，使定义数据的局部平凡中心余循环取值于 $Z(\widehat G)$。这个选取由
$$
 \ker^1(F,Z(\widehat G))\ \simeq\ \ker^1(F,Z(\widehat L))
$$
保证。证明是 Arthur §3 Lemma 2 的同一论证。两中心之商的特征格由未出现于 Levi 的简单根给出置换模，所有固定点的商环面连通，置换模的对偶环面的局部平凡一次上同调由 Shapiro 和 Chebotarev 消失。故此论证适用于函数域。后续每个扩张写成
$$
 s=s_L z,\quad z\in Z_L/Z_G,\qquad
 \widehat H_s=Z_{\widehat G}(s)^0,\qquad
 \mathcal H_s=\widehat H_s\,\mathcal L'.
$$
这里是**带固定 Levi 嵌入的**扩张，绝不能在此处再模去共轭。取包含 $s_L$ 的共同对偶环面。局部辅助点假设对有关数据完全分裂，故可逐条使用绝对根。

取 $d=\dim \mathfrak a_L^G$ 条 $\widehat G$ 的根 $B$，其限制在 $\operatorname{Lie}(Z_L/Z_G)$ 上线性无关。记
$$
 K_B(G,L)=\ker\left(Z_L/Z_G\xrightarrow{(\beta)_{\beta\in B}}
                     (\mathbf C^\times)^B\right).
$$
这映射在单位分支上为满同态且核有限。$B\subset R(\widehat H_s)$ 等价于 $\beta(z)=\beta(s_L)^{-1}$ 同时成立，恰有 $|K_B(G,L)|$ 个解。每个解自动使 $H_s$ 椭圆。因为 $Z_{H_s}\subset Z_{L'}$，$L'$ 椭圆给 $Z_{L'}^0=Z_L^0$，$B$ 又杀掉这连通中心模去 $Z_G^0$ 后的一切切方向。

写 $a=|Z_{L'}/Z_L|$，$b_s=|Z_{H_s}/Z_G|$。考察
$$
 Z_L/Z_G\subset Z_{L'}/Z_G\twoheadrightarrow Z_{L'}/Z_{H_s}.
$$
第一箭头指数 $a$，第二箭头核阶 $b_s$。所列 $B$ 在第一项上已满，第二箭头的核又被 $B$ 消去，故
$$
 |K_B(H_s,L')|=\frac{a}{b_s}|K_B(G,L)|,\qquad
 \iota_{L'}(G,H_s)=\frac a{b_s}.                         \tag{1}
$$
若需 $z$-对，将辅助的共同诱导中心同时商去，根全在其上平凡。以上等式先对原对偶中心计算，避免未经说明地把辅助中心格的体积也当成一。

由 (1) 对任一数 $A_B$ 有
$$
 A_B=\sum_{\substack{s=s_L z\\ B\subset R(\widehat H_s)}}
       \iota_{L'}(G,H_s)\,
       \frac{A_B}{|K_B(H_s,L')|}.                         \tag{2}
$$
这就是稳定系数。对每个实际满秩根组，把原表达式除以相应的 $|K_B|$。它在 $L'=L$ 时也给出减去所有真内窥项后的稳定余项。公式不假设 $Z_L$ 或 $Z_{L'}$ 连通。

## 二　辅助点 Weyl 求和

在共同分裂环面中固定 $t$，取权 $\chi$ 和一般正 $\lambda$。记 $W=W(G_v,T)$，$W_s=W(H_{s,v},T)$。T01 的未除目标重数的单个根组系数为
$$
 A_B=(-1)^d\sum_{\substack{x\in W\\xt=\chi}}
 \prod_{\beta\in B_x^+}\operatorname{sgn}(r_\beta)
 1_{\{r_\beta\langle a,b_\beta\rangle<0\}},
 \qquad j^*x^{-1}\lambda=\sum_{\beta\in B_x^+} r_\beta b_\beta ,
$$
其中 $B_x^+$ 表示把 $B$ 中各对根按 $x\beta>0$ 定向，只对 $t^\beta=1$ 的根组计算。$a$ 是各群共同选取的边界方向。不可假设上述系数与射线 $\lambda$ 无关。

在 $H_s$ 的转移若由分裂环面上所有 $W_s\backslash W$ 方向组成，写 $u$ 为每个左陪集的代表，取 $u\lambda$ 对 $H_s$ 正。目标为 $u\chi$，局部 Weyl 求和 $y\in W_s$ 满足 $y t=u\chi$。此时 $x=u^{-1}y$ 正好各出现一次，$y^{-1}u\lambda=x^{-1}\lambda$。对 $H_s$ 根的定向与 $x$ 定向相同，因为 $u\lambda$ 与 $\lambda$ 分别确定这两个正系。$Z_L^0=Z_{L'}^0$ 与 $Z_G^0=Z_{H_s}^0$ 给相同投影向量。于是该根组若在 $H_s$ 中可见，所用 $A_B$ 与 $G$ 相同。不能先分别除以 $|W_t^G|$ 与 $|W_t^{H_s}|$ 再做这一步。统一除法要在所有转移方向相加以后。

更一般地若嵌入在辅助点附带中心平移 $\eta_s\in Z(\widehat H_s)$，则应用上述论证时把 $H_s$ 的 Satake 记为 $\eta_s^{-1}t$，测试系数相应乘 $\eta_s^{u(n\lambda+\delta)}$。由于根消去 $\eta_s$，碰撞条件和等式均不变。

## 三　覆盖范围

上述证明只负责根组和相对系数，未把以下三项当作自动成立。

1. 全局相对离散分布在 Levi 上有恰当测度，并在几何与谱侧重标号时具有同一个 $\iota_{L'}(G,H_s)$。
2. 辅助点的分裂强正则平移的真实转移确为上节所列全部方向，且其他地点的选择维持同一比较。
3. 所有终端未知项能从椭圆稳定迹中分离。即使完成通常稳定迹公式，稳定侧的恒等数据仍需独立证明其对应的谱前 Arthur 包与系数。

对第 1 项，算式 (2) 与 Kottwitz 或 Arthur 使用的两层重标号所需相对指数一致。函数域下还要清点 $\ker^1$、内部形式的相关性、中央字格和实际层。对第 2 项，若所有有限个数据在辅助点均分裂，可望用分裂双陪集的轨道积分直接计算。第 3 项另须扭曲或谱几何输入。
