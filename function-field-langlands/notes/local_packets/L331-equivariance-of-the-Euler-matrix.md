# L331　未歧方向给 Euler 算子的交织

沿 L330。固定 \(V\)。以 \(\mathcal G_V\) 记 \(I_V\) 的不同实际组成，按 Whittaker 归一的 \(Q_V\) 作用写
\[
          I_V=\bigoplus_{\alpha\in\mathcal G_V}\alpha\otimes W_\alpha,
          \qquad W_\alpha\in{\rm Irr}(Q_V).
\]
记 \(E_{\mathcal G,V}\) 为这组实际组成间固定中央字的 Euler 矩阵，\(E_{0,V}\) 为 \(A_{V,0}\) 上的实际 Euler 矩阵。以 \(V=1\) 时的 \(E_{\mathcal G},E_0\) 为主要应用；此处 \(E_0\) 是实际超尖支撑块，不是 L323 §2 的抽象表示环矩阵。记
\(d_V(q)=\det(1-q|\mathfrak u/\mathfrak v)\)。

对每个 L327 的单项及次数，定义非负整数矩阵
\[
   N_{j,V}^i(\pi,\alpha)=
          [\operatorname{pr}_{A_{V,0}}
                   H^i\mathcal H_{j,V}(\alpha):\pi],
               \qquad \pi\in A_{V,0},\quad\alpha\in\mathcal G_V.
\]
各对象均为实际普通半单表示，因为是 (668) 的直和项。置
\[
                  N_{\rho,V}=\sum_{j,i}a_j(-1)^i N_{j,V}^i .
\]
这是整数矩阵，但暂不主张非负。它给 (652) 在超尖支撑块上的指定原像，即
\[
       (m_{\pi,\rho_V}^{\alpha})_{\pi\in A_{V,0},\ \alpha\in\mathcal G_V}
                         = E_{0,V}N_{\rho,V}.                       \tag{673}
\]

确其它超尖惯性块与这些 \(\pi\) 无 Ext，(668) 说明留存的上同调无需再减任何非温部分。L327 §1 保证 (664) 与除中心格版本的底层上同调相同。普通中央字分扇如 L319。因此 (639) 直接按上同调展开就是 (673)。在母端需要 (640) 时，\(m_{\pi,\rho_V}^{\alpha}\) 使用的是 L327 所取的限制矩阵函数，并非任取一份无关的整提升。

**命题。** 有
\[
                   E_{0,V}N_{\rho,V}=N_{\rho,V}E_{\mathcal G,V}.
                                                                     \tag{674}
\]
事实上逐单项逐次数成立。

证明。固定 \(j,i\)，置 \(H=H_{V,j}^i\)，并写
\[
 \beta_\pi(q)=
           {\rm tr}(\mathcal J_q\mid{\rm Hom}_{J_V}(\pi,H))
           =\sum_\alpha N_{j,V}^i(\pi,\alpha)\,{\rm tr}(q|W_\alpha).
\]
等式由 (664) 的加法性、原始 \(I_V\) 上的直和给出。由 (672) 求迹，只有被 \(q\) 保持的 \(\tau\) 有贡献。确切为
\[
       \beta_\pi(q)=\sum_{\tau:\,q\tau=\tau}
                  {\rm tr}(b_{q,\tau})\,
                  {\rm tr}\bigl(J_q^{\tau,\tau}\mid
                                {\rm Hom}_{J_V}(\pi,I_{\tau,V})\bigr).
\]

对每个固定 \(\tau\)，末一因子组成的列是这一实际支撑上射影特征标表的一列，若该列因乘子为零也无妨。R255 §2 给 \(E_{0,V}\) 作用在这列上是乘 \(d_V(q)\)。确其支撑块中按射影特征标基，Euler 算子就是乘以这个行列式类函数，其矩阵实对称。因此
\[
               E_{0,V}(\beta_\pi(q))_\pi=d_V(q)(\beta_\pi(q))_\pi .
\]
分裂输入上同理 \(E_{\mathcal G,V}\) 在 \(({\rm tr}(q|W_\alpha))_\alpha\) 列上乘 \(d_V(q)\)。这些列张成整个输入坐标空间，故得逐项的 (674)。

特别，此处没有假定分裂输入的 R260 名字与 \(W_\alpha\) 名字逐个相等，更没有假定任一实际内型的自交织迹就是 \(c_\pi\)。只用了两边的行列式是同一 \(Q_V\) 类函数。若只知 (653) 的格嵌入而无 (672)，该矩阵交织并不直接成立。
