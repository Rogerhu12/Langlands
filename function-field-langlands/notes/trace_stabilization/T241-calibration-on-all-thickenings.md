# T241　泛交织在所有开紧不变量上的配准及有界完整权

本条结合 T239 和 R221 对泛母的结论，给 T229 (A)。全程只在分裂模板使用正规交织，不在内型上预设归一自交织的乘子。记号同 T239，先取 $x=0$。所取 $\mathfrak c=\operatorname{Lie}C$，$T\subset C^\circ$ 极大环面，$M$ 为极小母。在 $G$ 取分裂指定泛件 $\pi_0$，$I=i_P^G g$。以下 Hom 不注明时为导出零次 Hom，基本开层延零省略。

## 1　有限厚化上逐紧层解矩阵

按 R221 §§1–2，在 $I$ 上有
\[
       \operatorname{End}_{G(k)} I=L[R],\qquad
       e=|R|^{-1}\sum_{r\in R}J_r,\qquad eI=\pi_0
\]
其中 $L=\overline{\mathbf Q}_\ell$，$R$ 用保持 $C^\circ$ 给定正室的 Weyl 代表，$J_r$ 在幺点保 Whittaker 泛函。$J_r$ 各自延为母未歧扭在该点的一份可逆 $r$ 半线性正规交织。确 R221 的最短路只过 $\mu$ 有限非零的秩一壁，逐壁积分有理矩阵在原点正则且可逆，乘常数校准**该点**的泛函即可。不要求这些延拓在整个形式邻域已按群乘法归一。写 $r$ 对函数的作用为 $f(\eta)\mapsto f(r^{-1}\eta)$，$J_{r,d}$ 表在 $\Lambda_d$ 上的半线性延拓。


先设 $\alpha$ 经 $R$ 因子化。按 T239 (239.3)，有相容的
\[
                  F_\alpha I_d=I_d\otimes\alpha.
\]
T239 §2 的开列 $u^\sharp$ 在上述坐标下就是 $v\mapsto v\otimes u(\log\eta)$，见 (239.2)。对每一 $C$ 等变多项式 $u:\mathfrak c\to\alpha$，
\[
      F_\alpha(J_{r,d})\circ u^\sharp
                               =u^\sharp\circ J_{r,d}.             \tag{241.1}
\]
这是同一张量收缩在光滑源上的自然性。半线性时先搬运系数作用。各粗谱函数在两种搬运下相同，因 $r$ 用中央化母头的对偶元给出，故可用同一有限精度的正则矩阵。注意 (241.1) 只在**已经回到 FS 的有理对象**后应用，毋须为 $J_{r,d}$ 在全群所有紧开同时清分母。

在一般 $t\in\mathfrak t=\operatorname{Lie}T$，$\operatorname{Stab}_C(t)=C_C(T)$，半单轨闭。任意 $a\in\alpha$ 给轨上的正则等变函数 $ct\mapsto \alpha(c)a$，因 $\alpha$ 在 $C_C(T)$ 上平凡。由约化群取不变量正合性可延为上述 $u$。取 $\dim\alpha$ 个这样的 $u_j$，其列矩阵 $U(t)$ 行列式非零，故 $U(\log\eta)$ 在 $\Lambda$ 的分式域可逆。


固定任一紧开，$I_d$ 的不变量是同一自由紧模型取模，故 (241.1) 可在有限矩阵上对 $d$ 取逆极限。右边对所有 $u_j$ 与使用 $J_r\otimes\alpha(r)$ 的左边相同，因为
\[
                \alpha(r)u_j(r^{-1}\log\eta)=u_j(\log\eta).
\]
两份半线性矩阵在分式域相等，从而在 $\Lambda$ 上相等，专化即给
\[
                         F_\alpha J_r=J_r\otimes\alpha(r).         \tag{241.2}
\]
这是每个紧开上的等式，故为普通光滑模的等式。不曾假定形式族的所有自同态在幺点仍为标量。

## 2　从泛件取出一个简单对象

对零荷的 $\gamma\in\operatorname{Rep} A$，即 $\gamma$ 在 $Z$ 上平凡，分解为 $\gamma^{B^+}$ 和余部。余部的每个母组成均非泛，故其 (239.3) 右侧与 $I$ 的所有 Bernstein 中心点不同。因为若相同，超尖支撑经有理 Weyl 搬运后相同，分裂母泛件仍泛，矛盾。这里物理母中心连通，Whittaker 资料只有一个有理轨。于是
\[
       \operatorname{Hom}(I,F_\gamma I)
                          =L[R]\otimes\gamma^{B^+}.
\]
右预合成 $e$，得 $Le\otimes\gamma^{B^+}$。再左乘 $F_\gamma e$，按 (241.2) 得 $\gamma^A$。故 $\operatorname{Hom}(\pi_0,F_\gamma\pi_0)=\gamma^A$。对同一基本权的两表取张量伴随，得
\[
   \operatorname{Hom}(F_{\widetilde\alpha}\pi_0,
                      F_{\widetilde{\alpha'}}\pi_0)
                         \simeq\operatorname{Hom}_A(\alpha,\alpha').
                                                               \tag{241.3}
\]


张量伴随使用的是 T239 §2 同一完备框给出的创生、收缩和幺等，关系式逐项保持。粗谱中心在 $\pi_0$ 上精确按给定点作用，对任一 Hecke 直和项仍如此，由 FS 的谱作用和开矩阵合成。

给定不可约 $\alpha$，$F_{\widetilde\alpha}\pi_0$ 是 (239.3) 中有限份幺正归诱移位的直和项，且 (241.3) 给一维自同态。因此它是一份移位普通不可约。此处也可直接用有限长组成在导出范畴中仍不可分解，End 为域，有限份这种对象的直和按 Krull–Schmidt 分解。

另外同一普通不可约在 (239.3) 的所有出现处**移位相同**。若两份母超尖诱导共用一项，则两超尖支撑经 $G_b(k)$ 中实际正规化元搬运后相同。该搬运由分裂 Weyl 元在母丛叠的作用实现。具体取代表 $m\in M(\breve k)$，以它代表 $b$。实际正规化元为 $y\dot w$，$y\in M(\breve k)$，$\dot w$ 是分裂有理代表，$y$ 给 $\operatorname{Ad}(\dot w)m$ 到 $m$ 的丛同构，故在基本层群上二者复合就是指定实际搬运。分裂母上该自同构保泛件及其泛资料的有理轨，对偶母头经内共轭后相同。Hecke 核、谱作用和普通上同调次数对群同构自然；将有给定中央权的母投影搬运后，在椭圆真纤维上仍是一个不可约母投影。故相应 $n_\beta$ 一致，且两名互相对应。


所以不同 $\alpha$ 的普通名不同，否则同移位的同一对象违背 (241.3)。记
\[
                  F_{\widetilde\alpha}\pi_0
                            =\Pi_{b,\alpha}[d_\alpha],\qquad
                         d_\alpha\in2\mathbf Z .
\]

## 3　真实整数权

在 $\gamma$ 取 $R$ 的不可约表时，(241.2) 和 $I$ 的群代数分解给
\[
           I=\bigoplus_{\gamma\in\operatorname{Irr}R}
                              (\dim\gamma) F_\gamma\pi_0
\]
各项均无移位，因 $(I\otimes\gamma)^R$ 恰给相应对偶等型的重数空间。令 $\mathcal R_h$ 为 $A$ 的正则表中中心字 $h$ 的部分，$\mathcal R_{M,h}$ 为 $B^+$ 的同类部分。两个群的 $Z$ 像相同，故
\[
       \mathcal R_h|_{B^+}=|R|\mathcal R_{M,h},\qquad
       \mathcal R_h\otimes\gamma=(\dim\gamma)\mathcal R_h .
\]
对 $I$ 作用 $F_{\widetilde{\mathcal R_h}}$，按 (239.3) 和上一分解各算一次，消去 $|R|$，得
\[
   \bigoplus_{\beta}(\dim\beta)\,i_{P_b}^{G_b}\tau_\beta[n_\beta]
        \simeq
   \bigoplus_{\alpha}(\dim\alpha)\,\Pi_{b,\alpha}[d_\alpha].
                                                               \tag{241.4}
\]
故取普通同调再忘次数，给出 $\alpha$ 到 T227 (227.2) 正权实际表的双射，且 $\ell_{\Pi_{b,\alpha}}=\dim\alpha$。这证明 T229 (A) 的等号版本。没有为权零的额外实际成员预设分类，分裂群则由 T220 没有这类额外成员。
