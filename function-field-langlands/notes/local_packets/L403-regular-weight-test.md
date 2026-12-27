# L403　正则处的单个权测试在整丛叠上等于非基本层的左伴随

设 \(G/k\) 分裂连通约化，\(k\) 等特征非阿，\(B=TU\)，\(D=\widehat G\)，\(L=\overline{\mathbf Q}_\ell\)，\(\ell\ne p\)。固定 L368 的几何互反、\(\sqrt q\) 和 HHS 的归一化。设
\[
    \Lambda=L[T(k)/T(\mathcal O)]=L[\widehat T],\quad
    I=i_B^G\Lambda,\quad
    \lambda\in Q^\vee,\quad \langle\alpha,\lambda\rangle>0
                                       \quad(\alpha\in\Phi_B^+).
\]
\(T(k)\) 在 \(\Lambda\) 上按左乘，\(i_B^G\) 归一化。未歧字 \(t\) 对应商 \(\Lambda/\mathfrak m_t\)，其几何 Frobenius 参数也是 \(t\)。给定 \(t\in\widehat T(L)\) 满足 \(C_D(t)=\widehat T\)。写 \(b=\lambda(\varpi)\)，\(G_b=T\)，\(d=\langle2\rho_B,\lambda\rangle\)。写 \(i_\lambda^T\) 为环面丛叠的该分支。

取 \(W^\vee\) 为最高权 \(\lambda\) 的不可约 \(D\) 表示，故 \(W_{-\lambda}\) 一维，\(Z(D)\) 在 \(W\) 上平凡。取 \(D\) 等变正则映射
\[
       f:D\longrightarrow{\rm End}(W),\qquad
       f(t)={\rm pr}_{W_{-\lambda}} .
\]
存在性由闭轨 \(D/\widehat T\subset D\)、仿射坐标环限制满及特征零取不变正合。 记 \(F={\cal F}_{W,f,\mathrm{Fr}}\) 为 L274、L301 的已有腿矩阵插入。几何腿点固定，保留此自同态。

**结论。** 设 \(f_\eta\in \Lambda\otimes{\rm End}(W_\eta)\) 是 \(f|_{\widehat T}\) 在 \(\eta\) 权上的矩阵。写
\[
   a=f_{-\lambda}\in\Lambda,\qquad
   D_0(X)=\prod_{\eta\ne-\lambda}\det(X-f_\eta),\qquad
   h=D_0(a).
\]
则 \(h(t)=1\)，在 \(\Lambda[1/h]\) 上 \(e=D_0(F)/h\) 为幂等，且在整个 \({\rm Bun}_G\) 上有自然同构
\[
   e\,T_W i_{1,!}^G\bigl(i_B^G\Lambda[1/h]\bigr)
       \ \simeq\ i^{\rm ren}_{b,\sharp}\bigl(\Lambda[1/h]\bigr)
                         \otimes W_{-\lambda}.                    \tag{822}
\]
这里 \(i^{\rm ren}_{b,\sharp}A=i_{b,\sharp}(A\otimes\delta_b^{-1/2})[-d]\)，\(\delta_b\) 直接用 [HHS 定义 2.2.3](https://arxiv.org/pdf/2409.07363#page=12)，不把 \(\delta_B\) 和 \(\delta_b\) 混用。(822) 也适用于 \(A=\Lambda_{\mathfrak m_t}\) 或 \(A=\Lambda/\mathfrak m_t^n\) 代替 \(\Lambda[1/h]\)。不要求深 HN 有界，亦不要求 \(t\) 满足绝对值条件。

## 1　环面次数、平移和矩阵

在 \(i^T_{1,!}\Lambda\) 上用 \({\rm Eis}_{B,!}\)。[HHS 推论 2.2.1(1)](https://arxiv.org/pdf/2409.07363#page=12) 给 \(i_{1,!}^G I\)。由 L300 (599)，
\(T_W i_{1,!}^G I\) 有有限过滤，按权 \(\eta\) 标号，分次为
\[
        {\rm Eis}_{B,!}\, i_{-\eta,!}^T\Lambda
                                      \otimes W_\eta,             \tag{823}
\]
而 \(F\) 在此分次为施于母输入的 \(f_\eta\)。

详述几个约定。靶盘框中源格到靶格的相对位置，对环面是 \(\eta(\xi)\)。由 L368 (739) 输出的 Kottwitz 标号为 \(-\eta\)。L300 在此靶框直接用 \({\rm CT}^{\rm loc}_B[\deg_B]\)，无需两次换脚。按 [FS VI.1.8、VI.3.1、VI.7.13](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf)，源格在靶标准格的次数正是 \(\eta\)，故去掉局部 CT 的归一化给移位 \([-\langle2\rho_B,\eta\rangle]\)。另一方面 [HHS 命题 2.1.2、定义 2.1.4、2.1.7](https://arxiv.org/pdf/2409.07363#page=10) 在 \(-\eta\) 分支给 \({\rm IC}_{{\rm Bun}_B}\) 的同一平移。母输入 \(\delta_B^{1/2}\) 经修改搬到母输出，正是 IC 的字。因此 (823) 左右没有多余的平移。

矩阵在环面端计算。取固定几何腿，逐坐标由指定除子丛将环面丛从分支 \(0\) 送到 \(-\eta\)，等价于 \(T(k)\) 模的恒等搬运。对展开 \(f\) 所用的分腿选同一几何刚化，按张积兼容取其各次幂。L300 §4 给分腿和融合的自然性。L328 §1 的两未歧中央扭在此相消。该论证只需在一份平凡环面字及其归一诱导上用标量游程核实总扭。局部 CT 的对偶包含若差共同内共轭，则按该共轭把权槽识别回 \(W_\eta\)，\(f\) 的等变性使矩阵同步识别回来。

对 \(\Lambda\) 不需假设普适 Weil 作用是某个纤维函子。任一分腿在母输出上的矩阵属于
\({\rm End}_{T(k)}^0(\Lambda)\otimes{\rm End}(W_\eta)
=\Lambda\otimes{\rm End}(W_\eta)\)。
对 \(\Lambda\to L_u\) 的每个有限阶未歧字商，按 [FS IX.6.5](https://people.mpim-bonn.mpg.de/scholze/Geometrization.pdf) 的环面计算及上述归一化，代值为 \(f_\eta(u)\)。这些点 Zariski 稠密，所以整矩阵为 \(f_\eta\)。同一论证适用于各个 \(f\) 的任意固定展开。对商模及局部化的版本，由自然性及环面端的直和相容逐个生成元验证。故 (823) 对所需的母系数均成立。

## 2　只取直和项

若三角中两端各被某个可交换自同态环的元素所杀，则中间被两元素之积所杀。确右端的零性使该自同态经左端分解，再作另一元即为零。由 Cayley–Hamilton 逐层应用得
\[
                (F-a)D_0(F)=0
\]
在整物及各过滤段上成立。\(D_0(X)-h\) 被 \(X-a\) 整除，故 \(e^2=e\)。在 \(-\lambda\) 权分次上 \(e=1\)，其他分次上 \(e=0\)。取直和项或取望远镜，比较唯一保留的分次即可。同构由过滤的实际箭头给出。

最后 \(\lambda\) 正则占优，[HHS 推论 2.2.14](https://arxiv.org/pdf/2409.07363#page=16) 中的 \(M\) 与 \(G_b\) 都是 \(T\)，故
\({\rm Eis}_{B,!}\,i_{\lambda,!}^T=i_{b,\sharp}^{\rm ren}\)。
得 (822)。若自始用相反的 \(\bar B\)，同一 \(\lambda\) 反占优，则 [HHS 推论 2.2.5(1)](https://arxiv.org/pdf/2409.07363#page=14) 直接给
\[
  e\,T_W i_{1,!}^G(i_{\bar B}^G A)
         \simeq i^{\rm ren}_{b,!} A\otimes W_{-\lambda}.           \tag{824}
\]
此处用同一 \(b=\lambda(\varpi)\) 的实际中心化子作 \(G_b=T\)，避免另以对面占优代表计算产生一次 \(w_0\) 搬运。下条将给比较 (822)、(824) 的具体含义。
