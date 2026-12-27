# P077　可变主单位层的普通补全和分支公式

用原 T193–194 的分裂节点记号。\(H\) 是一直接低群，\(D\) 为共同分裂中心环面，\(H/D\) 半单。将中心群概形写成
\[
        Z(H)=D\times C_0,\quad C_0\hookrightarrow A_0,\quad
        B=(H\times A_0)/C_0,\quad P=B/H=A_0/C_0,\quad q_0:B\to P ,
\]
其中 \(C_0\) 是有限分裂乘法型群，\(A_0\) 为分裂环面，商取反对角。分解由 \(X^*(Z(H))\to X^*(D)\) 向自由格的满射得到，允许 \(C_0\) 非光滑。\(D\) 是中心中极大环面，不将其与可能非约化的中心单位分支混淆。\(Z(B)=D\times A_0\)，\(K=\widehat{H/D}\)，\(\widehat B_{\rm der}\) 为 \(K\) 的单连盖。

取全局函数域 \(F\)，非空有限处集 \(S\)，\(A_0\) 上在次数空间单射且满秩的格 \(\Xi_0\)。固定 \(D\) 上有限阶字 \(\chi\) 和相容格。局部环面和根坐标均取分裂整模型，\(q_0:T_B\to P\) 取整环面截面 \(s\)。对 \(j=(j_v\ge1)_{v\in S}\) 令
\[
 \begin{split}
 V_j&=\prod_{v\in S}P(\mathcal O_v)_{j_v}\prod_{v\notin S}P(\mathcal O_v),\\
 R_j&=P(\mathbb A)/(P(F)q_0(\Xi_0)V_j).
 \end{split}
\]
各 \(R_j\) 有限，分母三个因子为内部直积。确第三个在 \(S\) 内要求主单位，故与处处整的有理单位交平凡，余者用次数。注意 \(s(V_j)\) 不要求中央。

## 1　真实尖点迹恒等式

令 \(f\) 为 \(S\) 外球、在 \(S\) 内双边 \(K_{H,j_v}\) 不变且对 \(s(V_j)\) 共轭不变的测试，可按 \(\chi\) 周期化。包括 P074 的正则管及固定层的大平移，只需先将 \(j_v\) 取足大。确正则管支在整紧群内，对 \(s(P_{j_v})\) 的交换子全入 \(K_{H,j_v}\)。大平移的环面点与 \(s\) 交换，同余核也保持，故所需层与平移长度无关。取
\[
                             F_f=f*e_{s(V_j)}
\]
为 \(B(\mathbb A)\) 上有局部常值密度的测试，\(f\) 在此先看作 \(H(\mathbb A)\) 上的测度。

可取有限多处 \(U\) 在 \(S\) 外，使
\(\prod_{u\in U}P(F_u)\to R_j\)
满，且同时完成 [N024](N024-adjoint-elimination.md) 的伴随检测。前者逐个非零 \(R_j\) 字取好处即可。令 \(f^{\rm av}\) 为在 \(U\) 的伴随平均。在两群的指定尖点空间上，补全端再固定 \(\Xi_0\) 平凡，有
\[
             \operatorname{tr}_{H,\chi}(f^{\rm av})
                   = |R_j|^{-1}\operatorname{tr}_{B,\chi,\Xi_0}(F_f).
                                                                    \tag{77.1}
\]
证明如下。给 \(r\in R_j\) 选 \(U\) 支撑的代表 \(p_r\)，记 \(b_r=s(p_r)\)。每个 \(b\in B(\mathbb A)\) 唯一写成
\[
               b=s(t)\xi\,h b_r s(v),\quad
        t\in P(F),\quad \xi\in\Xi_0,\quad h\in H(\mathbb A),\quad v\in V_j.
\]
下端取 \(K_H\) 为 \(S\) 内指定同余层，外面取标准整点的乘积。上端取 \(K_Hs(V_j)\)，它是紧开群。以上分解使上端尖点不变空间经 \(\Phi\mapsto(h\mapsto\Phi(h b_r))_r\) 等于下端 \(b_r K_H b_r^{-1}\) 不变空间的直和。确 \(s(V_j)\) 正规化 \(K_H\)，各 \(s(\cdot)\) 相互交换，左有理群为 \(H(F)s(P(F))\)，且两群常数项取同一幺根。给定下端函数，用分解逐点延拓即得逆映射。

在每支，\(F_f\) 按 \(\operatorname{Ad}(b_r)f\) 作用。改代表时有理搬运不改迹，\(\Xi_0\) 中央，\(s(V_j)\) 的共轭保持 \(f\)。于是该迹只看 \(R_j\)。同时它经 \(\prod_{u\in U}P(F_u)\) 的另一个有限商，即伴随元模内部搬运及伴随整点，因球测试由伴随整点保持。两商皆满，后者用 \(B(F_u)\to H_{\rm ad}(F_u)\) 满及 \(B(F_u)=H(F_u)s(P(F_u))\)，有限性用 N024。对两核交的商作平均，两边投影均匀，即得 (77.1)。未用 \(H(F_u)Z(B)(F_u)\) 开。

在 \(S\) 外，\(K_B=K_Hs(P(\mathcal O_v))\)，故 \(F_f\) 是球函数，其 Satake 值为 \(f\) 的值沿 \(\widehat B\to\widehat H\) 拉回。分裂整主系限制到 \(H\) 为相应整主系，旗、模字和球线相同，故所有参数上成立。这样可在原 R179 的球筛内同时加入各个补全层。

## 2　数学提升按 \(R_j^\vee\) 计数

给定一份在 \(S\) 外未歧、中心投影为 \(\chi\) 的算术椭圆标签 \(\gamma:\Gamma_F\to\widehat H\)。取其一份提升 \(\beta_0\) 到 \(\widehat B\)，在 \(S\) 外未歧，\(A_0\) 分量有限阶且在 \(\Xi_0\) 上平凡。存在性如下。到
\[
        \widehat H\times_{\widehat D}\widehat{D\times A_0}
\]
的映射为有限中央等源，取 \((\gamma,\chi,1)\) 的连续集合提升。其二余圈在 \(\widehat P\) 的有限核内，按 [N001](N001-wild-lifting.md) 的扭点提升消去。所得提升的额外分歧可按 [N050 §二](N050-adjoint-averaged-vacuum.md) 以一次全域有限阶商字消去，同时在次数格调正。具体在 \(S\) 外规定全部额外整单位字的逆，\(S\) 内只在充分深主单位上取一，在 \(q_0\Xi_0\) 规定次数修正，利用本篇开头的内部直积及有限指数作延拓。这不要求在 \(S\) 内让 \(A_0\) 的全部主单位平凡。

记 \(S_\gamma=C_K(\gamma)\)，\(\mathcal S_\gamma=S_\gamma/Z(K)\)，令
\(L_\gamma=\operatorname{im}(\mathcal S_{\beta_0}\to\mathcal S_\gamma)\)。
在 \(x\in S_\gamma\) 的任一导单连提升上取
\[
          \delta_x(\tau)=\widetilde x\beta_0(\tau)
                                \widetilde x^{-1}\beta_0(\tau)^{-1}
                                    \in\widehat P .
\]
这些恰为 \(\beta_0\) 的全部自扭，且为有限阶，盖核有限。按原 T193 §三，
\[
 \begin{split}
          Y_\gamma&=\mathcal S_\gamma/L_\gamma
                          \simeq\{\delta_x:x\in S_\gamma\},\\
          xZ(K)\in L_\gamma
             &\Longleftrightarrow
                   \gamma(\Gamma_F)\subset C_K(x)^\circ Z(\widehat H)^\circ .
                                                                  \tag{77.2}
 \end{split}
\]
理由是任一实现自扭的共轭者可乘中心进入导群，真正交换者在单连盖中给连通中央化群，其在 \(K\) 中像恰为 \(C_K(x)^\circ\)。所用论证均在特征零对偶端。自扭在 \(S\) 外未歧且在 \(q_0\Xi_0\) 平凡，故 \(j\) 足大时都在 \(R_j^\vee\)。于是
\[
     \#\{[\beta_0\,\xi]:\xi\in R_j^\vee\}
                   =|R_j|\,|L_\gamma|/|\mathcal S_\gamma|.        \tag{77.3}
\]
未声称所有可能提升被这份有限表穷尽，下一条检验其余提升在 (77.1) 的读数恰为零。
