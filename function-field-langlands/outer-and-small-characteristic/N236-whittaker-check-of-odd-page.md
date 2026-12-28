# N236　由地方温泛件和零轨重算奇阶稳定子迹

沿 [N235](N235-odd-wild-page-stabilizer.md) 的群、域、字符和严格头，$p$ 为任意奇素数。本文在同一组表示上比较两条算式。实际重数沿 N235 由整体函数空间求出。本文计算另一端时只用地方表的输入和全域的有限群，不预设 (222.2)。目的在于检验 (222.2) 通入普通页时的对偶方向。

## 一　同时固定一份泛归一

在 ${\rm GL}_p(\mathbb A_K)$ 第一槽取全域非平凡加性字 $\xi$ 及上三角极大幺群 $U$，用 $\xi(\sum_i u_{i,i+1})$ 作泛字。在 $\Pi_1$ 上取

$$
 {\cal W}(h)=\int_{U(K)\backslash U(\mathbb A_K)}
         h(u)\,\xi\!\left(-\sum_i u_{i,i+1}\right)\,du .
$$

此泛函非零。给出所需的短证明。对 $n=p$ 列出第 $i$ 列幺群 $V_i$，自由坐标为第 $1,\ldots,i-1$ 行。按 $i=n,n-1,\ldots,2$ 逐次在右平移变量上展开。已取 $i+1,\ldots,n$ 列的指定字后，所得函数左不变于左上角的 ${\rm GL}_i(K)$。它在 $V_i$ 上的常数项为零。确积分合并成列号 $\ge i$ 的幺群积分，所留的指定字在第 $(i-1,n-i+1)$ 型抛物的矩形幺根上平凡，可先沿该矩形取尖点常数项。其余非零 Fourier 字在 ${\rm GL}_{i-1}(K)$ 下传递，又该群保已取的字。故上一步若非零，这一步指定的相邻字也非零于某一右平移。归纳至末即证。

因行列式在 $U$ 上为一，

$$
                  {\cal W} M_\nu={\cal W}.
$$

按 N235 §六 的无重直和，选一份 ${\cal W}$ 非零的 $\pi_0$，则 $M_\nu$ 在此份上为一。各处的第一槽组成对上述地方字均泛。确取有非零值的纯张量，固定其余因子即给该处非零泛函。此论证也适用于 $K/F$ 裂处的两份 ${\rm GL}_p$ 同时受一个字核限制的情形。选定 $\nu(q_Bg)=\zeta$ 后，下文和 N235 同取 $\pi_j=R_B(g)^j\pi_0$。

## 二　全域精细群

记 $\psi$ 为第一槽的有限头、第二槽的常数图及主 Arthur 轴投到 $H$ 的增强。导单连对偶盖为 ${\rm SL}_p^3$，记其中心为 $E$。限制至 $\Gamma_K$，前两份不可约头的中央化群在各自 ${\rm SL}_p$ 中只有中心，第三份主轴也只有中心。取图不动只可能使这些严格中央化元更少。[S013 (63)–(65)](S013-refined-centralizers.md) 和 N235 给

$$
      S_0=E,\qquad S/E=\langle s_\nu E\rangle\simeq C_p,\qquad
      b(s_\nu)=\nu,\quad\kappa(s_\nu)=\kappa_\nu.
$$

这里 $s_\nu$ 可取第三分量为一。将第一槽的诱导模型按 $\epsilon$ 的商分解为 $p$ 条线，在第 $i$ 线上乘 $\zeta^i$，其中编号使商元 $a$ 把编号增加 $a$。行列式为一，交换差为 $\epsilon$。另一个分量经常数图传送，在交错的坐标中即给相反的字。亦可直接用 (63) 取任一升，在第三槽消去中心。重要的是交换差的类而非各坐标的具体共轭基。

Arthur 权在伴随空间上全为偶数，故

$$
                \epsilon_\psi=1,\qquad t_A=1 .
$$

第二式还用到第三份主轴标准表示 $\operatorname{Sym}^{p-1}$ 的次数为偶数。因 $H$ 准裂且取中性内型，精细中心在各处作用平凡。此处的普通页 $a$ 只参与整体投影。

## 三　各处 Langlands 商是零轨

在 $k=F_x$ 取第二槽的有理 Borel，第一槽保留整群，拉回为 $P=MU_P$；以 $\bar P$ 为反向。令 $\sigma_{j,x}$ 为 $M(k)$ 在 $\pi_{j,x}$ 的原空间上的作用。由 (235.2)，$M(k)\to B_{1,x}^0$ 满，确第一坐标任取，第二坐标取幺即可提升，提升必在 $M(k)$。故 $\sigma_{j,x}$ 不可约。第一槽的局部头为有限像，全部单值绝对值为一，半单头上没有比值为 $q_x$ 的权，故其 Deligne 轴平凡。按地方温表及正规限制（[N188 §一](N188-local-interfaces-before-enhancements.md)、[S020 §四](S020-local-common-group.md)），$\sigma_{j,x}$ 为相应母的温件。也可由 ${\rm GL}_p$ 的温性沿有限指数限制、再沿中心商拉回得到温性。第二槽在母上除去实字后只留平凡字及图。

反向幺根在该空间上作用平凡，所以归一 Jacquet 模为

$$
         r_{\bar P}\pi_{j,x}=\delta_P^{1/2}\sigma_{j,x}.
$$

第二伴随给从 $i_P^H(\delta_P^{1/2}\sigma_{j,x})$ 到 $\pi_{j,x}$ 的满射。实部 $\rho_2$ 正是第二槽在相应相对室中的严格正向量。该母为实部的整个中央化母，归诱项是 Langlands 标准模，故商已经确定。这里第二槽未取其可能的其它离散或温件。

由 [N119 (119.2)](N119-outer-IC-and-Morse.md) 的首项识别，$\sigma_{j,x}$ 的零 Deligne 轨在实扭后的参数空间中仍为零轨，故 $y_{\pi_{j,x}}=0$。同时 $X_x=0$，所以

$$
 \begin{split}
        \mathcal M_{\psi_x,\pi_{j,x}}&=\rho_{\sigma_{j,x}},\\
        \delta_x&=1,\qquad
 X_x(s;\pi_{j,x})=\operatorname{tr}
                (s^{-1}\mid\rho_{\sigma_{j,x}}).
 \end{split}                                                       \tag{236.1}
$$

此处第二行的 $X_x(s;-)$ 表示有序谱行。确原点的 IC 是放在零次的点层，消没循环移位 $[-1]$ 对点层给回原纤维，即使 $\ell_{Y_x}\ne0$ 也一样。实部中央化后对应精细群相同，若先在母上取行，(236.1) 在共同群上取限制。因母的幺根全来自第一槽，$\sigma_{0,x}$ 是指定泛件。由 [N168](N168-regular-embedding-one-direction.md) 的泛系数一、N188 §三 和地方真表首项，温泛件的系数在每一精细方向皆为一。具体地，对指定字取泛维数时仅该件有泛维数一，其余件皆零。因此

$$
                 X_x(s;\pi_{0,x})=1 .
$$

特别在单位元处得每个基准纤维均为一维。这里没有给整个非温的 $\pi_{0,x}$ 强加泛性。

## 四　共轭同时给出两个相反的指数

按 $f^g(x)=f(g^{-1}xg)$，把 $\pi^g$ 记为 $x\mapsto\pi(g^{-1}xg)$，这正是右平移 $R_B(g)$ 后在子空间上的表示。共轭保 Haar 测度，因为在导方向的行列式为一、在商上为幺。于是

$$
                \operatorname{tr}\pi(f^g)
                           =\operatorname{tr}\pi^{g^{-1}}(f).
$$

故虚行 $X=\sum_\tau c_\tau\operatorname{tr}\tau$ 在 $f^g$ 上的 $\operatorname{tr}\pi$ 系数是 $c_{\pi^g}$。对 $s_\nu^i$ 用 [S020 (89)](S020-local-common-group.md) 得

$$
      X_x(s_\nu^i;\pi_{j,x})=\nu_x(q_Bg_x)^{-ij}.
$$

这个等式亦可先对母的温行用 [S017](S017-geometric-frequency.md)，再用 (236.1)。因为 $\nu$ 只用第一坐标，选 $g$ 时可让第二坐标为幺，从而各 $g_x$ 直接保母。任何其它选法都给同一全域乘积。单位方向仍为一，故各 $\rho_{\sigma_{j,x}}$ 都是一维。乘遍地方，由 (236.1) 的逆迹得到

$$
       \operatorname{tr}(s_\nu^{-i}\mid W_{\pi_j})=\zeta^{-ij},
       \qquad
       \operatorname{tr}(s_\nu^{i}\mid W_{\pi_j})=\zeta^{ij}.
$$

于是直接算出

$$
 \boxed{\begin{aligned}
  \dim\operatorname{Hom}_{S_0}(1,W_{\pi_j})&=1,\\
  \dim\operatorname{Hom}_{S}((\lambda_a\circ\kappa)^{-1},
                                        W_{\pi_j})
                   &=\mathbf1_{\langle a,\kappa_\nu\rangle=\zeta^{-j}}.
 \end{aligned}}                                                    \tag{236.2}
$$

这两行与实际函数空间 (235.4) 逐项相同。特别若 $p=3,\ j=1$，$\lambda_a(\kappa_\nu)=\zeta^2$ 的三页有贡献，$\lambda_a(\kappa_\nu)=\zeta$ 的三页均无贡献。若只比较所有页的总数或只查中性页，均看不见这个错误。

**检验的边界。** (236.2) 检验了三项规范的组合，即交换差的正向像、母温行的几何互反以及把实际稳定子空间写成增强投影的对偶。它未检验一般非零轨的消没循环，亦不能替代完整几何上界或证明所有荷下的地方标号。
