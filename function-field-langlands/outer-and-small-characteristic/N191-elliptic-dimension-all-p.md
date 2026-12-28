# N191　两轴真模与逐严格椭圆维数式

固定任意 $p$、任意 $\ell\ne p$。采用原项目分裂链各项的原有量词。下文 L 编号专指 [地方卷](../source/Arthur-II/)，不指全迹卷的同名章。地方取 [N190](N190-tempered-characters-without-outer-global-count.md) 的分裂输入，整体另取 [N189](N189-strict-return-all-p.md) 表列的普通输入。给任一全域严格头 $b=b_\psi$，假设其唯一 Arthur 增强 $\psi$ 椭圆。

## 一　从实际支撑到局部 IC

先对一份实际比较模型固定半单头 $u\nu^x$。依 N190，同一幺正完整头的有序角色变换是指定中央荷下全部不可约表，各出现一次，母限制和实际归诱相容。故 [N118](N118-outer-cuspidal-support-and-walls.md) 的有序茎变换从各个等变不可约茎重数泛函送到**各一个**实际标准模。它按真实指数三角。经 N082 的 Fourier 公式、开轨判据和 L03 的反旗指数计算，实际超尖恰与准超尖对相配。这里有四处特征量词需要固定。

1. L03 中只用 Aubert 的带号不可约置换及其与 Jacquet 的反向关系。若一份离散件及其反向都温，两个相反室的指数同时合格，故每份非零 Jacquet 指数在相对实方向上为零。离散件的真旗指数严格，故它超尖。这个反证没有使用 L19 后段所述的 Aubert 对偶保幺性的驯分歧定理。L378 的几何中央号判据若使用分裂辅助群，只在验证复连通群的几何恒等式时换到原链大特征域，实际表示不跨域。
2. N118 §二 的支撑匹配依赖 $E\cap T$ 上的荷为幺及 N054 的有理旗判据，精细群用原带。N190 给全体实际中间母的温搬运。实际实方向取 N073 的等源，含整个中心的有限指数，中央字扇按 N055 变换。商格后一条射线可能含若干绝对倍根，沿该射线同时取惯性和 Frobenius 相位一。
3. 在一份超尖底上，按 [P191](P191-real-Plancherel-walls.md) §§二三 和 N118 §三 的秩一判据，有

$$
        k_{\alpha,\rm act}
               =\max_{a_{j,m}>0}\frac{m+2}{2j}
               =B_{\alpha,\rm geom}.
$$

  此处以 N118 的几何根坐标算实际正极点；$a_{j,m}$ 是 $j\alpha$ 上的紧部不动的第 $m$ 串数。不在此比例尺时须同时改写分母的线性根。几何端的第二个等号在复 Lie 代数中检验，若有更大参数，则相应秩一离散幂零的权二部完全落进真母，违反 distinguished。对任意实际群的实解析完成及中间母嵌入用 [P192](P192-actual-graded-corner.md)。
4. N119 §§一二 所用 L11、L13、L14 §三 只在分级 Hecke 代数和有限群上比较。对同一零扭底先由温限制及 L384 (779) 的平方和取等，得到所有向量稳定子的不可约置换，且与限制、共轭相容。对于一份向量稳定子 $H$ 和子群 $H_v$，限制再诱导在两种射影角色环上都是乘以同一个陪集置换特征标。固定空间相同的函数遂可通过这些特征标插值搬运。连通重数空间的延拓迹按同构因子循环积及 $D_4$ 三循环的真延拓读取，正具有该固定空间性质。这里从未假定实际与几何二余圈相等。

于是 [N119](N119-outer-IC-and-Morse.md) §三 的分块唯一性适用。非温标准项由真实方向的真母传递，真母温归诱由逐项上界及平方和取等，幺正超尖支撑在零扭主模上固定。L10 §一 由反向带号置换消去余下交换。得 N119 (119.2)。按 S016 的**本半单头**全部自扭取共同 $B_Y$，再沿 S019–021 比较下去。该步只更换系数及稳定子框，保留幂零轨和三角首项。因此在原群上也得逐普通件的 IC 等式。

## 二　实际正规模

在某一处记两轴为 $\iota_D,\iota_A$，$X=e_D,\ Y=f_A,\ 2x=h_D+h_A$，取相应幂零表示 $V^+$，作用群 $C$。对 $j_X(z)=X+z$ 的片
$\ker(\operatorname{ad} f_D)\cap V^+$，用 $\ell_Y(z)=\langle z,Y\rangle$。定义

$$
   \mathcal M_{\psi_v,\pi_v}=
    H^0\!\left((R\Phi_{\ell_Y}[-1]\,
                  j_X^*\mathrm{IC}_{\pi_v}[-\dim CX])_0\right).
$$

函数为零按原茎。这是复对偶几何的消没循环。依 N119 §四，横截、规则余法向和 Hessian 字相消给真正的有限群表示，且

$$
      X_v(s_v;\pi_v)=\delta_v
        {\rm tr}(s_v^{-1}t_{A,v}\mid\mathcal M_{\psi_v,\pi_v}),\qquad
  \delta_v=(-1)^{\dim Cy_{\pi_v}-\dim CX},\quad
                         t_{A,v}=\iota_A(-1).
$$

在逆迹约定下幂为二的 $t_{A,v}$ 不变。几乎处处的球位取平凡一维及正号。故 $W_\pi=\bigotimes_v\mathcal M_{\psi_v,\pi_v}$ 有定义。

## 三　维数式

按 [S022](S022-conditional-multiplicity-theorem.md) 置 $S_0=\mathcal S_{\rm st}^+,\ S=\mathcal S_{\rm ord}^+,\ \kappa:S\to(\mathcal K_G)_b$。令 $\delta=\prod_v\delta_v$，$t=\iota_A(-1)$ 的单连轴提升。则 $t$ 在 $S_0$ 中且在 $S$ 中中央；确提升与轴的交换差是连通群到有限中心的态射，恒为一。由 N189 (189.1) 第一式，

$$
      m^{\rm full}_{b,\ell}(\pi)
         =\delta\epsilon_\psi(t)
                 \dim\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi).
$$

若维数非零，左侧非负迫总号为正。若为零，先对 $S_0$ 平均就得零投影，所有陪集迹也为零。由于 $t\in S_0$，普通页的角色在 $t$ 上同为 $\epsilon_\psi(t)$。故

$$
\boxed{\begin{aligned}
 m^{\rm full}_{b,\ell}(\pi)
       &=\dim\operatorname{Hom}_{S_0}(\epsilon_\psi,W_\pi),\\
 {\rm tr}(U_k\mid\mathscr H_b(\pi))
       &=\frac1{|S_0|}\sum_{\substack{s\in S\\\kappa(s)=k}}
                          \epsilon_\psi(s){\rm tr}(s^{-1}\mid W_\pi),\\
 m_{a,[b],\ell}(\pi)
       &=\dim\operatorname{Hom}_{S}
               \bigl(\epsilon_\psi(\lambda_a\circ\kappa)^{-1},W_\pi\bigr).
\end{aligned}}                                                     \tag{191.1}
$$

该计算不需在每个地方先把 $t_{A,v}$ 当作标量。普通页若是中性页则 $\lambda_a=1$，仍保留严格轨道 $[b]$。若中心次数格要求的交换特征不合，先按 S022 取零。这里的实际重数是离散重数，包含尖点和剩余两部分。

**边界。** 此式只给椭圆增强所对应的全部实际项。若严格头的增强非椭圆，N189 给出的仍是带孤立返回的式子。要从同一证明推出没有其它离散项，仍需对各正规补全返回槽作消失论证。
