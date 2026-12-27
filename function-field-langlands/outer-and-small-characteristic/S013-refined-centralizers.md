# S013　外图下严格组、普通组与相干内型的中央荷

以下取 [S006](S006-neutral-fibre.md) 的 \(H,S,B,D_0,Q,J,D,T\)，并令
\[
 K=\widehat B_{\rm der},\qquad E=Z(K),\qquad C=Z(S).
\]
\(K\) 单连，\(E=\ker(\widehat Q\to\widehat D_0)\)。\(K\) 是所有同伴随群的对偶导盖。本文给出 (42) 在 Arthur 参数端对应的两个有限群。即使物理中心连通，图作用非平凡时也必须先把整个中央化群投到伴随群，再拉回导盖。直接在导盖内要求交换差为一会漏分量。

## 一　给定 Arthur 参数及严格提升

下文只以一份给定的椭圆 Arthur 参数 \(\psi\) 为起点。这里取
\[
          b_\psi(w)=\phi(w)\lambda(|w|^{1/2}),
            \qquad \lambda(t)=\iota_A
                    \begin{pmatrix}t&0\\0&t^{-1}\end{pmatrix},
\]
\(\phi\) 与 Arthur 轴交换，且在好点对忠实表示为权零。采用算术严格标记 \(b_\psi\) 的记法，等式先在 Weil 群上理解。对角的正负互换只须全篇一致。按 S007 提升 \(\phi\) 至 \(J\)，可取 \(d\) 投影有限像。Arthur 轴经单连性沿同一导盖唯一提升，与提升后的 \(\phi\) 交换，因交换差给出从该轴到中央环面的代数字。所得记为 \(\psi_J=(\psi_B,\delta)\)，其中 \(\delta\) 是 \(D\) 的环面标记。这里要求与给定中央扇相容。若先有 \(b_\psi\) 的一份提升，亦可扣掉提升的轴对角，因两种提升的比为中央余圈。局部有 Deligne 轴时，同样按导盖处理。

**引理 13.1。** 中央有限阶自扭保持 \(b_\psi\) 当且仅当保持 \(\psi\)。对所有提升同样成立。对一份给定交换差，可将实现 \(b_\psi\) 上共轭的元左乘 \(C(b_\psi)^\circ\) 中的元，使其同时实现完整 Arthur 参数的共轭。

**证明。** 选一处好点 Frobenius 的正幂 \(u\)，使其图像、所用有限余圈均为幺。实现自扭的 \(s\) 与 \(b_\psi(u)\) 交换。在忠实表示中，\(\lambda\) 的各权空间由 \(b_\psi(u)\) 的广义本征值按复绝对值分组恢复，因为 \(\phi(u)\) 的本征值模均为一，而 \(|u|\ne1\)。故 \(s\) 与 \(\lambda\) 交换，遂在 \(\phi\) 上实现同一自扭。

令 \(L=C_{\widehat H}(\phi)\)，为特征零约化群，\((e,h,f)\) 为该轴的三元组。\(e\) 在 \(\mathfrak l(2)\) 中的 \(C_L(h)^\circ\) 轨开，因为 \(\operatorname{ad}e:\mathfrak l(0)\to\mathfrak l(2)\) 由 \(\mathfrak{sl}_2\) 表示论满。\(s\) 正规化 \(L\) 且固定 \(h\)，故 \(se\) 在同一唯一开轨。左乘 \(C_L(h)^\circ\) 的元使其固定 \(e\)。再由 \(\operatorname{ad}e:\mathfrak l(-2)\to\mathfrak l(0)\) 单射，亦固定 \(f\)。修正元在 \(C(b_\psi)^\circ\) 内。若原元在导盖内，可在李代数中只用导盖内的相应中央化代数作相同论证。证毕。

由此 S007–008 中的 \(X_B,X_\beta,Y\) 均可直接用完整 \(\psi_B,\psi_J,\psi\) 计算。此引理没有从任一实际严格标记构造其 Arthur 轴。

## 二　导盖内的两个群

定义
\[
  \begin{aligned}
  P_{\psi_B}&=\{s\in K:
     c_s(\gamma)=s\psi_B(\gamma)s^{-1}\psi_B(\gamma)^{-1}\in E
                                  \quad\text{对一切 }\gamma\},\\
  C_B^+&=C_K(\psi_B),\qquad
  b(s)=[c_s]\in H^1(F,E)\hookrightarrow H^1(F,\widehat Q).
  \end{aligned}
\]
测试完整参数时另要求与轴交换，这也由连通轴向有限群的交换差平凡得出。\(c_s\) 是带图的一余圈，\(s\mapsto b(s)\) 为同态。最后的单射由 S012 §一。\(P_{\psi_B}/E\) 就是伴随对偶中投影参数的完整中央化群。确导盖中两个代表投到同一伴随元恰差 \(E\)，而 \(Z(\widehat B)\cap K=E\)。其 Lie 代数与 \(C_B^+\) 相同。椭圆性在此断言 \(P_{\psi_B}\) 有限，因在 \(\widehat H\) 中中央化群的导方向 Lie 代数与这里的相同。

有正合列
\[
       1\to E C_B^+\to P_{\psi_B}
                    \xrightarrow{b} X_B\to1.                    \tag{63}
\]
确 \(b(s)=1\) 在 \(H^1(F,E)\) 即为 \(c_s\) 是 \(E\) 中余边界，可乘 \(E\) 使其为一。反向任一自扭的实现者在 \(\widehat B\) 中可写 \(s z\)，\(s\in K,\ z\in\widehat Q\)。其交换差投到 \(\widehat Q\) 的类即 \(b(s)\)。故满射。

在 \(K\) 内定义
\[
         \mathcal S_{\rm st}^+=b^{-1}(X_\beta),\qquad
         \mathcal S_{\rm ord}^+=b^{-1}(Y).                       \tag{64}
\]
由 (39)，
\[
    1\to\mathcal S_{\rm st}^+
       \to\mathcal S_{\rm ord}^+
       \xrightarrow{\ s\mapsto\kappa_{b(s)}\ }
                    (\mathcal K_H)_{b_\psi}\to1 .                \tag{65}
\]

说明两群的内在解释。设 \(p:K\to\widehat H_{\rm ad}\) 为投影，\(\mathrm{ad}\) 表示 \(\widehat H\) 到该伴随群的投影。则
\[
 \begin{aligned}
      \mathcal S_{\rm st}^+
       &=p^{-1}\bigl(\mathrm{ad}(C_{\widehat H}(\psi))\bigr),\\
      \mathcal S_{\rm ord}^+
       &=\{s\in K:\ p(s)\in
            \mathrm{ad}(C_{\widehat H}(\psi|_{\Gamma_v},\iota_A))
                             \ \text{对所有 }v\}.
 \end{aligned}                                                   \tag{66}
\]
第二式中还要求 \(p(s)\) 中央化全域参数的伴随投影；若用所有地方的实际限制而非半单化，按稠密性亦可恢复该条件。局部使用完整局部 Arthur 头时，需按相容局部化选择分量的像，见下文。

证明第一式。给定 \(s\in P_{\psi_B}\)，其在 \(\widehat J\) 中对 \(\psi_J\) 的交换差在 (37) 中为 \((c_s,1)\)，投到 \(\widehat D\) 为一。投向 \(\widehat H\) 后可且仅可在 \(b(s)\) 沿 \(\widehat q_D\) 的像为零时用 \(\widehat T\) 中央元修正为严格交换。具体由 (29)，\(Z(\widehat J)=\widehat T\times\widehat Q\)；\(K\) 的元素在 \(\widehat J\) 中虽可同 \(\widehat B\) 的导群识别，但 \(E\) 在这个分解中可能同时有两个坐标。它投到 \(\widehat Q\) 的坐标为原 \(c_s\)，在 \(\widehat T\) 上的坐标记为 \(\tau_s\)。投 \(\widehat D\) 给
\[
              \widehat u_D\,\tau_s\ \widehat q_D\, c_s=1 .
\]
\(H^1(F,\widehat T)\to H^1(F,\widehat D)\) 单射由 \(\widehat T^\Gamma\widehat Q^\Gamma\) 的第二因子满到 \(\widehat D_0^\Gamma\) 得出。故 \([\tau_s]=1\) 当且仅当 \(\delta_{b(s)}=1\)，即 \(b(s)\in X_\beta\)。这里用 \(E\subset\widehat Q\) 时只指 \(\widehat B\) 及该坐标上的包含。第二式用完全一样的逐处判据及 (39)。

严格商 \(\mathcal S_{\rm st}^+/E=C_{\widehat H}(\psi)/Z(\widehat H)^\Gamma\)。普通商 \(\mathcal S_{\rm ord}^+/E\) 是允许在中心上有局部处处余边界的交换差的中央化群，正是 (65) 所需的扩张。两群在自由轨道时相同。

## 三　同时局部化

固定每个地方的嵌入。先对 \(\phi_B\) 的局部限制作 Weil–Deligne 化和 Frobenius 半单化，记所得为 \((r_v,N_v)\)。可同时对一切 \(s\in P_{\psi_B}\) 保持交换差 \(c_s|_{\Gamma_v}\)。确在足小惯性上全部这些有限余圈为一，故 \(s\) 固定幺幂惯性对数 \(N_v\)。去掉幺幂惯性后交换差未变。对 Frobenius，有限中心元在半直积中不必与它交换，但取幂使图和交换差均幺后，原元及扭后元的幺幂部分相同，因特征零中幺幂元的给定次根唯一。故取半单部分仍保留交换差。相容的 Arthur 轴也未变。

Deligne 三元组可选为被所有 \(s\) 和 Arthur 轴固定，并为 Weil 部按标准权搬运。详言之，\(\operatorname{Ad}r_v(W_v)\)、\(\operatorname{Ad}P_{\psi_B}\) 及 Arthur 轴生成的代数群 \(L_v\) 约化。第一项经有限惯性和半单 Frobenius，第二项有限，三者彼此交换。若 \(N_v\ne0\)，它的直线给 \(L_v\) 的代数字 \(\omega\)。对所有 \((N_v,h,f)\) 的三元组用作用
\[
             (h,f)\longmapsto
                    (l h,\ \omega(l)\,l f).
\]
这保持三元组方程。由 Jacobson–Morozov 共轭性，该空间是 \(C_K(N_v)\) 的幺根性根基的主齐性空间。可用三元组的权分解直接验证，中央化代数的正权部分为该根基的 Lie 代数，零权部分中央化整三元组，正权指数作用能逐权消去另一 \(h\) 的差且无稳定子。这个幺群受 \(L_v\) 作用，代数一次上同调为零，因为其特征中心列的各向量商上约化群在特征零线性约化。故有不动三元组。若 \(N_v=0\) 取平凡轴。由此得到完整局部参数 \(\psi_v\)，及同一组地方映射
\[
       \mathcal S_{\rm ord}^+\longrightarrow
       \mathcal S_v^+
          :=p^{-1}\bigl(\mathrm{ad}(C_{\widehat H}(\psi_v))\bigr)
         \longrightarrow \pi_0(\mathcal S_v^+).                   \tag{67}
\]
只需要此箭头，未要求局部化后无新分量。选择不同的同时不动三元组时，上述幺群中的唯一搬运者也被 \(L_v\) 固定，因而给出相同的比较。

## 四　相干实际内型

写 \(S^*\) 为准裂单连群，\(C=Z(S^*)\)。给定实际全域内型的伴随扭类 \(\zeta\in H^1(F,S^*_{\rm ad})\)。可对所有同导盖群选同一份相干的 \([C\to S^*]\) 刚性资料。说明允许任意图和 \(p\mid |C|\) 的依据。

首先，\(A_{S^*_{\rm ad}}=0\)。按 S004 只须说明 \(H^1(F,E)\) 的局全核零。对各槽用 Shapiro，再逐绝对简单根系作。由 Chebotarev，类先由图群膨胀，且在各循环子群为零。图循环的情形立即成立；试旋 \(S_3\) 时 \(H^1(S_3,\mathbf F_2^2)=0\)，见 S012。故给定各处伴随类即可唯一确定全域伴随类。

按 [Dillery，局部定理 5.10、命题 5.12、推论 7.11](https://arxiv.org/pdf/2008.04472#page=72)，
\[
    H^1(\mathcal E_v,C\to S^*)=E^\vee ,
\]
到 \(H^1(F_v,S^*_{\rm ad})\) 的投影是限制到 \(E^{\Gamma_v}\)。这里 \(E^\vee=\operatorname{Hom}(E,k^\times)\)，使用统一几何互反的配对方向。由 [Borovoi–Kaletha 的全域基本群公式](https://arxiv.org/pdf/2303.04120#page=81) 以及局部化，给定 \(\zeta_v\) 的这些字在 \(E^\Gamma\) 上乘积为一。确在 \(\pi_1(S^*_{\rm ad})\) 的有限拆域描述中，全域类的地方像之和在余不变量中为零，正对偶于此式。

各处先任取扩张 \(h_v\in E^\vee\)，几乎处处取一。可使
\[
                      \prod_v h_v=1\quad\text{在整个 }E.          \tag{68}
\]
确允许的逐处修正是 \(\operatorname{Ann}(E^{\Gamma_v})\)，这些子群生成 \(\operatorname{Ann}(E^\Gamma)\) 时需注意分解群代表的选择。可选一组上方点使所有出现的循环子群均被取到，因每个图群元可在新好点取为所选上方 Frobenius。于是交正为 \(E^\Gamma\)。采用全域刚性理论的所选上方点时亦使用此共同性质。有限群对偶便给所需修正。只需有限多个新位置。

[Dillery，全域推论 4.12–4.13](https://arxiv.org/pdf/2110.10820#page=41) 给出该族是同一个全域刚性类的局部化。在 \([C\to S^*]\) 上，所用 \(Y^{+,\rm tor}\) 即 \(\pi_1(S^*_{\rm ad})=E^\vee\)，因为单连群的基本群零、商群的基本群有限，取范数核的极限为全体。故该文的和为零恰是 (68)。全域刚性类的伴随投影等于所给 \(\zeta\)，由首段的单射。若最初已给定相干的导盖刚性类，直接使用其局部化，(68) 自动成立。随后对 \(H,B,B_\nu\) 及一切共同导群的中间群推前这一份资料。

解释为何可在 (67) 使用 \(K\) 而无另一份环面表示。按 \(H/C=S_{\rm ad}\times T\)，有 \(\widehat{H/C}=K\times\widehat T\)。局部刚性精细群为中央化群在此乘积中的逆像。投到 \(K\) 的像正是 \(\mathcal S_v^+\)，核是 \(\widehat T^{\Gamma_v}\)。按上述局部对偶的函子性，所给内荷是沿第一投影由 \(h_v\) 得到，特别在整个核上为一。故有限分量上的指定荷表示下降到 \(\pi_0(\mathcal S_v^+)\)。在 \(E\) 上它以 \(h_v\) 作用，采用对偶迹时统一取逆。在全域张积上由 (68) 无论哪一种方向都平凡。因此对任一由全域乘积形成的权 \(a(s)\)，若其余因子只依赖 \(s\) 的伴随像，则
\[
   \frac1{|E C_B^+|}\sum_{s\in b^{-1}(\nu)} a(s)
       =\frac1{|C_B^+|}\sum_{s\in s_0 C_B^+} a(s),
           \qquad b(s_0)=\nu.                                   \tag{69}
\]
两式皆是同一商上平均，没有因非平凡图而另乘 \(|E^\Gamma|\)。这里要用同一导盖刚性资料；改变任一处的荷而不保持相干性不能推出 (69)。

**范围。** 本条确定了严格全丛及普通单页公式所应比较的精细群、局部化及中央荷。没有将普通局部谱与这些精细群上的真实增强等同。后续的局部分支相容必须另证或列为假设。
