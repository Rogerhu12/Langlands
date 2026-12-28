# P265　深同余字的第二次校准及不同理想抵消

复核 [P068](P068-regular-congruence-module.md)、[P069](P069-twisted-congruence-calibration.md)。下面将超尖诱导的正性化为一行概率平均，因而此处没有平方可积特征标、Plancherel 或局部包的假设。

## 一　同余空间的正则模

用 P068 记号，$L$ 为局部域，$N$ 为正极大幺根，$\Psi_0$ 用导子 $\mathfrak p_L$ 的字。群分裂且中心为环面。取 $d_s$ 的赋值为 $s$，各简单根值为 $d_s$ 的 $a_s$ 按同一代数截面给出。$H_s=a_s^{-1}K_sa_s,\ V_s=H_s\cap N,\ L_s=a_s^{-1}(K_1\cap N)a_s$。高度 $h$ 的根方向深度分别为

$$
 V_s:\ -(h-1)s,\qquad L_s:\ 1-hs .
$$

故 $V_s\lhd L_s$，$L_s$ 正规化 $H_s$ 及其字，因为 $K_1$ 在 $K_s/K_{s+1}$ 上作用平凡。任意 $p$ 时这些都是实际紧群和字。

为核对 P068 的满射，先按 Cartan 分解把生成向量的右紧群搬运收到有限表。若左紧群元模素元不在负 Borel，则正则余切字在其所搬运的负 Borel 第 $s$ 层上不平凡，投影为零。此判据只用 Bruhat 与非恒等 Weyl 元有左下降。余下左紧元可取在 $K_1$。若第 $i$ 个正简单赋值 $\lambda_i$ 远低于 $s$，对应简单根层固定生成向量的平移却不在字核内，投影仍为零。若 $\lambda_i\ge s+C$，沿相应极大抛物在 Jacquet 上取 $a_i$ 的首一消去多项式 $P_i$，其中 $a_i$ 只平移方向 $i$。固定表允许同一紧开幺根平均杀掉 $P_i(\pi(a_i))w$。搬运后该群在 $K_{s+1}$，故得到阶数 $\deg P_i$ 的递推。于是把**所有** $\lambda_i>s+C+\deg P_i$ 的项降入有限宽度窗口。此处 $a_i$ 在 Levi 中央，固定紧层 Jacquet 有限维足够。没有主张 $a_i$ 在完整无限维 Jacquet 上有一份与表示无关的消去多项式。

搬回 $H_s$ 后，$a_s^{-1}a_\lambda$ 在窗口内只走固定紧集。$a_s^{-1}K_1a_s$ 的负 Borel 因子亦在固定紧群内。由光滑性只需对有限组 $w$ 作
$L_s\cdot e_{V_s,\Psi_0}w$。
令 $Q=\pi_{N,\Psi_0}$，$\Xi=(1+\mathfrak p_L)^\Delta$，记 $q_\eta(w)=[\pi(t_\eta)w]$ 为 P068 的平凡化。在 $N$ 的高度 $h$ 深度 $-ha$ 取 $D_a$。若 $q_\eta(w)$ 全零，紧性给共同 $a$ 使 $e_{D_a,\Psi_\eta}w=0$ 对整份 $\Xi$ 成立。取 $s\gg a$，$D_a\subset L_s$，且

$$
 D_aV_s/V_s=(\mathfrak p_L^{-a}/\mathcal O_L)^\Delta .
$$

因为高度至少二的坐标在 $D_a$ 内已落入 $V_s$。对 $V_s$ 的字等型，先剥掉可延拓到 $N$ 的 $\Psi_0$，剩下的就是该有限交换商的作用。傅里叶反演给 $e_{V_s,\Psi_0}w=0$。故以 $q_\eta(w_i)=e_i$ 常值提升所得的 (68.3) 确为满射。此处 $\Xi$ 的有限分片由加性有限商的字线性张成，可用有限组 $N$ 搬运拼出。

## 二　维数的反向只需超尖系数

取 $I=i_{P^-}^G\sigma$，$\sigma$ 超尖。经未歧扭可先使 $\sigma$ 幺正，紧群模型不变，开胞腔上的 $N$ 和紧环面作用不变。设 $N_M=N\cap M$。对任一光滑 $v,w$，

$$
 H([v],[w])=\int_{N_M}\langle\sigma(n)v,w\rangle\Psi_0(n)^{-1}\,dn
$$

在 $\sigma_{N_M,\Psi_0}$ 上给出正定型。确超尖系数模中心紧支，$N_M$ 在伴随群中闭嵌，故积分紧支。左右换元给下降。若 $H([v],[v])=0$，取包含该系数支撑的紧开子群 $D'\subset N_M$，则

$$
 0=\operatorname{vol}(D')\|e_{D',\Psi_0}v\|^2 .
$$

于是 $[v]=[e_{D',\Psi_0}v]=0$。维数有限可直接按 [P061 §二](P061-twisted-Whittaker-trace.md) 的统一支撑。此处 Levi 的中心仍为环面，因为取简单根基的子集。

在开胞腔 $C_c^\infty(U,\sigma)$ 上依上述正定型取正交归一的常值类提升 $w_i$。由开胞腔紧支和超尖系数，$c_{ij}(n)=\langle I(n)w_i,w_j\rangle$ 在 $N$ 紧支。对 $N_M\ltimes U$ 先在 $U$ 换元，再按紧环面平移，得到

$$
 \int_N c_{ij}(n)\Psi_\eta(n)^{-1}dn=\delta_{ij}\quad(\eta\in\Xi).
$$

这是 P066 (66.1) 在本处所需的全部。对 $v_i=e_{V_s,\Psi_0}w_i$，$n\in L_s$，

$$
 {\rm vol}(V_s)\langle I(n)v_i,v_j\rangle
  =\Psi_0(n)\int_{nV_s}c_{ij}(u)\Psi_0(u)^{-1}du .
$$

若 $nV_s$ 交紧支，取紧支中的代表，右边积分区域在该紧集内只由简单坐标模 $\mathcal O_L$ 决定。对 $\Xi$ 积分即得该积分为 $\mathbf1_{V_s}(n)\delta_{ij}$。若不交支撑，$i=j$ 时因 $c_{ii}(1)>0$ 也有同式。故 (68.3) 在诱导上单射。组成列取共同阈值，满射给出的维数差非负且可加，故逐组成均为零，继而对任意有限长表示成立。无需任何预先的 Whittaker 重数上界。

## 三　贡献的是扭迹，不能用上域维数代换

设 $L/k$ 循环可分，分歧指数 $e$，不同指数 $\delta$，生成元 $\theta$。取 $d_0=\varpi_L^{-\delta-1},\ d_s=\varpi_k^m d_0,\ s=em-\delta-1$。则 $\psi_k\circ\operatorname{Tr}(d_0\cdot)$ 导子为 $\mathfrak p_L$。搬回后的实施者
$\pi(a_s)^{-1}A\pi(a_s)=\pi(a^0)^{-1}A\pi(a^0)$
与 $m$ 无关，因 $a_s(a^0)^{-1}$ 来自 $k$。它在频率上按 $\eta\mapsto\theta\eta$ 作用。由 §一 的有限表消失，常值类提升与此作用的误差在 $V_s$ 投影后精确为零，故迹为余不变迹 $w_A$ 乘

$$
 \big|(\mathfrak p_L/\mathfrak p_L^s)^\theta\big|^d .
$$

这只用正则模的陪集基，不把非交换的 $L_s/V_s$ 当加性群。

置 $\Lambda_j=\mathfrak p_L^j,\ T=\operatorname{Tr},\ D=\theta-1,\ u=\lfloor(1+\delta)/e\rfloor$。由迹对偶 $T\Lambda_j=\mathfrak p_k^{\lfloor(j+\delta)/e\rfloor}$。两群 $H^{-1}_{\rm Tate}(\Lambda_1), H^0_{\rm Tate}(\Lambda_1)$ 同阶，用正规基格、公度性和有限商核像计数即可。于是

$$
 [\Lambda_1\cap\ker T:D\Lambda_1]=[\mathfrak p_k:T\Lambda_1]=q^{u-1}.
$$

对 $s$ 充分大，$\Lambda_s\cap\ker T\subset D\Lambda_1$。有限加性群的循环不动及余不动同阶，故

$$
 |(\Lambda_1/\Lambda_s)^\theta|
   =[T\Lambda_1:T\Lambda_s]\,q^{u-1}
   = q^{m-1-u}q^{u-1}=q^{m-2}.
$$

例如特征三的三次全分歧 Artin–Schreier 扩张 $y^3-y=\varpi^{-2}$ 有不同指数 $6$，则 $u=2$。若漏掉余不动的核因子，得到的幂会少一。一般公式已经精确抵消此项，P069 (69.1) 在 $p\mid e$ 保持。

校准测试 $F$ 按迹推前后是 $\varpi^{-1}$ 格的概率乘逆字，因 $T\Lambda_{-\delta-1}=\mathfrak p_k^{-1}$。旗积分中只有模素元负 Borel 的旗贡献，其内积分为 $q^{-d}$，乘旗概率与正常数 $c_k$ 得 $q^{-2d}$。正则模给出的极限也是 $q^{-2d}w_A$，故主项常数的比值为 $w_A$。这仅校准一份测试。任意测试的唯一主项仍需 P070–072。
