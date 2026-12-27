# T218　域不动组成的扭椭圆消失判据

本条重建 cc9b/R2960。令 $G$ 是分裂模板，$l/k$ 为有限循环扩张，$\theta$ 为生成元。用 $\theta$ 的某个 Weil 提升约定 $\lambda^\theta(w)=\lambda(\tilde\theta^{-1}w\tilde\theta)$。给 $G(l)$ 一份有界半单头 $\lambda$，惯性有限，严格类被 $\theta$ 保持。记
\[
 C=C_{\widehat G}(\lambda),\qquad U\subset C^\circ\text{ 极大环面},
       \qquad \widehat N=C_{\widehat G}(U).
\]
固定含 $U$ 的 $C^\circ$ 正 Borel $B_C$。选 $\xi$ 使 $\operatorname{Ad}(\xi)\lambda^\theta=\lambda$，乘 $C^\circ$ 元使保持 $(U,B_C)$。假定

1. 有 $\theta$ 不动普通件 $V$，其超尖支撑可对齐到 $N$ 的一份超尖 $\sigma$，标记与 $\lambda$ 作为 $\widehat N$ 内的参数相同。
2. 存在 $\widehat G$ 中非中央的 $v\in X_*(U)_\mathbf Q$，同时由 $N_C(U,B_C)$ 和 $\xi$ 固定。

则 $V$ 的任一域实施者在扭椭圆强正则开集上的扭迹为零。特别，当 $[C^\circ,C^\circ]\ne1$，第二条件自动满足，取 $B_C$ 的正协根和即可。

## 1　条件一的常用来源

若 $\lambda$ 下无普通超尖，且所有真 Levi 已知有界头的普通超尖必有椭圆头，则条件一对每个成员均成立。任取实际超尖支撑，设母为 $N'$。由归诱相容，把 $\lambda$ 在 $\widehat G$ 中调成来自 $\widehat N'$，由闭嵌入知母头也有界。


由母内椭圆性，$Z(\widehat N')^\circ$ 在 $C^\circ$ 极大，否则更大环面中央化 $Z(\widehat N')^\circ$，仍在 $\widehat N'$ 中。经 $C^\circ$ 搬至 $U$ 得所需对齐。亦有 $Z(\widehat N)^\circ=U$，因为它含 $U$ 且逐点中央化 $\lambda$。只用连通中心部分，不须将 $C$ 全部假为连通。

## 2　零墙

母 $\sigma$ 的中心字幺正，因母头有界。超尖故幺正，归一抛诱皆完全可约。对给定母支撑，在每个包含 $N$ 的环境中，归一幺正诱导不依所选抛物。可沿未歧一般变量用可逆交织，固定紧开载体上的迹为 Laurent 多项式，有限长字符独立及幺正完全可约给该点的同构。

用共同分裂环面位置，实际相对 Weyl 群等于对偶 $N_{\widehat G}(U)/\widehat N$。保持母的精确参数共轭类的子群为 $N_C(U)/C_C(U)$，因可用 $\widehat N$ 乘子把对齐提高为逐点中央化。实际稳定子 $W_\sigma$ 含在此子群。断言
\[
                    W_\sigma^0=W(C^\circ,U).                  \tag{218.1}
\]
左方为该点 Plancherel 零墙群。确在每条非零相对根的正射线，取所有对应根空间，即 $N$ 的相邻秩一扩大中的一个对偶幺根代数 $\mathfrak n$。$\mathfrak n^{\lambda(W_l)}$ 正是 $\operatorname{Lie}(C^\circ)$ 在这条正射线上全部 $U$ 权空间。其非零等价于有一个 $C^\circ$ 根。


这里根的射线及反射可统一在一份环境 Weyl 不变实内积下识别。对偶根是原根的正倍，向母中心方向的正交投影仍在同一射线；一个非零根在母中心上的核决定包含母的那一相邻扩大。T217 (217.1) 遂给零墙与 $C^\circ$ 根墙相同，也给零墙的反射一定保持 $\sigma$。二者作为 $U$ 上的保距反射，固定超平面相同即相同，得 (218.1)。

## 3　引到同一真母

令 $\widehat M=C_{\widehat G}(v)$。因 $v$ 非中央，$M$ 是真 Levi，选抛物链 $N\subset M\subsetneq G$。对 $W_\sigma$ 的每个元素，先在 $N_C(U)$ 取代表，再乘 $W_\sigma^0$ 使之保持 $B_C$。由条件二，新代表固定 $v$，故在 $W(M,N)$。于是
\[
  W_{\sigma,M}=W_\sigma\cap W(M,N)
       \longrightarrow W_\sigma/W_\sigma^0
\]
满射。其核 $W_\sigma^0\cap W(M,N)$ 正是 $W_{\sigma,M}^0$。这是有限 Weyl 群于 $v$ 的稳定子由过 $v$ 的根墙反射生成，结合 (218.1) 在 $M$ 内再用一次，或将 $v$ 搬进闭正室后直接用其面。

因此由 T217 §3，以下自然单射为同构
\[
      \operatorname{End}_M(i_N^M\sigma)
              \xrightarrow{\ \sim\ } \operatorname{End}_G(i_N^G\sigma).
\]
单射来自非零表示的抛诱不为零及正合性，同构来自维数相同。按两端完全可约，比较矩阵分块，知每个 $i_N^M\sigma$ 的不可约组成 $\tau$ 诱到 $G$ 仍不可约，不同组成诱起后仍不同。


## 4　域作用

写 $V=i_M^G\tau$。由域不动和超尖支撑唯一性，有相对 Weyl 元 $w$ 把 $\sigma^\theta$ 送到 $\sigma$。在对偶群内给其代表乘一份 $\widehat N$ 元调齐参数，得到 $N_C(U)\xi$ 中的元。在左再乘 $W_\sigma^0$ 使其保 $B_C$，并不改变普通件的对齐。所得元素固定 $v$，故相应 Weyl 搬运已在 $M$ 中。因而 $i_N^M(\sigma^\theta)\simeq i_N^M\sigma$，$\tau^\theta$ 仍在同一母诱导内。由 §3 的不同性，$\tau^\theta\simeq\tau$。

故 $V$ 的域实施者可由 $\tau$ 上的域实施者诱起，至多差标量。扭强正则椭圆点在 $P_M(l)\backslash G(l)$ 无固定有理旗。否则搬进 $P_M(l)\theta$，以幺根高过滤逐次消掉幺根项。各层须解 $1-\operatorname{Ad}(m)\theta$ 的方程，$m$ 为扭点的母投影，算子可逆，因相应的循环积作用没有不动向量，后者由强正则及半单元和母投影在束内几何共轭得出。于是扭中央化含 $M$ 的非中央分裂方向，矛盾。由 T214 末段旗空间的开闭分割，扭迹在该开集为零。

上述论证既不要求任何 $R$ 群乘子平凡，也不要求各个母增强已与普通件一一对应。只用实际支撑、T217 的零墙和交换代数维数。

