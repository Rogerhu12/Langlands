# N243　常数域外型的扭曲固定叠与模收缩

下面三篇把 [N223–227](N223-universal-spectral-projector.md) 的球上界推广到常数域外型，并分离严格算子。参考 [Jihao Liu 原稿定理 6.1–2 及证明，第 98–109 页](README.md#liu) 的扭曲和旋转方法。所取几何范畴及收缩不同，需重新给出证明。特别不把其定理中 $p\nmid |W_G|$ 的假设删掉后当作已知输入。

## 一　设定与半线性

$X_0/\mathbf F_q$ 为光滑真几何连通曲线，$X=X_0\otimes k$，$k=\overline{\mathbf F}_q$，先设亏格正。$G_0/\mathbf F_q$ 是由分裂钉住的连通约化群经算术生成元作用 $a$ 给出的群，中心为环面，允许非分裂。记 $G=G_{0,k}$，$D=\check G$，几何生成元在 $D$ 上作用为 $\theta$。约定在权格上 $\theta^*\lambda=a\lambda$。置

$$
 L=D\rtimes\langle\theta\rangle,\quad
 Y=\mathrm{Bun}_G(X),\quad f=a_Y F_Y,\qquad
 Z=\mathrm{LS}^{\mathrm{restr}}_D(X),\quad \sigma=\theta_*F_X^* .
$$

这里 $F_X,F_Y$ 取分裂模型的 $q$ 次幂态射。$E=\overline{\mathbf Q}_\ell,\ \ell\ne p$，在全部 Satake 构造中一致地取半 Tate 扭。以下使用 [P277–278](P277-two-sided-spectral-retraction.md) 的几何收缩及 [N224](N224-diagonal-for-toral-center.md) 的普通对角专化。它们只涉及 $k$ 上的分裂群和几何曲线，均不要求提升 $a_Y F_Y$ 至混合特征。

给 $\mathcal U=\operatorname{Rep}(D)_{\rm Ran(X)}$ 取自等价 $d$，将各腿的位置测试按 $F_{X,!}$ 传送，将几何标签 $V$ 换为 $V\circ\theta$。令 $\mathcal Q=\mathrm{QCoh}(Z)$。有对称幺半相容的同构

$$
  \mathrm{Loc}\,d\simeq\sigma^*\mathrm{Loc},\qquad
  f_!H_A\simeq H_{dA}f_!,\qquad f_!H^-_A\simeq H^-_{dA}f_!.       \tag{243.1}
$$

第一式由通用张量局部系统和位置积分的投影公式。后两式在有界修改图上同时对两份丛用 $f$。Frobenius 用普遍同胚下的等价，钉住因子按 $a$ 送修改余标。交换输入输出给第三式。多腿比较用 [V. Lafforgue 定理 12.16 及 §12.3](https://arxiv.org/pdf/1209.5352) 的扭曲 Satake 约束。几何标签可先从完整 $L$ 标签限制后取直和项，因由 $D$ 诱导至 $L$ 的表示限制回 $D$ 含原表示。几何态射的相容可在分裂 Satake 上直接取钉住传送检验，毋需将每个几何态射都提升为 $L$ 态射。

取 [P277 §一](P277-two-sided-spectral-retraction.md) 的 $C^\pm$，正向写 $C$。$C^\pm$ 的定义是两种 Hecke 作用下从 $\mathcal Q$ 出发的连续 $\mathcal U$-模函子范畴。于是

$$
       J\ \longmapsto\ f_!\circ J\circ(\sigma^*)^{-1}
$$

是其自等价，在单位处就是 $f_!$。预合成给出的 $\mathcal Q$ 作用使之对 $\sigma^*$ 半线性，正向记为 $\Phi$。投影核也保持，因定义 $\mathcal R$ 所用的乘法右伴随及单位的对偶泛函均在范畴自等价下传送，故 $d\mathcal R\simeq\mathcal R$，与 $\mathrm{Loc}(\mathcal R)\simeq\mathbf1$ 的代数结构相容。旋转时还需给 (243.1) 加中央奇偶修正，见下一篇。该修正不改变底函子。

由此得到 $\Phi$，并在另一步得到 $\mathcal Q$-线性的收缩 $U,R,\ UR\simeq1_C$。这两步之间不要求 $U$ 等变。实际上用 (225.4) 转移到泛端的算子是 $R\Phi U$，没有在泛端选择 Frobenius。

## 二　扭曲固定叠的大小

记 $W=Z^\sigma$，取导出不动点。令 $m=\operatorname{ord}(\theta)$，所以 $\sigma^m=(F_X^m)^*$。由 [AGKRRV I 定理 24.1.4，§25.1.1–3](https://arxiv.org/pdf/2010.01906v2#page=260) 对 $\mathbf F_{q^m}$ 的应用，$\sigma$ 稳定的几何连通分支仅有限多个，在各个这样的分支上 $\sigma^m$ 的带框固定叠是导出仿射概形且局部几乎有限型。这个输入为纯谱侧的结果，不使用同文关于自守幂零支撑的猜想。

固定一个这样的分支，带框呈示记作 $[R/D]$，取几何基点及至其 Frobenius 像的一条路径给出 $\sigma_r$，使
$\sigma_r(hr)=\theta(h)\sigma_r(r)$。对 $\sigma^m$ 使用迭代路径。记 $B_m$ 为该次幂的带框固定概形。依 [Liu 第 105 页](README.md#liu)，在经典截断上，所求带框固定概形是 $(B_m)_{\mathrm{cl}}\times D$ 中的闭子概形

$$
 (r,c,g),\qquad g\sigma_r(r)=r,\qquad
               c=g\theta(g)\cdots\theta^{m-1}(g).                \tag{243.2}
$$

经典测试环上带框对象没有自同构，故从 $(r,g)$ 补出 $c$ 唯一。第一个等式用形式仿射概形的闭对角，第二个用 $D$ 的分离性。由此得经典带框概形为有限型仿射。

导出情形**不**在 $B_m\times D$ 再对 (243.2) 中的冗余方程取导出零点。直接在 $R\times D$ 上对 $g\sigma_r(r)=r$ 作同伦等化。所得 ind-仿射对象收敛、无穷小黏合，具有可表的连通变形理论。确 $R$ 与 $D$ 满足这些条件，前两项由有限极限保持，余切对象由两份微分之差的余纤维给出。在任一测试点，余纤维仍连通，且由原余切对象的完美性仍完美。于是 [同文 §25.1.3](https://arxiv.org/pdf/2010.01906v2#page=261) 所用的导出仿射判据适用，带框对象为导出仿射概形。局部几乎有限型也由有限极限保持。去框得 $W$ 为拟紧且局部几乎有限型的导出代数叠。上述结论在系数特征零中成立，$p\mid m$ 时计算也不变。

## 三　平衡迹

由 [AGKRRV I 推论 7.8.12、§7.9.1](https://arxiv.org/pdf/2010.01906v2#page=93)，对形式仿射概形无交并的群商基底，只要纤维积一端的拟凝聚层范畴可对偶，相对张量积等于纤维积的拟凝聚层。应用于 $Z\times Z$ 和对角、图这两支，得到

$$
       \mathcal Q_\Delta\otimes_{\mathcal Q\otimes\mathcal Q}
                        \mathcal Q_\sigma\simeq \mathrm{QCoh}(W).
$$

这里不要求 $\sigma_r$ 同 $D$ 的作用逐元素交换。特别 (243.2) 中的扭曲等变已经足够。类比 [N225](N225-balanced-trace-arithmetic-action.md)，得连续泛函

$$
       \mathfrak T:\mathrm{QCoh}(W)\longrightarrow\mathrm{Vect}_E,
       \quad\mathfrak T(i^*v)=\operatorname{Tr}_C(H_v\Phi).
$$

平衡同构是 $\sigma z\to z$ 的普适实施。若在 $\sigma$ 稳定的几何开闭分支 $Z_1$ 上，泛端 $A_1$ 是 $\mathcal Q_1$ 的正则模，则按 [P274](P274-balanced-graph-audit.md) 的图核计算

$$
  \mathfrak T(N)=\Gamma_!(W_1,N\otimes i^*\mathcal L_1),\qquad
     \mathcal L_1=R\Phi U(\mathbf1_{Z_1}),\quad W_1=Z_1^\sigma ,    \tag{243.3}
$$

对支撑在 $W_1$ 上的 $N$ 成立。证明中 $i:W_1\to Z_1$ 是对角的基变，图核的相容性只用投影公式，并不要求图的带框提升固定换框群。这里 $W_1$ 的带框概形仿射，换框群特征零约化，通常截面连续且与 $\Gamma_!$ 相等，亦可只在下文的光滑开闭部分使用该等式。

由 [N223 §四](N223-universal-spectral-projector.md)，$\mathcal L_1$ 在任一几何点的纤维为零或一条分次线。该论证仅用 $\Phi$ 的半线性及可逆性。具体地，$R\Phi^{-1}U$ 与 $R\Phi U$ 的两种合成均为 $RU$，且 $RU$ 复合作用于任一侧都给原算子。故在一处纤维非零时，由 $R\Phi U\circ RU=R\Phi U$ 知 $\sigma$ 像处的幂等纤维也非零；同理本点亦然。幂等纤维各为 $E$，两互逆半线性核的相应纤维张积为 $E$，结论随之成立。
