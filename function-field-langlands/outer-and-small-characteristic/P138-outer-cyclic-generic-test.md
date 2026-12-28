# P138　一般外图的普通与循环扭正则泛测试

沿 [P135](P135-quasisplit-congruence-Whittaker.md)–[P137](P137-outer-leading-uniqueness.md)。$G/k$ 准分裂，$D=Z(G)$ 诱导。$L/k$ 循环可分或平凡。$T$ 是有理 Borel 的极大环面，由 P135 为诱导环面。$W_0=W(G,T)^{\Gamma_k}$，$D_G(t)=\prod_{\alpha\in\Phi}(1-\alpha(t))$。

**定理。** 存在紧支强正则测试 $f_m,f'_m$，分别支在 $G(k)$ 和 $G(L)$，满足

$$
   \begin{split}
     O_t(f_m)&=TO_{\delta,\theta}(f'_m)
                               \qquad(N\delta\sim_{\rm st}t),\\
     \lim_m\operatorname{tr}\pi_k(f_m)
               &=\dim(\pi_k)_{N(k),\Psi_k},\\
     \lim_m\operatorname{tr}(\pi(f'_m)A)
               &=\operatorname{tr}(A\mid\pi_{N(L),\Psi}).
   \end{split}                                                     \tag{138.1}
$$

取范数相认中央化群的同一 Haar，第一式逐有理轨，见到的稳定类仅有一份有理轨，非范数处全零。试验分别适用于每个固定有限长光滑容许表示。图的分歧、循环扩张分歧及两者的交均无条件。多支代数与中心字在 §4。

## 1　同一主项密度的比值

令 $I_L=i_{B^-}^G1$，$A_0 f(g)=f(\theta^{-1}g)$。由开胞腔积分 $w_{A_0}=1$，因 $\theta$ 保持 $\Psi$ 和幺根 Haar。取 P135 的固定 Lie 测试

$$
       F(X)=\operatorname{vol}(\Lambda)^{-1}{\bf1}_{\Lambda}(X)
                                \psi(-\operatorname{Tr}_{L/k}l(X)).
$$

其缩放就是 P135 的投影。由 (135.1)，对充分大的 $m$，
$\operatorname{tr}(\pi(f'_m)A)=w_A\operatorname{tr}(I_L(f'_m)A_0)$
在这份测试上精确成立。又 $\widehat F_0$ 在 $k$ 对偶上为一份包含 $-l$ 的紧开陪集的特征函数，因 Fourier 变换与迹的推前相容。P137 的余切积分严格正，因 $-l$ 在基旗余切纤维，紧开邻域的原像含非空开集。故

$$
                      C(V,A)=w_A C(I_L,A_0).
                                                                 \tag{138.2}
$$

普通情形取 $L=k$ 同得。因而每一份固定 Lie 缩放测试乘 $q^{-md}$，在一般表示上的极限等于整主系上极限乘相应 Whittaker 迹。无需先求固定点因子或余切 Haar 的数值。

## 2　正则环面管

在 $\mathfrak t(k)$ 取小紧开球 $\mathcal U$，使每个绝对根 $d\alpha(Y)$ 非零且绝对值固定。再对每个 $1\ne w\in W(G,T)$ 选 $T_{\rm ad}$ 的一个字 $\chi$ 使 $w\chi-\chi\ne0$，写成 $p^a\eta$，$\eta$ 不可被 $p$ 整除，同时使 $d\eta(Y)\ne0$ 且绝对值固定。选择可行，因各根本原，$T\to T_{\rm ad}$ 有截面，所用微分在可分闭包均非零，故在 $k$ 上排除有限多个真线性子空间即可。令 $x_m(Y)=z_T(\varpi^m Y)$，$m$ 足够大时

$$
    |1-\alpha(x_m(Y))|=q^{-m}|d\alpha(Y)|,\qquad
                 \eta(x_m(Y))^{p^a}\ne1 .
$$

故投到伴随仍为绝对 Weyl 自由，尽管 Weyl 作用在 Lie 上可能不忠实。

把 $\mathcal U$ 上光滑概率推到 $x_m(\mathcal U)$，再对 $W_0$ 平均，记为 $d\mu_m(t)=\rho_m(t)dt$。$W_0$ 的全部元有有理代表，因 $H^1(k,T)=1$。取 $G(k)/T(k)$ 上幺陪集附近小片的光滑概率 $d\eta(u)$，局部取代表。令

$$
          dP_m(t,u)=\frac{|D_G(t)|^{1/2}}{|W_0|}
                                    d\mu_m(t)d\eta(u).
$$

普通测试密度为 $dP_m$ 沿 $utu^{-1}$ 的推前。对扭端取 $c\in L$ 满足 $\operatorname{Tr}_{L/k}c=1$，范数局部解析截面 $r:T(k)\to T(L)$ 满足 $r(1)=1,\ dr_1(Y)=cY$，由迹为范数的微分和逆函数定理。选 $\mathfrak g(L)=\mathfrak g(k)\oplus M$，$M$ 上取紧支光滑概率 $d\zeta(Z)$。令 $v_m(Z)=z(\varpi^m Z)$，扭测试密度为 $dP_m d\zeta$ 沿

$$
                 v_m(Z)^{-1} u r(t)u^{-1}\theta(v_m(Z))
$$

的推前。

两端的轨方向 Jacobian 乘环面方向 Jacobian 都为 $|D_G(t)|$。普通端直接由根方向得式。扭端取
$(t,T(k)g)\mapsto g^{-1}r(t)\theta(g)$，在非环面块上把 $L\otimes_k\bar k$ 分成循环各槽，$1-\operatorname{Ad}(r(t))\theta$ 的行列式正是有序积的 $1-\operatorname{Ad}(t)$ 行列式。环面块按 $k$ 基逐列用迹截面与 $\theta-1$ 在商空间上的联合行列式，绝对值一。确用迹一正规基 $e_i=\theta^i e_0$，源基 $1,e_0,\ldots,e_{n-2}$ 和靶基 $e_0,e_1-e_0,\ldots,e_{n-1}-e_{n-2}$ 对正规基的行列式均为 $\pm1$。截面差落在 $(\theta-1)L$ 内，不改结果。$(u,Z)\mapsto T(k)u^{-1}v_m(Z)$ 局部可逆，因为两者的切向在缩放前分别给有理模环面方向及其补。故推前为光滑紧支密度。

绝对分裂后逐槽消去表明扭几何轨由有序积的共轭类决定，所见扭中央化群是 $T(k)$ 对应的 $k$ 环面。由 $H^1(k,T)=1$，普通与扭几何轨各只有一份有理轨。相同轨的环面原像均为 $W_0 t$，故同 [P074 §2](P074-split-regular-generic-test.md) 的横向质量一计算得

$$
              |D_G(t)|^{1/2}O_t(f_m)
                =|D_G(t)|^{1/2}TO_{r(t),\theta}(f'_m)
                =\rho_m(t).
$$


## 3　谱读数

每个 $w\in W_0$ 的环面分片在普通、扭两端的缩放极限图分别为

$$
       (Y,u)\mapsto \operatorname{Ad}(u)wY,\qquad
       (Y,u,Z)\mapsto c\operatorname{Ad}(u)wY+(\theta-1)Z .
$$

普通图微分可逆由 $d\alpha(wY)\ne0$，扭图先用迹，再用
$(\theta-1):M\to\ker\operatorname{Tr}_{L/k}$
的同构。两图的缩放近似在支撑上连同导数一致解析收敛，按有限小球分片，各球上线性项控制高次项，故最终给出完全相同的像球和密度，见 P074 §3。又 $|D_G(t)|^{1/2}$ 在每片为 $q^{-md}$ 乘固定因子。故两测试最终正是同名群上的固定 Lie 测试缩放乘 $q^{-md}$，可用 (138.2)。

在 $I_L,A_0$ 的旗模型上，$r(t)\theta$ 固定的 $L$ 有理旗必先为 $t$ 所固定，故绝对上含 $T$。在这些旗上 $r(t)$ 自身保持旗，余下条件即 $\theta$ 固定，恰为 $|W_0|$ 份有理旗。固定旗纤维上的归一模字为一，因循环一周后为紧环面元素的模字。旗切向上 $1-r(t)\theta$ 的行列式按同一逐槽计算是相应半系的 $1-t$ 行列式，绝对值 $|D_G(t)|^{1/2}$。于是整主系的扭特征标为

$$
                         |W_0|\,|D_G(t)|^{-1/2}.
$$

具体按 P074 §3 在紧旗空间算积分核对角迹，各固定旗点用差映射的局部逆函数定理，非固定部分在支撑充分小时无贡献。普通端同式。两测试在对应整主系上的迹均精确为一。由 (138.2) 得 (138.1)。

## 4　多支代数与中心

若循环代数有多支，沿圈标架使首回返为 $\theta$。首支用上述扭测试，其余支放足够深的同余概率单位，令有序卷积恰为首支测试。逐槽消去中间积分，轨积分和带实施者的测试迹均等于回返问题，见 [P075 §3](P075-wild-cyclic-generic-test.md)。若固定 $D(k)$ 字，扭侧取其沿范数的拉回。两端可按字周期化，作用在有指定字的表示上不改读数。确 $T_{\rm ad}\to T$ 截面定义在 $k$，在两侧同时使用，原环面值与指定截面的差仍为中央范数，逐轨给相同中心权；其他中央搬运只作商 Haar 换元。还要经过第二中心时，若是伴随环面的诱导中心扩张，两份置换格的扩张分裂，仍可使用同一办法。

本定理用于循环范数比较的首项。若要把这些普通测试同时沿一般外图的每条真内窥边转移，还须核对该边的相关环面及转移因子，不能把所有真边自动当成这里的范数边。
