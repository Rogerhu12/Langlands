# P306　逐腿输运核对 Xue 的 Weil 群同态

复核 [N243](N243-twisted-fixed-stack-and-retraction.md) 的半线性及 [N244](N244-twisted-excursion-before-center.md) 的严格算子。这里保留 [P274](P274-balanced-graph-audit.md)、[P275](P275-kernel-normalization-audit.md) 的平衡核比较和 [P305](P305-faithful-diagram-and-lisse.md) 的准光滑性。结论为选择几何次数一生成元的提升后，(244.4) 在经典点的值及作用在空腿函数上的算子确实如所写。不主张从点值恢复导出函数。

## 一　未积分的旋转

取几何有序块 $A,B$，修改标号按 [P276 §一](P276-frobenius-sign-audit.md)，所以 $A$ 的修改先从输出丛走向输入丛。令 $d$ 同时对位置作 $F_{X,!}$，标签改为 $V\circ\theta$。这确实按 $a$ 送去修改余标，因为对偶群上几何生成元在字符的**左**作用是逆拉回。以 $\sigma=\theta_*F_X^*$ 拉通用系统后，用任意测试作紧支积分，按投影公式得到 $\mathrm{Loc}(dA)=\sigma^*\mathrm{Loc}(A)$。

在有界 Hecke 链上 [P276 §二](P276-frobenius-sign-audit.md) 的相对 Frobenius 映射现在是

$$
    h\longmapsto (\operatorname{in}(h),a F(h))
    \quad\text{落在}\quad Y\times_{f,Y,\operatorname{in}}\mathcal H_{dA}.
$$

同原证明只多一个钉住同构。在对调两丛的作用上交换输入输出再作同一计算。两种映射都是可表有限万有同胚。局部坐标改变 $a$ 按根群钉住传送，故不改变半 Tate 幂。对完整标签，给定移动位置上的原系数，到传送标签所需的箭头为

$$
       V(h)\longmapsto V(\theta h),\qquad
       I_V=V(1,\theta),\quad I_V V(h)=V(\theta h)I_V .
$$

这是乘在几何旋转之前的系数箭头。为使它对一般几何态射也有意义，可先用诱导直和的函数代数标号，分量 $j$ 的作用为 $V_0\circ\theta^{-j}$。按该式 $I$ 把 $j$ 的向量送至底向量空间的 $j+1$ 项，后者在 $\theta$ 预合成后正好又有 $V_0\circ\theta^{-j}$ 作用。张量时按相同指标取项，收并亦同。其几何值由 [V. Lafforgue 定理 12.16](https://arxiv.org/pdf/1209.5352#page=158) 对纯商表示的断言固定。参看 [Liu 第 100 页](README.md#liu)。

[P275 §三](P275-kernel-normalization-audit.md) 中删双投影的步骤只要求 $d\mathcal R\simeq\mathcal R$ 的单位相容性和 $\mathrm{Loc}$ 后的双变量满忠实性。前者由定义在幺半自等价下的传送给出，后者由 [AGKRRV III 推论 2.3.3](https://arxiv.org/pdf/2102.07906v2#page=24) 分别固定另一变量并函子化。故 (244.3) 下原始旋转与普通核交换相同。两块测试足以检测未积分箭头。确同文 [§1.3.3](https://arxiv.org/pdf/2102.07906v2#page=15) 取 $Y=X^J$ 和零截面后迭代给

$$
       \mathrm{QLisse}(X^I)=\mathrm{QLisse}(X)^{\otimes I}.
$$

这一步只用几何乘积，无须假设 $Y=\mathrm{Bun}_G$ 的幂零支撑定理。构造性外积经 Künneth 给外积函子的满忠实性。两块 Verdier 对偶的张量积检测其中的态射，由 [P305 §二](P305-faithful-diagram-and-lisse.md) 的转换正可使用星配对。以上取等价及其自然变换，未用逐茎相同推出导出层态射相同。

分块循环在非空支撑上有 $e(A)+e(B)=0$，因为 $2\rho_G\bmod 2$ 固定于 $a$，且杀余根。按 [P276 §三](P276-frobenius-sign-audit.md)，普通核交换到 Satake 交换之差为 $(-1)^{e(A)e(B)}=(-1)^{e(A)}$，由 $z_\rho$ 的张量自同构消去一次。该自同构在 $\mathrm{Loc}(\mathcal R)$ 上恒等，因为是单位代数上的自同构。归一后的方向为从移动块的 $F_X$ 拉回到原位置，几何上对应

$$
 y_0\xrightarrow{A} y_1\xrightarrow{B} f(y_0)
 \quad\longmapsto\quad
 y_1\xrightarrow{B} f(y_0)\xrightarrow{dA} f(y_1)
$$

对紧支复形的反向拉回。次数 $n$ 的局部标签只需绕行后的 $V(1,\theta^n)$，可将前 $n-1$ 步当作几何标签传送。

## 二　对角泛点与乘积泛点

固定同 [Xue §§1.2.6–8](https://arxiv.org/pdf/2012.12833#page=8) 一致的从乘积几何泛点到对角几何泛点的专化。记 $k=\overline{\mathbf F}_q$，各个函数域代数闭包为 $\overline F_i$，已经由专化嵌入独立变量乘积函数域的代数闭包。记 $\mathrm{pow}_q$ 为代数闭域上的绝对 $q$ 次幂。对任一元组 $u_i\in W(X_0)$，令 $n_i$ 是几何次数，即 $u_i$ 在 $k$ 上为 $q^{-n_i}$ 次幂。取函数域 Weil 群提升 $\widetilde u_i$，令

$$
     \epsilon_i=\mathrm{pow}_q^{\,n_i}\widetilde u_i .
$$

它在 $k$ 上恒等，在第 $i$ 个 $F_i^{\mathrm{perf}}$ 上为绝对幂。由
$\bigotimes_{i,k}\overline F_i$
的整性和所选嵌入，$\otimes_i\epsilon_i$ 在分式域上的自同构可延拓为乘积代数闭包的自同构 $\epsilon$。它正落在 Xue 的 $\mathrm{FWeil}$ 中，且由其 §1.2.7，

$$
       \Psi(\epsilon)_i
             =\mathrm{pow}_q^{-n_i}\epsilon_i=\widetilde u_i .
 \tag{306.1}
$$

张量积的嵌入也可由几何变量独立直接验证。对有限多个有限扩域，取对应仿射开曲线的乘积，它在代数闭域上整，投影到原曲线乘积在适当开上有限。乘积泛点之上的同态核落在零素理想上，因整性及有限性只能为零。再取余极限。

[Xue (1.9)](https://arxiv.org/pdf/2012.12833#page=9) 的次序是先施 $\mathrm{sp}_\epsilon^*$，再施各支偏 Frobenius 的 $n_i$ 次幂。将前一个茎比较拉回对角泛点的茎，对外积复形由专化投影的函子性逐因子正是 $\epsilon_i$ 的比较。外积上的这个比较是茎函子的自然变换，故延拓到前节的张量积，允许再张量任一参数范畴的恒等函子。此处对两个茎采用的识别均由同一专化给定，在移动过的目标茎上将专化也施相同的 $F_X^{n_i}$。逆幂在 étale 层上按普遍同胚的逆等价解释，或先证 $n_i=0,1$ 再用逆与复合。因此在商后通常上同调上得到的就是 $u_i$ 的乘积 Weil 作用，由同文命题 6.0.10、6.0.13 与 (306.1) 保证。商前用 [P305](P305-faithful-diagram-and-lisse.md) 的幂格分离。

## 三　同一作用的谱值

取几何次数一的 $w$，按 $\epsilon_w=\mathrm{pow}_q\widetilde w$ 固定换框路径。若 $r$ 为几何表示，则 $F_X^*r$ 传回原框后在 $u\in P$ 上的矩阵为 $r(w^{-1}uw)$，因为绝对幂与域自同构交换。因此 $(r,g)$ 的固定方程为

$$
       g\theta\big(r(w^{-1}uw)\big)g^{-1}=r(u).
$$

这与 $\beta(u)=r(u),\ \beta(w)=(g,\theta)$ 的乘法关系一致。特别若 $u_i=w^{n_i}t_i,\ t_i\in P$，则第二节的整套比较在经典参数上的矩阵为

$$
               V_i\big((g,\theta)^{n_i}\big)V_i(r(t_i)).
$$

按第一节，$n_i=1$ 时是先施 $V_i(1,\theta)$，再按普适实施施 $V_i(g)$。也可取 $G$ 为具有三次常数下降的限制环面，三个几何权由 $a$ 循环置换。令 $V$ 取其中一个权的诱导，$V(1,\theta)$ 将 $j$ 送到 $j+1$，这时若把该箭头取逆，第 $j-1$ 项预合成 $\theta$ 后回不到原来第 $j$ 项的权。因而二次图可能掩盖的方向错误在三次图已可判别。

创生及湮灭使用 [V. Lafforgue (12.18)–(12.20)](https://arxiv.org/pdf/1209.5352#page=163) 的 $\Delta D$ 不变与余不变。把前述茎输运置于中间后，在 $W$ 的单位上给出实际复合

$$
    \mathbf1\longrightarrow i^*\mathscr V_{\bar\eta^I}
       \longrightarrow i^*\mathscr V_{\bar\eta^I}
       \longrightarrow\mathbf1 .
$$

各步与 $\mathfrak T\otimes1$ 的交换可在外积上检验，故作用在 $M$ 上正是通常算子。此论证只需选定一个提升得到单位自同态，其经典点值及在普通紧支上同调上的作用与提升无关。没有用经典点检测导出全局截面的单射性。泛点上的连续 Galois 延拓只在已有该延拓的有限维尖点部分使用。
