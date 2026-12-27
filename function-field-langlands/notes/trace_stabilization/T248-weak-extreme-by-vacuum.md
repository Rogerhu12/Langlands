# T248　含单值幺部的真实真空比较与弱类极端公式

用 T247、T228–229，保留这些条文的输入。设
\[
   A_Y=\prod_{v\in Y}\pi_0 C_K(r_v),\quad Q_\alpha=\boxtimes\alpha_v,
   \quad S_\sigma=C_K(\sigma),\quad \Omega=\mathscr E_r .
\]
$\Omega$ 为在 $Y$ 的半单头全命中的严格来源。于是
\[
 \boxed{\quad
 m_{J,\mathscr E}\!\left(\bigotimes'_v D_v(\alpha_v)\right)
       =\sum_{\sigma\in\Omega}
                         \dim(Q_\alpha^{S_\sigma}) .
 \quad}                                                          \tag{248.1}
\]
$D_v(\alpha_v)$ 是 T229 的普通极端子，$S_\sigma$ 在每个 $\alpha_v$ 上通过对齐框后映到 $A_v$，$Y$ 外取给定球件。这里不假设 $\mathscr E$ 在任何地方有椭圆 Weil 头，不假设全域有限像，也不假设任一高端完整温和标号已知。核心的几何读数先给不等式，(248.1) 要用 T228 的总量。

## 1　既有腿上的对偶投影

在 T247 左端，取 $p_v$ 在 $W_v^\vee$ 的任一模粗点的正则矩阵代表 $f_v$。预合成 $p_v$ 在 $T_{W_v}$ 上给 $f_v^\vee$，即逐点转置的对偶矩阵；幺半伴随把评价、余评价及张量交织同时转过去。按 [HP 5.11–5.12](https://math.mit.edu/~sdlh/papers/hp.pdf) 的同处融合及附加腿 Weil 相容，L274 §1 的开矩阵计算仍适用。具体把 $f_v^\vee$ 写成有限和


\[
                         b(1\otimes U(x))a
\]
的代数矩阵系数收缩，取辅助腿中一腿的 Weil 元为单位以安置 $U^\vee|_\Delta$，$\Delta$ 表对角。对偶矩阵交换 $a,b$ 并转置辅助矩阵，故辅助腿若用对偶表示就反转该 Weil 元，复原逐点的矩阵转置。总对角中央权在 $a,b$ 上不改。HP 同一对应的核基变换给这一组分裂 shtuka 上的算子。各运算可在有理上同调群论证，只在传送紧箭头时需要 T245 的完备性。故在 LZ 各 $\sigma$ 块上预合成 $p_v$ 是
\[
                           f_v(\sigma_v(\gamma))^\vee             \tag{248.2}
\]
作用在 $W_v$ 上。$\gamma$ 为该处选定的各 Weil 元。此处不是将 $\sigma_v$ 先半单化。

对标量矩阵同一论证，左端在 $I_0$ 一侧已自动只见命中的 $\Omega$。确任意局部闭游程在普通紧源的 $\mathfrak m$ 零化子上按 $r_v$ 评价，见 T239 §3 和 T245 §3。若 $\sigma_v^{ss}$ 不共轭于 $r_v$，取有限野惯性共同商的一组生成元、驯升及 Frobenius 的元组，两个半单元组的闭轨不同，某个标量不变正则函数值不同。由 (248.2) 高端读真实元组，但不变量在闭轨处取相同值。因此这一 $\sigma$ 块的普通 Hom 为零。也可逐个处理实际出现的 $\sigma$，无须统一所有可能的野商。


对命中的 $\sigma$，同时选框为 T239 §2 的半单元组 $x$。解释同时性。连续 $\ell$ 进像中野惯性有限。驯升 $t$ 的适当幂 $t^m$ 中央化野商且被 Frobenius 按 $q$ 次幂共轭，取算术方向。确先使中央化，Frobenius 关系相差一份野商元，再乘该元的阶即消掉。再乘幂后图像为幺幂，因特征值与其 $q$ 次幂成同一有限集。其对数为 $N$，惯性中央化 $N$，Frobenius 以 $q$ 作用。去掉驯升的 $\exp(N/m)$ 后惯性有限，Frobenius 幺部中央化有限惯性及 $N$。再去掉该幺部得到逐坐标半单元组。删掉的两幺群在原 Zariski 闭包中生成正规幺群，取包含原像之抛物的 Levi 投影直到像闭时二者必消失。各投影保持 Jordan 分解，所得闭轨元组与逐坐标半单元组共轭，因后者本有闭轨。见 cc9b R3256 §一。野商在半单化前后相同，原像的中央化群包含于 $C_v$。

因此在此框中 $S_\sigma$ 同时作用在真实元组及其逐项半单部。T239 §2 的 $\exp(tN_i)x_i$ 曲线论证给 (248.2) 等于指定的 $\widetilde\alpha_v$ 投影的转置。像在 $S_\sigma$ 上正为 $\alpha_v^\vee$。只规定闭轨上的值不足以得到这一步；必须使用同一粗完备矩阵的正则代表。


## 2　普通正下界

在分裂端按 [Lafforgue–Zhu，Proposition 1.2、Remark 1.4](https://arxiv.org/pdf/1811.07976) 取全层相容的 $A_\sigma$，这里记为 $\mathcal A_\sigma$，以免与地方分量群混淆。固定外侧球层，令
\[
                M_\sigma=\operatorname{Hom}_{G_Y}(I_0,\mathcal A_\sigma).
\]
有自然 $S_\sigma/Z$ 作用。$I_0$ 有限生成，有限层相容，故这是有限维诚实空间。全部严格 $\sigma$ 皆为算术椭圆，因为共同球类的伴随表示经 Chebotarev 同构，导槽不变空间为零。对角 $Z(D)$ 的总权为零，因此可用 $S_\sigma$ 代替完整对偶中央化群。由上一节，(247.2) 左边为
\[
          \bigoplus_{\sigma\in\Omega}
                         (M_\sigma\otimes Q_\alpha^\vee)^{S_\sigma}.
                                                                  \tag{248.3}
\]
取不变量和普通 Hom 可交换，因为是有限群平均，且只对诚实箭头使用加法性。

每个 $\sigma\in\Omega$ 满足
\[
                            \dim M_\sigma^{S_\sigma}=1.             \tag{248.4}
\]
确在 LZ 中取空腿，输出为实际分裂真空。由 T229 §1，普通 Hom 恰读每处指定泛件一次，T210 和 R198 即给 (248.4)，此处不使用 (248.1)。特别 $M_\sigma$ 含一份平凡表示。另一边 (247.2) 按 T229 §1 的反标准最大商引理，当 $n=0$ 时维数为 (248.1) 左边，$n\ne0$ 时为零。因此得到


\[
 m_{J,\mathscr E}\!\left(\bigotimes'_v D_v(\alpha_v)\right)
   \ \ge\ \mathbf1_{n=0}\,
 m_{J,\mathscr E}\!\left(\bigotimes'_v D_v(\alpha_v)\right)
 =\sum_{\sigma\in\Omega} \dim(M_\sigma\otimes Q_\alpha^\vee)^{S_\sigma}
 \ \ge\ \sum_{\sigma\in\Omega}\dim(Q_\alpha^{S_\sigma}).          \tag{248.5}
\]
这条下界不需要 T228 的谱总量及其树比较。

## 3　总量强迫每项等号

在所有允许 $\alpha$ 上乘 $\prod_v\dim\alpha_v$ 求和。T241 (241.4) 及 T223 实部母的中心荷对应给 T229 (A) 等号和全部正权表。于是 T228 (228.1) 表明 (248.5) 首尾加权和相等。权全正，故每一不等式都是等式，得 (248.1)。特别预测非零的元组必有 $n=0$。若直接采用 L285 (566) 已知每个有限像最小母的移位零，也得到同一结论，但上述证明并未以此为输入。

再记一个逐严格结果。将 $M_\sigma$ 的 $S_\sigma$ 不变线以外的部分记为 $M'_\sigma$。由每项等号，
\[
        (M'_\sigma\otimes Q_\alpha^\vee)^{S_\sigma}=0
                  \qquad(\text{每个允许的 }J,\alpha).             \tag{248.6}
\]
并未断言 $M'_\sigma$ 整体为零，因 $j_Y:S_\sigma\to A_Y$ 可有核。若改以某个含不变线的全域开列作计算，只有在其输出权形同 $Q_\alpha$ 时才可直接使用 (248.6)。

