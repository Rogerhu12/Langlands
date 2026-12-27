# P062　循环扭矩阵系数的 Cartan 尾界

令 \(k=\mathbf F_q((\varpi))\)，\(L/k\) 任意可分循环扩张，次数 \(n=ef\)，其中 \(e\) 是分歧指数，\(f\) 是剩余次数，\(q_L=q^f\)，生成元 \(\theta\)。允许 \(n=1\) 或 \(p\mid e\)。沿 [P061](P061-twisted-Whittaker-trace.md)，群 \(G\) 分裂，中心为环面，在两域用同一整钉扎。记正根数 \(d\)，简单根集 \(\Delta\)，\(r=|\Delta|\)。假定 \(r>0\)，环面可直接计算。

取根坐标图 \(z:\mathfrak g\to G\) 在零点附近，顺序为正根、环面、负根，微分恒等，根坐标取 Chevalley 一参数，环面以 \(x\mapsto1+x\) 取。正根按高度排列。各加性坐标取相应整数环体积一。给定 \(F\in C_c^\infty(\mathfrak g(L))\)，以密度记
\[
                 f'_m(x)\,dx=(X\mapsto z(\varpi^m X))_*
                                           (F(X)\,dX) .
\]
\(m\) 大于支撑所需的门槛。没有使用共轭等变的单位坐标。

## 1　估计目标

取 \(\bar G(L)=G(L)/Z(L)\)，\(\bar K_L\) 为标准极大紧子群。因物理中心为分裂环面，\(\bar T\) 的简单根给独立坐标，有代数截面到 \(T\)。下文各搬运均用任一升，结果不依赖中央选择。Cartan 分解用
\[
             \lambda=(\lambda_i)\in\mathbf Z_{\ge0}^\Delta,\qquad
                   \alpha_i(a_\lambda)=\varpi_L^{\lambda_i}.
\]
允许改变所取素元值的单位部分。记
\[
       s_\lambda=\sum_{\alpha>0}\alpha(\lambda),\qquad
       v_\lambda=\operatorname{vol}(\bar K_L a_\lambda\bar K_L).
\]
有 \(v_\lambda\ll q_L^{s_\lambda}\)，若所有 \(\lambda_i>0\)，则
\[
               v_\lambda=c_L q_L^{s_\lambda},\qquad
               c_L=q_L^{-d}|(G/B^-)(\mathbf F_{q_L})|.
\]
确指数由标准紧群与其共轭的交给出。各正根坐标深度 \(\alpha(\lambda)\)，先模素元给相应抛物指数，再乘各正深度根的 \(q_L^{\alpha(\lambda)-1}\)，即得。

按 P061 式 (61.1) 取右紧群平均后，
\[
 \begin{split}
 T_{\lambda,m}=v_\lambda\int_{\bar K_L}\int F(X)
  c_{A,K_L}\bigl(a_\lambda^{-1} h^{-1}z(\varpi^m X)
                         \theta(h)\theta(a_\lambda)\bigr)\,dX\,dh,\\
             \operatorname{tr}\pi(f'_m)A=\sum_\lambda T_{\lambda,m}.
 \end{split}
\]
**引理。** 有固定 \(C>0\)，对所有充分大 \(m\)，
\[
 \begin{split}
  T_{\lambda,m}&=0\quad\text{若某 }\lambda_i>em+C,\\
  q^{-md}|T_{\lambda,m}|
       &\le C q^{-\frac1e\sum_{\alpha>0}(em-\alpha(\lambda))_+}.
                                                               \tag{62.1}
 \end{split}
\]
所以改写 \(\lambda_i=em+\nu_i\)，不足零的项记零，可用与 \(m\) 无关的可和函数
\[
        C\mathbf1_{\nu_i\le C\ \forall i}\,
                        q^{-\frac1e\sum_i(-\nu_i)_+}
\]
控制整个和。

第一式直接由超尖性。沿删除 \(i\) 的极大抛物幺根 \(N_i\) 取紧开子群 \(U\)，使其左平均杀掉 \(c_{A,K_L}\)，因其涉及有限多个左光滑向量，Jacquet 模为零。将 \(x=z(\varpi^m X)\) 左乘 \(h a_\lambda u a_\lambda^{-1}h^{-1}\)。该元素在深度 \(\lambda_i-O(1)\) 内，故当 \(\lambda_i>em+C\) 时不改原测试密度。取 \(U\) 平均给零。

## 2　旗簇上的横向体积

对 \(h\in\bar K_L\) 及 \(b\in\bar B^-(\mathcal O_L)\)，把 \(h\) 改为 \(hb\) 不改被积式。确 \(a_\lambda^{-1}ba_\lambda\in\bar K_L\)，由右端扭紧群平均吸收。故在旗簇上积分。每个旗点均在某个 \(\bar K_k\) 搬运的正根大胞腔内。确由大胞腔条件的 Zariski 开性及 \(\bar K_k\) 在 \(\bar G_L\) 的 Zariski 稠密性即得。用紧性选有限多个相对紧坐标片，在其上可写
\[
                   h=h_0 n(y)b,\qquad h_0\in\bar K_k,\quad
                              b\in\bar B^-(L),
\]
\(y=(y_\alpha)\) 与 \(b\) 均在固定紧集，旗量被 \(dy\) 的常数倍控制。这里可取 \(h_0\) 的 \(k\) 有理升，\(b\) 的升亦可有界。因 \(\bar B^-\) 在 \(a_\lambda^{-1}(-)a_\lambda\) 下收缩或有界，支撑所需的紧集仍统一。

令 \(x_0=h_0^{-1}z(\varpi^m X)h_0\)，
\(y'=n(y)^{-1}x_0\theta(n(y))\)。其正根坐标记作 \(Y_\alpha\)。在 \(m\) 足够大时，\(y'\) 在大胞腔内，环面与负根部分近幺，且
\[
            Y_\alpha=(n(y)^{-1}\theta(n(y)))_\alpha
                                 +O(\varpi^m).
\]
误差允许统一固定分母。若被积式非零，必有
\[
                   v_L(Y_\alpha)\ge\alpha(\lambda)-O(1).
\]
确 \(a_\lambda^{-1}y'\theta(a_\lambda)\) 须在模中心的固定紧集，负根收缩、环面有界且单位比 \(a_\lambda^{-1}\theta(a_\lambda)\) 有界，故扩张后的正根因子在模中心的固定紧集。正幺根嵌入伴随群为闭嵌入，遂得断言。

对固定的 \(y\)，在 \(X\) 上这些条件使积分体积至多
\[
                          C_1 q_L^{-\sum_{\alpha>0}
                                             (\alpha(\lambda)-em)_+}.
                                                                    \tag{62.2}
\]
确由 \(x\mapsto y'\) 为两边平移和坐标变换，Jacobian 在有限片上有统一上下界。所有坐标都限制在固定点周围的 \(\varpi^m\) 倍有界球内，额外的正根条件逐坐标给此体积。这里尚未使用 \(y\) 的限制。

再看 \(y\)，令 \(b_\alpha=\min(em,\alpha(\lambda))\)。由必要条件
\[
               v_L((n(y)^{-1}\theta(n(y)))_\alpha)
                                                   \ge b_\alpha-O(1).
\]
左边坐标为 \((\theta-1)y_\alpha\) 加只依赖严格较低高度坐标的多项式。对任意常数项，在有界球上单个条件的体积至多
\(C_2 q_L^{-(1-1/n)b_\alpha}\)。
确 \(\theta-1:L\to L\) 为 \(k\) 线性，核恰为 \(k\)，在任一补空间上到像为同构。将 \(\mathfrak p_L^{b_\alpha}\) 放大至
\(\varpi^{\lfloor b_\alpha/e\rfloor}\mathcal O_L\)，其在该像中只给
\(O(q^{-(n-1)\lfloor b_\alpha/e\rfloor})\) 体积，与所称界相同到固定常数。逐次积分遂给旗体积至多
\[
                          C_3 q_L^{-(1-1/n)\sum_{\alpha>0} b_\alpha}.
                                                                    \tag{62.3}
\]
\(n=1\) 时此项只是有界。乘 (62.2)、(62.3) 和 \(v_\lambda\)，剩下 \(O(q_L^{\sum b_\alpha/n})\)，即 (62.1)。

## 3　固定偏移时的精确旗量

固定 \(\nu\)，使 \(\lambda_i=em+\nu_i\)，\(m\to\infty\)。此时上节所有 \(b_\alpha\ge em-O_\nu(1)\)，因此有贡献的旗必趋向 \(\theta\) 固定旗簇。确有限片坐标内 \(n(y)^{-1}\theta(n(y))\to1\)，任一极限均为 \(k\) 有理旗。故可改取覆盖全部 \(k\) 有理旗的残余胞腔
\[
    h=h_0 n(y)b,\qquad
      h_0\in K_k\ \text{遍历 }(G/B^-)(\mathbf F_q)\text{ 的一组升},
      \quad y\in\mathfrak p_L^d,\quad b\in B^-(\mathcal O_L).
\]
此处 \(b\) 已由右平均完全吸收。每个残余胞腔上旗概率为 \(c_L^{-1}dy\)。确其总质量为有限旗数的倒数，且 \(N(\mathfrak p_L)\) 左平移不变。

固定 \(k\) 线性补空间 \(L=k\oplus L_0\)。有贡献时可唯一写
\[
          n(y)=n(y_0)n(\varpi^m Z),\qquad
               y_0\in\mathfrak p_k^d,\quad Z\in L_0^d
              \text{ 在固定有界集内}.
\]
按高度三角逐次分解即可。先不要求第二部分小，在每条根坐标把前面产生的混合项扣去，再按 \(k\oplus L_0\) 分解。因为 \(n(y_0)\) 固定，\((\theta-1)\) 在 \(L_0\) 上有有界逆，刚才的全部 \(em-O_\nu(1)\) 条件逐高度迫第二部分在 \(\varpi^m\) 倍固定格内，随即 \(y_0\) 在 \(\mathfrak p_k^d\) 内。反向任意固定有界的 \(Z\) 与这些 \(y_0\) 在大 \(m\) 时都给合法胞腔坐标。取 \(L_0\simeq L/k\) 的商量，三角换元给
\[
                  dy=q^{-(n-1)md}\,dy_0\,dZ .                       \tag{62.4}
\]
后文取 \(h_1=h_0n(y_0)\in K_k\)。对不依赖其右 \(B^-(\mathcal O_k)\) 代表的函数，\(\sum_{h_0}\int dy_0\) 就是 \(c_k=q^{-d}|(G/B^-)(\mathbf F_q)|\) 倍的下方旗概率。

