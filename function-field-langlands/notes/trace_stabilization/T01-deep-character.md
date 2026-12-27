# T01　深平移的加权谱与墙余数

2026-12-26，工作稿。目标为把有限层普通 Arthur 问题中缺失的全局比较，化为仅用强正则椭圆几何项的相对离散比较。本稿先证明需要的仿射 Hecke 计算和 Fourier 引理。全局归一与稳定化见后续稿。文中的相对离散包含零维 Weyl 返回。不能用它替换普通离散重数。

## 1. 有限 Hecke 紧模型

令 $G_v$ 分裂，剩余域基数为 $q$。取 $I$ 体积一，$\theta_\lambda=q^{-\ell(t^\lambda)/2}1_{It^\lambda I}$ 对正锥内 $\lambda$ 定义，乘法延长至 $A=\mathbf C[X_*(T)]$。固定交叉关系的约定为
$$
\theta_\lambda T_s-T_s\theta_{s\lambda}
  =(q-1)(\theta_\lambda-\theta_{s\lambda})/(1-\theta_{-\alpha^\vee}).
$$
若几何定义取反，则同时更换参数坐标。$T_s$ 的特征值为 $q,-1$。记 $\mathcal H_0$ 为有限 Hecke 子代数，$V(t)=\mathcal H\otimes_A\mathbf C_t$ 以 $T_w\otimes1$ 为紧模型。$\theta_\lambda$ 在此基对 Bruhat 序三角，$w$ 的对角元为 $(wt)^\lambda$。初取一般位置的 $t$，使权互异且相关交织全可逆。

**方向。** 对正 Borel $B$ 与其上三角 Iwahori，$V(t)$ 对应 $\operatorname{Ind}_{\bar B}^G\chi_t$ 的固定向量。这里 $\bar B$ 与 $B$ 相反。生成元为支在 $\bar B I$ 上、在一取值一的截面，它由正平移按 $t^\lambda$ 作用。可直接对 $I/(I\cap t^\lambda I t^{-\lambda})$ 的上三角代表求和，只有落在 $t^\lambda U(\mathcal O)t^{-\lambda}$ 的代表在一有贡献，模正规化抵去 $q^{-\ell/2}$。若取 $\operatorname{Ind}_{B}^G$，则开放 Bruhat 格的向量按 $w_0t$ 作用。以下在仿射计算每个 $B_Q$ 都是实际诱导 Borel 的相反。这个相反影响室分母的符号。

原交织 $J_{s}(t):V(t)\to V(st)$ 的 $1$ 像为 $T_s-(q-1)/(1-t^{\alpha^\vee})$。这是交叉关系的直接计算。其球线标量为
$$
c_\alpha(t)=q-(q-1)/(1-t^{\alpha^\vee})
=q\frac{1-q^{-1}t^{-\alpha^\vee}}{1-t^{-\alpha^\vee}}.
$$
复合得到 $J_y(t)$。其 $1$ 像为 $T_{y^{-1}}$ 加 Bruhat 严格低项，顶系数恒为一，球标量 $c_y$ 是所有 $\alpha>0,\ y\alpha<0$ 的 $c_\alpha$ 之积。球归一 $R_y=J_y/c_y$ 满足无标量的群胚合成律，因为一般位置空间之间的交织一维且球线取一。

令 $E_1(t)$ 为 $t$ 的谱投影，$\ell_t$ 为其对偶左特征泛函，$\ell_t(1)=1$。有
$$
 \ell_t J_y(t)^{-1} J_y(t')1=1,\qquad
 \operatorname{tr} E_1(t)R_y(t)^{-1} R_y(t')
 =\frac{c_y(t)}{c_y(t')}.                       \tag{1}
$$
确实，$\ell_t J_y(t)^{-1}$ 在 $V(yt)$ 上是权 $t$ 的左特征泛函。$T_z$ 对 $z<y^{-1}$ 的张成空间在 $A$ 下稳定且没有此权。因而只读 $J_y(t')1$ 的恒定顶系数。此处 $t'$ 任意一般，紧模型的向量空间已固定。一般 $x$ 权不能在一个单独的乘积中照用 (1)。

## 2. 对已合并族换基

设 $L$ 是全局 Levi，在 $v$ 处不可假设其全部抛物都来自全局。记 $E=\mathfrak a_L^G$, $d=\dim E$，$\Lambda\in E_\mathbf C^*$。$Q\in\mathcal P_F(L)$ 对应相对室，$P$ 为基室。局部 $L$ 内选定正根，并对每个 $\overline{Q_v}$ 用同一套内部正根细化成 Borel $B_Q$。取 $B_P=B$。记从 $\bar B_P$ 到 $\bar B_Q$ 的球归一交织为 $R_{Q|P}(t)$。沿全局诱导扭 $t'=t e^{-j\Lambda}$，$j$ 表示局部化的线性映射，含 $\deg v$ 和所选对数单位。特别地一切内部根在 $j\Lambda$ 上取零。还给定一个标量或别处矩阵的 $(G,L)$-族 $D_Q(\Lambda)$，相邻室在公共墙相等且正则，$D_Q(0)=D_0$。置
$$
 C(t)=\lim_{\Lambda\to0}\sum_Q \epsilon_Q(\Lambda)
 R_{Q|P}(t)^{-1}R_{Q|P}(t')D_Q(\Lambda),\quad
 \epsilon_Q(\Lambda)=\frac{\operatorname{vol}(\check\Delta_Q)}
 {\prod_{b\in\check\Delta_Q}\langle\Lambda,b\rangle}.
$$
这个极限由相邻室消极点成立，亦见 Labesse–Lemaire §1.6、§14.3。令 $B_x=x^{-1}B_P$，它不必包含任何全局抛物的指定内部 Borel，甚至不必使 $L$ 标准。允许在整个主系列中对每个 $Q$ 插入经过 $B_x$ 的球归一交织。相应和为
$$
 R_{x|P}(t)^{-1}
 \left(\sum_Q\epsilon_Q R_{Q|x}(t)^{-1}R_{Q|x}(t')D_Q(\Lambda)\right)
 R_{x|P}(t').
$$
两端因子与 $Q$ 无关且可逆，故括号在 $\Lambda=0$ 正则，取极限后外面成为共轭。$E_x$ 被搬至 $E_1$。用 (1) 得
$$
 \operatorname{tr}_{V(t)} E_x(t) C(t)\theta_\nu
  =(xt)^\nu \lim_{\Lambda\to0}
   \sum_Q\epsilon_Q(\Lambda)D_Q(\Lambda)
   \prod_{\beta\in R(B_x)^+\cap R(B_Q)^-}
       \frac{c_\beta(t)}{c_\beta(t e^{-j\Lambda})}.         \tag{2}
$$
内部根因子恒为一。公式在一般位置上为有理恒等式。**须先在完整的族中换基，且在主系列中换基。** $x^{-1}B_P$ 可能把 $L$ 的块交错，直接声称能选一个具有同样效果的全局或局部 Levi 抛物是错误的。

## 3. 主系列子商的最大模权

为避免误用 (2)，记录它只需要用于最大模的主系列权的情形。令 $\sigma$ 是 $L_v$ 的酉不可约、有 Iwahori 固定向量，令 $t$ 为其主系列支集。假定所有稳定子来自值为一的根反射。令 $x$ 使 $xt$ 对所选 $G_v$ 正根满足 $|(xt)^{\alpha^\vee}|\ge1$。把 $x$ 写成极小右陪集代表与 $W_L$ 元的乘积。所选内部权必也满足同一不等式。内部最大模权只在球成分出现，且广义维数等于整个内部主系列中的广义维数。事实上，对内部最大模权 $\eta$，任一含该权的简单 Hecke 子商因含一个真正的 $A$-特征向量，必为 $\mathcal H_L\otimes_A\mathbf C_\eta$ 的商。球向量在此模中生成全模，见下段。整个主系列的球线维数一，故简单商为球模且仅出现一次。广义维数由 $A$ 广义权分解的正合性和 Bruhat 过滤得到。方向采用 $\theta$ 的坐标，$G_v$ 平凡表示的 $\theta_\lambda$ 值为 $q^{\langle\rho,\lambda\rangle}$。原项目 7c96ca84/R45 用另一侧 Borel 的唯一子模论证，两种方向不能混用。

**球向量的直接行列式检查。** 对任一分裂根系，取 $e=\sum_w T_w$。令 $L_x(t)=\ell_{xt}J_{x^{-1}}(xt)^{-1}$。在一般位置，此行泛函在 $T_x$ 上取一，在 $T_z$ 上为零除非 $x\le z$，由 Bruhat 三角与 (1) 的证明。特别地 $\ell_t(e)=c_{w_0}(t)$，因为 $\ell_tJ_{w_0}(t)^{-1}$ 只读最长元的顶系数。因此 $L_x(t)e=c_{w_0}(xt)/c_{x^{-1}}(xt)=\prod_{\alpha>0,\ x\alpha>0}c_\alpha(t)$。任取 $|W|$ 个 Laurent 多项式，有
$$
 \det_{T_w}\big(f_i e\big)
 =\det_{x,i} f_i(xt)
 \prod_{\alpha>0}c_\alpha(t)^{|W|/2}.                         \tag{2a}
$$
无根时直接取一。现令 $t=\eta\exp(\varepsilon H)$，$H$ 一般。记 $U=W_\eta$，$N$ 为值一的正根数。$U$ 按假设是反射群。选其反射表示（含固定方向）余不变量代数的一组齐次代表 $p_i$。由有限反射群基本定理，它们给多项式环作为不变量环模的一组基，次数之和为 $|U|N/2$，直接由 Hilbert 级数在一的对数导数得到。在一般 $H$ 的 $U$-轨道上，$(p_i(uH))_{u,i}$ 可逆，因为多项式能插值整个有限轨道且不变量在其上为常数。对每个 $xU$，在 $x\eta$ 的对数坐标用 $x$ 搬移这些 $p_i$，其余轨道点取零，按中国剩余定理用 Laurent 多项式同时实现充分高的有限阶 Taylor 多项式。于是 (2a) 右边第一个行列式沿此射线恰有 $|W|N/2$ 阶零点，系各轨道块的非零首项乘积。由于正根上 $\eta^{\alpha^\vee}\ne q^{-1}$，后面的乘积恰有同阶极点。故左侧在 $\eta$ 可逆，球向量甚至作为 $A$-模生成全模。这个证明只用所需方向的循环性，无须比对不同版本 Kato 判据的正根约定。

对一般 $L$ 中心扭，外部根不碰墙，$W_G/W_L$ 中不同陪集产生不相交的权集。若 $\sigma$ 非球便没有所需最大模权。若球，取 $t$ 为内部最大模权，将 $\sigma$ 实现为内部主系列的商。诱导后所需外部权的整个主系列广义权空间同构映到商中的相应广义权空间，核不含该权。球归一的 $Q|P$ 交织下降到商后是同一球归一交织，由标准积分对底表示态射的自然性和诱导分段得到。紧模型商映射不随中心扭改变。于是要计算 $E_x C\theta_\nu$ 在商上的迹，可以用整个主系列，该算子在核上的迹为零。相同内部权合并取谱投影，用一般内部参数逼近，(2) 的内部因子恒等于一，而外部因子在一般中心扭处正则，故得到相同公式并保留相同权的全部重复次数。这一步不要求主系列在全部参数处半单。

## 4. 墙的线性独立性

对每个外部根 $\beta$ 取 $b_\beta=j^*(\beta^\vee)\in E$。该向量在相对根的正或负对偶射线上，尺度任意。对给定 $x$ 只列 $B_x$ 的正外部根，因子中的可变条件为 $Q\beta>0$，因为 $B_Q$ 细化 $\overline{Q_v}$。写
$$
 h_\beta=\frac{c_\beta(t)}{c_\beta(t e^{-j\Lambda})}-1
    =\langle\Lambda,b_\beta\rangle\,g_\beta(t)+O(\Lambda^2),
\qquad g_\beta(t)=\frac{d\log c(z)}{d\log z}\bigg|_{z=t^{\beta^\vee}}.
$$
这里 $c(z)=q(1-q^{-1}z^{-1})/(1-z^{-1})$。展开 (2) 的乘积。对所取子集 $B$，$\prod_{\beta\in B}h_\beta$ 后的和为
$$
 F_B(\Lambda)=\sum_{Q:\ \forall\beta\in B,\ Q\beta>0}
    \epsilon_Q(\Lambda)D_Q(\Lambda).
$$
若 $\operatorname{rank}\{b_\beta:\beta\in B\}=r$，则 $F_B$ 在一般直线上至多 $r$ 阶极。证明如下。每个可能分母沿单一超平面只有一阶，非所列墙沿相邻室相消。对所列墙取留数，若条件矛盾所得为零，否则是该墙上余下根投影条件的同型室和乘固定体积因子。相邻室限制相等保证这是墙上的族。投影后秩降一，按维数归纳。因此 $F_B$ 的任一低于 $-r$ 次的齐次部分所有留数为零，故是负次数的多项式，只能为零。

只有线性无关的 $B$ 保留，且只需每个 $h_\beta$ 的一阶项。若 $|B|=d$，只取 $D_0$，且
$$
 F_B^{(-d)}(\Lambda)=\frac{|\det_E(b_\beta:\beta\in B)|}
 {\prod_{\beta\in B}\langle\Lambda,b_\beta\rangle}D_0 .
$$
由同一留数归纳，或由把定义这些半空间的整锥细分为室的计算得到。故 $d$ 阶项的总贡献正是
$$
 (xt)^\nu D_0\,\sum_{B\ \mathrm{basis}}
           |\det_E(b_\beta)|\prod_{\beta\in B} g_\beta(t).  \tag{3}
$$
所有其他项为少于 $d$ 个独立根的 $g_\beta$ 之积乘光滑系数。注意权导数不再作用于别处测试或未知恒等项。

## 5. 紧环面上的 Fourier 提取

参数 $\mu=i y$ 为紧环面，$t(y)=t_0 e^{-i j y}$。对最大模项，$\beta>_{B_x}0$ 意味 $|t(y)^{\beta^\vee}|\ge1$，故 $g_\beta$ 的奇点只可能在 $t(y)^{\beta^\vee}=1$。局部坐标于碰撞点 $y_*$ 有
$$
 g_\beta(t(y))=\frac{1}{i\langle y-y_*,b_\beta\rangle}+O(1).
$$
用共同的 $\mu=a\varepsilon+i y$ 边界值分解各项，$a$ 避开所涉各超平面。未拆分有限矩阵迹在实环面正则，因而各项按此相同方向的分布相加即原迹。设 $\nu=n\lambda+\delta$，$k_x=j^*(x^{-1}\lambda)$ 避开少于 $d$ 个独立根向量的所有张成空间。少于 $d$ 个实极的项沿其公共切向分部积分，任意阶趋零。满秩项按各碰撞点分片，设 $k_x=\sum_{\beta\in B}r_\beta b_\beta$。每个坐标的提取为
$$
 \int_{\mathbf R} e^{-in r u}\frac{H(u)}{i u+0\,h}\frac{du}{2\pi}
  \longrightarrow -\operatorname{sgn}(r)\,
    1_{\{r h<0\}} H(0)
$$
对任意光滑紧支撑 $H$ 和 $r,h\ne0$ 成立，系一维半轴 Fourier 变换。独立坐标同时使用得到同一结论，误差任意阶快降。局部 Haar 写为 $C_E\,dy/(2\pi)^d$，用与 $E$ 体积相对偶的 $dy$。行列式抵消 (3) 的体积，故每个碰撞点、每个 $x,B$ 的系数为
$$
 (-1)^d C_E (x t(y_*))^{n\lambda+\delta}\, D_0(y_*)
 \prod_{\beta\in B}\operatorname{sgn}(r_\beta)
            1_{\{r_\beta \langle a,b_\beta\rangle<0\}}.        \tag{4}
$$
此公式 $B$ 已按 $B_x$ 取向。不能把个别项视作与 $a$ 无关。相加独立性来自同一正则迹。秩一、全中性 $A_1$ 的例中两个 $x$ 恰有一个计负一，除以目标权的重数二及全局 Weyl 因子二后为 $-1/4$，与原项目 54db6241/R536 的 $-1/4$ 同号。

独立检查符号。对 $\mathrm{SL}_2$ 的上三角诱导 $\mathrm i_B(z)$，$z=q^{-s}$，紧模型取在 $1,w$ 的值作坐标。正平移和球归一交织的非球线如下
$$
 \theta_n=\begin{pmatrix}z^n&0\\
 (1-q^{-1})\sum_{j=0}^{2n-1}z^{n-j}&z^{-n}\end{pmatrix},
 \qquad \Pi_-=\frac1{q+1}\begin{pmatrix}q&-q\\-1&1\end{pmatrix},
 \qquad r_-(z)=\frac{z-q^{-1}}{1-q^{-1}z}.
$$
平移由上三角 $n(x)$ 代表按 $j=\mathrm{val}(x)$ 求和而得，交织由在 $|x|\le1$ 和 $|x|>1$ 两域积分得到。$\epsilon_{\bar B}=-1/\Lambda$，故非球线的归一加权导数在 $z=1$ 为 $+(q+1)/(q-1)$，用 $s\log q$ 作坐标。$\operatorname{tr}(\Pi_-\theta_n)$ 在紧圆上的极限分布为 $-(q-1)/(q+1)$ 倍在一的点质量。乘积给 $-1$，与 (4) 一致。

## 6. 最大模的选取

定层的 LL 谱只有有限个平移环面及零维点。在辅助点 $v$ 把目标写作权 $\chi$，$\log|\chi|=X$ 落在正室闭包。用 $W$ 不变 Laurent 多项式去掉复化像不含 $W\chi$ 的全部族，在目标点取一。对剩余族可写 $X=wY+jz$（允许同时将 $j$ 旋转为 $wj$），$Y$ 为其酉轴实指数。真实酉 Levi 底与中心扭正交，故 $\|Y\|\le\|X\|$，等号时 $z=0$，即目标已在真实紧环面上。以 Weyl 不变正定型识别权与协权，在导出方向取 $\lambda$ 充分接近 $X$ 的一般正室内有理射线再放大成整向量。如此 $\langle\lambda,w'Y\rangle<\langle\lambda,X\rangle$ 除非 $w'Y=X$。公共中心字相同的中心方向不影响比较。$X=0$ 时全部保留实部也为零。严格较小的项在除以 $\chi^{n\lambda}$ 后趋零，一致多项式增长可在紧模型三角分解或固定实部的谱投影上得出。实部并列的各项用上文 (2) 至 (4)。

所需 $\lambda$ 还可同时避开 Fourier 提取和几何椭圆化的有限组有理超平面。满秩碰撞点集合有限。用 $A$ 的 Laurent 插值多项式 $P$ 在 $\chi$ 取一、在全部其他零维点和满秩碰撞点的权取零，即用 $\sum_\delta a_\delta\theta_{n\lambda+\delta}$。每项仍在深入正室的单一 Iwahori 平移上。被动好处另可用固定球乘子隔开这有限张清单中的不同几乎处处弱类。无需由越来越长的被动支撑作谱投影。

## 7. 已定位的全局接口

原典为 [Labesse–Lemaire，第十四章](https://ems.press/content/book-chapter-files/50446)，§14.3 取连续室分母，Prop.14.4.2 与 Th.14.4.4 为完整谱，§14.5 为相对离散。分母号见 [作者稿](https://arxiv.org/pdf/2102.02517) Def.1.6.2。需将 $w\in W^L(M)_{\rm reg}$ 的项先在 $L$ 诱导分段，保留 $M_{S|wS}(0)\rho(w)$，它在 $L$ 等变。局部 $L_v$ 球块将全局交织限制到辅助点 $K_v$ 线上，得到 (2) 的别处族 $D_Q$。下稿应逐项核定这个分解、LL 体积常数、分片中心字、全局自扭和全测试稳定化的使用范围。此文件不声称给出了普通 Arthur 重数公式。
