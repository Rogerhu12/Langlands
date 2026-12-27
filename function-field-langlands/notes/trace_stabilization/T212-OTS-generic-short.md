# T212　用 Ohara–Tsai 缩短 T206–210 的野分歧泛超尖步骤

**这条路线替代 T206–208。** 取分裂 $G/k$，$p>3$ 且 $p\nmid |W|$。任一普通泛超尖的半单 GLa 头椭圆。无需猜测 Dat–Fintzen 的分块参数先等于 GLa 的野惯性限制。证明的驯裂版本可保留 CF II 定理 10.1.1 的 $[k(\mu_n):k]$ 素于 $p$ 条件，或取 $p>\operatorname{rk}_{ss}(G)+1$，见 T339。

## 1　同一个点上的两个紧诱导

取 [Cotner–Feng I §§6.1–6.6、7.2](https://arxiv.org/pdf/2609.16381v2) 的正规化 Yu 数据，$H=G^0$，底顶点为 $x$，$K=H(k)_{[x]}K^\dagger$，超尖为
\[
       \pi=\operatorname{c-Ind}_{K}^{G(k)}
                             (\tau\otimes\kappa\otimes\phi_d).
\]
这里明确约定 $\kappa=\epsilon_{\rm FKS}\otimes\bigotimes_{i<d}V_{\widehat\phi_i}$，见 CF I (6.5.1)。$\epsilon_{\rm FKS}$ 对 pro-$p$ 群 $K^\dagger$ 平凡，故仍可在下文把两份全 $K$ 延拓差记作字 $\xi$。可从严格递增扭 Levi 链的穷尽版出发，正规化把最后的深零扭字吸入 $\tau$，各 $\phi_i$ 依 CF I §6.6.3 在相应单连导盖像上平凡。这里 $[x]$ 为约化楼宇的点，$K^\dagger$ 由 $H(k)_{x,0+}$ 及各层半深群组成，$K^+$ 同式换成严格半深。

对这份正规化截短资料用 [Dat–Fintzen Lemma 2.8.5](https://arxiv.org/pdf/2602.12333#page=48)，得到 $(\varphi,\iota)$ 满足 $G_\iota=H$ 且在同一点 $x$ 上 $K^+_{\iota,x}=K^+$，$K^+$ 的标量字就是本数据的乘积延拓字。证明中逐深根系等式还给出相同的扭 Levi 链和跳跃，故 $K^\dagger_{\iota,x}=K^\dagger$，$K_{\iota,x}=K$。若仅有一层 $H=G$，正深中央字也可直接扭去。


这里 $Z(H)/Z(G)$ 各向异性是超尖资料的一部分。因此 [DF §§3.1、3.7.1](https://arxiv.org/pdf/2602.12333#page=56) 中 $G_{\iota,x}$ 恰为 $H(k)_{[x]}$，没有更小的全稳定子。

取任一 DF Heisenberg–Weil 系 $W_\iota$。作为 $K^\dagger$ 模，$\kappa\otimes\phi_d$ 和 $W_{\iota,x}$ 都由 $K^+$ 指定字唯一确定。确由 [DF (2.5.14)、§3.5](https://arxiv.org/pdf/2602.12333#page=37) 对应交替交换配对非退化，而 [CF I §6.3](https://arxiv.org/pdf/2609.16381v2#page=26) 的张量维数正是 $[K^\dagger:K^+]^{1/2}$，与 $W_{\iota,x}$ 相同。故这两份 $K$ 延拓只相差 $K/K^\dagger$ 上一维字 $\xi$。将 $\xi$ 视作 $H(k)_{[x]}/H(k)_{x,0+}$ 的字，按 [DF Corollary 3.4.14](https://arxiv.org/pdf/2602.12333#page=73) 有
\[
        \pi= I_{W_\iota}(\pi^0),\qquad
        \pi^0=\operatorname{c-Ind}_{H(k)_{[x]}}^{H(k)}(\tau\otimes \xi).
\]
有限连通约化头上 $\xi$ 在每份幺根上平凡。可将字拉到导群的有限单连盖，后者在 $q>3$ 时为完美群，幺根均有提升。亦可对各相对简单根的字用有理协根取非一伸缩直接验证。故 $\pi^0$ 是深零超尖，底有限尖因子只扭了一维字。


## 2　深零泛性与非奇异性

从 $\pi$ 泛，由 [Ohara–Tsai Theorem 4.7.2](https://arxiv.org/pdf/2612.22652#page=54)，$H$ 拟分裂且 $\pi^0$ 泛。其对复系数的泛定义和通常的扭 Jacquet 定义相同，见该文 §4.7 起首及 [Proposition 2.2.2](https://arxiv.org/pdf/2612.22652#page=8)。

由 [Kaletha, Supercuspidal L-packets, Lemmas G.2、H.1 及 Proposition H.2](https://arxiv.org/pdf/1912.03274)，$[x]$ 绝对特殊且 $\tau\otimes\xi$ 的连通有限尖因子泛。该处所需的正特征用法也见 [Ohara–Tsai §6.3](https://arxiv.org/pdf/2612.22652#page=62)。具体说，Mackey 分解中非零的一项给有限极大幺群一字，因有限尖性该字对每个简单方向都非平凡。若某个相对简单根未在该顶点给出简单方向，顶点的有限头中会有一条新的简单根来自当地非简单根或相对二倍根，Whittaker 字对此平凡，矛盾。故此点为 Chevalley 赋值，惯性作用可按针定折叠。去掉 $\xi$ 仍泛。

现在可从 T209 §1 直接往下用。当地全环面 $T_1$ 和针定环面的最大未歧子环面，按 T209 §2 的有限剩余扩张及提升在 $[x]$ 处共轭；惯性协根轨和的公式和当地范数证明均不变。结论是正规 Yu 资料为 $k$-non-singular，由 CF II v2 Theorem 10.1.1(2) 及 Li–Huerta Theorem C 得所需椭圆性。结合 R212 和 T210 得所有分裂中心连通群上每一半单头的泛件存在唯一。

