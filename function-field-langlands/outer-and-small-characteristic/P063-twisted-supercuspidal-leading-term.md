# P063　任意底特征下普通与循环扭超尖特征标的主项

沿 [P061](P061-twisted-Whittaker-trace.md)、[P062](P062-Cartan-bound.md) 的全部记号。取 \(k\) 上非平凡加法字 \(\psi\)，在 \(L\) 取 \(\psi_L=\psi\circ\operatorname{Tr}_{L/k}\)，以各简单坐标之和定义 \(\Psi\)。令 \(F_0\) 是沿
\(\operatorname{Tr}_{L/k}:\mathfrak g(L)\to\mathfrak g(k)\)
推前的密度，以两边给定的加性 Haar 量读为函数。定义
\[
        \mathcal P_k(F_0)=c_k\int_{\bar K_k}
                    \int_{\mathfrak b^-(k)}
                       F_0(\operatorname{Ad}(h)X)\,dX\,dh .
\]
**定理。** 对每个 \(F\in C_c^\infty(\mathfrak g(L))\)，
\[
      \boxed{\displaystyle
          \lim_{m\to\infty}q^{-md}\operatorname{tr}(\pi(f'_m)A)
                          =w_A\,\mathcal P_k(F_0).}                \tag{63.1}
\]
特别 \(L=k\)、\(A=1\) 时，右边是 \(\dim\operatorname{Wh}(\pi)\) 倍的同一密度。无需准对数、非退化不变型、指数映射或局部特征标展开。这里只证分裂、环面中心、超尖的情形，扭扩张则可任意野分歧。

## 1　固定 Cartan 偏移

按 P062 §3 固定 \(\nu\in\mathbf Z^\Delta\)，取 \(a=a_\lambda\) 满足
\[
         \alpha_i(a)=\varpi^m\varpi_L^{\nu_i},\qquad
         a=a_m^0 a_\nu,\quad a_m^0\in T(k),\quad
         \alpha_i(a_\nu)=\varpi_L^{\nu_i}.
\]
取同一代数截面作这些升。记 \(b_\nu=a^{-1}\theta(a)=a_\nu^{-1}\theta(a_\nu)\in T(\mathcal O_L)\)。定义
\[
            H_h(x)=\int_{\mathfrak b^-(k)}F_0\left(
                 \operatorname{Ad}(h)(Y+\textstyle\sum_i x_i X_{\alpha_i})
                                                  \right)\,dY ,
                 \qquad x\in k^\Delta.
\]
\(X_{\alpha_i}\) 为钉扎根向量。此函数随 \(h\in K_k\) 只取有限多值。沿 P061 §3 写 \(E_{b_\nu}\)。则
\[
 \lim_{m\to\infty}q^{-md} T_{em+\nu,m}
   =\sum_{h_0}\int_{y_0\in\mathfrak p_k^d}
        \int_{L^\Delta}
         H_{h_1}\bigl((\operatorname{Tr}(\varpi_L^{\nu_i}u_i))_i\bigr)
                      E_{b_\nu}(u)\,du\,dy_0,\qquad h_1=h_0n(y_0).
                                                                    \tag{63.2}
\]

验证各变量及体积。由 P062，\(h=h_1 n(\varpi^m Z)\)，吸收右 \(B^-\) 因子。将 \(X\) 换成 \(Y\)，定义
\[
          z(\varpi^m Y)=n(\varpi^m Z)^{-1}
             h_1^{-1} z(\varpi^m X)h_1\,\theta(n(\varpi^m Z)).
\]
对有界变量及大 \(m\)，Jacobian 绝对值为一，且
\[
                   F(X)=F\bigl(\operatorname{Ad}(h_1)
                                      (Y+(1-\theta)Z)\bigr).
\]
这是因为两边坐标之差在 \(\varpi^m\) 倍固定格内，局部常值消去它。\(Z\) 视作正根部分。再对正根取
\[
                         Y_\alpha=\varpi^{-m}\alpha(a)u_\alpha .
\]
有贡献时所有 \(u_\alpha\) 有界，负根和环面部分 \(Y^-\) 有界。系数函数的自变量是
\(a^{-1}z(\varpi^m Y)a\,b_\nu\)，
故其值在大 \(m\) 时恰是
\(c_{A,K_L}(n(u)b_\nu)\)。
而 \(F\) 的自变量中，非简单正根的 \(Y_\alpha\) 已趋于零，可直接以零替代，简单项留下 \(\varpi_L^{\nu_i}u_i\)。

这些变换后可对 \(u,Y^-,Z\) 取完整空间积分。确最后表达式的支撑先由 \(c_{A,K_L}\) 在正幺根方向的紧性控制全部 \(u\)，再由 \(F\) 的紧支控制 \(Y^-\) 及 \((1-\theta)Z\)，故 \(Z\) 也有界。原式中的有贡献区域则已由 P062 §3 及 §2 的坐标界统一控制。取公共有界集后，两边各次换元在大 \(m\) 下均有效。

Cartan、残余胞腔、横向管、根换元及归一化的体积乘积为
\[
      c_L q_L^{s_\lambda}\cdot c_L^{-1}\cdot q^{-(n-1)md}
                  \cdot q_L^{emd-s_\lambda}\cdot q^{-md}=1 .
\]
故只须计算加性横向积分。取 \(L_0=L/k\) 的商 Haar，\(1-\theta:L_0\to\ker\operatorname{Tr}\) 保持由迹序列给出的 Haar。确取正规基生成元 \(e_0\) 并缩放使迹一，\(e_i=\theta^i(e_0)\) 的和为一。\(1,e_0,\ldots,e_{n-2}\) 是第一份短正合列的适配基，\((e_i-e_{i+1})_{i<n-1},e_0\) 是第二份的适配基。两者与正规基的行列式均为 \(\pm1\)。此处不要求整正规基或自对偶格。

积分掉 \(Z\) 就在全部正根上沿迹纤维积分；积分掉 \(Y^-\) 是先沿其迹纤维再沿 \(\mathfrak b^-(k)\) 积分。因 \(h_1\) 有理且伴随行列式为一，合为 (63.2) 中的 \(H_{h_1}\)。最后由 \(c_{A,K_L}\) 积分掉所有非简单正根得到 \(E_{b_\nu}\)。证毕。

## 2　全部偏移求和

对 \(H_h\) 用 Fourier 反演，取
\(\widehat H_h(z)=\int H_h(x)\psi(-z\cdot x)dx\)，
对偶量按此式取。则 (63.2) 的内层等于
\[
       \int_{k^\Delta}\widehat H_h(z)
             \widehat E_{b_\nu}((-\varpi_L^{\nu_i}z_i)_i)\,dz ,
\]
其中 \(\widehat E\) 用 \(\psi_L\) 及 P061 的根坐标测度。对所有 \(z_i\ne0\)，非零项的 \(\nu\) 个数一致有界，因为 P061 §3 给所有 \(\widehat E_b\) 同一紧支，且避开坐标超平面。积分和求和可交换。对 \(a\in\bar T(L)\) 记
\[
        J(a)=\int_{N(L)} c_{A,K_L}(n a^{-1}\theta(a))
                            \Psi(ana^{-1})^{-1}\,dn .
\]
它右 \(\bar T(\mathcal O_L)\) 不变，确令 \(a\mapsto at\)，相应作 \(n\mapsto t^{-1}nt\)，用 \(c_{A,K_L}\) 的扭紧群不变性。对每个上述 \(z\)，选 \(a_z\in\bar T(k)\) 使 \(\alpha_i(a_z)=-z_i\)。于是
\[
 \begin{split}
       \sum_\nu \widehat E_{b_\nu}((-\varpi_L^{\nu_i}z_i)_i)
        &=\sum_\nu J(a_z a_\nu)\\
        &=\int_{\bar T(L)}J(a)\,da=w_A .
 \end{split}
\]
首式因 \(a_z\) 有理，不改 \(b_\nu\)；次式因各简单根赋值独立且遍取全部整数格；末式即 P061 式 (61.2)。

所以偏移和给 \(w_A H_h(0)\)。\(H_h(0)\) 不依赖右 \(B^-(\mathcal O_k)\) 代表，剩余旗积分按 P062 §3 就是 \(w_A\mathcal P_k(F_0)\)。极限和整个 Cartan 和的交换由 (62.1) 保证。

## 3　两个边界

若 \(\pi\) 为非幺正超尖且存在有限阶实施者，先按中央赋值乘一个 \(\theta\) 不变正实未歧字使其幺正。确用分裂群有理字格在中央余标上的有理满秩，且域作用不改赋值。测试支撑近幺，扭回不改任何值。

若 \(F_0=\mathbf1_{\mathfrak g(\mathcal O_k)}\)，则 \(\mathcal P_k(F_0)=c_k\)。普通情形由此特别得到
\[
                \lim_m q^{-md}\dim\pi^{K_m}
                         =q^{-d}|(G/B)(\mathbf F_q)|
                                     \dim\operatorname{Wh}(\pi).
\]
对扭作用须保留迹密度。直接取上方整格指标时，若有不同理想，推前一般不是下方整格指标。

