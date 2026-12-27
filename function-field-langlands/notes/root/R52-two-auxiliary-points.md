# R52　两个辅助点同时检验使全部非完整升元消失

这是针对 R50 低阶项的直接证明。它无需把每个正维环面的项另行构造成小群的不变量，也不要求两个辅助点的局部根系相同。

## 1　同时的 Euler 积分

用 [R50](R50-Euler-Fourier-identity.md) 的记号。设 \(d\ge2\)，有 \(G\) 等变的
\(p_i:W_i\to E^\vee\)，在**每一个** \(W_i\) 上 \(G\) 的稳定子都有限。取
\[
         W=\prod_{i=1}^d W_i,\quad p=\sum_i p_i,\qquad
         b_{i,e}(w_i)=\langle e,p_i(w_i)\rangle.
\]
除 R50 对 \(Y\) 的缩放假设外，假设 \(W_i\) 各有与 \(G\) 交换的缩放，使 \(b_{i,e}\) 正次齐次，其中允许零函数。对带有限群作用的构造集，记
\[
       P(X,u)=[H_c^\bullet(u^{-1}(0))]-[H_c^\bullet(u^{-1}(1))]
\]
为带上同调次数交错号的虚表示。则 (50.1) 中 \(e\) 那一项

* 若对 \(G_e\) 的每个有限阶元 \(s\) 都有
  \(\operatorname{rk} Z_{G_e}(s)>0\)，则为零；
* 若 \(G_e\) 有限，则等于
\[
       \operatorname{vdim}
          \left(P(Y,a_e)\otimes\bigotimes_i P(W_i,b_{i,e})\right)^{G_e}.
                                                                            \tag{52.1}
\]

**证明。** 在 (50.7) 的 \(s\) 项中，记 \(T=T_s\)。若 \(\dim T>0\)，在
\[
                 (W_1^s\times\cdots\times W_d^s)/T
\]
上只用第一份 \(T\) 作用。这个作用保留各 \(b_{i,e}\) 和对角稳定子的阶。每个轨道都有正维：若 \(t\) 的作用能由对角元 \(t'\) 抵消，则 \(t'\) 在第二因子的稳定子中，只有有限个选择；每个选择又只许有限多个 \(t\)。每个轨道的 Euler 数为零，故整个加权积分为零。可以先取同时对 \(T^d\) 的构造几何商，再在单个 \(T^d\) 轨上作上述积分，以免使用不稳定商的整体结构。

有限群情形按 (50.2)，只需验证 \(P(W,\sum b_{i,e})=\bigotimes_i P(W_i,b_{i,e})\)。逐一对 \(s\in G_e\) 取迹，等价于在不动点上算普通 Euler 差。在 \(\mathbb A^1\) 上各自的 Euler 推前是常数加原点特征函数的倍数，因各个缩放都保持不动点。卷积时只要有一个常数项就给常数；原点特征函数卷积仍是自己，系数遂相乘。非零层改用 \(-1\) 亦给同一虚表示。证毕。

## 2　升元的判别

取特征零算术半单点 \(b=\tau_b h_b(a^{\deg})\)，\(\tau_b\) 纯权零，令
\[
 D_b=Z_L(\tau_b)^\circ,\qquad G=Z_L(b)=Z_{Z_L(\tau_b)}(h_b),
             \qquad E=\mathfrak d_b(2,h_b).
\]
这里 \(h_b\) 是由权分解恢复的整余权。于是 \(G^\circ=Z_{D_b}(h_b)\)，\(E\) 的轨有限，证明如 R51 §1，交换升降。

若某个 \(e\) 不能以 \(h_b\) 为对角补成 \(D_b\) 中的三元组，则对每个有限阶 \(s\in G_e\)，都有 \(\operatorname{rk}Z_{G_e}(s)>0\)。

事实上 \(s\) 中央化 \(h_b\)，在约化群 \(Z_{D_b}(s)^\circ\) 中对 \(e\) 取相容三元组，设其对角为 \(h_e\)。可取 \(h_e\) 与 \(h_b\) 交换，见 R51 §1。则
\[
                             h_b-h_e\in X_*(Z_{G_e}(s)).
\]
由假设该余权非零。这也适用于零升元与非零 \(h_b\)。无须认定一般不连通群的每个分量中都存在稳定正秩的极大环面。

若 \(e\) 有所要求的三元组，则其轨唯一且开，因每条伴随 \(\mathfrak{sl}_2\) 串给 \([\mathfrak d_b(0),e]=\mathfrak d_b(2)\)。\(G_e\) 此时等于整个增强的稳定子，因固定对角和升元就固定降元。

## 3　与局部正规片的组合

假定有至少两个辅助点 \(x_i\)。在每处写
\[
 s_i'=c_i' h_i(\sqrt{Q_i}),\quad K_i=Z_L(c_i')^\circ,\quad
 H_i=Z_{K_i}(h_i),\quad Z_i=Z(K_i)^\circ,\quad
 V_i=\mathfrak k_i(-2,h_i).
\]
假定 \(h_i\) 是 \(K_i\) 中模中心 distinguished 的三元组对角，\(V_i^\circ\) 表示开轨。再要求
\[
       h_i=h_b+h_{D,i},\qquad
       G\subset H_i,\qquad G\cap Z_i\text{ 有限}                             \tag{52.2}
\]
（分别在各处的框中）。令 \(N_i\) 为 Deligne 降元，\(e_{D,i}\) 为升元。设
\[
 U_i=V_i\cap\ker\operatorname{ad}e_{D,i},\qquad
 W_i=\{u\in U_i:N_i+u\in V_i^\circ\}.
\]
\(G\) 中央化 \(N_i,h_{D,i}\) 因而也中央化 \(e_{D,i}\)。由 (52.2) 和开轨有限稳定子模中心，\(G\) 在每个 \(W_i\) 上稳定子有限。用不变型和整体升元在该点的取值构造
\[
              \langle e,p_i(u)\rangle=\kappa(e_{x_i},u).
\]
可乘各处非零常数。\(h_b\) 与 \(G\) 交换，保持 \(N_i\)，在 \(U_i\) 上有严格负权，并对上述泛函给权二的函数。故各处的缩放假设成立。

若 \(e\) 为完整升元，在 \(x_i\) 局部 Arthur 与 Deligne 三元组通勤，两者之和的对角为 \(h_i\)。相应的降元和 \(N_i+f_{A,i}\) 在 \(V_i^\circ\)，且 \(G_e\) 固定它，故 \(G_e\) 有限。在当前假设下每个完整增强自动椭圆。于是对全部满足第一节假设的 \(Y,g\) 得
\[
\boxed{\displaystyle
 \chi_c\left(
  \{(y,u_i): g(y)=\sum_i p_i(u_i),\ u_i\in W_i\}/G\right)=
 \begin{cases}
   0,& b\text{ 无增强},\\
   \operatorname{vdim}
    \left(P(Y,a_e)\otimes\bigotimes_i P(W_i,b_{i,e})\right)^{G_e},
                         & b\text{ 有增强}.
 \end{cases}}                                                               \tag{52.3}
\]
\(Y\) 可取 R46 的 \(P_b\times\prod Z'_v\)，要求把所有辅助点都放进中间延拓的开曲线定义。\(h_b=0\) 时 \(E=0\)，\(N_i\) 已开，\(U_i=0\)，\(W_i\) 是一点，本式仍有效。

**用途。** 若能把整图的特征零指标化为左端，则无需进一步在正维固定子图上进行补偿。与 R47 不同，本引理在有非交换中央化子和非平凡分量时同样有效。局部虚表示与自守 EP 的符号、整模型的稳定化及多点选取另需验证。
