# L419　交换对换基保留一个循环商的生成元陪集

给 R305 与对数权法一个自扭版本。它对任意有限群成立，本条不使用几何输入。

## 1　公式

设 \(H\) 有有限维复表示 \(V\)、二余圈 \(\kappa\)，以及满射
\[
                         q:H\longrightarrow C_e,\qquad A=\ker q.
\]
\(e=1\) 也允许。对 \(xy=yx\)，在扭群代数中写
\(e_y e_x e_y^{-1}=b(x,y)e_x\)。定义
\[
 \ell(\lambda)=
     \begin{cases}\log|1-\lambda|,&\lambda\ne1,\\0,&\lambda=1,\end{cases}
        \qquad
 \ell_V(x)=\sum_{\lambda\in{\rm Spec}(x|V)}\ell(\lambda).
\]
说 \(q(x)\) 原始，指它生成 \(C_e\)。若 \(q(x),q(y)\) 共同生成 \(C_e\)，对 \(n\ge1\) 写
\[
   c(n,x)=\gcd(n,e/{\rm ord}(q(x))),\quad
             R_e(n)=\prod_{p\mid e,\ p\nmid n}\frac{p}{p+1},
\]
所有 \(p\) 均跑素数。用 \(\Lambda(c)\) 为 von Mangoldt 函数。令
\[
  f_e(n,c)=R_e(n)\begin{cases}
     \displaystyle\log n+\sum_{p\mid n,\ p\nmid e}
                         \frac{\log p}{p-1},& c=1,\\[4pt]
     \displaystyle \frac c{\varphi(c)}\Lambda(c),& c>1 .
  \end{cases}
\]

则
\[
 \boxed{\ \sum_{\substack{xy=yx\\ q(x)\ {\rm 原始}}} b(x,y)\ell_V(x)
   =\sum_{\substack{xy=yx\\ \langle q(x),q(y)\rangle=C_e}}b(x,y)
       \sum_{\lambda\in{\rm Spec}(y|V^x)}
            f_e({\rm ord}(\lambda),c({\rm ord}(\lambda),x)).\ }    \tag{874}
\]
所有特征值按重数。右端只涉及 \(V^x\ne0\) 的项。\(e=1\) 时权为
\(\log n+\sum_{p\mid n}\log p/(p-1)\)。把 \(e=1\) 且 \(\ell\) 对所有特征值均取一的版本按下述同一计算做，即得 R305。

## 2　证明

只需对 \(\langle q(x),q(y)\rangle=C_e\) 的有序交换对作 R305 的 \({\rm SL}_2(\mathbf Z/m)\) 换基平均，\(m=\exp H\)。因为另一端没有其它来源，且 \(b(x,y)\) 在每次换基保持。固定一对，同时对角化。在一根共同特征线上用
\[
       L=(\mathbf Z/m)^2,\quad
       \chi:L\longrightarrow\mu_n,\quad \psi:L\longrightarrow C_e
\]
表示该线的特征值及商值，均取为满。写
\(c=[C_e:\psi(\ker\chi)]\)。
则 \(c\mid n,\ c\mid e\)。\((\chi,\psi)\) 的像是两个循环群沿阶 \(c\) 公共商的纤维积。确 \(\psi\) 投到此商后经过 \(\chi\) 且满，给该描述。

取换基的两行 \(r,r'\)。第一行在本原行中均匀，故 \(\chi(r)=1\) 的概率为 \(1/\Psi(n)\)，
\(\Psi(n)=n\prod_{p\mid n}(1+1/p)\)。
发生此事时 \(\chi(r')\) 恰有阶 \(n\)，且
\[
   \psi(\ker\chi)=\langle \psi(r),\psi(r')^n\rangle,\qquad
          c=\gcd(n,e/{\rm ord}(\psi(r))).
\]
后一式需保留 \(n\)，因为 \(\psi(r)\) 并非总能生成整个 \(\psi(\ker\chi)\)。故 (874) 右端每根线平均为 \(f_e(n,c)/\Psi(n)\)。

现在计算左端每根线的平均。先在全 \(L\) 中均匀取点 \(r\)，暂不要求本原。原始 \(\psi(r)\) 的概率为 \(\varphi(e)/e\)，在此条件下，\(\chi(r)\) 均匀分布于在阶 \(c\) 商上原始的元素。记此时 \(\ell(\chi(r))\) 的平均为 \(L(n,c)\)。由
\(\prod_{\lambda^{n/c}=a}(1-\lambda)=1-a\)
和圆分多项式在一处的值，
\[
 L(n,1)=\frac{\log n}{n},\qquad
       L(n,c)=\frac{c}{n\varphi(c)}\Lambda(c)\quad(c>1).
\]
后一圆分值直接由 \(\log c=\sum_{d\mid c,\ d>1}\log\Phi_d(1)\) 反演。第一式在 \(n=1\) 给零。

令 \(P_m=\prod_{p\mid m}(1-p^{-2})\)。用 Möbius 反演取本原行，\(\psi(r)\) 原始使两坐标公因子与 \(e\) 互素。当 \(d\mid m,\ \gcd(d,e)=1\)，在 \(dL\) 上均匀代值即将特征和商值同取 \(d\) 次幂，商阶及 \(c\) 均不变。故所求平均为
\[
 \frac{\varphi(e)}{eP_m}
      \sum_{\substack{d\mid m\\(d,e)=1}}
          \frac{\mu(d)}{d^2} L\big(n/\gcd(d,n),c\big).
\]
剔除 \(p\nmid ne\) 的公共因子，剩余乘以 \(\Psi(n)\)。对 \(p\mid n,\ p\nmid e\)，Möbius 和与 \(L\) 分母中的 \(n/\gcd(d,n)\) 给出因子 \(1-p^{-1}\)，恰被 \(\Psi(n)/n\) 和 \(P_m^{-1}\) 的此处因子抵消。在 \(c=1\) 的对数上还多出 \(\log p/(p-1)\)。每个 \(p\mid e\) 的因子为 \(p/(p+1)\)，若 \(p\mid n\) 则被 \(\Psi(n)/n\) 抵消。合起来正是 \(f_e(n,c)\)，证得 (874)。

附 \(\texttt{twlogtest.py}\) 按 \(\psi(i,j)=i\bmod e\) 枚举 \(1\le m\le25\) 的全部 \(e\mid m\) 与 \(\chi\)，共 \(22559\) 个数值核对，计算只供核查公式。

## 3　由真子空间恢复伪行列式

对每个非零 \(F=V^x\) 记
\[
 \begin{split}
 H_F&=\{g\in H:g|_F=1\},\quad A_F=A\cap H_F,\quad N_F=N_H(F),\\
 \mathcal Z_F(r)&=\big(\mathbf C_\kappa[H_F]_{q=r}\big)^{A_F}
                    \qquad(r\in C_e).
 \end{split}
\]
不变取内部共轭。给 \(b_0=yA_F\) 中 \(y\in N_F\)，取
\[
 \begin{split}
 T(F,r,b_0)&={\rm tr}({\rm Ad}(e_y)\mid\mathcal Z_F(r)),\\
 P(F,r,b_0)&={\rm tr}({\rm Ad}(e_y)\log_+\mathcal E_F
                                             \mid\mathcal Z_F(r)).
 \end{split}
\]
这里设 \(V\) 由整格给出，\(\mathcal E_F\) 为各齐次基 \(e_x\) 上乘 \(\det(1-x\mid V/F)\)。\(\log_+\) 在零值处规定为零。两个算子都保 \(A_F\) 不变部，且迹与 \(y\) 的代表无关。只需 \(P\) 在 \(r\) 原始处的值。

由这些数据决定
\[
       \prod_{\substack{[x]_A,\ q(x)=r_0\\
                   x\ {\rm 对}\ A\text{ 正则},\ V^x=0}}
                     \det(1-x\mid V),\qquad r_0\text{ 原始}.         \tag{875}
\]
此处对 \(A\) 正则指 \(b(x,y)=1\) 在 \(C_A(x)\) 上恒成立。

证明。写
\[
 D(F,r,b_0)=
    \sum_{\substack{z\in b_0,\ xz=zx\\V^x=F,\ q(x)=r}} b(x,z).
\]
同 R305，对各非零 \(F\) 按维数倒序，由
\[
 |A_F|T(F,r,b_0)=D(F,r,b_0)+
              \sum_{\substack{F'\supsetneq F\\b'\subset b_0}}
                                         D(F',r,b')
\]
求得全部 \(D\)。其中对空间和陪集本身取和。\(b_0\) 在 \(F\) 上的作用固定，且 \(q\) 值固定，故 (874) 的右端可求得。又
\[
  |A_F|P(F,r,b_0)=
      \sum_{\substack{z\in b_0,\ xz=zx\\ V^x=F,\ q(x)=r}}
                                    b(x,z)\ell_V(x).
\]
确若不动空间严格更大，行列式为零。若恰为 \(F\)，其商上的对数正是 \(\ell_V(x)\)。从 (874) 左侧减去这些非零 \(F\) 的量，仅余原始商值且 \(V^x=0\) 的和。

除以 \(|H|\) 即所有这类正则共轭类的行列式对数之和。确 \(q(x)\) 原始给 \(C_H(x)=C_A(x)\langle x\rangle\)，故 \(A\) 共轭类即 \(H\) 共轭类，正则条件相同。若 \(r_1,r_2\) 都原始，选 \(k\) 与 \(m\) 互素使 \(r_1^k=r_2\)。映射 \(x\mapsto x^k\) 给两组类的双射，保正则性及正行列式，因整格表示的行列式在相应圆分自同构下不变。故再除以 \(\varphi(e)\) 就是 (875) 的对数。

**必要输入。** \(e>1\) 时，仅知道每个 \(H_F\) 的通常简单模总数或其上置换迹不足以直接照套上述证明，所用的是 \(A_F\) 共轭不变的每个分次及相应的 \(y\) 迹。\(e=1\) 时自动化为通常中心和 R305 的数据。
