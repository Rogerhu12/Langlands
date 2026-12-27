# S004　一般外型的严格轨道、纯内页与真实稳定子

设 \(G\) 是任意已给的全域连通约化群，不假设准裂。记
\[
 A_G=\ker^1(F,G),\qquad B_G=\ker^1(\Gamma_F,Z(\widehat G)(k)),\qquad
                k=\overline{\mathbf Q}_\ell.
\]
这里右侧取连续余圈及所有地方限制。在全丛空间记 \(V_a\) 为一般点挠子类 \(a\in A_G\) 的支撑页，\(P_a\) 为支撑投影。\(V_0\) 正是通常的 \(G(F)\backslash G(\mathbb A)\) 页。

**结论。** 在全丛尖点空间上，每个 \(B_G\) 轨道的严格参数广义空间之和与每个 \(P_a\) 交换投影，故通常页有按 \(B_G\) 轨道的典范分解。这给 [V. Lafforgue，备注 12.11](https://arxiv.org/pdf/1209.5352#page=155) 所问的相容性。在整个离散谱上也成立，后者除 [S001](S001-discrete-excursions.md) 外使用 S005 的紧支撑相容。若轨道不自由，通常页需在某一个严格块上取真实稳定子的指定字，不能除以一个统一常数。以下论证无大特征假设。

## 一　两个有限群

给 \(G\) 取诱导中央环面核 \(P\) 的 \(z\)-扩张 \(H\xrightarrow{c}G\)，令 \(T=H/H_{\rm der}\)。可取
\[
                H=(G_{\rm der,sc}\times Z_G^{\circ,\rm red}
                              \times P)/C
\]
的惯常构造，其中 \(Z_G^{\circ,\rm red}\) 表示中心的最大环面，\(C\) 是前两因子到 \(G\) 的有限中央核，以反向嵌入置换环面 \(P\)。该嵌入对偶于一个置换格向 \(X^*(C)\) 的满射，因而允许 \(C\) 含非光滑的 \(p\) 部分。所得 \(H_{\rm der}\) 单连，\(\widehat T=Z(\widehat H)\)。有自然同构
\[
            A_G\ \longleftarrow\ A_H\ \longrightarrow\ A_T,\qquad
            B_G\ \longrightarrow\ B_H=B_T.                         \tag{13}
\]
\(A\) 的第一步由 \(H^1(F,P)=1\) 及 \(\ker^2(F,P)=1\) 的局全原理，第二步由 \(\pi_1(H)=X_*(T)\) 与 [Borovoi–Kaletha，定理 5.5.10、备注 5.5.11、命题 7.3.1–2](https://arxiv.org/pdf/2303.04120#page=81) 的函子性。对偶正合列是
\[
   1\to Z(\widehat G)\to\widehat T\to\widehat P\to1 .
\]
对全域或各地方的图像取不动部，末箭头仍满，因为特征零中不动李代数满射且 \(\widehat P^\Gamma\) 连通。诱导环面的对偶一次局全核由 Shapiro 与 Chebotarev 为零，故得右侧同构。这里从未要求实际 \(G\) 有 Borel。

再核对基数。令 \(M=\pi_1(G)\)，取有限拆群 \(\Delta\) 及分解群 \(\Delta_w\)。由 [同文推论 7.3.3(i)](https://arxiv.org/pdf/2303.04120#page=83)，
\[
 A_G\simeq\operatorname{coker}\left(
       \bigoplus_v H_1(\Delta_w,M)\to H_1(\Delta,M)\right).
\]
可取全部地方，或每个出现的分解群类型取一处。另一方面，\(B_G\) 的类限制到 \(\Gamma_E\) 是局部处处零的同态，故为零。由膨胀及同样的地方膨胀单射，\(B_G\) 是
\(H^1(\Delta,\operatorname{Hom}(M,k^\times))\)
到各分解群的限制核。条复形对偶和 \(k^\times\) 可除给 \(|A_G|=|B_G|\)。下文直接经实际字符固定配对方向。

## 二　有限余圈可由诱导环面抬起

写 \(V_{\rm tors}\) 为带有限图作用的特征零环面 \(V\) 的扭点，视为离散 Galois 模。则
\[
                       H^2(\Gamma_F,V_{\rm tors})=0 .             \tag{14}
\]
给出所需的算术证明。先对平凡作用的 \(\mathbf Q/\mathbf Z\)，在 \(p\) 部分由 \(\operatorname{cd}_p F\le1\) 得证。对 \(n\) 素于 \(p\)，\(\ker^1(F,\mu_n)=0\)，因为 \(n\) 次单位根来自常数域，取循环拆域后由 Chebotarev 先杀掉核上的同态，再取投到循环生成元的好点。由 [Poitou–Tate 对偶，Milne I §4](https://jmilne.org/math/Books/ADTnot.pdf#page=61)，\(H^2(F,\mathbf Z/n)\) 注入各地方二次群的直和。任一给定类只需处理有限个地方；当地二次群对偶于 \(\mu_n(F_v)\)，向更大的 \(n'\) 的转移对偶于 \(x\mapsto x^{n'/n}\)。当地素于 \(p\) 的单位根有限，选 \(n'/n\) 同时清掉这些阶即可。因此直极限为零。

一般情形取一个置换格向 \(X_*(V)\) 的满射，张量平凡模 \(\mathbf Q/\mathbf Z\)，等同于对偶群系数中的全部单位根，不是带算术圆分作用的单位根。所得中项二次消失由 Shapiro 及刚才对各有限扩张的证明，左项三次消失由全域函数域的上同调维数至多二。故 (14) 成立。

取 \(T\hookrightarrow R\) 为进入诱导环面的闭嵌入，商为 \(U\)。每个 \(\kappa\in B_T\) 可用扭点有限值余圈表示。确先膨胀自有限拆群，再对 \(\widehat T(k)/\widehat T_{\rm tors}\) 用唯一可除性消去一次上同调。于是由
\[
  1\longrightarrow\widehat U_{\rm tors}
    \longrightarrow\widehat R_{\rm tors}
    \longrightarrow\widehat T_{\rm tors}\longrightarrow1
\]
及 (14)，得一份 \(\widehat R\) 值连续有限像提升 \(\widetilde\kappa\)。此处无任何关于 \(p\) 与拆群阶互素的条件。

## 三　全丛上的实际字

令 \(\chi_R\) 为由 \(\widetilde\kappa\) 经 Shapiro 与类域论得到的有限阶自守字。它在 \(R\) 的全丛上是一份非零尖点本征函数，严格参数正为 \(\widetilde\kappa\)。确 \(A_R=1\)，右作用的该特征线一维；在每个 \(\operatorname{Res}_{E'/F}\mathbf G_m\) 因子，未歧处 Satake 的每个 Frobenius 置换轨道积就是对应上方地方的值，因而由 \(E'\) 上的 Chebotarev 唯一定出 Shapiro 字。取同一几何互反方向。

将 \(\chi_R\) 拉回 \(T\) 的全丛。它在通常页上为一，因为 \(\kappa\) 在每个地方为零，利用 [Langlands，环面对应定理 1–2](https://publications.ias.edu/sites/default/files/representations-of-abelian-algebraic-groups.pdf) 的局部函子性。故它在每一页恒定，且按张量积给 \(A_T\) 的字，记为 \(a\mapsto\langle a,\kappa\rangle\)。确全层环面的点是一个一般点挠子连同各地方框（几乎处处整），每页在 \(T(\mathbb A)\) 作用下传递，张量积将页号相加。此字与提升选择无关，理由如下。

按 [V. Lafforgue，命题 12.5](https://arxiv.org/pdf/1209.5352#page=153) 此拉回非零且严格参数为 \(\kappa\)。不同的 \(\kappa\) 给不同字符。基数相等便知已取齐 \(A_T^\vee\)，同一 \(\kappa\) 的所有选择必须给同一字。相乘两份提升得到积的提升，故这是群同构。全部有关字符有限阶，任一给定比较只须将辅助中心格缩到共同有限指数子格。也可以用下列具体描述核对配对。取拆域 \(E\)，全层 \(T\) 点群为
\[
            (X_*(T)\otimes(\mathbb A_E^\times/E^\times))^\Delta .
\]
选一般点挠子在 \(E\) 上的框，各局部框与它相除给右端元素；反向从不动幺类的一份代表取 Galois 差，落在 \(T(E)\) 中，给挠子及框。这与诱导环面的拉回相容。经 (13) 确定 \(G\) 上的配对。改变 \(z\)-扩张用二者在 \(G\) 上的纤积作共同比较，其导群仍单连，环面商之间的拉回保持上述配对。

在 \(G\) 的全丛上令
\[
               (U_\kappa h)|_{V_a}
                       =\langle a,\kappa\rangle\, h|_{V_a}.
\]
它与全部右作用交换，保留每一个层和给定中心。其对 \(H\) 的拉回是沿 \(u:H\to T\to R\) 的实际乘字。

## 四　严格广义空间的搬运

令 \(b\) 为严格全域标记，则
\[
                    U_\kappa:\mathscr H_b
                     \xrightarrow{\sim}\mathscr H_{\kappa b}.      \tag{15}
\]
先证尖点。\(c:H\to G\) 的全丛拉回单射。确由 (13) 每页来自唯一的上页，局部点的满射和几乎处处整满射由诱导核得到。每页的纤维模中央格后紧，抛物幺根同构，故保持尖点。拉回把 \(b\) 送到 \(\widehat c\,b\)，且该标记映射单射。若两个像由 \(\widehat H\) 中的 \(s\) 共轭，则 \(s\) 在 \(\widehat P\) 的像全域不动。由 (13) 证明中的不动部满射减去不动中心，可使 \(s\in\widehat G\)。

在 \(H\times R\) 上取 \(h\boxtimes\chi_R\)。它的整体严格标记是 \((\widehat c\,b,\widetilde\kappa)\)，其中 \(h\) 是上一段的拉回。可直接由 Künneth 与创生、湮灭、偏 Weil 作用的外积得出。也可先由右 \(R\) 作用知每个广义分量形如 \(h'\boxtimes\chi_R\)，再沿 \(H\hookrightarrow H\times R,\ y\mapsto(y,1)\) 用命题 12.5 作限制。第二投影由诱导环面的球值唯一，第一投影由 \(h\) 的严格分解唯一。

最后沿图 \(y\mapsto(y,u(y))\) 拉回。图为正规子群，故命题 12.5 适用，给出的对偶映射恰为将第二坐标沿 \(\widehat u\) 乘进第一坐标中心。于是上页得到 \((\widehat c\kappa)(\widehat c\,b)\)，由单射降回即得 (15)，逆为 \(U_{\kappa^{-1}}\)。

对剩余部分，S005 给紧支撑全丛上同一扭转的算子等式，按 (2) 投影到实际等型即可。由于 \(U_\kappa\) 有界且与右作用交换，它与整份等型投影交换。这里不需要假设普通页上已经有单个严格参数的算子作用。

## 五　稳定子和真实重数

固定一份普通不可约 \(\pi\)，下文空间均可理解为 \(\pi\) 的重数空间。记 \(B=B_G\)，\(B_b=\{\kappa:\kappa b\simeq b\}\)，\(r=[B:B_b]\)，并置
\[
             W=\bigoplus_{\kappa\in B/B_b}\mathscr H_{\kappa b}.
\]
则 \(W\) 对所有 \(P_a\) 稳定，因为
\[
                  P_a=|B|^{-1}\sum_{\kappa\in B}
                         \langle a,\kappa\rangle^{-1}U_\kappa .
\]
同一理由轨道和投影保持每页。设 \(e_b\) 为广义分量的代数投影，\(\lambda_a(\kappa)=\langle a,\kappa\rangle\)。有真正的互逆同构
\[
 \mathscr H_b[\lambda_a|_{B_b}]
       \ \underset{r e_b}{\stackrel{P_a}{\rightleftarrows}}\
                          W\cap V_a .                           \tag{16}
\]
确 \(e_bP_ae_b\) 在 \(\mathscr H_b\) 上只保留来自 \(B_b\) 的项，恰为指定等型投影的 \(1/r\)。反向对 \(y\in W\cap V_a\)，所有分量由
\(e_{\kappa b}y=\lambda_a(\kappa)^{-1}U_\kappa e_by\)
恢复。故 \(r P_a e_b y=y\)。

于是通常页上该轨道的实际重数为
\[
  \boxed{\quad
     m_{0,[b]}(\pi)
       =\dim\mathscr H_b(\pi)^{B_b}
       =\frac1{|B_b|}\sum_{\kappa\in B_b}
                   \operatorname{tr}(U_\kappa\mid\mathscr H_b(\pi)).
        \quad}                                                  \tag{17}
\]
任意指定页则把迹乘 \(\lambda_a(\kappa)^{-1}\)。当 \(r>1\)，\(\mathscr H_b\cap V_a=0\) 对一切 \(a\) 成立，因为存在把它搬到另一不交分量的 \(U_\kappa\)。特别 \(B_b=1\) 时，原项目 R344 的单块投影公式适用于任意 \(G\) 和任意自由轨；\(B_b=B\) 时，一个严格块本身依然可能跨越多页，按 (17) 取字才得到通常一页。

**此处尚未证明的断言。** 公式 (17) 是从真实全丛严格重数及稳定子迹取出普通页。单有 \(\dim\mathscr H_b\) 的 Arthur 等式不能计算其中所有非幺 \(\kappa\) 的迹。需要用扩大的交换差群及相干内型配对计算它们，或用额外的精确自扭迹比较。
