# N246　不假定中心光滑的对角专化

本篇把 [P245–248](P245-integral-Vinberg-diagonal.md) 对一般中心的构造与 [N224](N224-diagonal-for-toral-center.md)、[P279](P279-integral-diagonal-audit.md) 中后来的核验接合。结论为任意分裂连通约化群 $G/W(k)$ 的普通对角比较

$$
                    (\Delta_{Y_k})_!\mathbf1\ \xrightarrow{\sim}\
                    \mathrm{Sp}((\Delta_{Y_K})_!\mathbf1),        \tag{246.1}
$$

其中 $Y=\mathrm{Bun}_G$，符号沿用 N224。本篇同 P246 的编号独立。关键是从头至尾避开 $T\to T_{\rm ad}$ 的整截面假设。

## 一　赋值分解时只在伴随群取 Cartan

取 [P245](P245-integral-Vinberg-diagonal.md) 的 $V,a,A,s,\mathcal V,\bar Y$，以及相对态射 $\bar\delta:\bar Y\to Y^2$。大胞腔、整权片、正则优势权生成全权格，均对一般 $G$ 成立。外部环面在泛非退化部分按群概形自由，不要求中心约化。给定 DVR 测试，仍如 N224 §一 在特殊曲线一般点的完备严格 Hensel 化 $O$ 上，约到 $m s(b)$，其中 $m\in M(L)$，$L=\operatorname{Frac}(O)$。由简单根给
$\bar b\in T_{M,\mathrm{ad}}(L)$，坐标为非零的 $b_i$，并有

$$
                     s(b)v=\operatorname{Ad}_{\bar b^{-1}}(v)s(b)
                     \quad(v\in M).
$$

这是 [P245 (245.2)](P245-integral-Vinberg-diagonal.md) 的整等式，定义只用 $T_{M,\mathrm{ad}}$ 的作用。

对 $\bar m\bar b^{-1}$ 在 $M_{\mathrm{ad}}$ 内用 Cartan 分解，按 [P279 §一](P279-integral-diagonal-audit.md) 的整共轭论证，可取中项为指定环面中的反优势赋值。将两个整因子写成

$$
            \bar u\cdot d_1,\qquad d_2\cdot\bar v,\qquad
             u,v\in M(O),\quad d_i\in T_{M,\mathrm{ad}}(O).
$$

理由是先在剩余域上用可提升的元素移入大胞腔。剩余域无限，分裂 $M$ 的有理点稠密，到伴随群的像仍稠密，故可选这样的平移，且所选点由光滑性整提升。大胞腔中两侧幺根元经中央商同构提升，整环面元用共轭移到所需一端。于是

$$
   \bar m\bar b^{-1}=\bar u\,t_0\,\bar v,\quad
   h=u^{-1}m\,\operatorname{Ad}_{\bar b^{-1}}(v^{-1}),\quad
   \bar h=t_0\bar b .
$$

此处 $t_0$ 已吸收两整环面元。$h$ 是 $M(L)$ 中实际构成的元素，因伴随环面的逆像为 $T$，故 $h\in T(L)$。得到

$$
             m s(b)=u h s(b)v,\qquad
             v_O(\alpha_i(h))\le v_O(b_i)\quad(i\in I).
$$

未要求 $t_0$ 或 $\bar b$ 单独可提升。用原 DVR 的素元作 $(-v_O(h))(\pi)$ 后的整性、余点非退化、正规曲面延拓及权片检验唯一性同 N224 §一。遂得 $\bar\delta$ 真。

## 二　开部的系数不作常秩假设

记 $\pi:T\to T_{\rm ad}$。在可逆部 $G^+\to T_{\rm ad}$ 有截面 $s$，这同 $\pi$ 有截面是两回事。对 $b\in T_{\rm ad}$ 的截面即从按 $\operatorname{Ad}_{b^{-1}}$ 扭曲的源丛到靶丛的同构。忘掉靶丛及该同构给

$$
    \mathcal V^\times\simeq Y\times T_{\rm ad}.
$$

这个等价由保留源丛和 $b$ 定义，外部 $T$ 只在第二项按 $\pi$ 平移。故 $\bar Y^\times\simeq Y\times BZ_G$，原对角经给定平凡 $Z_G$ 标架的态射 $d$、开嵌入 $j$、$\bar\delta$ 分解。将 $j_!d_!\mathbf1$ 沿**光滑**覆盖 $\mathcal V\to\bar Y$ 拉回为

$$
                  \mathcal F=a^*j_{A,!}\pi_!\mathbf1_T.           \tag{246.2}
$$

使用的是 $T$ 光滑。这里 $BZ_G$ 可由 $[T_{\rm ad}/T]$ 呈示，未把给平凡中心标架当光滑覆盖。

在 $\mathcal V^\times$ 上验证专化同构。由权格的 Smith 标准形，$\pi$ 是分裂环面投影与有限幂态射的复合。投影按 N224 §二 的紧化给同一紧支复形，有限幂态射真，故在 $T_{\rm ad}$ 上

$$
          \pi_{k,!}\mathbf1\longrightarrow
                    \mathrm{Sp}(\pi_{K,!}\mathbf1)
$$

是同构，由真基变给出。再用 $Y$ 的光滑性拉回。即使某个幂为 $p$，此处也是对整目标取附近圈，不能把右边先限制到一条固定截面再求附近圈。例如 $t\mapsto t^p$ 的特殊纤维是普遍同胚，每个几何茎只有一维，泛端的通常茎有 $p$ 维。此差异不反驳上述基变，但排除了把两端统一看成固定秩正则表示的做法。

## 三　边界上只需可提升的缩放

在 $I$ 非全体的边界点 $x$，按 [P248 §二](P248-diagonal-specialization.md) 构造两份相反约化并换成 Levi 延拓的 $y$。所取权要求在 $I$ 上配对零、其余严格正，可乘整倍落入根格。决定两旗时在已知光滑的轨稳定子上检验几何点，见 P279 §四。Levi 交叠关系只用第一节的 $\operatorname{Ad}_{\bar b^{-1}}$，不选 $b$ 在 $T$ 的根。辅助开轨仍是 [P247 (247.1)](P247-affine-attracting-chart.md) 的 $N^-\times M\times A_I\times N$。因此 [P246](P246-disc-formal-comparison.md) 的共同缺陷圆盘及 P279 §二、三 的平坦胶合、混合特征导子和 étale 比较照用。比较是 **$A$ 上** 的，故对 (246.2) 的整份系数同样成立。这里只用两张光滑图共享同一个来自 $A$ 的复形，不要求它在整个 $A$ 上光滑。

在 $y$ 的仿射辅助图上，用

$$
                (\nu(z)^2,\nu(z)^{-1},\nu(z))
$$

的作用，$\nu\in X_*(T)$ 在 $I$ 上为零，其余严格优势。可将有理余标乘整倍得到它。由 [P247 §§二、三](P247-affine-attracting-chart.md)，这是非负分次，$y$ 有位于零作用像内的提升。底坐标缩放为乘 $\pi(\nu(z)^2)$，它**按定义**由 $T$ 的乘法提升。于是 $\pi_!\mathbf1_T$ 对此缩放等变，同样的等变性给泛端 $\mathcal F$。零作用像上至少一个简单根坐标消失，$\mathcal F$ 为零。按 (247.3) 及 P279 §四，专化在该像上也为零。这里取直和项只用泛端的有限幂覆盖，不在特殊端要求任一幂可分。由共同邻域传回 $x$。

开部同构和边界消失给 (246.2) 的标准专化同构。开延零的比较由开部恒等经伴随给出，真推前由真基变给出，投影与有限幂映射由第二节给出。光滑下降后沿 $\bar\delta$ 真推前，各比较的复合即 (246.1)。

## 四　应用到常数域群

现在 [N243–245](N245-strict-unramified-upper-twisted.md) 允许**任意中心**。以下列出还需修改的两处，避免在记号中仍默认中心连通。

* [P277](P277-two-sided-spectral-retraction.md) 的 (277.5) 改用 (246.1)。其余是两种有序 Hecke 核及特征零泛端的等价，只涉及约化群本身光滑。几何端 $Z(D)^\circ$ 一律在特征零系数上取。
* (244.1) 后取 $Z_{\rm t}=(Z_G)_{\rm red}^\circ$ 的不变余标格。它与原 $Z_G$ 有相同余标格，且到 $G_{\rm ab}$ 为等源。有限商的地方点均紧，处处好模型下属于整点，因此自由格的余紧性不变。更具体地，在有限域上按字符的扭作用，可将 $Z_G$ 送入某个环面，商为环面。$Z_G/Z_{\rm t}$ 的点在各处构成有限群，且每一中心有理地方元的赋值向量属于 $X_*(Z_{\rm t})$，乘当地素元的反余标后成为整点。因常数群局部在有限未歧扩张上分裂，赋值向量已为分解群不动，此分解在原域成立。故阿代尔中心仍等于 $Z_{\rm t}(\mathbb A)$ 与全部中心整点的乘积。$Z_{\rm t}$ 的次数零部分按 N244 处理。由此 (245.2) 不变。

本篇给一般中心的直接空级上界。带级别的广义离散作用及中心页分离另见 [N237](N237-central-descent-in-order.md)，不由对角比较单独推出。
