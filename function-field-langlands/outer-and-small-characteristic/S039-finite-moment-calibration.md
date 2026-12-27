# S039　多份同型探针的矩恒等式与单方向标定

本条是有限群论。结合 [S038](S038-pure-elliptic-block.md) 后，它可以替换预先给出某个探针自同构的要求。只从**一份**具有足够多个相同地方的普通弱式及共同虚表示出发，得到该探针在全部所用方向上的列置换。置换不必事先知道是群同态。

设 \(E\subset S\subset A_*\) 为有限交换群，\(\widehat{A_*}\) 为其全部一次字。\(A_*\) 表示一处纯探针的精细群，\(S\) 为全域精细群。\(E\) 是需在各处相消的共同中央带。若实际探针有限群未必交换，以下证明仍适用于其限制到 \(S\) 的角色张成全部函数且分点的情形，只需将字换成角色，保留 Schur 中央字。具体应用先取交换群。

## 一　探针的列置换

给定函数 \(Y_\rho:S\to\mathbf C\)，\(\rho\in\widehat{A_*}\)，满足
\[
         Y_{\mathbf1}=1,\qquad Y_\rho(es)=\rho(e)Y_\rho(s).
\]
假设向量 \(Y(s)=(Y_\rho(s))_\rho\) 彼此不同。设 \(r\ge2|S|-1\)，并有**同一份**函数 \(\mu:S/E\to\mathbf C\)，使对每一组 \(\rho_1,\ldots,\rho_r\) 满足 \(\prod_i\rho_i|_E=1\)，成立
\[
       \sum_{s\in S}\prod_iY_{\rho_i}(s)
          =\sum_{b\in S}\mu(\bar b)\prod_i\rho_i(b).                \tag{156}
\]
结论为
\[
 \boxed{\qquad \mu=1,\qquad Y_\rho(s)=\rho(F(s)),\qquad
           F:S\xrightarrow{\sim}S,\quad F(es)=e F(s).\qquad}       \tag{157}
\]

证明。未平衡时等式两边分别由 \(E\) 平移为零，故 (156) 对任意组成立。用幺字填满未使用的位置，得到两有限点测度
\[
          \sum_{s\in S}\delta_{Y(s)},\qquad
                     \sum_{b\in S}\mu(\bar b)\delta_{(\rho(b))_\rho}
\]
在总度至多 \(r\) 的全部复多项式上相等。在二者支撑并的至多 \(2|S|\) 个不同点上，取一份逐点分开的线性形式，再用一元插值，故测度本身相等。左边恰有 \(|S|\) 个不同点，质量均一。右边每个候选点都不同，故它们全部出现且质量均一。得到 \(F\)，由中央律和字分点得后式。证毕。

若左端的中央律为逆荷，则 \(F(es)=e^{-1}F(s)\)。可统一将名字换对偶以回到 (157)。若只在中性荷工作，把 \(S,A_*\) 换成其模 \(E\) 的商即可，所需份数也降到 \(2|S/E|-1\)。

## 二　任意另一份局部表

令 \(A\) 为有限群，\(j:S\to A\) 为给定同态，\(j(E)\subset Z(A)\)，允许有核。设 \(\rho\in\operatorname{Irr}A\)，记 \(\chi_\rho\) 为角色，\(h_\rho\) 为在 \(E\) 上的中央字。给一组函数 \(K^\alpha_\rho(s)\)，同一 \(\alpha\) 下有中央律 \(h_\rho\)，并有 \(K^\alpha_{\mathbf1}=d_\alpha\)。设另一份函数 \(M_\alpha\) 在 \(S/E\) 上满足
\[
   \sum_{s\in S} K^\alpha_\rho(s)Y_\eta(s)
       =\sum_{b\in S}M_\alpha(\bar b)\chi_\rho(j(b))\,\eta(b)
       \quad\left(\eta|_E=h_\rho^{-1}\right).                       \tag{158}
\]
不要求它等于 (156) 的 \(\mu\)。则
\[
                   K^\alpha_\rho(s)=d_\alpha(s)\,
                                 \chi_\rho(j F(s)).                  \tag{159}
\]
确在 \(\rho=\mathbf1\) 处，(157) 及 \(S/E\) 的全部字都可延至 \(A_*/E\)，给 \(M_\alpha(\overline{F(s)})=d_\alpha(s)\)。对一般 \(\rho\)，先取一份延拓 \(h_\rho^{-1}\) 的 \(\eta_0\)，再乘以全部模 \(E\) 字。代入上述 \(M_\alpha\) 并在 \(S/E\) 作 Fourier 反演，消去处处非零的 \(Y_{\eta_0}\) 即得 (159)。

典型情形是
\[
  K^\alpha_\rho(s)=\sum_\pi m^\alpha_{\pi\rho}\,c_\pi(j s),\qquad
    d_\alpha(s)=\sum_\pi {\rm EP}(\alpha,\pi)c_\pi(j s).
\]
这时 (159) 是 L319 (640) 的单方向形式。只需用一个已校准探针，不要求所有其它 \(\alpha\) 的中性重数空间先是真表示。若 \(Y_\rho\) 是纯探针在 Euler 名字表上的有序行，允许不同荷带一个统一的移位符号，(156) 的证明不要求先算该符号。

## 三　只保阶数就够的场合

若 \(E\) 是中央带，\(S/E\) 循环，且另知
\(\operatorname{ord}(\overline{F(s)})=\operatorname{ord}(\bar s)\)，
则每个 \(E\langle x\rangle\) 都被 \(F\) 双射到自身。这是因为循环群每个阶数的子群唯一。在椭圆方向的应用，若 \(x\) 在某一环面的李代数上无非零不动向量，\(E\) 作用平凡，则 \(F(x)\) 亦如此，且它们在 \(A\) 的像有相同中央化群。后者由 \(j F(x)=j(e x^a)\)、\(a\) 与 \(\operatorname{ord}(\bar x)\) 互素及 \(j(E)\) 中央得到。对满足 [S038 §二](S038-pure-elliptic-block.md) 的纯探针，(155) 恰给此阶数条件。

尚不能只凭 (157) 推出 \(F\) 是群同态。证明也不需要给普通有序表先指定一个圆分域。
