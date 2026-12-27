# P073　非光滑中心下整份限制的扭主项

设
\[
               1\longrightarrow H\longrightarrow B
                    \xrightarrow{q_0} P\longrightarrow1
\]
为分裂群的正规嵌入，\(P\) 为分裂环面，\(Z(B)\) 为环面。沿 [P072](P072-twisted-character-leading-term.md) 取 \(L/k,\theta\) 及 \(B(L)\) 上有限长光滑容许表示 \(\Pi\)，实施者 \(A\Pi(g)=\Pi(\theta g)A\)。令 \(\pi=\Pi|_{H(L)}\)，亦为有限长光滑容许表示，见 [N005](N005-local-restriction.md)。取相容的整根群和极大环面，选 \(q_0:T_B\to P\) 的整环面截面 \(s\)，它存在因为核为连通分裂环面。楼、根群、旗簇相同。把 \(H\) 的正负 Borel 记作 \(B_H^\pm\)。

**命题。** 对 \(F\in C_c^\infty(\mathfrak h(L))\) 的缩放测试 \(f'_{H,m}\)，仍有
\[
     \lim_m q^{-md}\operatorname{tr}(\pi(f'_{H,m})A)
                =w_A c_k\int_{K_{H,k}}\int_{\mathfrak b_H^-(k)}
                              F_0(\operatorname{Ad}(u)Y)\,dY\,du .   \tag{73.1}
\]
\(w_A\) 是共同极大幺根 \(N(L)\) 的带字余不变上的迹。此处 \(H\) 的中心可以非光滑，结论读整份实际限制。普通情形不要求 \(\Pi\) 内的每个 \(H\) 组成对给定字都有相同泛维数。

## 1　精确去掉一个商环面平均

取固定常数 \(C\) 大到使 \(f'_{H,m}\) 右 \(K_{H,j}\) 不变，其中 \(j=em+C\)。在 \(B(L)\) 上用测度
\[
                   f'_{B,m}=f'_{H,m}*e_{s(P_j)}
\]
其中 \(P_j\) 是 \(P(L)\) 的第 \(j\) 同余核，\(e\) 为概率。此乘积测度有局部常值紧支密度，因 \(q_0\) 有截面。则充分大 \(m\) 时
\[
                \operatorname{tr}(\Pi(f'_{B,m})A)
                        =\operatorname{tr}(\pi(f'_{H,m})A).         \tag{73.2}
\]
事实上有更强的固定层等式
\[
                   \Pi^{K_{B,j}}=\pi^{K_{H,j}}\qquad(j\ge j_0(\Pi)).
                                                                   \tag{73.3}
\]

取 \(\Pi\) 的有限多个 \(B(L)\) 生成向量 \(w\)，令 \(K_{B,j_0}\) 逐个固定它们。写 \(g=h a k'\)，其中 \(h,k'\in K_{B,L}\)，\(a\in T_B(L)\)。对于 \(t=s(y),\ y\in P_j\)，
\[
                  t g=b\,g\,(k'^{-1}t k'),\qquad
         b=t h t^{-1}h^{-1}\in K_{H,j}.
\]
这里仅用 \(t\) 与 \(a\) 交换及商环面交换性。\(t\) 正规化 \(K_{H,j}\)，\(k'^{-1}t k'\) 固定每个 \(w\)，故
\[
        \Pi(t)e_{K_{H,j}}\Pi(g)w=e_{K_{H,j}}\Pi(g)w.
\]
这些平均向量张成 \(\pi^{K_{H,j}}\)，而 \(K_{B,j}=K_{H,j}s(P_j)\)，得 (73.3)。两个紧群的概率平均交换，因此有算子恒等式
\(\Pi(f'_{B,m})=\pi(f'_{H,m})\)，
从而得 (73.2)。这一论证也适用于任意右 \(K_{H,j}\) 不变的紧支测试，只需 \(j\ge j_0\)。不需要中心到商环面的有理点映射开，也没有对全部表示预设统一的 \(j_0\)。

## 2　用补全群公式

取解析坐标
\[
                z_B(X,Y)=z_H(X)\,s(z_P(Y)),
                 \qquad \mathfrak b=\mathfrak h\oplus ds(\mathfrak p).
\]
这里 \(\mathfrak p=\operatorname{Lie}(P)\)。则 \(f'_{B,m}\) 正是固定密度
\[
                 F_B(X,Y)=F(X)\,
                    \frac{\mathbf1_{\varpi_L^C\mathfrak p(\mathcal O_L)}(Y)}
                         {\operatorname{vol}(\varpi_L^C\mathfrak p(\mathcal O_L))}
\]
的缩放测试。其沿迹推前是 \(F_0\) 乘一个 \(P\) 的 Lie 代数概率密度，增大 \(C\) 可使后者支撑任意小。对 \(u\in K_{B,k}\)，
\[
          \operatorname{Ad}(u) ds(Y)-ds(Y)\in\mathfrak h(k)
\]
在此小支撑上一致小至不改 \(F_0\)。故 P072 的负 Borel 积分中可先积掉该概率，剩下 \(H\) 的相应积分。且
\(K_{B,k}=K_{H,k}s(P(\mathcal O_k))\)，
后一个紧环面保持 \(\mathfrak b_H^-\) 及其测度，故旗平均可用 \(K_{H,k}\) 计算。两群旗数和正根数相等，Whittaker 余不变亦相同。用 (73.2) 即得 (73.1)。证毕。

特别 §1 给出固定表示在任意充分深的同一深度 \(j\) 的上、下层不变量相等。给定全部限制组成上的测试时，(73.1) 保留每个组成的真实重数。
