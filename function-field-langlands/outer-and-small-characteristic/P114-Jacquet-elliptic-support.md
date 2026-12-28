# P114　真扭 Jacquet 消失使 Fourier 函数支在椭圆集

保留 [P112](P112-abelian-operator-model.md)、[P113](P113-twisted-Ext-Fourier.md) 的全部假设及 $J_\delta^d=1$ 的归一。令

$$
              F=\sum_{\chi=\delta\chi}b_\chi\Theta_\chi,\qquad
                    f(s\delta)=\sum_\chi b_\chi\chi(s)^{-1}.
$$


**定理。** 若 $F$ 在一切真标准抛物的扭 Jacquet 虚行均零，则

$$
                           f(s\delta)=0\quad(h(s\delta)=0).        \tag{114.1}
$$

由 [P098](P098-cyclic-twisted-characters.md) 末段，上述假设在 $F$ 于非紧模中心扭强正则集为零时成立。因此在这种实际虚行上，(113.6) 可直接读成 P097 的椭圆和。

## 1　一份真正的中间母

设 $s\delta$ 非椭圆，$r$ 为 $s$ 在 $R$ 的像。取
$0\ne v\in X_*(T)_{\mathbf Q}$
受 $s\delta$ 固定。这是导方向，在 $D$ 中非中央。按 P112 §四 取

$$
            \widehat Y=C_D(v),\quad Q=Y N_Q,\quad P\subset Q,
                        \qquad S_v\supset A.
$$

$Y$ 为真母，$Q$ 可取在 $k$ 上定义。任何这类抛物都由 $G(k)$ 共轭至标准抛物，所以在此同样有真扭 Jacquet 消失。$S_v$ 受 $\delta$ 保持，因为 $s\delta$ 保持 $v$ 且 $S$ 交换。

对任意 $\delta$-不动 $\chi$，写 $\alpha=\chi|_A,\ \eta=\chi|_{S_v}$。在 $V^Y_\eta$ 上取 P112 (112.4) 的域实施者 $B_\eta$。此时 $V^Y_\eta$ 确域不动，实施者无需事先归一，因它与正规化的实施者只差非零标量。它诱上时在 $V_\chi$ 上为 $\chi(s)J_\delta$。

## 2　精确 Jacquet 重数

对固定 $\eta$ 及任意 $\chi'\in\widehat S$，有

$$
             [r_Q V_{\chi'}:V^Y_\eta]
                =\dim\operatorname{Hom}_Y(r_Q V_{\chi'},V^Y_\eta)
                =\mathbf1_{\chi'|_{S_v}=\eta}.                    \tag{114.2}
$$

右侧 Hom 等式即第一伴随与 (112.3)。为证明左侧不因扩张增大，先固定 $\alpha=\eta|_A$ 看 $r_Q I_\alpha$。几何引理的非零分次来自把 $M$ 搬入 $Y$ 的 Weyl 双陪集，分次是对应搬动超尖在 $Y$ 中的归诱。若其中含 $V^Y_\eta$，则该母支撑在 $Y$ 内共轭于 $(M,\sigma_\alpha)$，由超尖支撑唯一性。故恰可选相对 Weyl 稳定子 $R$ 中的代表。两个这样的代表给同一双陪集当且仅当在 $Y$ 中相差一个保持此母的搬运，故由

$$
                           R_v\backslash R
$$

编号。这里在 Weyl 群内检验即可，因为各群分裂，若两份标准环面母的支撑由有理元相互搬动，可再乘母元素令其保持固定极大分裂环面。每个这样的分次均同构 $i_{P\cap Y}^Y\sigma_\alpha$，由无零墙交织，故各含 $V^Y_\eta$ 一次。不同 $\alpha'\ne\alpha$ 的诱导不可能贡献，因为在环境中超尖支撑已不相交。

于是总重数为 $|R/R_v|$。而 Hom 所给的下界求和已是 $|S/S_v|=|R/R_v|$，因为有限交换群每个子群字都可延拓。逐项必取等。这证明 (114.2)，并说明非零时那份出现可用唯一商读取，无需假设整个 Jacquet 模半单。

## 3　实施者与逆字

取 $\chi$ 域不动且限制为 $\eta$。用一份非零嵌入
$i:V_\chi\to i_Q^G V^Y_\eta$
和对应的商
$q:r_Q V_\chi\to V^Y_\eta$。
按 P112 (112.4) 有

$$
         i_Q^G(B_\eta)\,i=\chi(s)i\,J_\delta,\qquad
             B_\eta q=\chi(s)\,q\,r_Q(J_\delta).
$$

因为 $Q$ 在 $k$ 上定义，幺点评价与域实施相容。于是该 Jacquet 商的实际域实施者为 $\chi(s)^{-1}B_\eta$。由 (114.2)，核中不再有同名普通件。故扭 Jacquet 行在 $V^Y_\eta$ 这一坐标上的系数，按 $B_\eta$ 计，恰为

$$
                  \sum_{\substack{\chi=\delta\chi\\
                                   \chi|_{S_v}=\eta}}
                                      b_\chi\chi(s)^{-1}.
$$

扭 Jacquet 行为零迫此数为零。确有限个不动普通件的扭迹独立，可在公共域不变紧开层上取 Hecke 矩阵单位，逐个选择与非零实施者迹配对非零的矩阵，见 P098。对全部如此出现的 $\eta$ 求和得 (114.1)。证毕。

**方向核查。** (113.2) 的逆字符和这里从诱上实施者反推 Jacquet 商得到的逆字符一致。若将 (112.1) 的谱线命名整体取对偶，则这两处须同时变号。
