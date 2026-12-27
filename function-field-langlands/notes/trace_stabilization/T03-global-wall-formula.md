# T03　普通全局迹的深平移极限

本稿把 T01 的局部计算与 Labesse–Lemaire（LL）原全局谱合并。所得等式为研究稿中的候选定理，尚待独立核查。T01 的方向已用 $\mathrm{SL}_2$ 紧模型复核。除注明外不假设 Ramanujan、非 CAP、稳定化、Arthur 包或真交织关系。

## 1. 测试与谱项

$G$ 为全局函数域 $F$ 上连通约化群的给定实际形式。先固定 LL 的分裂中心 $A_G(\mathbb A)$ 的酉自守字符 $\xi$。在一处分裂好点 $v$ 固定球单位 $e_K$，令 $h^v$ 在其余各处为固定层的测试，除有限处为球单位。$W$ 为 $G_v$ 绝对 Weyl 群，取目标未分歧 $\chi$ 满足
$$
 |\chi^{\alpha^\vee}|\ge1\quad(\alpha>0),\qquad
 W_\chi=\langle s_\alpha:\chi^{\alpha^\vee}=1\rangle .
$$
不要求 $\chi$ 正则。第二条件可在已有连续半单 $\ell$ 进好处参数时，由 Chebotarev 取 Frobenius 充分靠近单位得到。因为有限阶 Weyl 作用的不动子群只有有限多个分支，单位分支由相应根条件给出。下文不需要所有其他谱项预先就附有连续参数。

若需再指定几乎处处球弱类 $b$，始终同时指定 $v$ 的 $W\chi$。在所有谱项上只对固定有限测试涉及的有限点或有限离散数据做这两种筛选。仍可在任意预留坏处取任意测试。

$L$ 为含固定最小 Levi 的实际 $F$-Levi，$d=\dim\mathfrak a_L^G$。对 $t\in\widehat T/W_L^{\rm abs}$ 局部球数据，$Wt=W\chi$。记
$$
 {\cal D}_{L,t,b}(h^v_L)=
 \sum_{\xi_L|A_G=\xi}
 J^L_{\rm disc,\xi_L}\big(e_{K_{L,v}}\otimes h^v_L\big)_{t,b}.
$$
符号是 LL §14.5 的**相对**离散分布。$h^v_L$ 为取紧平均的正规化常数项，使诱导的表示迹等于常数项的底表示迹。筛选的 $b$ 指经嵌入到 $G$ 后的好处弱类。和号只列有贡献的 $\xi_L$。定层离散底模酉次数扭有限，扭在 $v$ 的像核有限，故此和有限。$W_L^{\rm abs}$ 是局部绝对 Weyl 群，不是下式的全局相对 Weyl 群 $W^L$。

$$
 C_{G,L}(t;\chi,\lambda)=
 \frac{(-1)^d}{|W_\chi|}
 \sum_{x\in W,\ xt=\chi}
 \sum_B\prod_{\beta\in B}
 \operatorname{sgn}(r_\beta)\,
 1_{\{r_\beta\langle a,b_\beta\rangle<0\}}.                \tag{1}
$$
此处 $B$ 跑遍 $x\beta>0$、$t^{\beta^\vee}=1$ 且 $b_\beta=j^*\beta^\vee$ 构成 $\mathfrak a_L^G$ 一组基的根组，$j$ 是次数扭局部化。令 $j^*x^{-1}\lambda=\sum r_\beta b_\beta$，取 $a$ 与 $\lambda$ 一般。$L=G$ 时空基给一。共轭 $L_v$ 到可与 T01 方向匹配的局部标准位置，只需用 $K_v$ 左乘改写诱导空间，右侧测试不动。

对适当固定好处球乘子 $p^v$ 和 $v$ 的 Laurent 多项式 $P=\sum a_\delta\theta_\delta$（必要的 $W$ 不变乘子已并入），存在整严格正 $\lambda$ 在导群方向，使 $P(\chi)=1$ 且
$$
 \lim_{n\to\infty}
 \frac{J^G_\xi\big(\theta_{n\lambda}P\otimes(p^v*h^v)\big)}
      {|W_\chi|\chi^{n\lambda}}
 =
 \sum_{L\in\mathcal L^G}\frac{|W^L|}{|W^G|}
 \sum_{[t]\in W_L^{\rm abs}\backslash W\chi}
 C_{G,L}(t;\chi,\lambda){\cal D}_{L,t,b}(h^v_L).           \tag{2}
$$
右边第一项 $L=G$ 就是目标相对离散迹。其余项全为严格低秩的相对离散分布。左边对每个充分大的 $n$ 只含强正则椭圆有理轨。若无需 $b$，去掉 $p^v$ 和相应筛选。乘子有存在性，选它们用到定层 LL 谱的有限性。因而 (2) 是比较已经存在的分布的方法，本身不提供谱前定义的系数。

## 2. 全局格与常数

用 [LL 作者稿](https://arxiv.org/pdf/2102.02517) §1.2–1.4、Def.14.3.3、Prop.14.4.2、Th.14.4.4，及[正式第十四章](https://ems.press/content/book-chapter-files/50446)。写 $\mathcal A_L=H_L(L(\mathbb A))$，$\mathcal B_L=H_L(A_L(\mathbb A))$，$c_L=\mathcal A_L/\mathcal B_L$。$\mu_L=\widehat{\mathcal A_L}$ 取 Haar 概率，限制到 $\widehat{\mathcal B_L}$ 的核 $\widehat c_L$ 也是有限概率。$\mathcal B_G=\mathcal B_L\cap\mathfrak a_G$，所以
$$
 \mathcal B_L^G=\mathcal B_L/\mathcal B_G
 \ \subset\ \mathfrak a_L^G,\qquad
 v_L=\operatorname{vol}(\mathcal B_L^G\backslash\mathfrak a_L^G).
$$
这里用的是 **投影后的 $\mathcal B_L$**，不是 $\ker(\mathcal A_L\to\mathcal A_G)$。

LL 中每个 $M\subset L,\ w\in W^L(M)_{\rm reg}$ 的系数，除去 $|\det(1-w|\mathfrak a_M^L)|^{-1}$，为
$$
 v_L^{-1}\sum_{\sigma\bmod\mu_L}
   \frac{|\widehat c_L|}{|\operatorname{Stab}_{\mu_L}(\sigma)|}
   \int_{\mu_L}(\cdots)\,d\mu .
$$
沿真实 $A_L$ 中心字分解。稳定子在 $\widehat c_L$ 内，因为自扭必须保持该中心字。每个纤维有 $|\widehat c_L|/|\operatorname{Stab}|$ 个互异代表，原系数恰把条件概率变成逐个代表的计数。固定 $A_G$ 字后，余下各度零中心字取计数，连续方向是 $\widehat{\mathcal B_L^G}$ 的平移，取 Haar 概率。该概率在 T01 的局部坐标写为
$$
 v_L\,dy/(2\pi)^d .
$$
因此 (4) 的 $C_E$ 与 $v_L^{-1}$ 精确相消，无额外次数、自扭或中心指标。按 $A_G$ 字取值可从积分恒等式局部 Fourier 分解，定层下次数变量的连续函数使几乎处处恒等式延拓为处处恒等式。需要固定完整物理中心字时再对紧余中心有限 Fourier 投影。若在中央次数格 $\Xi$ 商上取值，用有限有效中央代表展开，逐项相同。中央次数格不改变 $v_L$ 的相消。

## 3. 全局交织在辅助点的分解

选 $R$ 为 $L$ 中 Levi $M$ 的抛物，取 $S_Q=R U_Q$，$Q\in\mathcal P_F(L)$。基抛物 $S=S_P$。把 $I_S^G(\sigma)$ 写为 $I_P^G(I_R^L\sigma)$。记 $U_w=M_{S|wS}(0)\rho(w)$，包括真实自守重数空间的作用。因 $w$ 在 $L$ 内，$S,wS$ 在 $L$ 外根相同，故 $U_w$ 是 $L$ 内真实自交织的诱导。可由标准积分的根集分段看出，先在收敛域取值后延拓。$L$ 中心扭不改变它。

在 $v$ 分解酉有限长表示 $I_{R_v}^{L_v}\sigma_v$ 为不可约 $\rho$ 与外部重数空间的直和。此分解与 $L$ 的全局酉次数扭无关，$U_w$ 在 $\rho$ 上按恒等、在外部重数空间上按实际矩阵作用。一般次数扭 $\mu$ 处，$I_{P_v}^{G_v}(\rho\mu)$ 不可约且不同 $\rho$ 给不同表示。这不要求全局次数扭充满 $L_v$ 的局部中心。事实上，若 $\mu$ 变动时某 Jacquet 双陪集项可有与源相同的中心扭斜率，对任一全局中心协权，该项的 Weyl 元投影回 $\mathfrak a_L$ 后等于恒等。Weyl 元保长度，故它已逐点固定全局 $\mathfrak a_L$，属于 $W_L^{\rm abs}$。其余有限个双陪集由中心字分离。用几何引理、Frobenius 互反及酉完全可约性得到断言。

于是球块 $\rho$ 上的全局 $M_{S_Q|S_P}(\mu)$ 按 Schur 引理分成局部球线归一的 $R_{Q|P}(\mu)$ 与别处的算子 $A_Q(\mu)$。局部块随 $\mu$ 的紧模型固定。$A_Q$ 可直接由全局交织限制到 $v$ 的超特殊不动线取出，故在整个酉环面上光滑可逆，包括偶然碰撞点。它的相邻室相等关系由 LL $(G,L)$-族限制到此线得到。其余实际算子及 $h^v$ 插入后，取别处有限层迹，得到 T01 的
$$
 D_Q(\mu,\Lambda)=
 \operatorname{tr}_{\rm away}\big(
      A_Q(\mu)^{-1}A_Q(\mu+\Lambda)\,
      U_w\, I_{P}^{G}(h^v)\big).
$$
这里限制 $\rho$ 的重数空间，省略 $\mu$ 在 $h^v$ 上的记号。特别地 $D_Q(\mu,0)$ 与 $Q$ 无关。原交织的亚纯延拓和酉轴正则见 LL §5.3、§14.3。未分解前的酉轴光滑性足以对照 T01 的共同边界值。

对于非球块，仅需控制小实部项。实部最大且已通过 T01 第六节筛选的权必须来自球块。所有严格小实部项除以 $\chi^{n\lambda}$ 后一致趋零。可在 $\theta_\lambda$ 的固定模长谱圈用 Riesz 投影，选择与最大模有间隙的中间圆，由紧性一致估计低模部分的矩阵幂。该步骤不要求矩阵可对角化。

## 4. 提取与重组

实部并列项用 T01 第三至第六节。满秩碰撞点有限，有限 Laurent 插值保留 $xt=\chi$，在别处的有限球多项式隔开不同弱类。$D_Q(\mu,0)$ 只留下 $U_w$ 与别处原测试。对 $v$ 的球底表示取超特殊不动线，正是 $e_{K_{L,v}}$。其余处的迹用诱导分段及紧平均常数项移到 $L$。求和系数
$$
 \frac{|W^L|}{|W^G|}
 \frac{|W^M|}{|W^L|}
 \frac1{|\det(1-w|\mathfrak a_M^L)|}
$$
中后两项以及 $M,w$ 的和正是 LL §14.5 在 $L$ 的相对离散。含真实剩余谱和所有零维返回。得到 (2)。

注意 $\theta_{n\lambda}P$ 只取 $v$ 内规定测试，全部标量插值先在规定层完成。对一组待比较群可先列各群全部有限族，再用共同目标坐标在所有群上同时插值。没有使用不存在的有限球投影去杀穿过目标的正维族。

## 5. 椭圆几何

对 $n$ 充分大，每个 $\theta_{n\lambda+\delta}$ 支在强分裂正则元上。Iwahori 分解和正室压缩给每个元素共轭于 $(n\lambda+\delta)(\varpi_v)T(\mathcal O_v)$。在一般 $\lambda$ 的选择中，同时要求它与所有真绝对抛物的幂零根和的 Weyl 变换配对非零。若可见的有理点 $\gamma$ 落入真 $F$-抛物 $Q$，则
$$
 \det\big(\operatorname{Ad}(\gamma)|\operatorname{Lie} U_Q\big)
 \in F^\times
$$
在 $v$ 的估值绝对值线性增长。它及其逆又是 $\bigwedge^{\dim U_Q}\operatorname{Ad}$ 或其逆的特征值，其他各处紧支给统一界，几乎处处界零。中心不影响此值。乘积公式给矛盾。故有理点强正则椭圆，真抛物截断项同样为零，LL 几何仅为椭圆和。这一步承接原项目 7c96ca84/R45 §三及 54db6241/R112，去掉其非 CAP 谱投影的必要性。

## 6. 仍需核对

此稿给出普通迹谱内的等式，不含扭曲版的证明。特别是非分裂数据的辅助点同时选取、转移后的强正则支撑、$\ker^1$ 与真实内形式的重标号、带 $z$-对的中央测试，均须另行验证。即使这些比对都完成，$L=G$ 留下的仍是相对离散，不能据此指定谱前 Arthur 参数、恒等项质量或普通重数。
