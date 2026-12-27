# L339　全支撑的 Euler 矩阵整交织

沿 L335–338，继续记分裂 \(I_V\) 的组成集合为 \(\mathcal G_V\)，按泛线归一的真 \(Q_V\) 表写
\(I_V=\bigoplus_{\alpha\in\mathcal G_V}\alpha\otimes W_\alpha\)。
在未知普通标号之前，\(W_\alpha\) 遍历 \({\rm Irr}(Q_V)\)，\(W_{g_V}=1\)。\(E_{\mathcal G,V}\) 只按这些实际组成间的固定中央字 Euler 数定义。

对每个 \(j,i\) 取 L338 的 \(\beta_\pi\)，以整数矩阵 \(B^i_{j,V}\) 表示
\[
       \beta_\pi(q)=\sum_{\alpha\in\mathcal G_V}
                               B^i_{j,V}(\pi,\alpha)\,
                                          {\rm tr}(q|W_\alpha^\vee).
\]
置
\[
        N_{\rho,V}=\sum_{j,i} a_j(-1)^i B^i_{j,V},\qquad
        M_{\rho,V}=(m^{\alpha}_{\pi,\rho_V})_{\pi,\alpha}.
\]
\(M_{\rho,V}\) 按 (639) 取 L327 的共同整提升数据，行跑整个 \(J_V\) 的指定温和纤维。这里 \(N_{\rho,V}\) 是 L331 的替代构造，不假定两者的任一指定块相等。则
\[
              E_{J,V}N_{\rho,V}=M_{\rho,V}
                                  =N_{\rho,V}E_{\mathcal G,V}.       \tag{697}
\]

证明。因源端 \(\mathcal J_q\) 在 \(\mathscr H(\pi)\) 的作用取预合成逆，\(W_\alpha^\vee\) 的交错重数为
\[
         {\rm EP}_{J_V,\eta}\bigl(H^i\mathcal H_{j,V}(\alpha),\pi\bigr).
\]
固定中央字对齐见 L327、L335。由 (695)，此行列矩阵是 \(B^i_{j,V}E_{\mathcal G,V}\)：确 R255 给在 \(W_\alpha\) 基上乘 \(d_V\) 的矩阵为 \(E_{\mathcal G,V}\)，它实对称，同样适用于 \(W_\alpha^\vee\) 基。由 (696)，同一矩阵又为 \(E_{J,V}B^i_{j,V}\)。以 \(a_j(-1)^i\) 求和，按 (664) 的有界有限长上同调取 Euler 即得 (697)。所有 Ext 均有限且只在有限多次，可按 L322 §1 和 L336 处理。这里无须把非温成分先改写为温成分。

## 1　可直接去掉一次 Euler 因子

记 \(X_{V,t}=(c_\pi(t))_\pi\) 为实际母端的全部有序列，\(b_{\mathcal G,V}(t)=(c_\alpha(t))_{\alpha\in\mathcal G_V}\)，二者都不是预先给定的交织迹列。对任何母端椭圆方向 \(t\)，
\[
              N_{\rho,V}^t X_{V,t}
                          =\chi_{\rho,V}(t)\, b_{\mathcal G,V}(t),    \tag{698}
\]
其中 \(\chi_{\rho,V}(t)={\rm tr}\rho_V([F_{K_V}(y_t)])\)，\(y_t\) 为 \(t\) 的升。升之间差共轭，由无不动方向给出。这里一开始已使有界 Weil 部有限，母端仍然如此。

确 (640) 在母端取该方向给
\[
      M_{\rho,V}^t X_{V,t}
              =\chi_{\rho,V}(t)\, E_{\mathcal G,V} b_{\mathcal G,V}(t).
\]
分裂输入在整份平方可积支撑块上取，故 \(d_\alpha\) 正是所写的 Euler 坐标。按 R255，\(X_{V,t}\in{\rm im}\,E_{J,V}\)；同理分裂群的整列在实际 Euler 的像中，投到分裂支撑块仍在其像中。所以 \(b_{\mathcal G,V}(t)\in{\rm im}\,E_{\mathcal G,V}\)。按 (697)，\(N_{\rho,V}^tX_{V,t}\) 也在此像中。两边在像中乘 \(E_{\mathcal G,V}\) 相同，得 (698)。

特别若 \(V=1\)，\(n_\rho=N_{\rho,1}(\cdot,g)\) 满足
\[
                   n_\rho^t X_s=\chi_\rho(s)\quad(s\text{ 椭圆}).     \tag{699}
\]
这一步只用分裂泛坐标为一，未用 R260 对 \(E_{\mathcal G,V}b_{\mathcal G,V}\) 的更强公式。当 \(V=U\) 时所有母端方向椭圆，同一证明给完整母表上的等式。
