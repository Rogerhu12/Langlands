# P072　任意有限长表示的循环扭主项公式

令 \(k\) 为局部函数域，\(G/k\) 分裂连通约化且中心为环面，\(L/k\) 为任意有限循环可分扩张，生成元 \(\theta\)。取 \(\pi\) 为 \(G(L)\) 有限长光滑容许表示，\(A\pi(g)=\pi(\theta g)A\)。取 \(k\) 上导子为 \(\mathcal O_k\) 的加法字 \(\psi\)，用钉扎及 \(\psi\circ\operatorname{Tr}_{L/k}\) 取 \(N(L)\) 上非退化字 \(\Psi\)，记
\[
                       w_A=\operatorname{tr}(A\mid\pi_{N,\Psi}).
\]
在其余不变对偶上即 \(\lambda\mapsto\lambda\circ A\) 的迹。令 \(z\) 为任意在 Lie 代数原点处到群幺元的解析坐标，微分恒等。对 \(F\in C_c^\infty(\mathfrak g(L))\) 记
\[
        f'_m(g)\,dg=(X\mapsto z(\varpi^m X))_*(F(X)dX),\qquad
        F_0(Y)\,dY=(\operatorname{Tr}_{L/k})_*(F(X)dX).
\]
各根及环面加性坐标取整数环体积一，\(K_k\) 上取概率。令 \(d=|\Phi^+|\)，\(c_k=q^{-d}|(G/B^-)(\mathbf F_q)|\)。

**定理。** 在 [P002](P002-building-trace.md) 所用的楼分解及标准 Jacquet 模理论下，
\[
      \boxed{\quad
        \lim_{m\to\infty}q^{-md}\operatorname{tr}(\pi(f'_m)A)
                = w_A\,c_k\int_{K_k}\int_{\mathfrak b^-(k)}
                         F_0(\operatorname{Ad}(h)Y)\,dY\,dh .
                        \quad}                                     \tag{72.1}
\]
无需 \(p\) 足够大、循环阶与 \(p\) 互素、准对数或幺正性。包括 \(L=k\) 的普通迹。该论证给出缩放极限，不使用全特征标展开。

## 1　傅里叶侧的余切积分

可固定 P062 的乘积坐标，因为任意两份坐标在缩放后的变换于固定紧集上一致趋向恒等，Jacobian 的绝对值最终为一，紧支局部常值密度最终不改。若 \(G\) 是环面，用有限维性及光滑性直接得式。以下记
\[
              \mathfrak c=(\mathfrak b^-)^\perp\subset \mathfrak g^\vee,
                   \qquad \mathfrak c^\circ=
                  \{Y\in\mathfrak c\,:\,Y(X_{\alpha_i})\ne0\ \forall i\}.
\]
在 \(\mathfrak g(k)\) 和对偶用 \(\psi\) 作 Fourier 变换，负号取在正变换。由 [P071](P071-truncation-polynomials.md)，极限存在并由 (71.1) 表示。对其中 \(H_h\) 用非简单正根的 Fourier 反演，
\[
               \widehat H_h(z)=\int_{Y\in\mathfrak c(k),\
                                                   Y(X_{\alpha_i})=z_i}
                                   \widehat F_0(\operatorname{Ad}^*h\,Y)
                                                \,dY_{\rm high}.
\]
确对 \(F_0\circ\operatorname{Ad}h\) 先积掉 \(\mathfrak b^-\) 等于对偶变量在其上取零，再把较高正根坐标置零等于对偶方向积分，所得即所写公式。各坐标对偶量均以整数环为体积一。

余切丛
\[
             \mathcal X=G(k)\times^{B^-(k)}\mathfrak c(k)
                         =T^*((G/B^-)(k))
\]
上取余切体积 \(d\Omega\)，在任意坐标中为底与对偶纤维的乘积量。此量 \(G(k)\) 不变，因底坐标微分与纤维的逆转置具有互逆的 Jacobian。P070 的残余胞腔里，底点代表 \(h=h_0n(y_0)\)，纤维代表 \(Y\in\mathfrak c(k)\)，有
\(d\Omega=dy_0\,dY\)，
因为 \(n^{-1}dn\) 的根坐标矩阵三角且对角为一。亦即底为 \(c_k\) 倍的 \(K_k\) 旗概率，纤维为上述加性量。

令 \(\mathcal X^\circ=G(k)\times^{B^-(k)}\mathfrak c^\circ(k)\)，其补集为零测集。写
\[
                \rho([h,Y])=\operatorname{Ad}^*h Y,\qquad
                a([h,Y])=D((v_k(Y(X_{\alpha_i})))_i)
                                             \quad(h\in K_k).
\]
\(a\) 在 \(\mathcal X^\circ\) 上良定，因负 Borel 紧整点对各正简单根向量模 \(\mathfrak b^-\) 只作单位缩放。由 P071 的多项式增长，\(a\,d\Omega\) 局部有限，且在 \(\rho^{-1}(C)\) 上绝对可积，对任意紧 \(C\subset\mathfrak g^\vee(k)\) 成立。确 \(h\) 紧使 \(Y\) 有界，各简单坐标赋值在固定下界以上有指数衰减。故 (71.1) 化为
\[
                 \int_{\mathcal X^\circ}\widehat F_0(\rho(x))
                                                      a(x)d\Omega(x). \tag{72.2}
\]

## 2　唯一 Borel 与不变性

原迹在 \(G(k)\) 共轭下不变，因为 \(\theta\) 在该群上恒等。对每个固定 \(g\in G(k)\)，共轭在缩放后的坐标中一致趋向 \(\operatorname{Ad}(g)\)，如 §1 所述使密度最终等于相应线性换元。迹推前与该线性作用相容，且
\(F\mapsto F_0\)
满射，确取迹的 \(k\) 线性截面并在核上取任一紧支局部常值的概率密度即可。于是 (72.2) 给出的 \(\rho_*(a\,d\Omega)\) 对全部 \(G(k)\) 不变。这里用 \(\det\operatorname{Ad}=1\) 及 Fourier 反演。

关键是 \(\rho\) 在 \(\mathcal X^\circ\) 上单射，即使 \(p\) 为坏素数也成立。若 \(Y\in\mathfrak c^\circ\) 且 \(Y\) 杀掉 \(\operatorname{Ad}(g)\mathfrak b^-\)，写
\(g=b^-\dot v b_1^-\)。
将左负 Borel 移到 \(Y\) 上，它仍属于 \(\mathfrak c^\circ\)。若 \(v\ne1\)，一个左下降给出
\(\operatorname{Ad}(\dot v)\mathfrak b^-\)
包含一条正简单根线，矛盾。故 \(g\in B^-(k)\)。这证明单射，未要求对应的几何态射可分。

由单射和等变性，推出 \(a\,d\Omega\) 在 \(\mathcal X^\circ\) 上也不变。确对其中任一紧集 \(C\)，其像为紧 Borel 集，在 \(\mathcal X^\circ\) 内原像恰为 \(C\)，搬运后亦然。故两份局部有限测度在所有紧集相同。由 \(d\Omega\) 不变且 \(a\) 局部常值，\(a\) 逐点不变。在基旗处，\(T(k)\) 可独立缩放全部简单坐标，因中心为分裂环面而 \(T\to T_{\rm ad}\) 有截面。函数 \(a\) 只读各简单坐标赋值，故必须为常数 \(c\)。不需要证明整个余切正则部分是单一有理轨。

## 3　校准常数

取 \(a=c\) 回代 (72.2)，在整个 \(\mathfrak c(k)\) 上用 Fourier 反演得
\[
                   c\,c_k\int_{K_k}\int_{\mathfrak b^-(k)}
                                     F_0(\operatorname{Ad}(h)Y)\,dY\,dh .
\]
用 [P069 §3](P069-twisted-congruence-calibration.md) 的一份显式 \(F\)，此式为 \(c\,q^{-2d}\)，而 (69.1) 给 \(w_A q^{-2d}\)。于是 \(c=w_A\)，证毕。

作为独立校验，超尖情形由 P061–063 的矩阵系数积分直接得到，普通温情形由 P064–067 的幺根平均得到。这里 P068 的维数论证在使用 P066 (66.1) 时只取超尖诱导，不需 P067。
