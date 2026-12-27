# T243　直接在反标准源上做精细自扭下降

本条验证 T231 (231.4)，因而 T232 的 (A)，并给 T236 的实点商字作用。方法与 cc9b R3179–80 同源，在实点只用 T242 (242.1) 及极端 Jacquet 的全忠实性，不需事先比较实点自扭与母上逐个归一化。对本条目的允许 T242 的一切偶位移。

## 1　实际有限表上的等价

沿 T231，写 $G\subset B$，$q:B\to Q=B/G$，$U=J^+(k)$，$P=J(k)$，$D=\widehat B$，$K=D_{\rm der}$，$Z=Z(K)$。上头 $r^+=\lambda^+\nu^x$，$C=C_D(r^+)$，并记
\[
 E=\{a\in K:[a,r^+]\subset\widehat Q\},\qquad
 A=\pi_0 E,\quad N=\pi_0 C_K(r^+),\quad
 Y=A/N,\quad \chi_a=[a,r^+] .
\]
$Y$ 为有限商字群，在 $qZ(B)(k)$ 平凡，$E$ 全在实部母内。基本上荷 $b$ 在 $Z$ 上限制为 $h$。对 $V\in\operatorname{Rep}(N,h)$，按 $\omega_b$ 延成 $\widetilde V$。在分裂上群取 T242 的反标准源 $I_0^-$，定义
\[
       L(V)=\bigoplus_i H^i\big(i_b^* F_{\widetilde V}i_{1!}I_0^-\big),
       \qquad M(V)=r_{\mathrm{extr}} L(V),
\]
$r_{\mathrm{extr}}$ 指 T242 §3 含反扭的极端 Jacquet。按 T241–242，$M$ 是从 $\operatorname{Rep}(N,h)$ 到上端有界**正权母表**生成的有限半单加法范畴的等价，且 $L$ 是 $M$ 的反标准归诱。


此处全忠实性只在普通模使用。环境表的每个同调次数本身属于反标准归诱的加法范畴，因 T242 (242.1) 对直和按分次成立。

## 2　同一商框

在商环面的每个次数，取从单位丛出发在所给几何腿作相应次数的修改所得的丛，按各坐标取框再张量，使相加对应张积。取实际基本上丛投到该次数的框。于是与 T239 §4 同，对 $q$ 拉回的字线可作传送，在各个 Weil 元上按中央字平移。具体写 $t_\chi \gamma=\chi\gamma$，对任一环境矩阵 $p$ 取 $p'(\chi\gamma)=p(\gamma)$。按投影公式有几何比较
\[
        \mathcal T_\chi F_p i_{1!}I_0^-
              \ \longrightarrow\
        F_{p'} i_{1!}\mathcal T_\chi I_0^-,\qquad
          \mathcal T_\chi=\otimes(\chi\circ q).
                                                               \tag{243.1}
\]
这是同构。原则上只需在几何腿上比较，辅助腿的各 Weil 操作已在 $p'$ 改值。不同相对位置在 $Q$ 的修改按总中央权决定，故张量态射、合腿及框组合均相容。字线在 $\mathcal T_\chi$ 里用 $q$ 的两份实际同态。有限阶字允许逐模操作，按 T237 在实点的这些对象中取像。

对 $a\in E$，$t_{\chi_a}r^+=a r^+a^{-1}$。分裂母泛件有唯一保 Whittaker 泛函的对应自扭同构，由 R221 的指定泛件唯一性。按 T236 §1 把它归诱为 $I_0^-$ 的自扭同构。将 (243.1) 的参数框由 $a$ 对齐并施此同构，再取上述普通同调和极端 Jacquet，得


\[
   \theta_a(V):\mathcal T_{\chi_a}M(V)\xrightarrow{\sim}M(V^a),
       \quad V^a(n)=V(ana^{-1}),\quad
   \theta_{ac}(V)=\theta_c(V^a)\mathcal T_{\chi_c}\theta_a(V),
       \quad \theta_n(V)=M(V(n))\quad(n\in N).
                                                               \tag{243.2}
\]
第二式中 $\theta_c$ 的源已按字的交换性合并。验证时 $t_{\chi_a,*}\widetilde V$ 在 $a r^+a^{-1}$ 的纤维是原 $V$，由 $a$ 从 $r^+$ 搬到此框，恰把作用写为 $V^a$。先 $a$ 再 $c$，搬运元为 $ac$，因中央平移不改共轭箭头。框及泛函归一都按乘法。若 $a$ 是中央化元，此搬运即自身的作用；在 $C_K^\circ$ 内该作用平凡，故全式下降到 $A$。这些等式对完整矩阵仍成立，因为 T235、T242 §1 所用横截使联合对齐只作相应共轭，横截上的矩阵本为常值。极端 Jacquet 全忠实，故 (243.2) 同时在 $L(V)$ 上按归诱给出。

对 $\alpha\in\operatorname{Rep}(A,h)$，设 $V=\alpha|_N$，
\[
       D_a=M(\alpha(a^{-1}))\theta_a(V).
\]
则 $D_n=1$，$D_cD_a=D_{ac}$，且
$D_a\Pi(u)=\chi_a(qu)^{-1}\Pi(u)D_a$，此处 $u$ 在实际上母群 $U_L$。即得真实的 $Y$ 作用。如果在 T235 中取同时投到 $\alpha$ 的 $E$ 等变幂等，则 (243.1) 后 $p'=p$，再搬运的 $\alpha(a)$ 正好被上式抵消，所以在环境表上就是 T236 (236.2) 的算子。


## 3　有限群论

由 (243.2)，$\alpha$ 的资料等价于一份上母正权表 $W=M(V)$ 及满足前段关系的 $D$。确从 $D_a\theta_a^{-1}$ 用全忠实性取回 $V^a\to V$，逆矩阵给 $\alpha(a)$；两条关系恰给群律及在 $N$ 上原有的作用。

设 $P_L$ 为下实际母。$U_L/P_L Z(B)(k)$ 仍是 $Q(k)/q Z(B)(k)$，由 T230–231 的母上满射。所有上母名有相同 $Z(B)$ 字。对任两份上正权表
\[
  \operatorname{Hom}_{P_L}(W_1,W_2)
       =\bigoplus_{\chi\in Y}
                  \operatorname{Hom}_{U_L}(\mathcal T_\chi W_1,W_2).
                                                               \tag{243.3}
\]
确按有限商分字，额外字改变上母半单头不能出现。由 $Y$ 定义和 T223，该改变判据在实部母与高群相同。

取 $D$ 不变片是全忠实函子。对 $W_1^D\to W_2^D$ 的 $P_L$ 箭头，把它在其它本征片延为零，并按 (243.3) 分为 $f_\chi$。按 $fD_a=f=D_a f$，在每个字上有 $f_{\chi_a}=f_1D_a=D_a f_1$，故 $|Y|f_1$ 同时交织 $D,U_L$，其在不变片就是指定箭头。反向唯一性由 $U_L$ 满到 $Y^\vee$，故能把不变片搬到所有本征片。有限半单限制由 T231，故
\[
                         \tau_\alpha=M(\alpha|_N)^D
\]
在 $\alpha$ 不可约时是一个普通不可约，且各名不同。


对上端单件 $\tau_\rho=M(\rho)$，从 $M(\alpha|_N)$ 到 $\bigoplus_{\chi\in Y}\mathcal T_\chi\tau_\rho$ 取同时交织，目标 $D$ 为字坐标平移。该 Hom 由到幺字坐标的 $U_L$ 箭头自然给出，目标不变片为 $\tau_\rho|_{P_L}$。于是
\[
           [\tau_\rho|_{P_L}:\tau_\alpha]
                            =[\alpha|_N:\rho].                    \tag{243.4}
\]
得 T231 (231.4) 等号，正权下表已穷尽且权为 $\dim\alpha$。分裂层上母幺名的不变片为下母的指定泛件，确输入自扭保泛函，其它本征片上该泛函为零。上母唯一泛件限制只有此一维泛坐标，故与 T229 源一致。

在高端按 T242 §3 将 $D$ 再归诱，其不变片为
\[
                  X_\alpha=i_{\bar Q_P}^P(\tau_\alpha\nu^x).
                                                               \tag{243.5}
\]
因为 $U=Q_U P$，旗商相同，在 $P$ 取函数值时移动商字的乘子为一，故逐值取不变。对不可约 $\alpha$，此不变片原来即集中在一个偶位移，确不同次数不被 $D$ 混合，且该归诱因简单头而不可分解。最后对任一上头普通不可约 $\Sigma$，同 (243.3) 的幺字坐标证明给
\[
    \operatorname{Hom}_U(L(\alpha|_N),\Sigma)
               \xrightarrow{\sim}
              \operatorname{Hom}_P(X_\alpha,\Sigma|_P).
\]
逆为先预合成不变平均，再取幺字部分乘 $|Y|$。这一步只用中央字及上头，不用 $\Sigma$ 已属极端正权表。

