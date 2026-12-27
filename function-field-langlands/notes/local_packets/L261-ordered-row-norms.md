# L261　R212 的全基直接给范数，免谱轨的上界

沿 R207–212，\(G\) 分裂中心连通，\(D=\widehat G\)，\(K=D_{\rm der}\)，\(Z=Z(K)\)。只取椭圆 Weil 头，按共同未歧扭先作幺正。本文在 L260 (513) 与 R212 的前提下给
\[
 \begin{aligned}
  \langle X_{\varphi,s},X_{\varphi,t}\rangle
      &=\delta_{[s],[t]} |C_{A_\varphi}(s)|,\\
  \|U_\lambda\|^2&=|A_\lambda|\qquad\text{（任意物理中心）},\\
  |A_\varphi|^{-1}\sum_{s\in A_\varphi}
                 c_i(s)\overline{c_j(s)}&=\delta_{ij},
                    \qquad c_i(s)=(X_{\varphi,s})_i .
 \end{aligned}                                                     \tag{515}
\]
内积为实际普通系数上的 Hermitian 内积，第一变量线性。\(A_\lambda=C_{\widehat H}(\lambda)/Z(\widehat H)\)，不要求 \(\widehat H_{\rm der}\) 单连。下述论证重排 cc9b/R2941 §§3–5、R2942 §2，只用 R211 的有序小片公式，尤其不需原 R1308 的谱轨范数估计。

## 1　正规补全的范数因子

按 R207 取 \(H\subset B\)，\(A=Z(B)\)，\(P=B/H\)，\(\lambda_B\) 为指定提升，\(L=B(k)/A(k)H(k)\)。在 \(\lambda_B\) 上的限制重数矩阵为 \(R\)。记 \(Y\) 为保持 \(\lambda_B\) 的 \(\widehat P\) 参数字群。每个这类字在 \(A(k)\) 平凡，因为两份共轭参数在 \(\widehat A\) 中投影相同，故由 \(L^\vee\) 给出。

逐个交织空间，因共同中央字，
\[
 \operatorname{Hom}_{H(k)}(\pi|_H,\pi'|_H)
  =\operatorname{Hom}_{A(k)H(k)}(\pi,\pi')
  =\bigoplus_{\chi\in L^\vee}\operatorname{Hom}_{B(k)}(\pi,\chi\pi').
\]
故 \(R^{\mathsf t}R=\sum_{\chi\in Y}[\chi]\)。R212 的上稳定行按泛质量一归一，故逐个自扭不变。用 R207 得
\[
             \|U_\lambda\|^2=|Y|\cdot\|U_{\lambda_B}\|^2 .
\]
且有
\[
          1\to A_{\lambda_B}\to A_\lambda\to Y\to1 .
\]
确对 \(\widehat H\) 中的中央化元取任意 \(\widehat B\) 升，送到与 \(\lambda_B\) 的交换差。此差在 \(\widehat P\) 中，故为字。中心的逆像等于中心（交换子落在导群与中央环面核的有限交，用连通性），所以对中心商良定义。核和满射都从定义得到。故若中心连通上群已有范数公式，本群也有。

## 2　同一边的椭圆内积

固定非中央 \(s\) 的升 \(\tilde s\in C_K(\varphi)\)，令 \(D'=C_D(\tilde s)=\widehat H,\ K'=C_K(\tilde s),\ Z'=Z(K')\)，\(O\) 同 R208。对同一边上的两份可转移的稳定超尖行 \(U,U'\)，记高行 \(X,X'\)。按 R211 (211.1) 和 L260 有
\[
         \langle X,X'\rangle_G
                 =[Z':Z]\sum_{a\in O}\langle U,aU'\rangle_H .      \tag{516}
\]

逐项核对如下。椭圆有理环面模共同分裂中心用同一概率测度，强正则且模中心 Weyl 自由的点为满测度。按稳定不变量小片对实际高轨求和后，绝对因子模长一、轨差字正交给
\[
   |D_x|\sum_{y\in\mathcal F_x}\sum_{a\in O}
                       \dot U(y)\overline{(a\dot U')(y)} .
\]
这里 \(D_x\) 为 R211 的有限轨差群，点表示乘平方根判别，绝非再次乘判别式。用低实际轨差数换高实际轨数之比恰为 \([Z':Z]\)，因高低各为同一 \(\widehat I^\Omega\) 模 \(Z,Z'\)。在高稳定 Cartan 框中，所有实际有理嵌入的分母可合并为 \(|C_W(\Omega)|\)，因为这个群作用在实际嵌入类上，其轨道给实际 Cartan，稳定子即各自有理 Weyl 群。高稳定类的低框为 \(W'\backslash W\) 中搬 \(\Omega\) 入 \(W'\) 者。每个这样的 \(u\) 在高稳定 Weyl 群下的稳定子为 \(C_{W'}(u\Omega u^{-1})\) 的共轭。故对全部框求和并除高分母恰还原低稳定 Cartan 的各自分母。低框存在及枚举完整是 R211 §1。以上有限重排在 (513) 的绝对收敛范围内，故得 (516)。

不同高模中心共轭型的行已由轨差字直接正交，也与稳定行正交。若模中心型相同而 \(A_\varphi\) 类不同，按 R211 §2 对齐后对应的低标记在不同 \(O\) 轨。由 (516) 及普通支撑分离，内积仍零。

## 3　从非单位列递推出单位列

按绝对根数归纳，环面显然。对每条真边，\(\lambda=\varphi_s\) 的低群补全根数已减，故 §1 给低行 \(\|U_\lambda\|^2=|A_\lambda|\)。与 \(O\) 搬运后相同标记的稳定行相同，由 R207 的唯一性和泛归一。其余搬运后普通支撑互异，故
\[
             \|X_{\varphi,s}\|^2
                 =[Z':Z]\,|O_\lambda|\, |A_\lambda|=|C_{A_\varphi}(s)|.
\]
最后一等式用正合列
\[
  1\to C_{K'}(\varphi)/Z\longrightarrow C_{A_\varphi}(s)
                                       \longrightarrow O_\lambda\to1 .
\]
确右边的代表可乘一 \(K'\)-元使之严格固定 \(\varphi\)，核正是严格交换于 \(\tilde s\) 的那些类。

单位列尚无范数，但所有列构成已证正交基，且每列在泛件 \(g\) 上的坐标都是一。故 Parseval 恒等式给
\[
          \frac1{\|U_\varphi\|^2}
              =1-\sum_{[s]\ne1}\frac1{|C_{A_\varphi}(s)|}
              =\frac1{|A_\varphi|}.
\]
此处用 R212 的全基恰好取等，不用任何谱轨界。再用 §1 完成本秩不连通中心的范数。行内积由方阵酉性得 (515)。

因此 R2955 (E167) 中与普通标号无关的两条结论已可直接取用，给 \(c_g=1,\ d_i=c_i(1)\in\mathbf Z_{>0}\)，\(\sum_i d_i^2=|A_\varphi|\)。这还不能单独推出各 \(c_i\) 是真特征标。
