# R234　对任一完整椭圆温和参数，先在分裂群上取得一件平方可积表示

设 \(G/k\) 分裂、中心连通。令 \(\Phi=(u,\iota)\) 为 R226 所记的完整温和参数，\(\dim C_D(\Phi)=\dim Z(D)\)，称为椭圆。则在 R200 的存在输入下，
\[
 \mathcal T_G(r(\Phi))\ne\varnothing .
\]
在所有内型上若有该标记的温和表示，它必平方可积模中心。

## 1　唯一完成及其方向

[Gan–Harris–Sawin，刊本 Theorem 1.2、Corollary 1.3](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/local-parameters-of-supercuspidal-representations/10EEB98855332F11F5555C45665BBA5F) 给实际温和表示的本质温和完成。若需在本处辨认幺正性，正实部分的中央方向由 FS 中央字及相应的等源检测，所以该完成为温和。唯一性也见 R226 §1。任何非离散温和成员由真 Levi 中平方可积幺正归诱给出，按抛诱相容，母完成推高就是同一份 \(\Phi\)。真 Levi 的正维额外中央方向矛盾。这是 **椭圆推出离散**，反向尚待证。也可在 R226 总量归纳中只对真 Levi 使用完成结论。

## 2　取得平方可积的超尖支撑

在 \(C_K(u)^\circ\) 中取包含 \(\iota\) 对角的极大环面 \(T\)。置 \(\widehat M=C_D(T)\)，则
\[
                   C_{\widehat M}(u)^\circ=Z(\widehat M)^\circ .
\]
确在 \(K\) 内的中央化群单位分量恰为 \(T\)，而 \(T\) 中央于 \(\widehat M\)。分裂 \(M\) 中心仍连通，故 R200 给该 \(u\) 的实际幺正超尖 \(\tau_0\)。将 \(\iota\) 正对角所给的未歧正实扭记为 \(z_0\)，令 \(\tau=\tau_0 z_0\)，它在 \(G\) 的中心上幺正，且推高半单同态恰为 \(r(\Phi)\)。

以下是 cc9b/R3276 用于分裂群的情形，重列所需论证。用 [Gan–Lomelí §6 Theorem 6.1](https://pure.mpg.de/rest/items/item_3185258_2/component/file_3451109/content#page=26) 及 [Li-Huerta Theorems A、C](https://arxiv.org/abs/2301.09711)，在 \(M\) 的各相邻秩一群上应用。可先取超尖的全域化并用真局部参数的半单相容，再把未歧字作为秩一变量，环境的中央扭不改两向交织的除子。若超尖中央字需要有限化，先对母作幺正未歧扭，移回后仍为同一有理函数恒等。绝对的 Haar 常数不影响除子。对任意 \(P\) 有 Levi \(M\)，秩一分解给出 \(\mu_P\) 的除子为在 \(\mathfrak g^\vee/\mathfrak m^\vee\) 全部正负根上的 Artin \(\gamma(0)\) 乘积除子。

这里任一 WD 模的 \(\gamma\) 除子可用其半单 Weil 模。取 \(Q=V^I/(\ker N)^I\)，则对偶中的相应商为 \(Q^\vee|\cdot|^{-1}\)，在 \(L(1,V^\vee)/L(0,V)\) 中两边的修正行列式之比只差可逆 Laurent 单项式，因为是在比较 \(1-A\) 与 \(1-A^{-1}\)。\(\epsilon\) 也无除子。故不需要独立地辨认全域化所得的 \(N\)。

对 \(L\) 群表示 \(E\) 写 \(d_i(E)=\dim\operatorname{Hom}_{W_k}(|\cdot|^i,E\circ r)\)，其中母用母半单值。按有界 Weil 不可约与 \({\rm Sym}^a\) 分解伴随表示，有
\[
        (d_0-d_1)(\mathfrak g^\vee)=\dim C_D(\Phi).
\]
只有平凡 Weil 因子的偶次串有贡献，非零偶次串的两项相消。对母群同样得 \(\dim C_{\widehat M}(u)\)，因为扭在母的中心。所有非母根空间的中央权均非零，故在该点每一经过该点的一次因子确贡献一阶。按极点为正计总阶，得
\[
  {\rm pole}_{\tau}\mu_P
       = \dim C_{\widehat M}(u)-\dim C_D(\Phi)
       = \dim Z(\widehat M)-\dim Z(D).
\]
[Heiermann，§§3.4、8.7 及推论](https://arxiv.org/abs/math/0212303) 的最大阶判据给出以 \((M,\tau)\) 为超尖支撑的平方可积模中心表示。在 \(M=G\) 时直接取 \(\tau_0\)。抛诱相容即给所需的标记。未从这个判据推断整个诱导的每个组成均温和。
