# L309　用边界各旗扩大支撑，构造可取迹的对应

本条是有限型几何的一条切除引理。设 \(U\subset X'\) 均为有限域上分离有限型概形，\(U\) 开。工作于代数闭域上，\(L=\overline{\mathbf Q}_\ell\)。有限群 \(\Delta\) 作用在 \(X'\)，保 \(U\)。\(e\in L[\Delta]\) 为幂等。设
\[
                X'-U=\bigcup_{i=1}^r A_i,\qquad A_i\subset B_i
\]
各为闭集，每个 \(B_i\) 有有限个开闭旗片 \(B_{i,a}\)，且每片及 \(A_i\) 均受 \(\Delta\) 保持。记 \(A_{i,a}=A_i\cap B_{i,a}\)。所有旗编号可在扩大后的常数域上固定。假设对所有非空 \(I\subset\{1,\dots,r\}\) 和全部编号有
\[
               eR\Gamma_c\left(\bigcap_{i\in I}A_{i,a_i},L\right)=0.  \tag{619}
\]

给 \(U\to X'\) 的一个紧支上同调对应，其支撑 \(D_0\subset U\times X'\) 为闭集，向 \(U\) 真，且受**靶上**的 \(\Delta\) 保持。对应已施靶投影 \(e\)。要求
\[
 (x,y)\in D_0,\quad y\in A_{i,b}
             \quad\Longrightarrow\quad x\in B_{i,a}
                                  \ \text{且}\ a\ne b .               \tag{620}
\]
另假设原对应来自一个更大空间上的有限对应，故 \(D_0\) 在紧化后的闭包向**靶 \(U\)** 拟有限，具体应用会核实此点。

## 1　紧化与扩大支撑

取 \(\Delta\)-等变真紧化 \(X'\subset\bar X\)，使每个固定 \(i\) 的不同 \(\overline{B_{i,a}}\) 互不相交。确先取一份 Nagata 紧化，再用 \(\Delta\) 的各个图的乘积闭包使之等变。两个不交的闭集在紧化里可将其两闭包的理想和爆破，该中心在边界，爆破后两个严格变换不交；在任一爆破图中，用作生成的那个理想元所属的闭集，其严格变换在该图为空。对有限多对依次操作。全部闭包取原 \(X'\) 内所述集合在当前紧化的闭包，理想和均可取 \(\Delta\)-稳定。

令 \(j':X'\to\bar X\)，\(j:U\to\bar X\)。因 \(D_0\) 对 \(U\) 真，它在 \(U\times\bar X\) 仍闭。设
\[
        E_i=\bigcup_{a\ne b}(B_{i,a}\cap U)\times\overline{A_{i,b}},
             \qquad D=D_0\cup\bigcup_i E_i .
\]
在 \(U\times U\) 不添加任何点。记 \(\bar D\) 为其在 \(\bar X\times\bar X\) 中的闭包。

## 2　对应的提升

记 \(\mathbb D_U\) 为常值层的 Verdier 对偶。以 \(D_0\) 为支撑的原对应给
\[
       k\in H^0_{D_0}
                 (U\times\bar X,\mathbb D_U\boxtimes j'_!L_{X'}).
\]
这是 \(c_1^*L\to c_2^!j'_!L\) 的核描述，原对应有多重分支时先沿到乘积的真映射推前。假设 \(e k=k\)，这里靶群作用只动第二因子。

**主张。** 其在支撑 \(D\) 中的像有提升
\[
      \widetilde k\in H^0_D(U\times\bar X,\mathbb D_U\boxtimes j_!L_U),
                    \qquad e\widetilde k=\widetilde k.                \tag{621}
\]

证明。于 \(A=X'-U\) 及 \(A_I=\bigcap_{i\in I} A_i\) 记 \(L_A^!,L_I^!\) 为从相应局部闭集延零到 \(\bar X\)。按 \(j_!L_U\to j'_!L_{X'}\to L_A^!\)，只须说明
\[
 eR\Gamma_{D_0}(\mathbb D_U\boxtimes L_A^!)
                   \longrightarrow
 eR\Gamma_D(\mathbb D_U\boxtimes L_A^!)
\]
为零。用有限闭覆盖的 Čech 复形表示 \(L_A^!\)，各项为 \(L_I^!\)，箭头按加指标取限制。令
\[
                           D_I=D_0\cup\bigcup_{i\in I}E_i.
\]
因 \(D_I\subset D_J\) 当 \(I\subset J\)，上述箭头在整个 Čech 图上经由各项
\(eR\Gamma_{D_I}(\mathbb D_U\boxtimes L_I^!)\) 因子化。这里可以用有限半单纯图的同伦全化，所有映射都是自然的扩大支撑和限制。因此只须证明这些中间项逐个为零。

在 \(\overline{A_I}\) 上，\(I\) 中的每个旗值都有两两不交的闭包，故有按旗元组 \(\mathbf b\) 的开闭分解。对其中一片，\(D_I\) 的相交支撑等于
\[
                  \left(\bigcup_{i\in I,\ a\ne b_i}
                                   B_{i,a}\cap U\right)
                         \times\overline{A_{I,\mathbf b}} .
\]
确 \(E_i\) 自身给所示整份乘积，而 \(D_0\) 在这里由 (620) 已包含于该并集。特别，包括紧化边界在内都可以用此**乘积形状**。因 \(L_I^!\) 自 \(\overline{A_I}\) 闭推前，作带支撑上同调可先限制在该闭乘积上。由外积及 \(\overline{A_I}\) 真，所得即第一因子的带支撑上同调张
\(R\Gamma_c(A_{I,\mathbf b},L)\)。靶投影 \(e\) 只动后者，故由 (619) 杀掉，证毕。

此论证不从 \(eH_c(A)=0\) 直接推出某个局部 cohomological correspondence 可以截断。局部支撑障碍须通过 \(D_I\) 逐项消去。也不需要在一个 \(D_I\) 内对不在 \(I\) 的所有面同时检查。

## 3　全局核

沿第一个因子开嵌入延拓。由 Verdier 对偶 \(Rj_*\mathbb D_U=\mathbb D(j_!L_U)\)，以及外积的开嵌入直像兼容，有
\[
 R\Gamma_{\bar D}(\bar X\times\bar X,
          \mathbb D(j_!L_U)\boxtimes j_!L_U)
       =R\Gamma_D(U\times\bar X,\mathbb D_U\boxtimes j_!L_U).
\]
外积兼容也由两次 Verdier 对偶及 \(!\)-外积直接得到。故 (621) 给真空间 \(\bar X\) 上一份以 \(\bar D\) 为对应的 \(j_!L_U\) 自同态核。其在 \(U\times U\) 的限制仍是原对应。此核不必唯一。它在紧支上同调中给从 \(R\Gamma_c(U)\) 到 \(eR\Gamma_c(U)\) 的箭头，接自然的 \(R\Gamma_c(U)\to R\Gamma_c(X')\) 后恰是原算子。这是核描述下的函子性。因目标的 \(e\) 部分没有边界上同调，最后一个自然箭头在该部分是同构。
