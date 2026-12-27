# T90　纯环面正秩的整数判据，无需分类有限群

保持 T89 的输入。设 $J^\circ=T$，$Q=W$ 在 $\mathfrak t=X_*(T/Z)_{\mathbf R}$ 上忠实作用，$\dim\mathfrak t>0$。对给定实际普通张量 $\pi$ 逐个读迹，令
\[
      \rho_0=F_L|_\pi,\qquad
      \rho=\operatorname{Hom}_{G(\mathbb A)}(\pi,V_L),\qquad
      a=\dim\rho_0=\dim\rho .
\]
$\rho$ 是真正的 $Q$ 表示，$a$ 为未插交织的极小母归诱的真实重数。$\rho_0$ 按 T89 §2 为先取 $U/T$ 不变量的分量系数。假设它为真正的 $Q$ 表示，或只假设
\[
                       \operatorname{Re}\rho_0(q)\le a
                          \quad(q\ {\rm elliptic}) .                       \tag{90.1}
\]
这里对中心连通的模型，若 L01 虚行在相关各处已给实际表示，条件自动成立。若只知虚性，不把 (90.1) 当成形式结果。严格返回 $T=E$ 给
\[
 0\le d=m_{L,\psi}(\pi)=
 \frac1{|Q|}\sum_{q\ {\rm elliptic}}
             \frac{\rho_0(q)-\operatorname{Tr}\rho(q)}
                     {\det(1-q\mid\mathfrak t)}\quad\in\mathbf Z.            \tag{90.2}
\]
若 $a\le1$，则 $d=0$。该结论允许任意秩，允许 $\det(1-q)=1$，亦允许完全未知的实际扭相位。

**证明。** 在椭圆元上 $D(q)=\det(1-q\mid\mathfrak t)$ 是正整数。置 $b(q)=a-\operatorname{ReTr}\rho(q)\ge0$。故
\[
              d\le |Q|^{-1}\sum_{\rm ell} b(q)/D(q)
                         \le a-\dim\rho^Q.                                \tag{90.3}
\]
若 $\rho$ 平凡，第一步已给 $d=0$。若不平凡，第二步严格。任一有限群由其中各素数幂阶元生成，因每个元素的素部分皆是该元的幂且相乘还原它。取 $\rho(q)\ne1$ 的某个 $p$ 幂阶元，则 $b(q)>0$。若它非椭圆，这项已删。若椭圆，其整数格上的作用模 $p$ 为幺幂，故 $D(q)\equiv0\bmod p$，权严格小于一。这证明
\[
                    d < a-\dim\rho^Q\qquad(\rho\ne1^{\oplus a}).          \tag{90.4}
\]
尤其只要实际非平凡部分总维数至多一便有消失。交换 $\rho$ 与 $\rho_0$ 还可得负向的同类界，但这里已知 $d\ge0$。

如果只知 (90.1) 而不知 $\rho_0$ 的确切表示，(90.3) 仍可用。若所有地方 $\pi_v$ 的分量系数是一维字或零，整个 $F_L|_\pi$ 当然只是一维字或零，故无条件落在此特例。特别在给定的严格来源、处处球张量上，$Q$ 及 $\epsilon_\psi$ 任意，消失都成立。
