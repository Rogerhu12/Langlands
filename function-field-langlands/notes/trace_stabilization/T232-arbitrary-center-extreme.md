# T232　任意中心全极端加权式及严格等号的最后一步

承 T228–231。令 $G$ 分裂，中心任意，$J$ 任一内型。用 T230 的主动集 $V$，外取指定球件。固定一份算术椭圆球弱类、中心扇和格，及主动处半单头 $r_v$。写 $K=\widehat G_{\rm der,sc}$，$Z=Z(K)$，$\kappa:K\to\widehat G$。记
\[
 \mathcal A_\sigma=\kappa^{-1}C_{\widehat G}(\sigma),\qquad
 A_v=\pi_0\kappa^{-1}C_{\widehat G}(r_v),\qquad
 j_v:\mathcal A_\sigma\to A_v.
\]
$\mathcal A_\sigma$ 有限。区域 $\mathscr E_r$ 表所有相合严格来源。$\ell_{\pi_v}$ 用 T231 真实整限制作定义。则
\[
 \boxed{\displaystyle
   \sum_{\boldsymbol\pi}\left(\prod_{v\in V}\ell_{\pi_v}\right)
                         m_{J,\mathscr E}(\pi^V\boxtimes\boldsymbol\pi)
     =\sum_{\sigma\in\mathscr E_r}\ \sum_{\boldsymbol\alpha}
        \left(\prod_{v\in V}\dim\alpha_v\right)
        \dim\left(\bigotimes_{v\in V}j_v^*\alpha_v
                                      \right)^{\mathcal A_\sigma}}
                                                               \tag{232.1}
\]
其中 $\alpha_v\in\operatorname{Irr}(A_v,h_v)$。左侧权非零的表有限。右侧在给定半单头上的中心字由该头的上升在 $C(k)$ 上限制给出，局部与全域均如此。确任两升只差商环面字，在 $C$ 上平凡，由 FS 的连通中心字相容及同导限制可知实际限制的所有成员也有该字。可按 T230 §3 先仅固定 $D$ 字，最后保留所求中央扇。


## 1　普通上端

对 $\sigma$ 取 T193 的任一全域升 $\beta$，记
\[
  S_\beta=C_K(\beta),\quad N_v=\pi_0C_K(r_v^+),\quad
  Y_\sigma=\mathcal A_\sigma/S_\beta,\quad Y_v=A_v/N_v .
\]
这里 $r_v^+$ 取 $\beta$ 局部化的半单头，按下头同时对齐。$Y_\sigma$ 即 T193 计算的全域交换字群，按 $P$ 的类域论嵌入 $R^\vee$。局部 $Y_v$ 也按交换字计算，交换差在局部半单化时不变。确它取值于有限中心，限制到局部 Weil 像的约化商后仍是同一字；也可逐生成元先保留有限惯性部分和 Frobenius 半单部分，交换到中央的共轭关系在乘法 Jordan 分解上仍成立。惯性幺部被逐点中央化。

取 $V$ 各处下群紧测试，普通迹正是 $\ell_{\pi_v}$，在所有要比较的其它成员上为零。只需同时比较有限张表，即下群的算术椭圆弱类各局部头的有限普通纤维、上群所有 T193 的提升普通纤维的整限制和 $b_r$ 的共轭。该有限性用 R199 §1 的实际有限纤维输入，内型在未歧扩张后分裂，故适用。选测试用通常普通迹独立性，无支撑要求。$V$ 外取球单位，外加共同球选择。T230 (230.1) 的右侧由共轭保权恰为 (232.1) 左侧的 $|R|$ 倍。

同式左侧 $V$ 内额外中央平均只保留 T193 的上升条件。每个上件读到的系数由 (231.2) 是 $|Y_v|\ell^+_{\Sigma_v}$，若投下的头不合则为零。


上端各完整球弱类和本次筛的相容性同 T205 §2。对这些类逐个应用 (228.1)，即按每一命中严格来源的有限群加权和给总数。这里先完成上端的**普通全弱类**求和，才可重排为对 $\sigma$ 及其提升求和。由 T193，每份 $\sigma$ 有 $|R|/|Y_\sigma|$ 个提升。所有提升在各处的分量群、荷及标记映射相同，因为差为商环面字。故除去 $|R|$ 后，每份 $\sigma$ 对应
\[
        \frac{\prod_{v\in V}|Y_v|}{|Y_\sigma|}
             P(S_\beta;(N_v),h) ,                               \tag{232.2}
\]
$P$ 表 (232.1) 右侧单一严格群及相应地方群的有限群和。$V$ 外两层只测球线，对未歧普通上件给一，见 T194 §3。

## 2　有限群的同一比值

用 $Z_v$ 记 $Z$ 在 $N_v$ 或 $A_v$ 中的像，二者相同。若某 $h_v$ 不经该像，则上下表同为空。否则置
\[
         B_0=\{s\in\mathcal A_\sigma:
                      j_v(s)\in Z_v\ \text{对所有 }v\in V\}.
\]
则 $B_0\subset S_\beta$。确 $s$ 的全域交换字在 $V$ 处全部为一，而 $\prod_{v\in V}P(F_v)\to R$ 满。故这个字在 $R$ 上平凡。这正是 T230 要求主动处含一组除子类生成元的原因。

在下层及上层分别用中心片的正则表取迹，得
\[
\begin{aligned}
 P(\mathcal A_\sigma;(A_v),h)
     &=\frac{\prod_v |A_v/Z_v|}{|\mathcal A_\sigma|}
             \sum_{s\in B_0}\prod_v h_v(j_v(s)),\\
 P(S_\beta;(N_v),h)
     &=\frac{\prod_v |N_v/Z_v|}{|S_\beta|}
             \sum_{s\in B_0}\prod_v h_v(j_v(s)).
\end{aligned}
\]
故 (232.2) 恰为第一行，无论最后的字和是否为零。得 (232.1)。

## 3　逐严格

若已在下层实现 T229 的 (A)、(B)，其 (A) 中的权改为 (231.1)，则 (229.3) 与 (232.1) 逐项消去正差，得
\[
 m_{{\rm disc},J,\sigma}(\otimes_v'D_v(\alpha_v))
   =\dim\left(\bigotimes_v j_v^*\alpha_v\right)^{\mathcal A_\sigma}
   =\frac1{|\mathcal A_\sigma/Z|}
          \sum_{\bar s\in\mathcal A_\sigma/Z}
                  \prod_v\operatorname{tr}\alpha_v(j_v(s)).        \tag{232.3}
\]
最后等号用 $\prod_v h_v=1$。$V$ 外若另给有限多个非幺名，先将这些地方一起加入 $V$，余处取分裂球名。下层的分裂幺名为指定泛件，需保证 (B) 的分裂源约定与此相同。如只有下界版 (B)，即 (229.3) 本身，同样足够。(A) 可由 (231.4) 取得。式 (232.1) 不需上述额外输入。它省掉 cc9b R3325 所用的严格自扭搬运，未省略验证 (B) 在下群成立所需的几何比较。

