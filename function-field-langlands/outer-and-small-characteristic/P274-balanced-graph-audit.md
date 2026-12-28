# P274　复核 N225。以图核和双模逐箭头识别平衡迹

约定积分核第一槽是输入，第二槽是输出。设 $Z,\sigma,\mathcal Q,C,\Phi$ 如 [N225](N225-balanced-trace-arithmetic-action.md)，$W=Z^\sigma$。本篇不调用刚性版本的增强迹定理。直接在所取平衡泛函上计算。关键是方向、收缩以及余评价并不要求 $\mathcal O_Z$ 紧。

## 一　平衡与通用实施的方向

$\mathscr E_C=C^\vee\otimes C$ 的 $\mathcal Q\otimes\mathcal Q$ 左作用为

$$
  (a\boxtimes b)\cdot(\lambda\boxtimes w)
       =(\lambda H_b)\boxtimes H_a w.
$$

任意多个这样的作用先把 $b$ 一列按合成倒序，再把 $a$ 一列按顺序排在对象侧。预合成给 $\mathscr E_C^\vee$ 的右作用。因此

$$
  l_C(v)=H_v\Phi,\qquad
  r_C(u)(\lambda\boxtimes w)=\lambda(H_u w)
$$

分别对图模、对角模线性。为避免只核验一次交换，在长度 $m$ 的条分解上，右模约束两边均归结为

$$
       \lambda(H_{b_m}\cdots H_{b_1}H_u H_{a_1}\cdots H_{a_m}w).
$$

合并相邻项、插入单位、给 $u$ 作右作用分别由这串乘法的结合、单位、对称约束给出。左模约束同样用 $\Phi H_b\simeq H_{\sigma^*b}\Phi$ 的幺半相容。于是所得同伦在整个相对张量积上定义。对纯张量核作此检验足够，因从 $C^\vee\otimes C$ 出发的连续函子及其态射等价于分别连续双函子及其态射。

把 $b$ 从图端移到对角端的箭头是

$$
   \operatorname{Tr}(H_u H_{\sigma^*b}\Phi)
   \longrightarrow \operatorname{Tr}(H_u\Phi H_b)
   \longrightarrow \operatorname{Tr}(H_b H_u\Phi).
$$

第二箭头就是循环映射，在秩一上为
$(\lambda H_b)(H_u w)=\lambda(H_bH_u w)$。这里没有把 $H_b$ 与 $H_u$ 再交换。若要把同一腿放回末位以便迭代，需要另用对称约束。

[AGKRRV I §7.10.4](https://arxiv.org/pdf/2010.01906v2#page=96) 及 [§24.3.1](https://arxiv.org/pdf/2010.01906v2#page=252) 给出所需的相对张量积等价。可将 $W$ 上的点写成

$$
          (t,s,\tau_1:t\to s,\ \tau_2:t\to\sigma s).
$$

$t$ 为对角端，$s$ 为图端。平衡将图端的 $b_{\sigma s}$ 经 $\tau_2^{-1}$ 送到 $b_t$，再用第一槽识别 $\tau_1$ 送到 $b_s$。故实施为 $\tau_1\tau_2^{-1}:\sigma s\to s$。取 $\sigma$ 为局部系统的 $f^*$，实施即 $f^*\mathcal E\to\mathcal E$。在曲线上次数 $n$ 的点处，$n$ 次此箭头从 $\mathcal E_{f^n x}$ 运到 $\mathcal E_x$，对应几何 Frobenius。这个计算还说明，换用反向路径作不动点记号时，必须把实施也取逆。

## 二　收缩不需要等变提升的伴随函子

若 $U:A\to C,\ R:C\to A$ 为连续 $\mathcal Q$-模函子，有**模**同构 $\epsilon:UR\to\mathrm{id}_C$，则 $T\mapsto RTU$ 是双侧作用的模函子，且

$$
  r_A(u)(R(\lambda\boxtimes w)U)
    =\lambda(U H_u Rw)
    \xrightarrow{\sim}\lambda(H_u URw)
    \xrightarrow{\epsilon}\lambda(H_u w).
$$

将第一节的整串乘积代入 $H_u$ 后，交换同 $\epsilon$ 相容正是 $\epsilon$ 的模态射条件。故 (225.4) 对整个平衡泛函成立。若只知道 $UR$ 作为普通函子等于恒等，直接取该普通同构作 $\epsilon$ 没有保证。[N223 §三](N223-universal-spectral-projector.md) 在模范畴内改用 $R(UR)^{-1}$ 可以克服此问题，因模函子在底层为等价时其逆带有唯一相容的模结构。

## 三　正则模上先写出左右模核

[AGKRRV I 命题 7.5.4、7.6.4](https://arxiv.org/pdf/2010.01906v2#page=90) 的自对偶为

$$
          \operatorname{coev}=\Delta_*\mathcal O_Z,\qquad
          \operatorname{ev}=\Gamma_!(Z,-)\circ\Delta^*.
$$

[同文推论 7.8.12、§7.9.1](https://arxiv.org/pdf/2010.01906v2#page=93) 给出所需外积和相对积等价，也适用于这些形式仿射概形的无交并取商。设 $A=\mathcal Q$，$\Phi'=L\otimes\sigma^*$，$\gamma:Z\to Z\times Z,\ s\mapsto(\sigma s,s)$。在这个**输入在前**的核约定下，左右模有具体公式

$$
 \begin{aligned}
     (a\boxtimes b)\cdot K&=(b\boxtimes a)\otimes K,\\
     l_A(v)&=\gamma_*(v\otimes L),\\
     r_A(u)(K)&=\Gamma_!(Z,u\otimes\Delta^*K).
 \end{aligned}
$$

第一式对纯外积核由评价立得。第二式把 $\mathrm{id}\otimes\Phi'$ 作用在对角核上，用 $(1\times\sigma)^*\Delta_*\mathcal O_Z=\gamma_*\mathcal O_Z$。第三式就是评价。其模约束是限制外积再作投影公式，对应

$$
     \gamma^*(b\boxtimes a)=\sigma^*b\otimes a,\qquad
     \Delta^*(b\boxtimes a)=b\otimes a .
$$

对 $r_A$ 此约束在纯张量上正是第一节的秩一公式。对 $l_A$ 是把图核的输入作用按图拉到输出，故为 $\Phi'$ 既定的半线性约束。各式在多项作用下一起成立，因它们都是外积沿同一态射的对称幺半拉回。

令 $i:W\to Z$ 取对角侧投影，用第一节的第一槽把图侧投影与之识别。导出基变与投影公式给出

$$
    r_A(u)l_A(v)
       \simeq\Gamma_!(Z,i_*i^*(u\otimes v\otimes L)).
$$

对 $(a,b)$ 的平衡正是按第一节的路径把两份外积限制到交叠。因此在所有条分解次数上相容，所表示的函子为

$$
              N\longmapsto\Gamma_!(Z,i_*(N\otimes i^*L)).
$$

最后 $i$ 为对角的基变，是概形态射。这里 [引理 7.5.5](https://arxiv.org/pdf/2010.01906v2#page=90) 原文就仿射源叙述，不能按字面直接代入 $W$。但其证明完全适用。两边外积等价存在，且

$$
     (i\times1)^*\Delta_{Z,*}\mathcal O_Z
       \simeq(\mathrm{id}\times i)_*\Delta_{W,*}\mathcal O_W
$$

都是同一图的推前。故 $i^*$ 的对偶为 $i_*$，对单位取对偶得到 $\Gamma_!(Z,i_*(-))=\Gamma_!(W,-)$。这证明 (225.5)，只在算术代数叠 $W$ 上另用 [§24.3.4](https://arxiv.org/pdf/2010.01906v2#page=252) 换为通常截面。

**结论。** N225 的平衡、收缩及图核公式在以上约定下相容。此处依赖上游的半线性模作用与模收缩。特别没有从普通迹的向量空间同构推断出算术作用相同。
