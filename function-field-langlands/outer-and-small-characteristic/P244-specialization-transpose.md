# P244　球上界只需专化的转置，不用专化保紧或 Verdier 商

本文重排 [N143](N143-Beilinson-specialized-image.md) 至 [N145](N145-unramified-upper-all-primes.md)。给出对 N142 的保紧、N143 的精细 $*$ 核与余单位、N145 §二 的幺代数论证均无依赖的替代。仍须核查特征零等价、GR 的普通 $!$ 对角专化以及球迹同几何 Hecke 的匹配。后两项分别见下篇。下称

- [A1](https://arxiv.org/pdf/2010.01906v2) 为 AGKRRV 的限制局部系统论文。
- [A2](https://arxiv.org/pdf/2012.07665v2) 为其幂零自对偶论文，[A3](https://arxiv.org/pdf/2102.07906v2) 为迹论文。
- [GR](https://arxiv.org/pdf/2508.02237v1) 为 Gaitsgory–Raskin 的专化论文。

## 一　充分条件

沿 N144 记 $Y=\operatorname{Bun}_G$，泛端 $K$ 特征零，特殊端 $k=\overline{\mathbf F}_q$。令

$$
 Z=\operatorname{LS}^{\rm restr}_{\check G,k},\quad
 \mathcal Q=\operatorname{QCoh}(Z),\quad
 A=\operatorname{Shv}_{\rm Nilp}(Y_K)_{Z},\quad
 D=\operatorname{Shv}(Y_k),\qquad S=\operatorname{Sp}|_A .
$$

$Z$ 通过曲线特殊化作为泛端参数叠的开闭部分。泛端 $A$ 上的 Hecke 系数由 $Z$ 上的通用系数提升。所有张量积取连续导出版本。

只取如下三条几何输入。

1. 泛端使用特征零几何 Langlands 等价和 A2 定理 3.2.2。其自对偶的配对为 $d_K(a,a')=R\Gamma_c(Y_K,a\otimes^*a')$，单位 $l_A\in A\otimes A$ 在普通外积下是

$$
          P_{K,k}^{(1)}v_K=P_{K,k}^{(2)}v_K,\qquad
          v_e=(\Delta_{Y_e})_!\mathbf 1_{Y_e}.
$$

这里 $P_{K,k}$ 是整幂零投影再取 $Z$。由 A2 命题 3.1.4 的整份恒等式限制而来。限制时可交换槽，因为 [A2 (2.4)](https://arxiv.org/pdf/2012.07665v2#page=18) 的 Chevalley 变换保 $Z$，且谱作用可用 A1 推论 12.8.4(b) 从 Ran 作用识别。具体说，$d_K(H_Ba,a')=d_K(a,H_{\tau B}a')$ 由交换修改的源和靶得到，再将此等式沿 Ran 到 $\mathcal Q_K$ 的作用延拓。故在开闭分支分解中，$Z$ 与其补集配对为零。
2. GR (4.5)、命题 4.2.5 及相邻融合相容方块，带参数的命题 4.3.3 的交换式和注 4.3.4。特殊端记 $P=H_{\mathcal R}$，$\mathcal R$ 用 A3 §2.4 定义。这里仅当作具体积分 Hecke 函子，不要求其在 $D$ 中的像是幂零层。特殊端曲线的局部系统提升后再专化为原系数。
3. GR 推论 5.1.5 的 $\operatorname{Sp}(v_K)\simeq v_k$。

这给出在普通层范畴中的等式

$$
  L:=\boxtimes(S\otimes S)(l_A)
       \simeq P^{(1)}v_k\simeq P^{(2)}v_k\quad
                         \text{于 }D(Y_k\times Y_k).
 \tag{244.1}
$$

式左用 GR (4.5) 由纯外积连续延拓。不需要把全对角 $v_k$ 分解成外积。

## 二　先在专化像上证 $P=1$

令 $C\subset D$ 为闭于余极限、稳定的满子范畴，由 $S(A)$ 生成。它由一小集生成，因 $A$ 可呈示，取一组生成元映到 $D$ 即可，故仍可呈示。记嵌入为 $j$，$S=jU$。**本段没有要求 $j$ 的右伴随连续。**

证明 $Pj\simeq j$ 时须处理 $D$ 中的全部态射。单有 $PS\simeq S$ 不够。对有限腿 $I$ 置 $\Lambda_I=\operatorname{QLisse}(X_k)^{\otimes I}$。有全忠实嵌入

$$
 C\otimes\Lambda_I\longrightarrow
 D\otimes\Lambda_I\longrightarrow D\otimes\operatorname{Shv}(X_k^I)
             \xrightarrow{\boxtimes}\operatorname{Shv}(Y_k\times X_k^I).
 \tag{244.2}
$$

第一箭头由 $\Lambda_I$ 可对偶，张量后等于对 $\Lambda_I^\vee$ 取连续函子。第二箭头用 $D$ 可对偶，见 A1 §§F.1.1–2 的全层紧生成。先在每个曲线因子嵌入 $\operatorname{QLisse}(X_k)\hookrightarrow\operatorname{Shv}(X_k)$，并对其余可对偶因子张量，最后作曲线因子间的外积。所用的是张一个可对偶范畴保持全忠实，无须 $\operatorname{QLisse}$ 的嵌入保紧。尤其 $X_k=\mathbf P^1$ 时，不能把 $\operatorname{QLisse}$ 当作 $\operatorname{IndLisse}$，见 A1 §1.3.3、附录 E.2.6；该情形 $\operatorname{QLisse}$ 仍可对偶。最后箭头用 A1 §F.9.1 的全层结论。这里没有引入 §F.9.3 之后的半维条件。

对每个 $a\in A$，

$$
       H_{V,k}(Sa)\simeq\operatorname{Sp}(H_{V,K}a)
               \in\operatorname{Im}(C\otimes\Lambda_I).
$$

由 (244.2) 的像对余极限封闭，取满子范畴时 Hecke 系统及其融合约束均下降到 $C$。各腿达到此结论后可在 $\operatorname{End}(C)\otimes\Lambda_I$ 中表示这些函子，因为 $\Lambda_I$ 可对偶。由 [A1 定理 8.1.4、(8.10)](https://arxiv.org/pdf/2010.01906v2#page=103)，这些数据给出 $\mathcal Q$ 作用，取遍 Ran 等于经 $\operatorname{Loc}$ 的作用。如需仅用无腿函子看 $U$ 的线性，将多腿等式各张任意曲线系数、沿腿取紧支积分，得到 Ran 线性，再用 A1 推论 12.8.4(b)。

现在用 [A3 推论 2.4.9](https://arxiv.org/pdf/2102.07906v2#page=26) 的 $\operatorname{Loc}(\mathcal R)=\mathcal O_Z$，得到

$$
                         Pj\simeq j .                          \tag{244.3}
$$

这是 $C$ 的全部态射上的自然等价。

## 三　直接用转置

取双线性函子 $d_k(F,G)=R\Gamma_c(Y_k,F\otimes^*G)$。定义 $R_D:D\to A$ 为 $S$ 对上述配对的转置，即

$$
 R_D(F)=(1_A\otimes d_k)
                 \big((1_A\otimes S)l_A\otimes F\big),\qquad R_0=R_Dj.
$$

全部运算连续，只需 $A$ 已有自对偶。于是

$$
           S R_D(F)=\operatorname{pr}_{1,!}
                   ( L\otimes^*\operatorname{pr}_2^*F)= P(F).
 \tag{244.4}
$$

第一等号对纯外积由定义成立，再连续延拓。第二等号把 (244.1) 写作 $P^{(1)}v_k$，按 A2 定理 3.2.2 证明 §3.2.6 的紧支基变将 $P$ 移到最外。对未投影的 $v_k$，由 $\operatorname{pr}_1\Delta=\operatorname{pr}_2\Delta=1$ 及投影公式得到 $F$。此计算适用全部 $F\in D$，只用 Hecke 对应的普通 $*$ 拉回、张量、$!$ 推前。

由 (244.3) 及 (244.4) 得到

$$
                         UR_0\simeq1_C,\qquad j(C)=\operatorname{Im}P .
 \tag{244.5}
$$

于是 $C$ 为可对偶范畴 $A$ 的收缩，亦可直接取 $(U\otimes U)l_A$ 作单位、$d_k|_C$ 作配对，(244.4) 在两个方向上即为三角恒等式。Frobenius 及其逆同时保持 $P$ 的像，因为 $\mathcal R$ 的构造由通用系数、Ran 对角和 $\Gamma_!$ 给出，曲线 Frobenius 换元保持这些数据。由 Hecke 作用得 $\Phi$ 在 $C$ 上为半线性自等价。

说明 (244.5) 也给出 $\mathcal Q$-模收缩。对 $B\in\operatorname{Rep}(\check G)_{\rm Ran}$，以 $H_B^A$ 表示其经 $\operatorname{Loc}$ 在泛端 $Z$ 块的作用。由转置的定义，

$$
 \begin{split}
 d_K(a,R_D H_B F)
   &\simeq d_k(Sa,H_BF)
    \simeq d_k(H_{\tau B}Sa,F)\\
   &\simeq d_k(S H^A_{\tau B} a,F)
    \simeq d_K(a,H^A_B R_D F).
 \end{split}
$$

这里 $S H_B^A\simeq H_B S$ 是 §二 的多腿相容，张任意特殊端曲线系数后再积分。首尾用 $A$ 的对偶性。因此 $R_D$ 是 Ran 线性的，$R_0$ 由 A1 推论 12.8.4(b) 成为 $\mathcal Q$-线性函子。

此处有一项简化。令 $E_0=UR_0$。这是 $\mathcal Q$-线性函子，且 (244.5) 说明其底函子是等价。故 $E_0$ 在 $\mathcal Q$-模中也是等价，因为对其底逆函子的约束可逐次沿 $E_0$ 的全忠实性搬运，或者用忘却模结构的函子反映等价。定义

$$
          R=R_0 E_0^{-1},\qquad
          UR=E_0 E_0^{-1}\simeq1_C
              \quad\text{在 }\mathcal Q\text{-模中}.              \tag{244.5a}
$$

如此无需检查 (244.4) 给的某个特定自然同构本身符合全部模高阶约束。几何核收缩仍按 (244.4) 作，谱侧重排取 (244.5a) 的模自然等价。

## 四　非幺乘法已经足够

限制到 Frobenius 稳定的几何开闭分支 $Z_b$，假设按 N145 §一 已有 $A_b=\mathcal Q_b$。仍写 $U,R$ 表示限制。于是

$$
 B=RU(\mathcal O),\qquad L_+=R\Phi U(\mathcal O),\qquad
 L_-=R\Phi^{-1}U(\mathcal O)
$$

满足

$$
 B\otimes B\xrightarrow[\sim]{m} B,\qquad
 B\otimes L_+\simeq L_+,\qquad L_+\otimes F^*L_-\simeq B.
 \tag{244.6}
$$

第一箭头由 $R(UR)U\to RU$ 给出。它满足结合律，因为 $R(UR)(UR)U$ 的两处等价可以任意先后施行。没有伴随单位。

**引理。** 域上任意复形 $E$ 若有结合的同构 $m:E\otimes E\to E$，则 $E=0$ 或 $E\simeq\mathbf1$。

**证明。** 取分次上同调 $V$，域上的 Künneth 公式对无界复形仍成立。由结合律和 $m$ 单射，得

$$
                  m(x,y)\otimes z=x\otimes m(y,z).
$$

若 $V\ne0$，固定非零 $x,y$，从 $m(x,y)\ne0$ 知存在非零标量 $c_y$ 使 $m(y,z)=c_y z$ 对所有 $z$ 成立。固定上述 $x$ 后，$m(x,y)=c_y x$ 对所有 $y$ 成立。由 $m$ 单射，$y\mapsto c_y$ 为单射，故 $\dim V=1$，由乘法次数得该线处于零次。证毕。

取 (244.6) 在几何闭点 $b$ 的导出纤维，依此引理 $B_b$ 为零或一条零次线。若为零则 $(L_+)_b=0$，否则由第三式 $(L_+)_b$ 为一条分次线。增强迹的循环性使用 (244.5a) 即得

$$
 \mathcal T_C|_{Z_b^F}
       =\operatorname{Tr}^{\rm enh}(R\Phi U,\mathcal Q_b)
       =\iota^* L_+ .
$$

前一等号只要模线性收缩，后一等号由正则模的 Hochschild 链定义，见 A1 §7.10.4、定理 7.10.6 与 A3 §§4.5.1–3。N145 §三、四 原来的逐分支估计因而不需要 N142–143 的保紧或 Verdier 商。

**结论范围。** 本文是在 §一 的三个输入下给出对 N144 §§一、二 及 N145 §二 的独立替换。椭圆点的算术开闭性、中心格、增强迹和通常球算子的识别需另审。这里没有宣称 $R$ 是 $U$ 的右伴随。
