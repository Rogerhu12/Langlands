# L368　几何 Hecke 的中央方向与同时扭字

沿 L367，\(k\) 为等特征非阿局部域。这里的 Hecke 标准为 \(i_b^\ast T_W i_{1,!}\)，实际普通群上的字为
\[
                  \chi_y=y\circ\operatorname{Art}^{\rm geom}
\]
经 \(P\to T=P_{\rm ab}\) 拉回。同一 \(T\) 也作各内型的交换商。采用 R240、T222 的无撇有序系数，\(c_\Pi(z)=h(z)^{-1}k_\Pi\)。以下核实荷和扭字的两个不同符号。

## 1　输入输出的基本类

取 [FS VI.1.6、VI.2.4、IX.0.1](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 的两丛对应。在 \(E_1\to E_2\) 的局部有理同构坐标上使用 \(\mu(\xi)\) 的相对位置。\(p_1^\ast\) 施于输入，\(p_{2,!}\)（等价地在有界支撑上用真推前）到输出。若 \(W\) 的中央权为 \(\omega\in X^\ast(Z(D))=X_\ast(T)\)，所有出现的位置投到 \(T\) 均为同一 \(\omega\)。逐分裂字 \(\lambda\) 取线丛，得到
\[
          \lambda(E_2)=\lambda(E_1)
                    (\langle\lambda,\omega\rangle x).
\]
确 \(\mu(\xi)\) 在 \(x\) 将输入格送到 \(\xi^{\langle\lambda,\omega\rangle}\) 倍输出格。这也在负整指数成立。由于 [FS II.2](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 中 \(\mathcal O(1)\) 对应 \(\varpi^{-1}\sigma\)，故
\[
       \kappa_{\rm out}=\kappa_{\rm in}-\omega .                    \tag{739}
\]

此处基本类用算术 \(q\) 次幂 \(\sigma\) 写等斜率丛下降，\(J_b(k)\) 为 \(g=b\sigma(g)b^{-1}\) 的自同构群。这与 Weil 参数的几何互反分开。T222 的实际内荷为 \(\kappa(b)|_Z\)：在伴随群内取长度零代表 \(b_0=\lambda_0(\varpi)\dot w\)，对应内扭 \({\rm Ad}(b_0)\sigma\)。与分裂模板中 \(\dot w\sigma\) 下降的未歧环面比较，后者内型平凡，由有限域 Lang 和逐层光滑提升。两内扭相差该环面余圈 \(\lambda_0(\varpi)\)。其 Tate–Nakayama 类是余标 \(\lambda_0\)，因为未歧循环扩张的算术生成元取基本类时用 \(\varpi\)，而 \(\sum w^i\lambda_0=0\)。在有理轨因子取此配对的逆，正给 \(h^{-1}\)。故从中性至 \(J^+\) 的未对偶 Hecke 权满足
\[
                       \omega|_Z=h^{-1}.                          \tag{740}
\]
例如 \(GL_n\) 的伴随长度零代表以循环矩阵 \(J e_{n-1}=\varpi e_0\) 取 \(\lambda_0\) 第一坐标一，\(h(\zeta)=\zeta\)。从该基本层用标准表示到中性，对应 \(\mathcal O(-1/n)\hookrightarrow\mathcal O^n\)，与 FS IX.7.4 的文字一致。若某引文将位置定义为反向有理同构的型，应先把该处 \(W\) 取对偶，不能将 IX.3 局部 Shimura 塔的简略 \(\mu\) 记号直接套到上述两个投影。


## 2　字层与腿

在 \({\rm Bun}_T\) 上作有限阶乘法线 \(\mathcal A_y\)。用共同的基本类代表 \(\lambda(\varpi)\) 把各分支认作 \([*/T(k)]\)，每支放同一光滑线 \(\chi_y\)。乘法由这些代表的相乘和字的相乘给出，并取单位刚化。它对 \(y\) 的相乘也严格相容。拉回至 \({\rm Bun}_P\) 仍用同一符号，基本层恰为扭 \(\chi_y\)。

给各腿取中央权 \(\omega_i\) 齐次的 \(W_i\)。在 Hecke 支撑上，交换化的输入丛等于输出丛乘 \(\prod_i\mathcal O(-\omega_i x_i)\)。此处等号有函子意义，因泛同构已给定，线丛的亚纯截面连同相对 Cartier 除子即确定上述同构；单腿的相对陈述可由 FS VI.2.4 在 \(v\) 覆盖上化至 \(\mu(\xi)\)，所得同构在补集上已指定故唯一下降。多腿经卷积空间逐腿使用，相撞处各指数相加；有理同构的复合在补集上给同一个同构，故真推前及 Satake 并腿时相容。对 \(\mathcal A_y\) 用乘法、投影公式得到
\[
 T_{\boxtimes W_i}(A\otimes\mathcal A_y)
   \simeq T_{\boxtimes W_i}(A)\otimes\mathcal A_y
                     \otimes\boxtimes_i \mathcal L_{\omega_i,y},\qquad
 \mathcal L_{\omega,y}(x)=\mathcal A_y\big(\mathcal O(-\omega x)\big).
\]

\(\mathcal L_{\omega,y}\) 的 Weil 表示是 \(\omega(y)\)。只需按余标化约至 \(\mathbf G_m\)；此时以标准表示及其对偶作两腿，第二腿放单位 Weil 元，第一腿放任意 \(\tau\)，所求即该纯量游程。按 [FS IX.6.5](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 及其证明，这就是几何互反的字在 \(\tau\) 之值。此证与一切乘法相容。为在忘 Weil 后使用上式，只须对固定几何除子 \(x_0\) 选一次 \(\mathcal O(-x_0)\) 到 \(\varpi\) 代表的同构，随 \(\omega\) 推出，所有 \(y\) 同时沿它刚化。由此合腿、添腿、并腿的比较不含二余圈；改变该同构只引入 \(y\) 的字。换具体基本层代表时同理。

该构造就在 [FS IX.0.1、IX.6.1](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 的 Hecke 对应上作，投影公式同样适用于 \(\ell\) 进版本的 \(\natural\) 推前。字层在有限 étale 覆盖上平凡，可先在覆盖上作恒等、再按表示下降。故也适用于 L300–301 所用的动机 Hecke 及其特征零实现；无需从纯量游程相等反推矩阵游程相等。按高中心格取商无影响，因 \(\chi_y|\Xi_P=1\)。

## 3　矩阵插入的共轭

设 \(J_y:A\to A\otimes\mathcal A_y\)，在固定几何腿上按上式令
\(
 U_y:T_W A\to T_W A\otimes\mathcal A_y
\)
为 \(T_WJ_y\) 后作比较。若 \(J_y\) 为同构，则任意 L301 矩阵插入满足
\[
         U_y\mathcal F(f)U_y^{-1}
           =\mathcal F\big(f(y\mathbf d)\big)\otimes 1_{\mathcal A_y},
       \qquad (y\mathbf d)_i=y(\tau_i)d_i .                        \tag{741}
\]
确将 \(f\) 按 Peter–Weyl 写成辅助腿的矩阵元，逐腿取中央齐次。固定 \(W\) 的锚腿上 Weil 元为一，所有辅助腿的 Weil 元 \(\tau_i\) 则在 §2 的同构下多出标量 \(\omega_i(y(\tau_i))\)。创生、收缩的态射为 \(D\) 等变，故中央权守恒，忘 Weil 的刚化相消。此为 (741)。若 \(J_yJ_z=J_{yz}\)（第二次按字张量默识别），同一推导给 \(U_yU_z=U_{yz}\)。式 (741) 仅需要几何 Hecke 自然性，无须任何非半单参数上的谱特征层。
