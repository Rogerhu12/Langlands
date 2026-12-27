# R81　任意旧点的正负切维差与有序交织阶数

沿 R80。取 \(\mathfrak a^\vee\) 中出现母外权的一条实直线，取 \(\alpha(\beta)>0\) 的方向，令 \(\mathfrak n\) 为 \(\operatorname{Lie} L\) 中 \(A\) 权在此开射线上的直和，\(\mathfrak n^-\) 为反向。全局 \(\beta=-\mu+0^+b\) 的首项正是 SG83 §1 的 \(d\)，因 R60 的 \(a=\sqrt q\) 用正次幂，而实际正实幺根参数按 \(Q^{-s}\) 读，换算为 \(s=d/2\)。首项为零的方向也用同一微扰。令 \(\xi=u|_I\)，保留全部有限惯性，\(t=u(F)Q^{-x}\)，\(Q\) 为当地剩余基数。\(N\) 是原 Deligne 降元。置
\[
             h_c(W)=\dim (W^\xi)^{t=c},
         \qquad h_c^N(W)=\dim(W^\xi\cap\ker{\rm ad}N)^{t=c}.
\]
每个 \(W\) 按所需的 \(\xi,t\) 稳定；第二种记法只给同时保 \(N\) 作用的空间使用。对固定位置 \(w\) 用 R80 的 \(Q',D'\)，取相应反幺根 \(\bar{\mathfrak u}'\)。令
\[
  X=\mathfrak n\cap\mathfrak u',\qquad
  Y=\mathfrak n\cap\bar{\mathfrak u}',\qquad
  L_{w,\alpha}=h_{Q^{-1}}(X)+h_Q(X)-2h_1(X).
\]

## 1　几何端的等式

若 \(m_{\pm\alpha}\) 表 (80.5) 在正负**整条开射线**上的带号重数和，则
\[
       \boxed{\quad
         m_\alpha-m_{-\alpha}
            =L_{w,\alpha}+h_1^N(\mathfrak n)-h_Q^N(\mathfrak n).
              \quad}                                                         \tag{81.1}
\]
\(D'\subset\widehat M\) 意味着 \(\mathfrak n=X\oplus Y\)，反射线相应两项与 \(Y,X\) 对偶，因可用不变型。\(N\) 不必保持 \(X,Y\)。记 \(U_\pm\) 为 \(U\) 的两射线部分，直接由 (80.5)
\[
 \begin{aligned}
 m_\alpha&=h_1(Y)+h_{Q^{-1}}(X)-h_{Q^{-1}}(\mathfrak n)+\dim U_+,\\
 m_{-\alpha}&=h_1(X)+h_Q(Y)-h_Q(\mathfrak n)+\dim U_- .
 \end{aligned}
\]
有限惯性取不变后仍有完美配对。由 \(V/U=[\mathfrak h,N]\)，
\[
 h_1(\mathfrak n)-h_{Q^{-1}}(\mathfrak n)+\dim U_+
                =h_1^N(\mathfrak n).
\]
反射线商的对偶为 \(t=Q\) 且与 \(N\) 通勤的正射线空间，故 \(\dim U_-=h_Q^N(\mathfrak n)\)。相减即得。这是 T69 (2) 的含野版本。此处保留普通切维，绝不能把 \(\xi\) 换成含 \(\dot\omega\) 的更大群。

## 2　实际分级上的等式

令 \(\widehat C'\subset D'\) 为搬运后的超尖母。按 SG93 §3 在 \(w\) 位置对齐实际精确超尖支撑，将 \(Z(\widehat C')^\circ\) 的实扭坐标记成 \(E\)，其上原点是纯幺正的 \(\tau'\)，实际点为 \(\eta\)。\(A\subset Z(D')^\circ\subset Z(\widehat C')^\circ\)。在 \(E^\vee\) 每一条有非零 \(A\) 限制的相对根直线上，按此限制在 \(\beta\) 上为正定向。用 \(\theta\) 表分级反射根系中该线的正约化根，参数为 \(k_\theta>0\)。则
\[
  \boxed{\displaystyle
    L_{w,\alpha}=
      \sum_{\substack{\theta|_{\mathfrak a}\in\mathbb R_{>0}\alpha\\
                     \theta\ \text{在搬运后的测试旗幺根中}}}
        \left(\mathbf1_{\theta(\eta)=k_\theta}
             +\mathbf1_{\theta(\eta)=-k_\theta}
             -2\mathbf1_{\theta(\eta)=0}\right).}                             \tag{81.2}
\]
「在幺根中」按同方向的全部绝对根理解。由于 \(D'\) 为由 \(Z(D')^\circ\) 决定的母，射线限制非零时，这些根对测试旗同号。限制方向不同但共线的各 \(\theta\) 独立相加，不再乘限制的格指数。

证明。在该相对根直线上取 \(Z(\widehat C')^\circ\) 的正射线权空间总和 \(X_\theta\)。把 \(\eta\) 沿正交于此墙的实（复化）坐标变为变量。以 \(t(\eta)\) 记超尖头的半单 Frobenius 扭此实部。由于 \(X_\theta\) 在 \(Z(\widehat C')^\circ\) 上的各权非零且同向，任一点处
\[
 h_{Q^{-1}}(X_\theta)+h_Q(X_\theta)-2h_1(X_\theta)
\]
恰为下式在一点的零阶数（极点为负），式中 \(a\) 遍历 \(\xi\) 不变部上 \(t(\eta)\) 的全部本征值，计重数：
\[
        \prod_a\frac{(1-Q^{-1}a)(1-Q^{-1}a^{-1})}
                          {(1-a)(1-a^{-1})}.
\]
各因子的过零在该直线上是横截的，重数来自本征重数。幺正相位非一不贡献。将 \(X_\theta^u\) 按超尖头的 Deligne 三元组分成串，逐串消去相邻项，所得除子正为 L12 (52) 秩一 Plancherel 函数的**相反**除子。这里 \(X_\theta\) 的整个串均可取，因为是相对于 \(\widehat C'\) 的外部表示，三元组在 \(\widehat C'\) 内。原头与此超尖头的半单量一致：母 \(D'\) 的精确支撑固定，归诱保半单头，且整个正反幺根及 \(A\) 权按 \(D'\) 表示计算。故这种在 \(D'\) 内的搬运不改变所求和。

由 L12 §1 所用的实际 Plancherel 输入及秩一有理式，若无分级反射根则此实切片无零极。否则在 \(\theta(\eta)=0\) 是二阶零，在 \(\pm k_\theta\) 各为一阶极，其余实点无零极。亦即本节的反除子正给 (81.2) 中一项。这里按单一约化相对方向取一次实际秩一因子，倍根已在此前的整个 \(X_\theta\) 中计入。最后把所有可贡献方向相加便得 (81.2)。

在 SG91 §3 的右模约定下，原正室取测试旗的反面。SG93 (93.7) 的 \(w^{-1}\theta<0\) 因而恰为搬运后测试旗含该正射线的条件，且其 \(m_\theta(\eta)+m_{-\theta}(\eta)\) 正是 (81.2) 的括号。若为适应 \(\beta\) 对根系作一次共同共轭，则只搬运两边的标号。这样在齐次图附近，即使数条根同时退化，同一个 \(w\) 的全部负半空间系数都是同一份 (80.5) 给出的第一项。联合计算还使用 SG93 的长度过滤和 T77 的齐次箭头；只知每条墙上的行列式阶数不能得到这一点。

## 3　尚待合并的项

(81.1) 余下的 \(h_1^N-h_Q^N\) 与 \(w\) 无关，来自用普通全域交织时删掉该处球因子的修正。若全局正实方向在此射线上严格正，T69 §3 的消去适用；在正实方向为零时第二个端点仍由权界排除，但完整 \(L\) 函数的分子分母边界项要一并计算。以下将用中间延拓的对偶性把这些端点与 R72 (72.3) 的一次切空间合并。
