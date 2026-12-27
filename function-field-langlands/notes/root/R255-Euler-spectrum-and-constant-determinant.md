# R255　Euler 算子的谱及行列式常数时的普通正交

设 \(C^\circ=U\) 是环面，\(\mathfrak u=\operatorname{Lie}U,\ S=\pi_0 C\)，\(Q\) 表示 \(S\) 在 \(\mathfrak u\) 上的像。沿 R254 及 R245。在这一纤维的普通不可约系数空间上，取自伴算子 \(E\) 使
\[
                 \langle a,E b\rangle_{\rm ord}
                         =\operatorname{EP}(a,b).
\]
其本征值均属
\[
              \{\det(1-w|\mathfrak u): w\in Q\}.                 \tag{255.1}
\]
特别所有本征值均为非负整数。此处取值集合只给包含关系。证明沿 cc9b/R3340 §§2–3，给出所需的算子层表述。

## 1　平方可积支撑的自扩张

按实际支撑轨取代表 \((N_J,\delta)\)。按 R239、R253，\(\widehat N=C_D(U)\)，实际稳定子 \(W_\delta\) 在 \(\mathfrak u\) 上的作用来自 \(Q\)，无零墙。取
\[
       I=i_N^J\delta,\qquad
          A={\rm End}_J I=\mathbf C_\kappa[W_\delta],
\]
取幺正交织基 \(J_w\)。未歧字切空间 \(\mathfrak a_N\) 模高中心同 \(\mathfrak u\) 等变同构。固定高中央字 \(\eta\)，则
\[
   \bigwedge{}^*\mathfrak a_N\otimes A
         \ \xrightarrow{\sim}\ {\rm Ext}^*_{J,\eta}(I,I),
                 \qquad v\otimes a\longmapsto j(v)a,              \tag{255.2}
\]
其中 \(j\) 为 R245 自扩张的归诱。不同实际支撑轨的 Ext 全零。确用第一伴随的导出式，Jacquet 上非幺正指数按中央字分离。由 R254 §1，其余为平方可积件的直和。沿 R245 (245.1) 取 Ext，仅同支撑轨的同一份 \(\delta\) 有贡献，出现 \(|W_\delta|\) 次。各次由 \(\operatorname{Hom}(r_N I,\delta)\) 的基上拉即可，此即 (255.2)。

右 \(A\) 在第二因子右乘，左 \(J_w\) 在两因子分别以 \(\bigwedge w,J_w\) 作用。为核对后一项，将 \(\delta\) 作未歧双数扭。按一条约化路径作秩一交织，在所取幺正点无零墙，Plancherel 标量正则非零，故正反交织在该点附近正则可逆。确逐紧开层的秩一有理矩阵只依一变量，幺轴上的伴随复合给一致有界性，排除该点极点，反向复合给逆。逐步合成并用固定的母同构，得到 \(I_z\to I_{wz}\) 的局部可逆族，专门化处可调到 \(J_w\)。于是在一次扩张上 \(J_w j(v)J_w^{-1}=j(wv)\)，乘积给全部次数。

## 2　谱与正交

给每一实际组成 \(\pi\) 令 \(\alpha_\pi\) 为 \({\rm Hom}_J(\pi,I)\) 的射影特征标，乘子 \(\kappa\)。沿普通系数线性延拓。由 (255.2) 按 \(A\) 双模取重数，\(\operatorname{Ext}^i_{J,\eta}(\pi,\pi')\) 的维数为 \(\alpha_{\pi'}\) 在 \(\bigwedge^i\mathfrak u\otimes\alpha_\pi\) 中的重数。该重数对称，因为外幂为实自对偶。故按支撑正交直和，在每轨上
\[
 \begin{aligned}
 \langle b,b'\rangle_{\rm ord}
     &=|W_\delta|^{-1}\sum_w\overline{\alpha_b(w)}\alpha_{b'}(w),\\
 {\rm EP}(b,b')
     &=|W_\delta|^{-1}\sum_w\det(1-w|\mathfrak u)
                            \overline{\alpha_b(w)}\alpha_{b'}(w).
 \end{aligned}
\]
第一式是同乘子的 Schur 正交。乘以普通类函数保持射影类函数空间，故得 (255.1)。

由 R244，每一 \(V_s\ne1\) 的列 \(X_s\) 被 \(E\) 杀掉，因为由真母诱出。椭圆列之间由 R246 逐项正交且正范数，合 R239 的全基可知核正好是前一批列的张成。R254 的真弱常数项消失使两批列在普通内积下正交。因此 \({\rm im}(E)\) 为全部椭圆列的张成。

若 \(Q\) 的所有无非零不动向量的元素有**同一**行列式 \(\det(1-w)=d>0\)，则 \(E\) 在像上等于 \(d\)，故
\[
     \langle X_s,X_t\rangle_{\rm ord}
             =\mathbf1_{s=t}|C_{\bar S}(\bar s)|                 \tag{255.3}
\]
对全部椭圆列成立。若没有此种元素则没有椭圆列。其它列由 R254 §3 沿各真母归纳。只须在每一实际所用母上检查同一常数条件，可以随母改变。本条不要求 \(S\) 交换。

## 3　两条推论

* 若 \(S/\bar Z\) 是初等交换二群，所有实际母相应的商也是其子群，因中央化一份环面的连通分支在 \(C^\circ\) 中连通，剥去中央方向如 R254 §3。作用只有特征值 \(\pm1\)，故每层皆可取 \(d=2^{\dim U}\)。加上 R253，这给任一此种纤维的全表普通正交。
* 一般也有 \(\sum_\pi k_\pi^2=|\bar S|\)。可用 R253 先降到环面情形。若 \(U=1\) 用 R246。否则单位列在 R254 §3 用最小母，此母上平方可积，故仅需该母的 R246，无需其它非单位列的行列式常数条件。
