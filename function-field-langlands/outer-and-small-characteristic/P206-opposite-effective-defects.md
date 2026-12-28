# P206　反向旗的有效剩余除子及临界丛的一致不稳定性

沿 [P204](P204-critical-principal-parts.md) 取一分裂、绝对单根系的群。先在光滑曲线上工作。在足够多但固定的辅助点之外，加入 $n$ 个 [P205](P205-parity-Cartan-drop.md) 的点，同一非空 $J$，同一 $M$。对所有临界丛作同时估计，允许主部在任意点为零。

## 一　逐点反向旗

取任一光滑标记点，$\lambda=\sum m_i\omega_i^\vee$。用 P204 (204.1) 的 $r$，作反向 Iwasawa 分解

$$
                r^{-1}=n^-t^{-\nu}k,\qquad
       n^-\in N^-(k((t))),\quad k\in G(k[[t]]) .
$$

$\nu$ 的符号按 $x_\alpha(t^{-1})$ 在秩一给 $\nu=\check\alpha$ 选。令

$$
                              \lambda'=\lambda-\nu .
$$

**结论。** $\nu$ 在非负整余根锥，$\lambda'$ 优势。若是 P205 点，则

$$
                   \lambda'\ \succeq_{\mathbb Q}\
                            \sum_{j\in J}\omega_{j^\star}^\vee .
                                                                  \tag{206.1}
$$

这里用有理余根锥，仅作支撑估计。

证明。取足够可除的基本权 $\xi$ 为原群整权。在相应 Weyl 模中，作用于最高权向量并投回该权线，$r^{-1}$ 的系数为 $1$，另按 Iwasawa 分解则属于 $t^{-\langle\xi,\nu\rangle}k[[t]]$。所以 $\langle\xi,\nu\rangle\ge0$。因 $r^{-1}$ 来自单连盖的正幺根，Iwasawa 余标在余根格，亦可直接在盖上作分解。

在补集上余伴随场为 $f_u$。从 $r^{-1}$ 所给的格子换到 $n^-t^{-\nu}$ 所给标架，场仍整，且简单根分量为

$$
                         t^{m_i-\langle\alpha_i,\nu\rangle}.
$$

这是因为 ${\rm Ad}^*_{(n^-)^{-1}}f_u$ 仍消灭 $\mathfrak b^-$，并在正单根上取同样值。故 $\lambda'$ 优势。

最后设 $\mu=\mu(r^{-1})$。Iwasawa 分解中投到最高权线的整矩阵行具有至少一枚单位，因 $k$ 整可逆，下三角 $n^-$ 不改首行。因此 $r^{-1}$ 的矩阵最小赋值至多为 $-\langle\xi,\nu\rangle$。Cartan 分解给其最小赋值为 $\langle w_0\xi,\mu\rangle$，得到

$$
                    \nu\preceq_{\mathbb Q}-w_0\mu .
$$

由 P205，$-w_0\mu\preceq \eta-w_0\eta$，代入即 (206.1)。证毕。

上述计算同时给有理负旗在曲线全部光滑标记点的延拓。延拓后负 Borel 约化的环面丛为

$$
                 T'=T_0\prod_x \nu_x(\mathcal O(x))
                    =T_*\prod_x\lambda'_x(\mathcal O(-x)).
                                                                  \tag{206.2}
$$

故 $\alpha_i(T')=W(-D'_i)$，其中
$D'_i=\sum_x\langle\alpha_i,\lambda'_x\rangle x$ 均为有效除子。

## 二　线性增长及真抛物分裂

记 $g$ 为曲线亏格，$w=\deg W=2g-2$。令 $\vartheta$ 为最高根，$h=h_\vartheta$，$\delta=\sum_{j\in J}\langle\vartheta,\omega_{j^\star}^\vee\rangle>0$。负旗的 $-\vartheta$ 根线是 ${\rm Ad}(E_G)$ 中的线子丛，且

$$
        \deg L_{-\vartheta}(T')
              = -h w+\sum_x\langle\vartheta,\lambda'_x\rangle
                    \ \ge\ \delta n-h w .                            \tag{206.3}
$$

确各 $\lambda'_x$ 优势，且 $\vartheta$ 在余根锥上非负，故在 P205 点用 (206.1) 即可。$\mathfrak g_{-\vartheta}$ 为 $B^-$ 不变直线只用根串，无好素数假设。于是这些丛一致逃出任何预先给定的有界族。对任意非零优势整权，也可在相应 Weyl 模取最低权线，同理得到严格正线性斜率的下界。

取常数

$$
       B>\max_{\beta>0}\{0, h_\beta w+2g-2\}
\quad\text{并设}\quad
       I=\{i:\deg D'_i\le B\}.
$$

当 $n>hB/\delta$ 时 $I$ 不会是全体单根。令 $P_I^-=M_I U_I^-$。若 $\beta>0$ 不属于 $I$ 的根系，则

$$
              \deg L_{-\beta}(T')\ge -h_\beta w+\deg D'_i>2g-2
$$

对某一 $i\notin I$ 成立。令 $E_M$ 为把反向旗延到 $P_I^-$ 后的 Levi 商。则

$$
             E_G\simeq E_M\times^{M_I}G,\qquad
             H^1(C,(\mathfrak g/\mathfrak p_I^+)_{E_M})=0 .
                                                                  \tag{206.4}
$$

证明。$E_M$ 有负 Borel 约化。沿 $U_I^-$ 的负根高度取递减正规过滤，在负 Borel 作用下各分层商的坐标为上述线丛，$H^1=0$，故其扭挠子都平凡，给出第一式。同一过滤作用在线性商上给第二式。特别 $\operatorname{Bun}_{P_I^+}\to\operatorname{Bun}_G$ 在分裂提升处光滑，负根方向不再贡献相对障碍。分裂不唯一，不将此点的任意自同构当成保持全部旗。

## 三　正规化版本及边界

在几何约化 Gorenstein 曲线上逐分支使用 $\nu_a^*W$，仍得 (206.2)–(206.4) 的分支版，次数与 $2g_a-2$ 分别用 $\deg\nu_a^*W$ 与 $2g(\widetilde C_a)-2$。奇点处在正规化上 $r$ 整，故不添除子。每一条增长分支足以给一致逃离有界族，因为固定有界族沿正规化的拉回仍有界。若仅这一分支上的 $n$ 趋于无穷，$I$ 仅在该分支选择。

对整体曲线断言存在该分裂还须处理奇点粘合。具体障碍中含有原环盘与多支盘在导子上的负旗是否相同，不能由 $\theta$ 在奇点余伴随幂零直接断言。这里先不把分支分裂当作整体分裂。

最后，(206.3)–(206.4) 只说明临界点落在何种丛上。即使尖性已知在某些闭层上给逐点迹零，限制到该层的附近圈仍可能非零。特别不能从 (206.3) 单独推出 [N148](N148-projective-specialization-error.md) 的缺陷项为零。
