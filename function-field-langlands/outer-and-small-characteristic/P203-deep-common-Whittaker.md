# P203　任意根系的余伴随主字，半阶极点界及不可分旗的全域排除

从 [N146](N146-oversized-coadjoint-cones.md) 的典范点反例转向 [N147](N147-G2-meromorphic-Whittaker.md) 的带零点相位。这里不逐型解余伴随方程。让**每个简单根字在同一批点有深公共零因子**，另外的零因子和各重数可以不同。得到全根系、全特征的定量极点界和全域有理性。对原文 II 的奇异闭纤维先在每个正规化分支得结论，粘合另论。

## 一　置零判据

设 $G$ 分裂半单，$B=TN$ 为正 Borel，$\Phi^+$ 正根系，$B^-$ 为相反 Borel。以下在任意域上工作，向量用 Chevalley 根基。取

$$
       f(x_\alpha)=
       \begin{cases}1&\alpha\text{ 正单根},\\0&\text{其它根},\end{cases}
         \qquad f|_{\mathfrak t}=0 .
$$

${\rm Ad}^*_r f$ 在正根上仍为这些值，因 $N$ 共轭只添高根。依任意固定顺序写 $r=\prod_{\alpha>0}x_\alpha(r_\alpha)$，记 $h_\alpha$ 为根高。置

$$
       F_\beta(r)=({\rm Ad}^*_r f)(x_{-\beta})\quad(\beta>0).
$$

则 $F_\beta$ 为权 $h_\beta+1$ 的整齐次多项式，变量的权为 $h_\alpha$。确经伴随环面的 $\rho^\vee(s)$ 缩放时，$f$ 权为负一，$x_{-\beta}^*$ 权为 $h_\beta$。伴随环面在各根群及对余伴随表示的作用足够，不要求余标在给定中心模型有升。

**引理。** 所有 $F_\beta$ 的共同几何零点只有 $r=1$。此处不加环面坐标方程。

证明。在共同零点 $\theta={\rm Ad}^*_r f$ 消灭 $\mathfrak n^-$。其环面分量必为零。确 $\theta,f$ 都消灭 $\mathfrak n^-$，按 $B^-wB^-$ 分解，先撤两边的 $B^-$ 不改环面限制，剩余两个限制由 $w$ 搬运，见 [P086 §一](P086-quasiminuscule-detector.md)。于是 $\theta=f$。而 $f$ 消灭的负 Borel 旗只有标准一份。若 $g\in B^-wB^-$ 给另一份，则左侧 $B^-$ 作用后正单根坐标仍非零，故 $w^{-1}$ 不送任何正单根到负根，只能为一。于是 $rB^-=B^-$，即 $r=1$。全程仅对几何点，不要求该公共零概形约化。证毕。

若一份逐点幂零的 $\theta$ 限制到 $\mathfrak n$ 为给定非退化简单字 $f_u$，则在代数闭包内有唯一 $r\in N$ 使 $\theta={\rm Ad}^*_r f_u$。确用 $BwB^-/B^-$ 分解一份被消灭的负旗，必须 $w=1$。搬回后简单字未改，消灭整个负 Borel 已固定余下坐标。唯一性由上引理及伴随环面校准。若 $\theta,f_u$ 在域 $K$ 定义，则 $r$ 在纯不可分有限扩张内定义，特征零时已在 $K$ 内。

## 二　半阶界

取离散赋值环，分式域 $K$，$v(t)=1$，约定 $v(0)=+\infty$。设 $u_i$ 是非零整元素，$m_i=v(u_i)\ge0$，

$$
 m_*=\min_i m_i,\qquad
 m_\beta=\sum_i b_i m_i \quad\left(\beta=\sum_i b_i\alpha_i\right).
$$

对上述解 $r$ 在代数闭包中取延拓赋值。若 $\theta$ 整，则

$$
             \boxed{\quad v(r_\alpha)\ \ge\
                      -m_\alpha+\frac{h_\alpha m_*}{2} .\quad}       \tag{203.1}
$$

特别若所有 $m_i=0$，则 $r$ 整，即使它最初并不有理。

证明。令 $\lambda$ 为伴随环面中 $\alpha_i(\lambda)=u_i$ 的元素，$r'=\lambda r\lambda^{-1}$。则

$$
       {\rm Ad}^*_\lambda\theta={\rm Ad}^*_{r'}f,\qquad
       v(r'_\alpha)=m_\alpha+v(r_\alpha),\qquad
       v(F_\beta(r'))\ge m_\beta .
$$

若 $r'\ne1$，置 $c=\min_\alpha v(r'_\alpha)/h_\alpha$。对赋值为 $-c$ 的元素按根高缩放 $r'$，所得各坐标整且至少一枚为单位。由引理，至少一份 $F_\beta$ 在此整点为单位。故

$$
           (h_\beta+1)c=v(F_\beta(r'))\ge m_\beta\ge h_\beta m_* .
$$

这给 $c\ge m_*/2$，证毕。若 $r'=1$ 则不等式自然成立。证明不需要将任何 Chevalley 高次矩阵在 $p$ 处求逆。

## 三　全域下降不受不可分次数影响

令 $C$ 为代数闭域上光滑射影连通曲线。取线丛 $W$（通常为 $\omega_C$ 或正规化拉回的对偶化线丛），$T_0$ 为一份环面丛，$L_i$ 是简单根线丛，给非零映射 $u_i:L_i\to W$ 的零除子 $D_i$。对根 $\alpha$ 记 $D_\alpha=\sum b_i D_i,\ L_\alpha=W^{h_\alpha}(-D_\alpha)$。取有效除子 $E$ 满足

$$
                    2E\le D_i\quad(\text{一切 }i).
$$

设 $z$ 是 $N^{T_0}$ 挠子，$\theta$ 为相应 $G$ 丛上整的 $W$ 值余伴随场，逐点幂零，限制到 $\mathfrak n$ 给 $f_u$。若

$$
                \deg E-\deg W>\max(0,(2g(C)-2)/p),                 \tag{203.2}
$$

则上述 $r$ 在每份一般标架中均在原函数域内，定义了一份有理负旗。它在 $D_i$ 外整，局部每份根坐标的极点至多为

$$
                       P_\alpha=D_\alpha-h_\alpha E .             \tag{203.3}
$$

特征零时有理性和 (203.3) 不需 (203.2)。

证明。令 $F$ 为绝对 Frobenius，
$\mathcal B_e=F^e_*\mathcal O_C/\mathcal O_C$。
它也可写成 $\mathcal O_C^{1/p^e}/\mathcal O_C$。对每个 $h\ge1$，置 $M_h=W^h(-hE)$。有

$$
                         H^0(C,\mathcal B_e\otimes M_h)=0
                                  \quad(e\ge1).
$$

确微分给 $\mathcal B_1\hookrightarrow F_*\Omega^1_C$，由光滑曲线的局部参数或函数域的 $p$ 基可知其核恰是 $p$ 次幂。故对一切 $j\ge0$，
$H^0(\mathcal B_1\otimes M_h^{p^j})$
嵌入 $H^0(\Omega^1_C\otimes M_h^{p^{j+1}})$，由 (203.2) 后者为零。再用相继 Frobenius 的正合列及投影公式得断言。

取有限个开标架、同一足够大的 $e$。按根高递推。换标架是环面缩放及以 $N$ 的整元左乘。群法的高度 $h$ 分量是两个该分量相加再加低高度坐标的多项式，因而在低高度已知有理后，$r_\alpha$ 模过有理函数之差按 $L_\alpha$ 变换。由 (203.1)，沿 $P_\alpha$ 清极点后得到

$$
       H^0(C,\mathcal B_e\otimes L_\alpha(P_\alpha))
                            =H^0(C,\mathcal B_e\otimes M_{h_\alpha})
$$

的一份截面。这里所用商确实注入一般点模有理函数的商，因为 $\mathcal O_C$ 在函数域中整闭。上式为零，故该坐标已在函数域中。递推给全体坐标。证毕。

## 四　约化 Gorenstein 曲线

若 $C$ 为几何约化的射影 Gorenstein 曲线，取 $W=\omega_C$，在各正规化分支 $\widetilde C_j$ 先用 $W_j=\nu_j^*W$。只须 $\nu_j^*E$ 逐支满足 (203.2)，因为上文并未要求 $W_j$ 等于分支的典范线。以总商环为有理函数，此时仍有唯一的几何负旗，且已在各**原分支函数域**定义。特殊奇点处的剩余自由度不能直接删掉。若 $D_i$ 的支撑全在光滑部，局部 $r$ 在正规化环 $\widetilde{\mathcal O}$ 整。故模 $N(\mathcal O)$ 的剩余部分经

$$
            N(\mathcal O/\mathfrak c)\backslash
                              N(\widetilde{\mathcal O}/\mathfrak c)
$$

给出，其中 $\mathfrak c$ 是导子理想。确两边的根坐标均可提升，而模 $\mathfrak c$ 的幺核相同。进一步还需将 ${\rm Ad}^*_r f_u$ 落在 $\mathcal O$ 的方程加回，这一条件同样只用上述有限商环。这样保留了 [N151](N151-G2-singular-curve-correction.md) 类型的奇点修正，未用“在正规化上整”代替“在原曲线上整”。

**界限。** (203.1) 处理全部坏素数，包括 $E_6,E_7,E_8$ 及 $F_4$。它是临界支撑的约束，不能单独给出齐次积分的非零专化。
