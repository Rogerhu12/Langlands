# T229　从双向一列到逐严格公式，只需最小的开列读取

本条给 T228 走到 cc9b R3324 (J8) 的精确逻辑。把仍要几何验证的输入列为 (A)、(B)。尤其不把弱类内的普通恒等当成严格来源的恒等。亦不需 R3266、R3269 中恢复任意两批增强之间的全部算子或余有限地点的表。

## 1　反方向诱导作源

保留 T228 的资料，给定允许增强 $\alpha_v$。在 $x_v$ 的实际母上取相应 $\tau_{\alpha_v}$，设
\[
 I_v^-(\alpha_v)=i_{\bar P_v}^{J_v}(\tau_{\alpha_v}\nu^{x_v}),\qquad
 D_v(\alpha_v)=\operatorname{soc}
                       i_{P_v}^{J_v}(\tau_{\alpha_v}\nu^{x_v}).
\]
则 $I_v^-$ 的最大半单商恰为 $D_v$ 一次。由 [Dat–Helm–Kurinczuk–Moss, Cor. 1.3](https://arxiv.org/abs/2203.04929)，到任一简单 $\pi$ 的 Hom 是
$\operatorname{Hom}_{M_v}(\tau_{\alpha_v}\nu^{x_v},r_{P_v}\pi)$。
非零时 $r_{P_v}\pi$ 含所给极端指数，且 $\pi$ 的头由诱导相容已知。T202 §2 给此绝对值的广义本征和恰为一个简单对象，故同时为子及商，且 $\pi=D_v$。反向 $D_v$ 有所需 Jacquet 组成一次，故 Hom 一维。不同母名给不同 $D_v$。此证明不需假定所有相同半单头的实际普通成员均被极端指数读到。

令 $V$ 含全部非球及非分裂处，外取指定球件 $\pi^V$。对每份严格 $\sigma\in\mathscr E_r$ 记
\[
 M_\sigma(\alpha)=\operatorname{Hom}_{J(\mathbb A)}
 ((\boxtimes_{v\in V} I_v^-(\alpha_v))\boxtimes\pi^V,
                           \mathscr H_{\rm cusp,\sigma}^{J}).
\]


取真实尖点空间中的严格块，包括重数空间上可能的全广义部分。它作为点群模半单，因每层尖谱有限且有正定形式。由上段 $\dim M_\sigma(\alpha)$ 恰为所问严格重数。外部球件在分裂连通中心模板上按 T205 约定，分裂幺名由 T202 §3 为指定泛件。于是 R198 给中性模板上 $\dim M_\sigma(\mathbf1)=1$。

## 2　足够的两项输入

(A) 在每个实部母，几何给出从允许 $\operatorname{Irr}(A_v,h_v)$ 到 T227 (227.2) 权非零的实际 $\tau$ 的单射，保持幺名且满足
\[
                         l_{\tau_{\alpha_v}}\ \ge\ \dim \alpha_v .
                                                                 \tag{229.1}
\]
cc9b R3164 (7′) 的正则表式足够，不需其 (E294) 全分支等式。实际上若得到 (7′) 各普通同调的分解，把所有次数直接求和即得 (229.1) 等号。未要求先知道内型全有序局部特征标表。只求上面单射时，即使有额外权零成员，也不妨碍下述论证。

(B) 写 $A_V=\prod_v A_v$，$Q_\alpha=\boxtimes_v\alpha_v$，$S=S_\sigma$ 经 $j_V$ 作用。只需在所给内型及分裂模板间，对 $z\in(Q_\alpha^\vee)^S$、$w\in Q_\alpha^S$ 的基构造线性箭头
\[
 C(z):M_\sigma(\mathbf1)\to M_\sigma(\alpha),\qquad
 B(w):M_\sigma(\alpha)\to M_\sigma(\mathbf1)
\]
满足
\[
                 B(w)C(z)= z(w)\operatorname{id}.
                                                                 \tag{229.2}
\]
可将右边同时乘同一个非零标量。这里第二个箭头只须在第一个箭头的像之和上定义。


说明 (B) 在开列证明里准确用到的内容。若已有 cc9b R3265 (E381) 及 R3266 §一 的一般基本层紧箭头读取、相应的有限有理母投影与真实尖谱闭合，则 $C(z)$ 就是张量 $Q_\alpha$ 的一批开列。$B(w)$ 取张量 $Q_\alpha^\vee$ 的反向开列，再预合成余评价
$\mathbf1\to Q_\alpha^\vee\otimes Q_\alpha$。
由两批作用与卷积相容，复合是 $w\otimes z$ 在余评价上作闭收缩。其值在 $\sigma$ 为 $z(w)$。空层若只有一维，则任何正则闭游程在该层即为这个标量，无需额外证明中间层上游程均已半单。加荷时，取基本升 $\omega_v\in X^*(Z(\widehat G))$ 延拓各 $h_v$，其和限制到 $Z$ 为零，减去一处该和后仍延拓原 $h_v$ 且总荷为零。反向取相反基本升。由 $C_{\widehat G}(\sigma)=S Z(\widehat G)$，上述不变向量就是全中央化群的不变向量。几何输入仅在这两次改层的实际箭头及其收缩上需要。

要由一般闭合的环境函数构造上述开列，可对 $C_{\widehat G}(\sigma)$ 固定向量用 R174 §4 的全域闭轨延拓，环境表可用张幂和直和包含所需有限张量。这个代数步骤本身不能代替几何对读或输出在实际普通尖谱内的证明。若仅已知 R174 (174.5) 对闭合零关系的应用，则仍需验证 (B) 的带内型输出版本。

## 3　消去所有正差


不变空间的自然配对非退化，由有限群平均。取对偶基 $z_i,w_j$，及 $0\ne a\in M_\sigma(\mathbf1)$。由 (229.2)，$C(z_i)a$ 线性无关。故
\[
                   \dim M_\sigma(\alpha)
                         \ge \dim Q_\alpha^{S_\sigma}.           \tag{229.3}
\]
对所有命中来源及全部增强，左边乘 $\prod_v l_{\tau_{\alpha_v}}$，右边乘 $\prod_v\dim\alpha_v$。由 (A)，逐项仍不小于。左边总和至多为 (228.1) 左侧，因严格块在普通尖谱上的重数相加、且不同局部增强给不同张量。右边总和恰为 (228.1) 右侧。故每一个差均为零，得到
\[
 \boxed{m_{{\rm disc},J,\sigma}
             \left(\bigotimes'_vD_v(\alpha_v)\right)
        =m_{{\rm cusp},J,\sigma}
             \left(\bigotimes'_vD_v(\alpha_v)\right)
        =\dim\left(\bigotimes_v j_v^*\alpha_v\right)^{S_\sigma}.}
                                                                 \tag{229.4}
\]
若相应预测维数正，各处 (229.1) 都自动为等号，额外正权成员不再有普通极端贡献。对分裂模板若已有 T205 普通式，也可单用该式的加权总和，仍须验证其对应的权是 (A) 所需正权。在 T228 走法下不需要这一额外辨认。

