# N054　一般外型的全域 Levi 相关性和局部判据

这是 L116 §§一、二 的外图版本。允许任意底特征。区别在于判别有理旗用到的是**每个分解群自己的不动中心单位部**。

令 \(G/F\) 准裂，\(J\) 为其相干内型。固定标准有理 Levi \(M\)，令
\[
 R=M/Z(G)\subset G_{\rm ad},\qquad K=\widehat{G_{\rm ad}},
 \qquad E=Z(K),\qquad K'_M=\widehat R\subset K .
\]
\(K\) 为导单连对偶，\(K'_M\) 为其标准 Levi。令 \(K_M=(K'_M)_{\rm der}\)，\(U_M=Z(K'_M)^\circ\)，\(U_M\) 是按几何中心取的环面。取共同有限图商 \(\Delta\)，对 \(\Omega\subset\Delta\) 置
\[
              A_{M,\Omega}=(Z(K'_M)^\Omega)^\circ
                          =(U_M^\Omega)^\circ .
\]
写 \(A_M=A_{M,\Delta}\)，\(A_{M,v}=A_{M,\Delta_v}\)。取 [S013](S013-refined-centralizers.md) §四 的刚性荷 \(h_v\in E^\vee\)，限制到 \(E^{\Delta_v}\) 即实际伴随内类的字。

**命题。** \(J\) 有对应给定旗、母的全域有理对 \((P_J,M_J)\)，当且仅当
\[
                     h_v|_{E\cap A_{M,v}}=1\quad(\text{全部 }v).
                                                                  \tag{54.1}
\]
此时
\[
 \frac{N_J(M_J)(F)}{M_J(F)}
     \simeq \frac{N_G(M)(F)}{M(F)}
     \simeq
       \big(N_{\widehat G}(\widehat M)/\widehat M\big)^\Delta .
                                                                  \tag{54.2}
\]
相应双射也适用于搬运两个已给相关母的类。特别右边不能用全部绝对正规化群替代。

## 1　根格和局部内类

单连对偶 \(K\) 的简单余根在其余标格中给基。对物理群 \(R\to G_{\rm ad}\)，有整格正合列
\[
     0\longrightarrow P_M:=Q_G^\vee/Q_M^\vee
       \longrightarrow \pi_1(R)\longrightarrow\pi_1(G_{\rm ad})
                       \longrightarrow0.                           \tag{54.3}
\]
这里的 \(Q^\vee\) 用物理绝对余根，\(P_M\) 是以漏掉的简单余根为基的置换格。确两物理群共用极大环面，只将其余标格分别除以相应余根格。对偶地
\[
     1\longrightarrow E\longrightarrow Z(K'_M)
                          \longrightarrow \widehat P_M\longrightarrow1,
 \qquad \widehat P_M=\operatorname{Hom}(P_M,\mathbf C^\times).
\]
对任意 \(\Omega\)，\(\widehat P_M^\Omega\) 连通，且 \(A_{M,\Omega}\) 满到它。后者由有限群在特征零 Lie 代数上取不变量正合。故
\[
       Z(K'_M)^\Omega=E^\Omega A_{M,\Omega},\qquad
       \pi_0 Z(K'_M)^\Omega=E^\Omega/(E\cap A_{M,\Omega}).          \tag{54.4}
\]
这并不表示 \(U_M^\Omega\) 连通。

由 [Borovoi–Kaletha 的局部基本群描述及函子性](https://arxiv.org/pdf/2303.04120#page=58)，局部 \(H^1(F_v,R)\) 即 \(\pi_1(R)_{\Delta_v,\rm tors}\)，亦即 (54.4) 右端的字群。映到 \(H^1(F_v,G_{\rm ad})\) 为单射，像正是 (54.1) 给的条件。若伴随内类在此像内，可换框使扭余圈取值于 \(R\)，得到实际有理旗和母。反向同时对齐实际有理旗和母，所得伴随余圈取值于二者的共同稳定子 \(R\)。

## 2　全域提升

对 \(B=\pi_1(R)\) 使用共同有限 Galois 拆域 \(L/F\) 及其群 \(\Delta\)，放大前一节的图商不改结论。记 \(V_L\) 为其地方集。按 [Borovoi–Kaletha 定理 5.5.10、注 5.5.11 和局部化公式](https://arxiv.org/pdf/2303.04120#page=63)，\(H^1(F,R)\) 由
\((B[V_L]_0)_{\Delta,\rm tors}\) 给出，局部化是地点求像。序列
\[
 (B[V_L]_0)_{\Delta,\rm tors}\longrightarrow
      \bigoplus_v (B_{\Delta_v})_{\rm tors}
                \longrightarrow (B_\Delta)_{\rm tors}             \tag{54.5}
\]
在中间项正合。确先不取挠部分，从 \(B[V_L]\to B\) 取余不变量并用诱导模即得，第一箭头之核是 \(H_1(\Delta,B)\) 的像，有限。一个中间挠元的任一原像乘一个正整数落入此有限核，因而原像亦为挠元。

若 (54.1) 成立，取各处唯一的 \(R\) 类，几乎处处为幺。其总和在 \(B_\Delta\) 中为挠元，向 \(\pi_1(G_{\rm ad})_\Delta\) 映为零，因为原来是给定的全域伴随类。按 (54.3) 余不变量，其核为 \((P_M)_\Delta\) 的像且后者单射，因 \(H_1(\Delta,\pi_1(G_{\rm ad}))\) 有限而 \((P_M)_\Delta\) 自由。故此总和为零。(54.5) 产生一份全域 \(R\) 类。它投到原给定全域伴随类，由伴随群的局全核消失，见 [N024](N024-adjoint-elimination.md)、S013 §四。于是有全域有理旗和母。其逆向已由局部证明。这一步没有假设所有环面都满足局全原理。

## 3　有理正规化和位置

把一个模板相对搬运写成将两标准绝对母相互搬运的 Weyl 类。每类取唯一将源母正根送到目标母正根的代表。若该类图不动，代表也图不动，故钉扎的 Tits 升有理，给准裂有理搬运。反向有理搬运显然给不动类。这里钉扎代表在导单连盖中先取，再投到物理群即可，特征二不改变辫关系。

先在同一母的情形证明向实际群的满射。取模板搬运 \(n\)，在落实原有理对的框中，\(P\) 和 \({}^nP\) 都含 \(M\) 为母。扭余圈在 \(R\)，故两旗在实际群中均有理，仍以同一 \(M_J\) 为母。它们的绝对型相同，由同型有理抛物的有理共轭性，可在 \(J(F)\) 中搬运。再由目标旗幺根的有理元，调整母到 \(M_J\)。所得实际正规化元有指定相对类，因为一个旗母对的共同稳定子就是母。核的断言同理。

两个母的情形，把源旗和源母先用模板搬运送到目标母。取已实现目标母的框，这对也给一份实际有理对。再将原有源有理对搬到它，即得所需元素。这个证明也给局部版本，局部改用 \(\Delta_v\)。任一含有已实现母的较大模板有理母和相容旗，在同一框中均有实际实现。中心的有理次数实空间按同一代表作用，因为实际内扭在母中心作用平凡。由此得到 (54.2)。

## 4　外 \(A_3\) 的检验

在非分裂二次图的一处取 \(K=\mathrm{SL}_4\)，标准母的块为 \(1,2,1\)。图在对角环面上为反序取逆。此处
\[
 U_M=\{\operatorname{diag}(a,b,b,(ab^2)^{-1})\},\qquad
               \theta(a,b)=(ab^2,b^{-1}).
\]
故 \(U_M^\theta\) 有 \(b=\pm1\) 两个分支，\(A_{M,v}\) 只取 \(b=1\)。\(E=\mu_4,\ E^\theta=\{\pm I\}\)，但 \(E\cap A_{M,v}=1\)。非平凡内荷 \(h_v(-I)=-1\) 时母仍相关。取
\[
 d=\operatorname{diag}(1,-1,-1,1)
           =(-I)\operatorname{diag}(-1,1,1,-1)
               \in K_M\cap U_M .
\]
由 (54.4) 相应的母中心字在 \(d\) 上是 \(-1\)，因为等式右端第二因子属于 \(A_{M,v}\)。若与分裂情形一样宣称 \(K_M\cap U_M\) 上母内荷平凡，就得相反的值。所有等式只在特征零对偶群上计算，允许物理域特征二及野二次扩张。

反过来，在全域此二次型的全分裂地方，\(A_{M,v}=U_M\) 含 \(E\)，故必须要求那里的内类为幺。仅查全域小环面 \(A_M\) 也不能判别相关性。下一条给出保留原刚性资料的固定项算法。

