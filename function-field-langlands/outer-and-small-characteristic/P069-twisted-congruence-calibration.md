# P069　野循环扭的深同余字精确校准

沿 [P062](P062-Cartan-bound.md) 的循环扩张 \(L/k\)、标准图 \(z\)、\(G,\theta,n=ef,q,d\) 及坐标体积。取 \(k\) 上导子 \(\mathcal O_k\) 的 \(\psi\)，在 \(N(L)\) 取
\[
             \Psi(n)=\psi\!\left(\operatorname{Tr}_{L/k}\sum_i n_i\right).
\]
令 \(\pi\) 为有限长光滑容许表示，\(A\pi(g)=\pi(\theta g)A\)，记 \(w_A\) 为 \(A\) 在 \(\pi_{N,\Psi}\) 上的迹，等于 \(\lambda\mapsto\lambda\circ A\) 在相应 Whittaker 空间的迹。不同理想为 \(\mathfrak p_L^\delta\)。令
\[
         s=em-\delta-1,\qquad
         \xi_s(z(X))=\psi(\varpi^{-m}\operatorname{Tr}_{L/k} l(X)),
                                               \quad z(X)\in K_s .
\]
**定理。** 对一切充分大的整数 \(m\)，
\[
            \boxed{\quad\operatorname{tr}(\pi(e_{K_s,\xi_s})A)
                                      =q^{(m-2)d} w_A .\quad}       \tag{69.1}
\]
这里 \(e_{K_s,\xi_s}\) 是乘以逆字的概率测度。无需 \(p\nmid n\)，也不要求 \(A\) 的阶有限。

## 1　把实施者搬到正则模

取 \(d_0=\varpi_L^{-\delta-1}\)，\(\psi_0(x)=\psi(\operatorname{Tr}(d_0 x))\)，
\(d_s=\varpi^m d_0\)。由不同理想的定义，\(\psi_0\) 的导子为 \(\mathfrak p_L\)，故可用 [P068](P068-regular-congruence-module.md)。取同一个分裂环面截面给出 \(a^0,a_s\) 使各简单值分别为 \(d_0,d_s\)。在 \(H_s\) 模型中实施者为
\[
        A_\beta=\pi(a_s)^{-1}A\pi(a_s)
                =\pi(a^0)^{-1}A\pi(a^0),\qquad
        \beta=\operatorname{Int}((a^0)^{-1}\theta(a^0))\circ\theta .
\]
它与 \(s\) 无关。\(\beta\) 保持 \(\Psi_0,H_s,V_s,L_s\)，且经 \(a_s\) 搬回 \(K\) 后就是 \(\theta\)。记 \(A_\beta\) 在 \(Q=\pi_{N,\Psi_0}\) 上的作用为 \(B\)，则 \(\operatorname{tr}B=w_A\)，由 \(\pi(a^0)\) 搬运即可。

按 P068 §2 的平凡化，
\[
                 q_\eta(A_\beta w)= B\, q_{\theta^{-1}\eta}(w).
\]
因此对 P068 的常值提升 \(w_j\)，
\(A_\beta w_j-\sum_i B_{ij}w_i\)
在全部 \(\Xi\) 上的类都为零。由该节的平均消失引理，最终 \(e_{V_s,\Psi_0}\) 杀掉全部这些差。用 (68.3) 可见 \(A_\beta\) 在正则模上按 \(\beta\) 置换陪集，并在重数空间上按 \(B\) 作用。由于 \(\Psi_0\) 不变，不出现额外字因子。陪集集合由钉扎坐标等变识别为
\[
            (N\cap K_1)/(N\cap K_s)
                         \simeq(\mathfrak p_L/\mathfrak p_L^s)^d
\]
上逐坐标的 \(\theta\) 作用。这是集合的识别，无需交换群结构。

## 2　野循环的固定点数

记 \(D=\theta-1,\ T=\operatorname{Tr}_{L/k}\)，\(\Lambda_j=\mathfrak p_L^j\)。由迹对偶，
\[
                  T\Lambda_j=\mathfrak p_k^{\lfloor(j+\delta)/e\rfloor}.
\]
置 \(u=\lfloor(1+\delta)/e\rfloor\)。有
\[
                       |(\Lambda_1\cap\ker T)/D\Lambda_1|=q^{u-1}.
\]
确循环群的 Tate 群 \(\widehat H^{-1},\widehat H^0\) 在该格上同阶。用正规基得到与此格可公度的自由 \(\mathcal O_k[\theta]\) 正则格，两群都为零。对任一有限商，直接由 \(T,D\) 的核像计数，两群同阶，再用双周期正合列即得。此处 \(\widehat H^0=\mathfrak p_k/T\Lambda_1\)。

有限群 \(\Lambda_1/\Lambda_s\) 的固定点与余不变同阶。因 \(D\Lambda_1\) 在 \(\ker T\) 内为开格，充分大的 \(s\) 有 \(\Lambda_s\cap\ker T\subset D\Lambda_1\)。故
\[
 \begin{split}
          |(\Lambda_1/\Lambda_s)^\theta|
          &=|\Lambda_1/(D\Lambda_1+\Lambda_s)|\\
          &=|T\Lambda_1/T\Lambda_s|\,|(\Lambda_1\cap\ker T)/D\Lambda_1|
            =q^{m-1-u}q^{u-1}=q^{m-2}.
 \end{split}
\]
取 \(d\) 次幂即证 (69.1)。这一计数保留了不同理想及深层固定点多出的因子，在野情形二者恰相消。

## 3　与主幂密度的归一化

令 \(\Lambda_L=\mathfrak g(\mathcal O_L)\)、
\(\Lambda_k=\mathfrak g(\mathcal O_k)\)。取
\[
           F(X)=\frac{\mathbf1_{d_0\Lambda_L}(X)}
                             {\operatorname{vol}(d_0\Lambda_L)}
                                 \psi(-\operatorname{Tr} l(X)).
\]
则 P062 的 \(f'_m(x)\,dx=e_{K_s,\xi_s}\)，因为解析图在小球上携带的 Haar 密度恒定。按迹推前
\[
           F_0(Y)=\frac{\mathbf1_{\varpi^{-1}\Lambda_k}(Y)}
                                {\operatorname{vol}(\varpi^{-1}\Lambda_k)}
                                   \psi(-l(Y)).
\]
由 P068 中的 Borel 唯一性，在 [P063](P063-twisted-supercuspidal-leading-term.md) 的 \(\mathcal P_k(F_0)\) 积分中，只有 \(\bar h\) 约化后落在负 Borel 时非零，此时内层值为 \(q^{-d}\)。故
\[
                 \mathcal P_k(F_0)
                        =c_k q^{-d}/|(G/B^-)(\mathbf F_q)|=q^{-2d}.
\]
由 (69.1) 正好得到 \(q^{-md}\operatorname{tr}(\pi(f'_m)A)
=w_A\mathcal P_k(F_0)\)。这给任意有限长表示在这一份带字测试上的精确等式。
