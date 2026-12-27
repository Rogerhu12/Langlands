# T346　互素回程的两个实际单位传递

T345 的局部配对中，R350 只需未歧球单位及分歧处的充分深紧开单位。这里另写一份不带泛字符的证明。分歧深格省去自对偶正规基的要求。使用实际有理轨积分，不乘判别式。以下 \(J/k\) 分裂半单，\(k\) 为局部函数域，\(L/k\) 循环可分，\(\theta\) 生成，次数 \(l\) 与 \(m=|W(J)|\) 互素。非平凡根系下 \(l\) 自动奇，但以下深单位构造不使用奇性。

对普通强正则 \(t\) 写 \(T=Z_J(t)\)。扭标记用 \(d\in J(L)\) 且有序积与 \(t\) 在 \(J(L)\) 共轭。在下文各实际相遇的扭轨里 \(t\) 是 \(T(L)\to T(k)\) 的范数，故由 T345 的局部唯一性，这是相应有理扭轨。固定同一 \(T(k)\) 的 Haar，扭侧用上述共轭所诱导的识别。两组测试均为相应紧开群 \(K,K'\) 的概率单位，结论为
\[
 \int_{T(k)\backslash J(k)}\frac{1_K(g^{-1}tg)}{\operatorname{vol}(K)}\,dg
 =
 \int_{T(k)\backslash J(L)}
       \frac{1_{K'}(g^{-1}d\theta(g))}{\operatorname{vol}(K')}\,dg .
                                                               \tag{346.1}
\]
扭侧商记号指按搬运后的扭中央化群。若 \(L\) 换成诱导代数，先按循环顺序卷积合并成一支。等式中不需要额外 \(l\) 或 \(|l|_k\) 因子。


## 一　未歧扩张的球概率单位

取分裂整模型的 \(K=J(O_k), K'=J(O_L)\)。用 [Kottwitz, *Base change for unit elements of Hecke algebras*, §§1–2](https://www.numdam.org/article/CM_1986__60_2_237_0.pdf) 的格比较。为明确跨有理轨的识别，设 \(\breve k\) 是最大未歧扩张完备化，\(\Phi\) 为算术 Frobenius，\(\mathcal K=J(O_{\breve k})\)。令 \(\theta=\Phi^j\) 在 \(L\) 上成立，选整数 \(b,h\) 满足 \(lb-jh=1,\ m\mid h\)，可由 \((l,jm)=1\) 达到。

若 \(t\in K\)，取 \(C\in\mathcal K\) 满足 \(\Phi^l C=Ct^h\)。令
\[
               d=Ct^b\Phi^j(C)^{-1}.
\]
所用整 Lang 解存在，因为特殊纤维连通，逐次同余核为向量群，最后取完备极限。\(d\) 被 \(\Phi^l\) 固定。在 \(J(\breve k)\) 与 Frobenius 的半直积中，\(C\) 的共轭把
\[
            (t^h\Phi^l,t^b\Phi^j)\quad
                  \text{变为}\quad(\Phi^l,d\Phi^j).
\]
左边两元生成 \(t,\Phi\) 所生成的群，因整数矩阵行列式为单位。因此 \(N_\theta d=CtC^{-1}\)。


需要把 \(C\) 修正到 \(J(L)\)。取 \(T\) 的 Galois 分裂域 \(K_1/k\)，次数 \(s\mid m\)。\(t\) 在 \(T\) 中有界，因其在一忠实表示的全部特征值为单位，所用权生成 \(T\) 的整特征格。故 \(t^{-h/s}\) 在 \(K_1\) 的分裂坐标上为单位。在
\[
                 \operatorname{Res}_{O_{K_1}/O_k}\mathbb G_m
\]
的各坐标上解整 Lang 方程，得到 \(B\in T(K_1\otimes_k\breve k)\) 满足 \(\Phi^l B=B\,t^{-h/s}\)，这里 \(\Phi^l\) 仅作用在第二因子。该整模型光滑且特殊纤维连通，因为剩余域环面连同逐层主单位的向量群连通。取环面范数 \(z=N_{K_1\otimes\breve k/\breve k}B\) 得
\[
          \Phi^l z=z\,t^{-h},\qquad C z\in J(L).
\]
故有序积在 \(J(L)\) 中就是 \(t\) 的共轭。搬运扭中央化环面时 \(C\) 与 \(Cz\) 给同一映射。

反向若 \(d\in K'\)，两元 \(V_0=\Phi^l,V_1=d\Phi^j\) 交换。取
\[
              X=V_0^{-j}V_1^l,\qquad Y=V_0^b V_1^{-h}.
\]
\(X\in\mathcal K,\ Y\in\mathcal K\Phi\)。用整 Lang 解使 \(Y\) 变为 \(\Phi\)，则 \(X\) 变为某个 \(t\in K\)。由逆矩阵可再用上一段给出 \(L\) 上有理共轭。这证明支撑相遇双向一致。


整 Lang 解还说明 \(\Phi^a\) 在 \(J(\breve k)/\mathcal K\) 上的不动格恰由相应未歧扩张的有理格给出。左乘 \(C\) 因而把 \(t,\Phi\) 的共同固定格与 \(\Phi^l,d\Phi^j\) 的共同固定格双射。它对 \(T(k)\) 等变，由上段中央化子的识别可知。两边积分均是对应格轨的稳定子体积倒数之和，故 (346.1) 成立。这里一切等式均针对单个有理轨。

## 二　任意循环扩张的深概率单位

现可有 \(l=p\)。假设 \(J\) 的整 Chevalley 李代数 \(\mathfrak j_O\) 上 Killing 形式完美，中央等源阶素于 \(p\)。只取 \(J\) 半单单连时，直接在它的单位支操作。取共轭等变整坐标
\[
 B(Q(g),Y)=\operatorname{tr}((\operatorname{Ad}(g)-1)
                                         \operatorname{ad}(Y)).
\]
\(dQ_1=1\)，其单位支逆记为 \(E_0\)，它在 0 有整形式幂级数，在充分小邻域上收敛。可用任意具有同样性质的共轭等变坐标代替。对于 \(g\) 在有限扩域中的任意点，只要 \(Z,\operatorname{Ad}(g)Z\) 都在所需收敛域，就有
\[
                E_0(\operatorname{Ad}(g)Z)=gE_0(Z)g^{-1}.
\]
确在取忠实矩阵表示以后，该等式逐齐次次数成立，因为它在形式完备化上是逆映射的唯一性。可在两端分别取极限，不需 \(g\) 有界。


取任意正规基 \(e_i=\theta^i e_0,\ 0\le i<l\)，以共同的标量调到 \(\sum_i e_i=1\)。这一步总能做，因为正规基各元线性无关，故和不为零，且和被 \(\theta\) 固定。记
\[
 U=\sum_i O_k e_i,\quad U'=\sum_{i=0}^{l-2}O_k e_i,\quad
 \Lambda=\mathfrak j_O,\quad \Lambda_U=\Lambda\otimes_{O_k} U.
\]
则 \(U^\theta=O_k,\ U=O_k\cdot1\oplus U'\)。对 \(\varpi\) 为下域素元与 \(j\) 充分大，取
\[
        K=E_0(\varpi^j\Lambda),\qquad
        K'=E_0(\varpi^j\Lambda_U).
\]
均为紧开群，且 \(K'\) 被 \(\theta\) 保持，\(K'\cap J(k)=K\)。确群律和取逆的线性项为加法和取负，其余项对任一给定的满格在统一充分缩小后严格落入下一层。这不要求 \(U\) 对乘法封闭。

令
\[
        F_0(X)=\prod_{i=0}^{l-1}E_0(e_i X),\qquad
        s(t)=E_0(e_0 F_0^{-1}(t)).
\]
此处 \(F_0\) 取 \(k\) 上的一个小邻域。各因子两两交换。可先对 \(\mathfrak j(k)\) 的正则半单 \(X\) 证明，因为均在 \(Z_J(X)\) 的极大环面中央化子内，见上面的等变性，再用稠密性。故 \(F_0\) 在 \(k\) 上取值，微分为恒等，充分缩小后可逆。\(F_0\) 及其逆也具有上述逐齐次等变性。


有 \(N_\theta s(t)=t\)，正则时 \(s(t)\in T(L)\)。对任意 \(g\in J(L)\)，两小点 \(t,t'\) 间满足
\[
 g^{-1}s(t)\theta(g)=s(t')
       \quad\Longleftrightarrow\quad
            g\in J(k),\quad g^{-1}t g=t'.                         \tag{346.2}
\]
正向先乘有序积得第二式，代回共轭等变性即得 \(\theta(g)=g\)，反向同理。注意对无界 \(g\) 只须两端的级数收敛。

写 \(a=E_0(Y),\ t=E_0(Z)\)，其中
\[
    (Y,Z)\in\varpi^j\Lambda_{U'}\times\varpi^j\Lambda .
\]
映射 \((Y,Z)\mapsto Q(a^{-1}s(t)\theta(a))\) 在原点的一阶部为
\((\theta-1)Y+e_0 Z\)。它是整格同构，矩阵的各列为正规基相邻差及首基元，行列式为单位，即使 \(p\mid l\) 亦然。充分缩小后高阶部严格收缩，故该图双射到 \(\varpi^j\Lambda_U\)。同理，由 \(U=O_k\cdot1\oplus U'\) 可知左乘图
\[
       (h,a)\longmapsto h a,\quad
       h\in K,\quad a\in E_0(\varpi^j\Lambda_{U'})
\]
双射到 \(K'\)。于是横截面在 \(J(k)\backslash J(L)\) 上单射，像 \(B_j\) 的商 Haar 体积为 \(\operatorname{vol}(K')/\operatorname{vol}(K)\)。确该商映射在横截面上发生重合时，所差的左乘元必须在 \(K'\cap J(k)\) 中。


现在任一命中上盒的扭轨均有代表 \(s(t)\)，\(t\in K\)。对这样的代表，(346.2) 与第一张图表明
\[
    g^{-1}s(t)\theta(g)\in K'
    \quad\Longleftrightarrow\quad
    g=h a,\quad h\in J(k),\quad h^{-1}t h\in K,\quad
                    a\in E_0(\varpi^j\Lambda_{U'}).
\]
其中分解唯一。先在 \(T(k)\backslash J(k)\) 积分，再对 \(B_j\) 积分，商体积给出 (346.1)。反过来，所有普通命中轨本来就有 \(s(t)\) 的明示代表，故两边支撑相遇的条件相同。

深格部分的特征要求可以只取 \(p\) 不除 Killing 形式的整判别式及所用等源阶，另保留 T345 的 \(p\nmid m\)。其余特征界和乘子选择互不依赖。若固定的是有限个实际表示，只须把 \(j\) 加大到 \(K\) 固定所需向量。和 R178 的泛字符上界不同，本条不需要非退化幺根字、Rodier 极限或主幂零元的任何小式。

