# P112　无零墙时交换分量群给出的普通和扭交织

沿 [P111](P111-neutral-Levi-equivariance.md) 全部假设。再假设 $\lambda$ 的每个实际成员都具有参数最小 Levi 上的超尖支撑。若 $M=G$ 这就是说给定整包 (111.1)。取 $P$ 为以 $M$ 为 Levi 的抛物，令

$$
                  I_\alpha=i_P^G\sigma_\alpha,\quad
                       I=\bigoplus_{\alpha\in\widehat A}I_\alpha .
$$

群均在 $L$ 上取值。则有真正相干的 $S\rtimes\langle\delta\rangle$ 作用在 $I$ 上，$S$ 作用与 $G(L)$ 交换，$\delta$ 实施 $\theta$，且

$$
      I=\bigoplus_{\chi\in\widehat S}\chi\otimes V_\chi,\qquad
          I_\alpha=\bigoplus_{\chi|_A=\alpha}\chi\otimes V_\chi .    \tag{112.1}
$$

各 $V_\chi$ 为互异实际不可约，正好是 $\lambda$ 的整份表。域搬运作用为

$$
                 \delta:V_\chi\longrightarrow V_{\delta\chi},
          \qquad (\delta\chi)(s)=\chi(\delta^{-1}s\delta).
$$

唯一泛件是 $V_1$，泛维数一，$\delta$ 在其泛线上为一。未强制 $\delta^d=1$，其中 $d=[L:k]$。

## 1　抛物间的无相位交织

有界超尖为幺正，$I_\alpha$ 完全可约。所有相对秩一的 Plancherel 值非零。确 [P105](P105-twisted-vanishing-without-minimality.md) (105.1) 的不动 Lie 空间是 $\operatorname{Lie}C_D(\lambda)$ 的一份非零权，而这个 Lie 代数就是 $\operatorname{Lie}Z(\widehat M)$，非零权空间全为零。故按原 T217 及其补记 T347、F4，标准未归一交织 $J_{Q|P}$ 在此点正则可逆。取标准 Haar，根群整点体积一。每条无向相对墙 $a$ 对应的双向复合标量 $j_a(\sigma_\alpha)$ 为有限正实数。取其正平方根，设

$$
           U_{Q|P}(\sigma_\alpha)=J_{Q|P}(\sigma_\alpha)
                     \prod_{a\ {\rm separates}\ P,Q}
                                     j_a(\sigma_\alpha)^{-1/2}.
$$

由 [Waldspurger §IV.3 (3)–(5)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FF540ECB59B31AFC0A7874C87F54EE0A/S1474748003000082a.pdf/la-formule-de-plancherel-pour-les-groupes-p-adiques-dapres-harish-chandra.pdf#page=52)，或沿最短室链逐墙使用标准积分的乘法，得

$$
                     U_{Q'|Q}U_{Q|P}=U_{Q'|P}.                    \tag{112.2}
$$

确未归一复合比单次交织多出的正是走过又走回的每条墙的一份 $j_a$，两份平方根恰消去它。Weyl 代表在 $k$ 整点、域搬运和母同构均保持该式，因所取 Haar 在此搬运下不变。中间 Levi 内的交织诱上也是这一交织，由相同的根群积分可见。不需要假定不同 $\alpha$ 的 $j_a$ 数值相同。

## 2　消去实际代表差

对 $\gamma=s\delta^j$ 按 P111 写 $w=w_\gamma$，在 $I_\alpha$ 上先作域搬运、左移 $n_w$ 和 P111 的 $E_{\gamma,\alpha}$，到 $i_{wP}^G\sigma_{\gamma\alpha}$，再作 $U_{P|wP}$，得算子 $D_{\gamma,\alpha}$。具体在交织前对诱导函数用

$$
              f(g_1)\longmapsto
                  E_{\gamma,\alpha}\,
                         f\bigl(\theta^{-j}(n_w^{-1}g_1)\bigr).
$$

它把 $G(L)$ 作用搬为经 $\theta^j$ 的作用。合成 $\gamma,\gamma'$ 时，(112.2) 及 (111.4) 只余实代表之差 $z(w,w')\in Z(M)(k)$。其在归一诱导取值上给一个中央字标量，根模字在该元素上为一，因为所选代表整。所有 $\sigma_\alpha$ 同一标记，故的确有**同一个乘子**

$$
       D_{\gamma,\gamma'\alpha}D_{\gamma',\alpha}
                           = c(\gamma,\gamma')D_{\gamma\gamma',\alpha}.
$$

也可直接把 $z(w,w')^{-1}$ 放在最终未交织函数的左端读出该标量。对 $a\in A$，$D_{a,\alpha}=\alpha(a)$。

在 $I_1$ 的非退化带字余不变上取值。此线一维，其余 $I_\alpha$ 在相同字下皆零。确归一抛诱的极大幺根余不变只留长胞，得到一份相应母泛余不变，域实施者保持指定字。不同母泛字由 $M(L)$ 共轭，因为 $Z(M)$ 为分裂环面。记 $l(\gamma)$ 是 $D_{\gamma,1}$ 在这份线的标量，则

$$
            l(\gamma)l(\gamma')=c(\gamma,\gamma')l(\gamma\gamma'),
                         \qquad l(a)=1 .
$$

所以统一令 $J_\gamma|_{I_\alpha}=l(\gamma)^{-1}D_{\gamma,\alpha}$ 就是所需的真正群作用。它在泛线上恒等，且保留了 $J_a|_{I_\alpha}=\alpha(a)$。特别这里没有从一般 $R$ 群交换代数的维数直接推出乘子平凡。


## 3　标号和完整性

$M$ 的相对 Weyl 群中，保持 $\lambda$ 的 $\widehat M$ 共轭类的子群正是 $R$。确可左乘一个 $\widehat M$ 元调成逐点中央化，其作用在 $T$ 上的核是 $C_C(T)$ 的像。P111 表明每个相应实际搬运保持每个 $\sigma_\alpha$。反之保持超尖者一定保持标记。故实际稳定子是整个 $R$，且不同 $\sigma_\alpha$ 的支撑绝不相遇。

对固定 $\alpha$，每个 $R$ 元取一份 $S$ 升，所得 $J_s$ 在 $I_\alpha$ 线性独立。可直接经第一伴随在 $r_P I_\alpha$ 作幺点评价。几何引理的非零分次是相对 Weyl 元标记的超尖搬运。对应 $s$ 的积分在其前开并集为零，在自己的分次正是开胞积分再接母同构，非零。由于这里所有交织正则可逆，不需以零墙方程先去极，三角对角元不失，见原 T347 的 F5.2。几何引理和第一伴随又给维数上界 $|R|$。所以

$$
           \mathbf C[S]/([a]-\alpha(a):a\in A)
                     \xrightarrow{\sim}\operatorname{End}_G(I_\alpha).
$$

因群交换，左端恰为 $\chi|_A=\alpha$ 的所有一维块的直积。完全可约给出 (112.1)，且每个 $V_\chi$ 只出现一次。任一 $\lambda$ 实际成员按假设都来自最小母超尖，把头调入 $\widehat M$ 后由 (111.1) 知均在这些诱导中。域作用按群关系置换字。$J_\delta$ 在 $V_1$ 泛线上为一，故 $J_\delta^d$ 在该不可约上真为一。

## 4　中间 Levi 的实际嵌入

取有理余标 $v\in X_*(T)_\mathbf Q$，设 $\widehat Y=C_D(v)\supset\widehat M$，$R_v$ 为 $R$ 中固定 $v$ 的子群，$S_v$ 为其在 $S$ 的全逆像。若 $r\delta$ 固定 $v$，取 $s\in S$ 为 $r$ 的升，则可同时在 $Y$ 内构造 $J_sJ_\delta$ 及所有 $J_{s'}$（$s'\in S_v$），再从 $Y$ 诱上。具体地取 $Q$ 为 $Y$ 的相应抛物，$P\subset Q$。这些搬运的 $n_w$ 都在 $Y$，因为对应 Weyl 元固定 $v$。在 $Y$ 上使用 §二 相同的标量 $l(\gamma)$，乘子仍为同一母中央字给出的那个，故真有群作用。诱上算子与本篇相同，由 (112.2) 及诱导传递。若最初 $P$ 不是这一位置，先用 (112.2) 搬到这里，同时共轭全部 $J_\gamma$，泛标量也不变。

因此

$$
     i_{P\cap Y}^Y\sigma_\alpha
       =\bigoplus_{\eta\in\widehat{S_v},\ \eta|_A=\alpha}
                    \eta\otimes V^Y_\eta,\qquad
     i_Q^G V^Y_\eta=\bigoplus_{\chi|_{S_v}=\eta} V_\chi.           \tag{112.3}
$$

若 $\eta$ 受 $s\delta$ 固定，在 $V^Y_\eta$ 取上面定义的域算子，则其诱上的域算子在每份域不动 $V_\chi$ 上是

$$
                               \chi(s)J_\delta .                   \tag{112.4}
$$

同一式对非不动轨指把对应各线轮换。这里只用一份域实施者，可以有非一的 $d$ 次幂标量。
