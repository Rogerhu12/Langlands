# T154　正交于母导群的一条反向根使任意阶搬运可见

$L_{\rm der}$ 为单连 $E_7$ 或 $E_8$，允许环境中心。用 $T=J^\circ$、$M=Z_L(T)$、$Q$ 如 T89，$\mathfrak t$ 约去环境中心。设在某个含 $T$ 的极大环面中有根 $\theta$ 正交于 $M_{\rm der}$ 的全部根，$q\in Q$ 的作用使
\[
                              q\theta=-\theta .
\]
因单边根系中正交的根不成根串，$\theta$ 的根线是 $M$ 的一维表示，仍记 $\theta$。$q$ 的作用不依赖在 $M$ 内的调整。则
\[
             z=\theta^\vee(-1)\in T^q,\qquad
             \chi=\theta\psi\ \text{为非幺二次字}.
\]
确 $\theta^\vee$ 映入母的连通中心，后者恰为 $T$。$n\in J$ 反转此根，给 $\chi^2=1$。若 $\chi=1$，根线在整个算术头与 Arthur 轴下不动，违反 $J^\circ=T$。

按 SG160 在旧有限集 $S$ 上取平凡二次字 $\beta$，新增分歧集 $C$ 非空并且每处 $\chi_v$ 未歧非幺。作新头
\[
                         \psi'=z^\beta\psi .
\]
则
\[
       J'{}^\circ=T,\qquad Z_M(\psi')=Z_M(\psi),
            \qquad Q'=Q\cap\operatorname{Stab}(z).
\]
确在任一新歧处，$z$ 的非幺权空间无惯性不变量。其余空间的作用不变，故没有新的连通中央化根。


新正规化稳定元也必须逐点固定 $z$，反过来原稳定元固定 $z$ 即保新头。

在新位置
\[
       R=Z_L(z,g),\qquad R_M=Z_M(g)\ \text{连通},\qquad
            \pi_0R=C_2,
\]
其中 $g$ 是新紧 Frobenius，$n$ 给 $\pi_0R$ 的非幺元。证明如下。$R_M$ 连通因母导群单连。$Z_{L_{\rm der}}(z)$ 的根系恰为 $\pm\theta$ 及正交根，连通。取其单连覆盖
\[
  SL_{2,\theta}\times D_\theta,\qquad
          D_\theta=
            \begin{cases}
                \operatorname{Spin}_{12},&E_7,\\
                E_7^{\rm sc},&E_8 .
            \end{cases}
\]
根格指数分别为 $\sqrt{2\cdot4/2}=2,\sqrt{2\cdot2}=2$，核阶二且投到首因子非幺，因为正交根的余根格在其子空间内饱和（亦由以 $\theta^\vee$ 定义的 Levi 之导群单连可见）。带外部中心时，从上述覆盖乘 $Z(L)^\circ$ 出发，核在导群内的交仍为原来的二阶核。

取 $g$ 的提升 $\tilde g$，其在 $SL_2$ 的分量为 $\operatorname{diag}(i,-i)$ 或其逆，因为 $z$ 在 $\theta$ 根上取一，$\theta(g)=-1$。在 $Z_L(z)$ 内，中央化 $g$ 的元与 $\tilde g$ 的提升交换子落在上述二阶核。交换子的核为单连导群中 $\tilde g$ 中央化群的像乘中心，故连通。


$n$ 在首因子上反转极大环面，故把 $\tilde g$ 的首坐标变成其负数，确给非幺交换子。它保持 Arthur 轴，$Z_R(H)$ 的两分量也齐。故 T153 可用。

特别若 $-I\in Q$，任取一条上述正交根便能使它在新增位置可见。这只要求有根正交于母导群，不要求该根轴的反射本身属于 $Q$。若 $\operatorname{Stab}_Q(z)$ 还有别的椭圆元，比较时仍须按 T153 §2 同时计入。

