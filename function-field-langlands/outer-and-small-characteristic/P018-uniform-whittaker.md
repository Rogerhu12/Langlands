# P018　任意特征的准分裂群上同时估计所有表示的 Whittaker 投影

本篇证明原 R178 (178.2) 在任意准分裂群上的替代式。关键是使用余伴随轨道的整同余稳定子。坏特征下该轨道映射可能不可分，用微分的单射性会丢掉结论。

## 1　命题

设 \(k\) 是局部函数域，\(\mathcal O,\varpi\) 为赋值环和素元，\(G/k\) 连通约化且准分裂，\(B=TN\) 为有理 Borel。取加性字 \(\psi\) 的导子为 \(\mathcal O\)。固定 \(k\) 上 Whittaker 字 \(\Psi=\psi\circ y\)，其中 \(y:N\to\mathbf G_a\) 取绝对简单根坐标的非退化线性和。可用任意有理钉扎及各绝对简单根轨道上的迹给出这种字。

给定单位元任意小邻域 \(U\)，存在一列紧开 pro-\(p\) 子群 \(D_j\subset U\) 及其光滑字 \(\xi_j\)。写
\[
                   f_j=\operatorname{vol}(D_j)^{-1}
                         \mathbf1_{D_j}\xi_j^{-1}.
\]
对每个光滑复表示 \(V\) 同时有
\[
        \dim f_jV\le \dim V_{N(k),\Psi}.                          \tag{18.1}
\]
若右边有限，则对该表示最终为等号。可同时照顾任意有限组这样的 \(V\)。给有限个光滑中央字时，可令 \(\xi_j\) 在 \(D_j\cap Z(G)(k)\) 上平凡并使相应中央字在该处平凡，因而能按指定中央字周期化。

## 2　唯一性与紧性

写 \(\lambda=\rho^\vee\in X_*(T_{\rm ad})\)，用它在 \(G\) 上的共轭作用分绝对高度。在 \(\mathfrak g=\operatorname{Lie}G\) 上取只在高度一非零的 \(Y\in\mathfrak g^*(k)\)，使 \(Y|_{\mathfrak n}=dy\)。有
\[
     \{n\in N(\bar k): Y\circ\operatorname{Ad}(n)=Y\}=\{1\}.       \tag{18.2}
\]
确实，\(Y\) 消去 \(\operatorname{Lie}B^-\)，且这唯一确定了被它消去 Lie 代数的 Borel。若另一 Borel 由 \(b^-\dot w\) 共轭 \(B^-\) 得到，\(Y\circ\operatorname{Ad}(b^-)\) 仍在每条简单根线上非零。非恒等 \(w\) 存在左降，即 \(w^{-1}\) 将某条正简单根送到负根，矛盾。于是稳定者正规化 \(B^-\)，在 \(N\) 中只能为一。这一证明只用几何点。

在有限分裂域 \(E\) 上按钉扎取 Chevalley 模型，记
\[
 C=G(k)\cap G(\mathcal O_E),\qquad
 C_r=G(k)\cap\ker(G(\mathcal O_E)\to G(\mathcal O_E/\varpi^r)),\qquad
 \Lambda=\mathfrak g(k)\cap\mathfrak g(\mathcal O_E).
\]
这里统一用 \(\varpi\) 的幂，\(r\ge1\)。记 \(a\) 为 \(\lambda(\varpi)\) 的作用。固定足大的整数 \(c\)，令
\[
   N_c=\{n\in N(k)\cap C:
      (Y\circ\operatorname{Ad}(n)-Y)(\Lambda)\subset\varpi^c\mathcal O\}.
\]
它是紧开子群，由 (18.2) 和紧性知 \(c\to\infty\) 时缩至一。特别可令 \(a^{-1}(N_c)\subset C\)。它又满足 \(a(N_c)\subset N_c\)。事实上 \(Y\circ\operatorname{Ad}(n)-Y\) 在正高度上恒零，而 \(\Lambda\) 按高度直和分解。在高度 \(d\le0\) 上把 \(n\) 换为 \(a(n)\) 使差乘以 \(\varpi^{1-d}\)。

## 3　构造与正交

取单位小邻域上的 \(k\)-解析坐标 \(z:G\to\mathfrak g\)，微分为恒等，使 \(Yz|_N=y,\ Yz|_{B^-}=0\)。用 \(N B^-\) 的乘法图并在 \(N\) 上以高度一坐标为首组参数即可。对足大 \(r\)，
\[
        z(C_r)=\varpi^r\Lambda .
\]
在 \(E\) 上与整参数换元及其逆的线性项为恒等，余项在 \(2r-O(1)\) 层，取 \(k\) 点即得。乘积的加法误差及 \(u\in C\) 共轭与 \(\operatorname{Ad}(u)\) 的误差在同一层，对 \(u\) 一致。

先固定 \(c\)，令 \(j\gg c+1,\ r=j-c\)。取
\[
 D_j=N_c C_r,\qquad
 \xi_j(nh)=\psi\bigl(\varpi^{-j}(y(n)+Yz(h))\bigr)
        \quad(n\in N_c,\ h\in C_r).
\]
在 \(C_r\) 上这是字，因 \(2r-O(1)\ge j\)。两字在交上一致，且在 \(C\) 中保持 \(C_r\) 上该字的充要条件恰是
\[
            (Y\circ\operatorname{Ad}(u)-Y)(\Lambda)
                          \subset\varpi^c\mathcal O .
\]
这里用到 \(\Lambda\) 为整格及导子的定义。故上式良定且乘法。\(D_j\) 是 pro-\(p\)，由 \(B^-\) 与 \(N\) 的位置可知 \(D_j\cap Z(G)(k)=C_r\cap Z(G)(k)\)，其上字为一。

在 \(D_j\) 中可以按两种次序分解为 \(N_c\) 与 \(B^-(k)\cap C_r\) 的乘积，概率 Haar 测度为这两个因子的概率测度乘积。事实上 \(C_r\) 的大胞腔分解给出这两种次序，\(N(k)\cap C_r\subset N_c\)。紧群中两子群的乘积若为全群，概率测度的断言可降至有限商逐个计数。

令 \(H_j=a^{-j}(D_j)\)，搬运其字，所得概率投影记 \(P_j\)。在 \(H_j\) 中，\(N\) 部分递增穷尽 \(N(k)\)，字为 \(\Psi\)。\(B^-\) 部分递减至一，字平凡。回到第 \(j\) 个标架，\(H_{j+1}\) 的像为
\[
          a^{-1}(N_c)\,a^{-1}(B^-(k)\cap C_{r+1}).
\]
第二因子已在 \(B^-(k)\cap C_r\)，第一因子在 \(C\)。于是该像的任何元素正规化 \(C_r\)，而它保持上文 \(C_r\) 的字当且仅当第一因子在 \(N_c\)，亦即该元素已在 \(D_j\)。在交上两字一致，由 \(N,B^-\) 分解可见。

若 \(h\in H_{j+1}\setminus H_j\)，在第 \(j\) 个标架用 \(C_r\) 上不同字的投影正交得 \(P_j h P_j=0\)。所以
\[
         P_j P_{j+1}P_j=[H_{j+1}:H_j\cap H_{j+1}]^{-1}P_j .     \tag{18.3}
\]

## 4　取极限

由 (18.3)，\(P_{j+1}:P_jV\to P_{j+1}V\) 单射。在 \(P_jV\) 上先平均缩小的 \(B^-\) 部分，此映射就是更大 \(N\) 部分的带字平均。这类映射的合成是最后一次平均。每个向量被足小的 \(B^-\) 部分固定，故它在带字余不变中的像由某个 \(P_jV\) 给出。带字余不变为零的向量是有限个带字差之和，因而被足大 \(N\) 部分的平均杀掉。这证明直限正是 \(V_{N(k),\Psi}\)。

保留偶数 \(j\) 即可。此时 \(a^j\) 由 \(G(k)\) 的元素给出，因为 \(2\rho^\vee\) 是协根和。故 \(\dim f_jV=\dim P_jV\)，得到 (18.1)。先将 \(c\) 取足大，再将偶数 \(j\) 取足大即保证支撑要求。若只要抽取有限组表示的泛维数，也可将 \(c\) 任意增大后依次取满足要求的偶数 \(j\)。

本篇没有使用中心同源在 \(k\) 点满射，也没有要求群经驯扩张分裂。扭轨的比较另行处理。

