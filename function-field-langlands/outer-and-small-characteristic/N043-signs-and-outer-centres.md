# N043　两处矩阵比较的正负号与外图下的中心条件

本条复核原项目 R373、R375、R377 的换向约定，给出推广所需的精确代数条件。几何作用及各处普通迹的来源仍按原项目分别取作输入。特别在小特征不先假设 R241 或 R243 的结论。

## 1　同时固定三个约定

以特征零域上的表示为系数。局部出发矩阵为 \(\tilde\rho^\vee\)，由中性基本层走到升为 \(\omega\) 的基本层。采用 R373 的出发命名，旁点 \(x\) 的 \(\tilde\nu^\vee\) 送 \(g_x\) 到 \(j_\nu\)。当 \(x\) 的线已证明无移位，取逆的 \(\tilde\nu\) 将 \(j_\nu\) 送回 \(g_x\)。保留 LZ 重数空间上原本的左作用，普通谱在 \(t\) 的有序系数为 \(c_\pi(t)\)，中央律为逆荷。

先在原分裂模型工作。令 \(S=C_K(\tau_v)\)，\(Z=Z(K)\)，\(B=Z(C_K(s))\subset S\)，\(A=C_K(\tau_x)\) 可交换，\(B\subset A\)。有限交换群上已有 \(F_B\in\operatorname{Aut}(B)\)，满足
\[
 F_B(z)=z^{-1}\quad(z\in Z),\qquad c_{j_\nu}(t)=\nu(F_B(t)).
\]
用 \(w\) 处固定读数 \(\zeta(t)\)，省去该点时取它恒一。要求 \(\zeta|_{tZ}\) 为常数且 \(\zeta(t)\ne0\)。

先用返回的中性线 \(\nu\in\widehat{A/Z}\)。R375 的两种真空计算给
\[
 \frac1{|B|}\sum_{b\in B}\operatorname{tr}(b\mid M_\alpha)\nu(b)
 =\dim(M_\alpha\otimes\nu)^B
 =\frac1{|B|}\sum_{t\in B}c_\alpha(t)\zeta(t)\nu(F_B(t)).
\]
中性输出的 \(M_\alpha\) 上 \(Z\) 平凡。将左侧换元 \(b=F_B(t)\)。有限交换群的子群上每个字都可延拓，故
\[
       \operatorname{tr}(F_B(t)\mid M_\alpha)
                              =c_\alpha(t)\zeta(t).                \tag{43.1}
\]
这里左式没有对 \(F_B(t)\) 取逆。若先把 \(M_\alpha\) 换成其对偶，左式需同时改向。

## 2　逐次消去中心

在源上取两处出发矩阵 \(\tilde\rho^\vee,\tilde\nu^\vee\)，其中 \(\rho|_Z\) 的中央字是 \(h\)，\(\nu|_Z=h^{-1}\)。伴随将幂等送到对偶空间上的转置，其像为 \(\tilde\rho,\tilde\nu\) 而非再取一次逆。若 \(V[n]\) 是出发输出的直和项，则
\[
             \operatorname{Hom}^i(V[n],P)
                       =\operatorname{Hom}^{i-n}(V,P).
\]
在生成函数中这是乘 \(z^n\)。令
\[
 m^\alpha_{\pi\rho}(z)=\sum_n a^\alpha_{\pi\rho,n}z^n,\qquad
 D(z)=(1+z)^{d_v+d_x},
\]
其中 \(d_i\) 是相应地方中心分裂秩。不同点不必等秩。按原 L441 的超尖 Ext 计算，若在两处都保留原中心格作用，两种计算给
\[
 \frac{D(z)}{|B|}\sum_{t\in B}\zeta(t)\nu(F_B(t))
 \left(\sum_\pi m^\alpha_{\pi\rho}(z)c_\pi(t)
               -c_\alpha(t)\operatorname{tr}\rho(F_B(t))\right)=0.   \tag{43.2}
\]
严格地说，第二项由对偶矩阵在重数模上读
\(\operatorname{tr}(b\mid M_\alpha)\operatorname{tr}\rho(b)\nu(b)\)，
再以 (43.1) 换元。第一项在实际真空上读 \(j_\nu\) 和每份 \(\pi[n]\)。使用的外点读数必须相同。

在 Laurent 多项式环约去 \(D(z)\)。括号在 \(Z\) 上按 \(h^{-1}\) 变换，\(\nu\circ F_B\) 在 \(Z\) 上按 \(h\) 变换。若延拓到其它中央字，(43.2) 中的和自动为零。故比较全部字并消去 \(\zeta(t)\) 得
\[
      \boxed{\ \sum_\pi m^\alpha_{\pi\rho}(z)c_\pi(t)
                =c_\alpha(t)\operatorname{tr}\rho(F_B(t))\ }.      \tag{43.3}
\]
在 \(t=s\) 即 R375 (375.2)。把指标先取 Euler 数会在中心正秩时丢失该结论。这里只用 \(w\) 的一个处处非零读数，符合 R377。

## 3　有图作用时的充分条件

用真正的局部中央化群 \(C_i=C_D(\tau_i)\) 和 \(Z_i=Z(D)^{\Gamma_i}\)。设有全域来源 \(\sigma\)，其中央化群
\[
      B_0=C_D(\sigma)\quad\text{可交换且半单},\qquad
      Z_0=Z(D)^{\Gamma_F},\qquad B_0/Z_0\ \text{有限}.
\]
这里可交换且半单指由半单元组成的可交换代数群。取相容标架使 \(B_0\subset C_i\)。则
\[
 B_0\cap Z_i=Z_0,\qquad B_0/Z_0\hookrightarrow C_i/Z_i .            \tag{43.4}
\]
第一式因为 \(Z(D)\) 中逐点与 \(\sigma\) 交换的恰为全域不动中心。设 \(C_x\) 是对角化群，每个 \(B_0/Z_0\) 字都能由一个 \(C_x/Z_x\) 字给出。给 \(\omega_x\in X^*(Z_x)\)，任一在 \(Z_0\) 上与之相符的 \(B_0\) 字，先与 \(\omega_x\) 拼成 \(B_0 Z_x\) 字，再延拓到 \(C_x\)。故只须固定
\[
                      \omega_x|_{Z_0}=\omega_v^{-1}|_{Z_0}
\]
就有全部 Fourier 测试。这一条件在基本升的全域平衡处使用。某些精细刚性化还会指定额外的带，必须在同一带上检验相应的交与延拓条件。

具体地，在这套群上若两处有相同的真空和伴随比较、权线无移位，旁点规则由 \(F_0\in\operatorname{Aut}(B_0)\) 给出且 \(F_0|_{Z_0}\) 是反演，则 (43.1)–(43.3) 原样成立。此时取 \(t\) 遍历 \(B_0/Z_0\) 的代表，分母为 \(|B_0/Z_0|\)。每份被平均的积在 \(Z_0\) 上平凡，故与代表无关。没有单独将带非平凡中央字的迹当作商上的函数。两处允许不同未歧扭秩，仍按 \(d_v+d_x\) 消去。

一般不应先将 \(C_i\) 写成 \(Z_i\cdot C_{D_{\rm der}}(\tau_i)\)。例如未歧酉群 \(\mathrm U_2\) 有 \(D=\mathrm{GL}_2\)，钉扎作用 \(\delta(g)=g/\det(g)\)。令驯惯性映到 \(\operatorname{diag}(\xi,\xi^{-1})\)，其中 \(\xi\) 的阶为 \(q+1>2\)，Frobenius 映到 \(w\delta\)，\(w\in\mathrm{SL}_2\) 为非平凡 Weyl 元的代表。因 \(\xi^q=\xi^{-1}\)，这定义有限像参数。惯性中央化群为对角环面，\(w\delta\) 在其上按每个坐标取逆。故 \(C_i=\mu_2^2\)，而 \(Z_i=C_{\mathrm{SL}_2}(\tau_i)=\{\pm I\}\)。这是椭圆纯 Weil 参数，连 \(q=2\) 也成立。

具体障碍如下。把 \(g\in C_i\) 写作 \(g=yz\)，其中 \(y\in D_{\rm der}\)，\(z\in Z(D)^\circ\)。余圈
\[
    {}^\gamma y\,y^{-1}=z\,{}^\gamma z^{-1}
            \quad\text{值在 }D_{\rm der}\cap Z(D)^\circ .
\]
这里左侧使用参数作用。若该类在上述交的 \(H^1\) 中消失，可将 \(y,z\) 同时改为不动元。否则此种改写失败。因而 (43.4) 直接在实际中央化群做，避开了先验分解。另见 [O027](O027-marked-geometric-spectral-weights.md) 的精细升差。

## 4　核查边界

原 L305 §二 以 (612) 在改变孤立升时左端不变，依次对全部许可荷检测分量字。这在 \(T^w\) 上也覆盖非椭圆 \(w\)，故 R376 取一个坐标取反的 \(w_i\) 合法。对 \(\mathrm{Sp}_{2n}\)，中心负号产生该 \(\pi_0T^{w_i}\)，确须用非中性荷。由各坐标核及其补逐个保持，得 \(F|_{T[2]}=1\) 作为映射的恒等自同构。

外型的一般 \(F_0\) 尚需构造。即使在分裂端，(43.3) 也要求普通弱和足以读取这两份真空。[N042](N042-elliptic-outer-fibre.md) 给出闭轨矩阵代值，不能替代这一自守输入。
