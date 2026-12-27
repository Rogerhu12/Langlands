# T233　直接算出内型符号及椭圆谱作用的移位奇偶

在 T222、T225、T226 的条件下，实际上
\[
                      s(J)=e(J)=(-1)^{\mathrm{rk}_k G-\mathrm{rk}_k J},
                    \qquad n_\eta\in2\mathbb Z.                  \tag{233.1}
\]
只在李代数上对未歧降下的根轨作二次 Gauss 求和。无需选择 Coxeter 参数校准，也不需引用 Weil 指标对内扭的抽象比较。底域 $k=\mathbf F_q((\varpi))$，$p$ 奇，导 Killing 型在 Chevalley 格上完美，$B_0$ 取 T226 §4 的内扭相容型，在分裂中心方向另取单位型。取加法字 $\psi$ 的导子为 $\mathcal O_k$，即在 $\mathcal O_k$ 平凡，在 $\varpi^{-1}\mathcal O_k$ 非平凡。

## 1　归一化二次积分

T226 §4 已将 $s(J)$ 识别为 $a_J(n)/a_G(n)$ 的相位，$n$ 充分大，$a$ 按正 Haar 和
$\psi(\varpi^{-2n}B_0(X,X))$ 计算。可选任意小格盒，因离开零点的差在大 $n$ 时积分为零。故只须在 $k$ 上正交分块算相位。

在单位格上的非退化整型（Gram 行列式为单位），其上乘 $\varpi^{-2d}$ 时积分为正实数，$d$ 充分大。确对 $d>0$ 将单位格按模 $\varpi$ 分盒，除零盒外平移 $\varpi^{2d-1}$ 倍整向量产生非平凡加法字，故仅零盒贡献，除 $\varpi$ 后 $d$ 减一。$d=0$ 显然。双曲平面可按单位型处理，任意超双曲空间同样。


记 $k_m/k$ 为未歧 $m$ 次扩张。看 $k_{2m}$ 上的 $k$ 二次型
\[
     X\longmapsto
          \operatorname{Tr}_{k_m/k}
               \big(\varpi^r d_0\,X\overline X\big),
      \qquad d_0\in\mathcal O_{k_m}^{\times},
\]
横线为 $k_{2m}/k_m$ 共轭。相应相位为 $(-1)^r$。确迹配对整完美，所用加法字经迹拉回后仍为零导子。$r$ 偶时归入前例。$r$ 奇时同样消去偶数层，最后余下一次有限域求和。以 $\psi_m$ 记剩余非平凡加法字，所得和为
\[
             1+(q^m+1)
                \sum_{a\in\mathbf F_{q^m}^{\times}}\psi_m(d_0 a)
                    =-q^m .
\]
此为负实数，结论成立。

## 2　下降后的每一个根轨

按 T222 §4，将伴随内类取为有限未歧余圈，Frobenius 值为
\[
                     u=\lambda(\varpi)\dot w
\]
其中 $t^\lambda w$ 是保持基本 alcove 的仿射长度零元，$\dot w$ 是 Chevalley 代表。此处 $\lambda$ 专表余标。$J$ 的李代数即分裂李代数上
$\mathcal F=\operatorname{Ad}(u)\operatorname{Fr}$
的不动空间。分裂中心槽及 Cartan 槽的整格被 $\mathcal F$ 保持，且整型完美，未歧下降后仍完美，故不影响相位。分裂端整个积分同样具有正相位。根槽之间只有相反根配对，单位根向量的配对为单位。

若 $w$ 根轨 $\mathcal O$ 与 $-\mathcal O$ 不同，则对应两块分别全迷向，下降后相互非退化配对，合为双曲空间。余下设 $\mathcal O$ 长 $2m$，$\alpha\in\mathcal O$，则 $w^m\alpha=-\alpha$。记
\[
     r_j=\sum_{i=1}^j\langle w^i\alpha,\lambda\rangle.
\]
$\mathcal F$ 不动根向量在 $w^j\alpha$ 的系数由第零项 $x_0$ 决定，为
$c_j\varpi^{r_j}\operatorname{Fr}^j x_0$，$c_j$ 是单位。因 $r_{2m}=0$，$x_0$ 满足一份单位的 Frobenius 方程。取某个单位解 $c$ 后，全部 $x_0=cX$，$X\in k_{2m}$。此处 $c_{2m}$ 可取有限阶符号，故可在有限未歧扩张内选 $c$，亦可由有限循环扩张的 Hilbert 90 得到。

把 $j=0$ 和 $m$ 两项在 $B_0(X,X)$ 中的配对合并，所得为
$\varpi^{r_m}d_0 X\overline X$，$d_0$ 是单位，含因子二。因 $\mathcal F$ 保配对且 $\mathcal F^m$ 交换这两根，合并项在 $\operatorname{Fr}^m$ 下不变，故 $d_0\in k_m$。其它相反根对给该项的全部 Frobenius 共轭。因此恰是第一节的迹范数型，贡献 $(-1)^{r_m}$。


## 3　总奇偶

在自反根轨中，$w\alpha,\dots,w^m\alpha$ 恰从每对相反根中取一个。因此 $r_m$ 模二就是该轨正根与 $\lambda$ 配对之和。对一对非自反根轨，从其中一轨取所有根同样每对取一个，但其配对总和为零。确此根和在 $w$ 下不变，而有限仿射阶给 $\sum_{i<r}w^i\lambda=0$。相乘得
\[
                     s(J)=(-1)^{\langle2\rho_G,\lambda\rangle}.
\]
长度零给该数等于 $\det(w)$。可从基本 alcove 跨壁验证：平移 $\lambda$ 跨每组正根的平行墙 $|\langle\alpha,\lambda\rangle|$ 次，有限 $w$ 的跨墙奇偶为 $\det w$，总路径回到原 alcove 所以总奇偶为零。由 T222 §4，$\det w=e(J)$。

最后，T225 的基本权 $\omega_b$ 向伴随模板投影给相同内类。故任一反向腿权 $\mu$ 在伴随余标模余根格中给 $\pm\lambda$，由相同的内类约定决定。此识别也可用 T222 的有限未歧基本代表直接核对，余标的 Kottwitz 类即平移部分。$2\rho_G$ 在余根格上取偶数，故 $\epsilon_b=(-1)^{\langle2\rho_G,\lambda\rangle}$。与 $s_\eta=\epsilon_b(-1)^{n_\eta}$ 比较，得到 (233.1)。特别内型端所有椭圆名都只需偶移位，不用假设各次数均为零。

