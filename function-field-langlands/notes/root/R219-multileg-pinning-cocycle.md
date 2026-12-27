# R219　用有限条 Hecke 腿识别母表示的射影乘子

下面复核 旧稿 R2965，以 R218 为输入。仍允许不连通中心。设有限群 \(R\) 经保针定自同构 \(\alpha_r\) 作用在 \(N\)，保给定 Whittaker 字（所有简单根取同一加法字），且每个同向针定对偶搬运 \(\widehat\alpha_r\lambda\) 在 \(D\) 内共轭于 \(\lambda\)。表示的左作用取与 \(\alpha_r^{-1}\) 预合成。令
\[
  1\to K\to \mathcal A\to R\to1,\qquad
  \mathcal A=\{(h,r)\in (D/Z)\rtimes R:
                   \operatorname{Ad}(h)\widehat\alpha_r\lambda=\lambda\}.
\]
右式在未取商的 \(D\) 中判等。取截面 \(a_r=(h_r,r)\)，记 \(k_{r,s}=a_ra_sa_{rs}^{-1}\)。由 R218 得标号 \(\sigma_\rho[j_\rho]=\rho*g\)。则
\[
        {}^r\sigma_\rho\simeq\sigma_{{}^{a_r}\rho},\qquad
          j_\rho=j_{{}^{a_r}\rho}.
\]
若 \(r\in R_\rho\) 稳定此名，取 \(D_r\) 在 \(\rho\) 空间上实现 \(a_r\) 的共轭，写
\(D_rD_s=c_\rho(r,s)\rho(k_{r,s})D_{rs}\)。
则在物理 \(\sigma_\rho\) 上可取实施者
\[
   U_r\sigma_\rho(n)U_r^{-1}=\sigma_\rho(\alpha_r(n)),\qquad
               U_rU_s=c_\rho(r,s)U_{rs}.                         \tag{219.1}
\]
此处余圈的方向将在普通诱导时使用。

## 1　只在实际几何 Hecke 算子上作搬运

由 [FS 定理 VI.11.1、命题 VI.12.1 的证明、第 IX.1 节及推论 X.1.3](https://arxiv.org/abs/2102.13459)，[HJ 第 4–5 页](https://arxiv.org/pdf/2404.04083v2#page=5)，对 \(D^I\) 的表 \(L\)，合腿并忘掉 Weil 后的 \(T_L\) 是 \(T_{\operatorname{diag}L}\)。在 \(g\) 的真纤维上作用的是对角限制在 \(C\) 上的表，独立 Weil 作用的矩阵为 \(L((\lambda(w_i))_i)\)。这是对带 \(W_k^I\) 作用的平凡丛在 \(BC\) 上换底得到的式子。对角表示映射也在同一公式内。

在未作真纤维限制的实际范畴中，对搬运函子 \(P_r\) 有
\[
                  P_r T_L \simeq T_{L\circ(\widehat\alpha_r^{-1})^I}P_r .
                                                                    \tag{219.2}
\]
说明此式所需的复合律。将束及修改同时沿群同构换结构群，Hecke 对应两投影及局部模型按同一换元交换，腿基底不动。两次换群与一次复合的规范识别在对象上就是先后更换右作用，故满足结合律。Satake 纤维函子上的换元由同一个 Grassmannian 同构给出，合腿、卷积和腿的 Weil 作用均保持。Tannaka 群的同构在环面分次上是余标的同向搬运，在简单根上由秩一 Levi 给针定搬运；这正是 FS VI.11 的秩一构造与 VI.12.1 证明中对同构的函子性。固定同一 Tate 规范。即使先只确定到环面共轭，逐一校正到保针定后，两次校正的差落在**对角中心**。本文对角总中央权均为零，其上该差为一。因此 (219.2) 在所用核上可复合，且与单腿对角表示态射交换。推拉后得到同样的识别。

取 \((D/Z)\rtimes R\) 的一份表 \(V\)，在 \(K\) 上含全部不可约。可用一个忠实 \(D/Z\) 表及其对偶的有界次张量和，再加各 \(R\) 搬运的直和。由 R212 泛唯一及保泛字，\(g\) 上取保持泛函的实施者，因泛维数一而成真正的群作用。用 (219.2) 与 \(V(1,r)\)，得到 \(i_1^*T_V i_{1!}g\) 的各普通上同调上的实施者 \(L_r\)，满足 \(L_rL_s=L_{rs}\)。以下只需这些实施者对实际矩阵的共轭，不用假定谱等价已给更高阶等变结构。

## 2　整块矩阵均可由这些腿检测

对 \(M\in\operatorname{End}_K(V)\)，在一个有限元组 \(x=(\lambda(w_i))_{i\in I}\) 处有同时共轭等变正则多项式 \(P:D^I\to\operatorname{End}(V)\) 取值 \(M\)。确取惯性有限像生成元与 Frobenius，元组的稳定子为 \(C\)，生成群闭包为环面的有限扩张，故同时共轭轨闭（特征零闭轨判据）。在此闭轨用 \(P(hxh^{-1})=V(h) M V(h)^{-1}\)，取正则函数的等变提升，因特征零取不变正合。

进一步可取
\[
             P(y)=b\,L((y_i),1)\,a,
\]
其中 \(L\) 为 \(I\sqcup\{0\}\) 腿表示，\(a:V\to\operatorname{diag}L,\ b:\operatorname{diag}L\to V\) 为 \(D\) 态射。确先用某 \(D^I\) 表 \(B\) 的矩阵系数表示 \(P\)。对 \(H=\operatorname{Hom}(V,\operatorname{diag} B)\)，可选一个对角不变原像
\(\sum b_i\otimes a_i\in\operatorname{Hom}(\operatorname{diag}B,V)\otimes H\)。取 \(L=B\boxtimes H^\vee\)，由 \(H\otimes H^\vee\) 的恒等张量给 \(a\)，该原像给 \(b\)。可只保留对角中心权零的直和项，它在所有独立 Weil 作用下保持。

在 \(T_V g\) 上按 \(a\)、各腿 \(w_i\) 和单位腿、\(b\) 依次作用。所得 \(E(M)\) 由 §1 第一段正是 \(M\) 的谱作用。由 (219.2)，\(L_r E(M)L_r^{-1}\) 由多项式
\(y\mapsto V(1,r)P(\widehat\alpha_r^{-1}y)V(1,r)^{-1}\)
给出。因 \(\widehat\alpha_r^{-1}x=\operatorname{Ad}(\widehat\alpha_r^{-1}h_r)x\)，代入即得
\[
            L_r E(M)L_r^{-1}=E(V(a_r) M V(a_r)^{-1}).               \tag{219.3}
\]

## 3　两处重数空间上的比较

写 \(V=\bigoplus_\rho W_\rho\otimes M_\rho\)，其中 \(W_\rho\) 为 \(\rho\) 的空间，\(M_\rho\) 为重数空间。R218 在中性层上将第二份分解给为
\(\bigoplus_\rho\sigma_\rho[j_\rho]\otimes M_\rho\)。
在两式上完整的 \(\prod_\rho\operatorname{End}(M_\rho)\) 逐块同向作用。因此 (219.3) 搬运块中心幂等元直接给出名与次数的自然性。若 \(r\in R_\rho\)，把 \(V(a_r)\) 限于此块写成 \(D_r\otimes B_r\)，则 \(B_rB_s=c_\rho(r,s)^{-1}B_{rs}\)。第二式在对应次数的普通上同调上由 (219.3) 知 \(L_r=U_r\otimes B_r\)。其为真作用即给 (219.1)。取 \(D_r\) 幺正，则 \(c_\rho\) 模一；幺正母表示时，\(U_r\) 的正范数比例给有限群的正实字，故也都是一。泛件可取 \(D_r=1\)，\(U_r\) 保给定的泛函。
