# P065　平方可积表示的 Whittaker 矩阵正交

沿 [P064](P064-square-integrable-estimates.md) 的 \(G/L,\pi\)，固定非退化 \(\Psi\)，写
\[
        Q_\Psi=\pi_{N,\Psi},\qquad
        H([v],[w])=\int_N \langle\pi(n)v,w\rangle\Psi(n)^{-1}\,dn.
\]
由 (64.2) 绝对收敛，左右平移变元给在余不变上的良定性。内积对第一变量线性。

**定理。** \(Q_\Psi\) 有限维，\(H\) 正定。对其任一线性算子 \(B\) 及光滑单位向量 \(v\)，有
\[
     d_\pi\int_{N\backslash\bar G}
            H(B[\pi(g)v],[\pi(g)v])\,d\dot g=\operatorname{tr}B.   \tag{65.1}
\]
特别 [P061 式 (61.2)](P061-twisted-Whittaker-trace.md) 对所有平方可积表示仍成立。确当有实施者 \(A\) 时，取 \(B\) 为 \(A\) 在 \(Q_\Psi\) 上的作用。

## 1　泛函的有限性与平方可积性

令 \(W_{\lambda,v}(g)=\lambda(\pi(g)v)\)，\(\lambda\) 为任意泛函。与 P061 §2 相同，对固定 \(v\)，若 \(g=a h\) 为 Iwasawa 代表，\(h\in K_L\)，则各简单坐标赋值 \(j_i=v_L(\alpha_i(a))\) 有统一下界。下面证明
\[
    |W_{\lambda,v}(a h)|\le C_{\lambda,v}\,
              \delta_B(a)^{1/2} q_L^{-\epsilon'\sum_i(j_i)_+} .    \tag{65.2}
\]
只需对有限多个紧群搬运向量证明，可把 \(a\) 的单位部分并入右侧。

设 \(a_i\) 的简单坐标除第 \(i\) 个为 \(\varpi_L\) 外全为一。取标准深度 \(s\) 足大使 \(K_s\) 固定 \(v\)。序列 \(e_{K_s}\pi(a_i^j)v,\ j\ge0\) 在有限维空间内由同一矩阵迭代，见 P064 §1。按 (64.1) 在任一坐标泛函上的估计，存在一首一递推多项式，根的绝对值全严格小于 \(\delta_B(a_i)^{1/2}\)。确先在平移张成的有限维序列空间上取移位，非零特征序列须满足同一指数界。

过到 \(N_i\) 的平凡 Jacquet 模后，此序列与 \(\pi(a_i^j)v\) 的像相同。由 P064 §2 的 Iwahori 分解，除 \(N_i\cap K_s\) 平均外各因子原已固定向量。这说明递推多项式 \(P_i\) 满足
\(P_i(\pi(a_i))v\in\pi(N_i)\)，
右边表示 Jacquet 核。取 \(N_i\) 中一个紧开群平均杀之。只要 \(j_i\) 足大，因该幺根内仅简单坐标 \(i\) 被 \(\Psi\) 看见，\(\Psi\) 对按 \(a\) 共轭后的整个平均群平凡。故
\[
                \lambda(\pi(a)P_i(\pi(a_i))v)=0 .
\]
门槛与其它坐标及 \(\lambda\) 都无关。逐个使用这组常系数递推，有限长初始区间决定全部值，多项式因子可由指数余量吸收，得到 (65.2)。同一初始有限值也决定整个泛函，因非零 \(v\) 生成 \(\pi\)。所以 \(Q_\Psi\) 有限维。Iwasawa 体积含 \(\delta_B^{-1}\)，故 (65.2) 给
\(W_{\lambda,v}\in\mathcal H=L^2(ZN\backslash G,\omega\Psi)\)。

非零泛函给出的映射是 \(\pi\) 到 \(\mathcal H\) 的等距嵌入乘常数。确拉回内积在每个紧开不变量上由有限维线性算子表示，这些算子由平均相容给出光滑模上的 \(G\) 自同态，再用 Schur 引理。极化给泛函空间上的正定内积，取其标准正交基 \(\lambda_a\)，使
\[
             \langle W_{\lambda_a,u}, W_{\lambda_b,w}\rangle
                                  =\mathbf1_{a=b}\langle u,w\rangle .
\]

## 2　核的两种表示

对光滑 \(u,w\) 和模 \(ZN\) 紧支光滑 \(F\in\mathcal H\)，置
\[
       (SF)(g)=d_\pi\int_{\bar G}
                     F(h)\langle\pi(h^{-1}g)u,w\rangle\,d\bar h .
\]
积分由 (64.2) 绝对收敛，先沿 \(N\) 积分即可。将 \(u\) 看为变量，\(u\mapsto SF\) 是 \(G\) 同态，评价于幺元给一个 \(\Psi\) 泛函，所以 \(SF\) 在各 \(W_{\lambda_a,u}\) 的张成中。下面证明
\[
                  SF=\sum_a\langle F,W_{\lambda_a,w}\rangle
                                             W_{\lambda_a,u}.       \tag{65.3}
\]
与 \(W_{\lambda_b,u'}\) 作内积，换元 \(g=h y\)，有迭代积分
\[
             d_\pi\int_{\bar G}\langle\pi(y)u,w\rangle
                         \langle F,R(y)W_{\lambda_b,u'}\rangle\,dy .
\]
这里 \(R\) 是右正则作用。为说明换序，原 \(h\) 模 \(ZN\) 在固定紧集，取有界代表。只须对这些代表一致估计
\[
            \int_{\bar G}|\langle\pi(y)u,w\rangle|\,
                                      |W_{\lambda_b,u'}(h y)|\,dy .
\]
在 \(h y\) 上作 Iwasawa，沿 \(N\) 积分由 (64.2) 及紧平移给 \(\ll\delta_B(a)^{1/2-\eta}\)。配 (65.2) 及 \(\delta_B(a)^{-1}\) 体积，在所有简单坐标有下界时取 \(\eta>0\) 充分小即绝对可和。故换序合法。再将 \(F\) 正交投影到 \(\lambda_b\) 所给的等距副本，按 Schur 正交，所得为
\(\langle F,W_{\lambda_b,w}\rangle\langle u,u'\rangle\)。这证明 (65.3)，不需要先验的一般 Whittaker–Plancherel 公式。

另一方面直接沿 \(N\) 积分，得到
\[
             (SF)(g)=d_\pi\int_{N\backslash\bar G}
                         F(h)H([\pi(g)u],[\pi(h)w])\,d\dot h .
\]
两边核在每个变量局部常值，比较任意紧支 \(F\)，在 \(g=h=1\) 即有
\[
                        d_\pi H([u],[w])
                            =\sum_a \lambda_a(u)\overline{\lambda_a(w)} .
                                                                  \tag{65.4}
\]
因此 \(H\) 正定。将 \(u,w\) 的类取为 \(B[\pi(g)v],[\pi(g)v]\)，用正交基的积分关系，即得 (65.1)，包括绝对收敛。

