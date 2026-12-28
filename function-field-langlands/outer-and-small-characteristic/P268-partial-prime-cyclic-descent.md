# P268　部分素数上的循环下降及按实际有限群计数

本篇将 [P079](P079-wild-cyclic-generic-inequality.md) 与 [P090](P090-coprime-cyclic-monotonicity.md) 两端同时纳入一个公式。保留其局部、几何、球筛及有限性输入。使用 [P267](P267-coprime-secondary-character.md) 的群和测试记号，令

$$
 z=|Z(K)|,\qquad e=e_K,\qquad
 \mathcal P=\{\text{整除 }d\text{ 的素数}\},
 \qquad e_{\mathcal P}=\prod_{\ell\in\mathcal P}\ell^{v_\ell(e)} .
$$

对有限群 $S$，记 $S_{\mathcal P}$、$S_{\mathcal P'}$ 为元素阶的素数全部在 $\mathcal P$ 内、外的两集合，均含幺元，不要求是子群。令 $z'=|Z(K)_{\mathcal P'}|$。

**假设。** $e_{\mathcal P}\mid d$。循环字 $\lambda$ 在原参数 $b$ 的一个未歧处 $u$ 的惯性上满。$b$ 连续、有限系数、有限分歧、算术完全可约椭圆、交换投影有限。记上下域目标完整弱类 $\mathscr E_F,\mathscr E_E$ 的共同大小为 $N$，记 $S_\rho=C_K(\rho)$。除 $(e,d)=1$ 的情形外，假定所有真低节点的正规补全已知相应标记的泛一。结论为

$$
 \boxed{\quad
 \left|N+\frac{z'}{z}
       \sum_{\rho\in\mathscr E_F}\
       \sum_{[c]\ \text{于 }(S_\rho)_{\mathcal P}}
                         (a_F(\rho c^\lambda)-1)\right|
                              \le A_E .\quad}
 \tag{268.1}
$$

内和按 $S_\rho$ 的实际共轭类。若 $(e,d)=1$，只留 $c=1$，公式为 $A_F\le A_E$，无需真低泛一。若 $e\mid d$，则 $z'=1$，取全部 $c$，即 P079 (79.1)。不限制 $p\mid d$ 或 $p\mid e$。

## 一　保像、严格来源及额外延拓

因 $\lambda(I_u)=\mathbf Z/d$，$b(I_u)=1$，有 $b(\Gamma_E)=b(\Gamma_F)$。完整弱类间限制为双射。确上域任一严格来源在忠实表示中线性共轭于 $b|_{\Gamma_E}$，由 Chebotarev 和半单性。用相同共轭者搬运 $b$ 的全部实际像，仍落于 $D$，在每个元处半单不变量相同，给出下域同弱类延拓。两份同弱类延拓在忠实表上使用的共轭者若在上域给出相同实际表示，则二者的比中央化全部像，故下域也相同。有限性按原 R181 §一 的开轨证明。

每个 $h\in S_\rho$ 的阶除 $e$。确 $h$ 半单，$K$ 单连使 $C_K(h)$ 连通。因 $D=KZ(D)^\circ$，其中心包含在 $S_\rho$ 中，故 $C_K(h)$ 半单，适用 (267.3)。

若只在全分解好点筛选，固定原中心字后，所有普通延拓为

$$
 \alpha=\rho c^\lambda,\qquad
  \rho\in\mathscr E_F,\quad c\in S_\rho,\quad c^d=1,\qquad
 S_\alpha=C_{S_\rho}(c).
$$

确在 $\Gamma_E$ 上先对齐到唯一的 $\rho$。两份作用的商逐个中央化限制像，且在 $K$ 内。因为原 $\rho$ 的限制像就是全部像，商为循环群到 $S_\rho$ 的同态，剩下的共轭恰是 $S_\rho$ 共轭。在 $e_{\mathcal P}\mid d$ 下，$c^d=1$ 等价于 $c\in(S_\rho)_{\mathcal P}$。全部 $\alpha$ 仍算术椭圆且交换投影相同。

## 二　第二中心的二分

先固定每层的测试和辅助平均，再按原 R179、T189 §一 同时选球筛。对有第二核的真项只在第二核字已固定的子空间取相对次数扭。该部分的常数项和次数切片用的是有理格、特征零函数空间，均不需对 $d$ 作整除假设。全分解处第二核字为一，球投影在其严格纤维上作。每个固定层最后才取全分解大平移。由 N025 (25.1) 先有

$$
 T'_{G/E}(f')=\sum_{[s]_K}z_s^{-1} ST_{H_s,\chi,\omega}(g_{s,1}) .
$$

若 $(n,d)=1$，其中 $n=\operatorname{ord}(s)$，用 (267.1) 保留对应普通项。

若 $(n,d)>1$，将该稳定项按普通递归化为真项。每个终端对偶群保持原 T189 (189.2) 的形状

$$
 \mathcal L=(D'\times\mathbf G_m)/\langle(s,\zeta_n)\rangle,
 \qquad D'\subset D ,
$$

其中 $D'$ 在 $\mathcal L$ 中的像就是第二核投影 $[h,v]\mapsto v^n$ 的核。此描述因 $s$ 在每个后继节点仍在其极大环面中心而保持。若一终端有被筛到的尖点标记 $\eta$，则 $\eta|_{\Gamma_E}$ 在 $D'$ 内，送到 $D$ 后与 $b|_{\Gamma_E}$ 在各半单值上一致。其核与后者相同，且其 $K$ 中央化群有限，分别用忠实表和伴随表判断。取 $\tau\in I_u$ 满足 $\lambda(\tau)=1$。则

$$
 \eta(\tau)^d=1,\qquad
 \eta(\tau)\text{ 中央化 }\eta(\Gamma_E).
$$

这是因为 $\tau^d\in\Gamma_E$ 且 $b(\tau)=1$，并可对所有 $[\tau,\sigma]$ 用同一结论。写 $\eta(\tau)=[h,v]$。原中心字在 $u$ 未歧，故 $h\in K$。由 $D'\hookrightarrow\mathcal L$ 的单射，$h$ 逐点中央化 $\eta(\Gamma_E)$。由 §一 的证明，$h^e=1$。

此时 $v^n=\exp(\pm 2\pi i/d)$。故可写 $v^d=\zeta_n^a$ 且

$$
                 a=\pm1+kd,\qquad h^d=s^a
$$

对某整数 $k$ 成立。对任一素数 $l\mid(n,d)$，$l\nmid a$，所以 $s^a$ 的阶被 $l$ 整除。可是 $h^e=1,\ e_{\mathcal P}\mid d$ 使 $h^d$ 的阶素于 $l$。矛盾。此处适用于 $n\nmid d$ 的情形，不将 $v^d$ 误写为固定的一份本原根。因此上述项为零，包括非幺中央 $s$。得到每份固定层的精确比较

$$
 T'_{G/E}(f')=\sum_{\substack{[s]_K\\ \gcd(\operatorname{ord}s,d)=1}}
                        z_s^{-1} ST_{H_s,\chi}(g_s).
 \tag{268.2}
$$


## 三　逐个下域延拓的权

除以全分解大平移的共同数 $c_m^*\ne0$，按 P078 的极限，从各个普通节点读取稳定基准。若 $(e,d)=1$，直接用 (267.4) 和 §一，此时不进入低群。其余情形只假定真低节点泛一。

先取一份 $\alpha$。对非中央 $[s]_K$，该份 $\alpha$ 在所给 $[s]$ 位置贡献

$$
 \sum_{\substack{[x]_{S_\alpha}\\ x\sim_K s}}
                           \frac{1}{|C_{S_\alpha}(x)|}.
 \tag{268.3}
$$

确搬运者 $k\in K$ 使 $x=k^{-1}sk\in S_\alpha$。因 $C_K(s)$ 连通，每个 $S_\alpha$ 共轭类在左除 $K_s$、右除 $S_\alpha$ 后给一份搬运。低稳定基准是 $z_s/|C_{S_\alpha}(x)|$，再由 (268.2) 的 $z_s^{-1}$ 消去。每个 $x\in S_\alpha$ 的中央化群都满足半单条件，故无漏项。后续低群的中央化群可能不连通，须先按原 T195 §三 的分量数抵消得该低基准。这里只在首边使用单连性。

另一方面，普通完整首边的全部中央项相同且合计系数一。减掉 (268.3) 的全体非中央项后，母稳定项除 $c_m^*$ 的极限为

$$
 \sum_{\alpha}\left(\frac{z}{|S_\alpha|}+a_F(\alpha)-1\right).
$$

(268.2) 保留的中央项只有 $z'$ 个，其总系数为 $z'/z$。把 (268.3) 的保留项加回来，得到

$$
 \lim_m\frac{T'_{G/E}(f'_m)}{c_m^*}
   =\sum_{\alpha}\left(
       \frac{|(S_\alpha)_{\mathcal P'}|}{|S_\alpha|}
           +\frac{z'}{z}(a_F(\alpha)-1)\right).
 \tag{268.4}
$$

特别这里即使 $c$ 非中央，也不能把 $S_\alpha$ 用 $S_\rho$ 或其交换化替换。

## 四　有限群恒等式与上界

对任一有限群 $S$ 有

$$
 \sum_{[c]\ \text{于 } S_{\mathcal P}}
     \frac{|C_S(c)_{\mathcal P'}|}{|C_S(c)|}=1.
 \tag{268.5}
$$

左边乘 $|S|$ 就是交换对 $(c,x)$ 的个数，其中 $c\in S_{\mathcal P}$、$x\in S_{\mathcal P'}$。映射 $(c,x)\mapsto cx$ 是到 $S$ 的双射，确任一元素在自己生成的循环群中有唯一的这两部分。反过来，给定这样的交换对，由两阶互素，$c,x$ 均是 $cx$ 的幂。故原分解就是唯一分解。证毕。

对每个 $\rho$ 用 $S=S_\rho$ 及 $S_\alpha=C_{S_\rho}(c)$，(268.4) 第一项按 (268.5) 合计严格为 $N$。上域固定普通张量的酉实施者迹界及 [P266](P266-uniform-twisted-trace-error.md) 的误差趋零给
$\limsup_m|T'_{G/E}(f'_m)/c_m^*|\le A_E$。
于是得到 (268.1)。若每份额外延拓有 $a_F(\alpha)\ge1$，$A_E=N$ 即逐项迫使 $a_F(\alpha)=1$，尤其 $c=1$ 的全部原类。此时无需计算实施者在重数空间上的相位。
