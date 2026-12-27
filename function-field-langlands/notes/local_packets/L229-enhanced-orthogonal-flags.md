# L229  真荷长矩形化为带二次单值的正交旗

接 L228。取单块 \(U(A,b)\)，\(A>b+2,\ A\equiv b\bmod2\)。令
\[
       \widetilde K=\operatorname{Pin}(E),\quad E=U_0,\qquad
       \widetilde{\mathscr F}=\operatorname{GL}(E)/N ,
\]
其中 \(N\) 是上三角幺幂群。后一空间参数化完整旗及每个一维商的一份非零向量。右对角环面 \(T=(\mathbf C^\times)^b\) 逐个乘这些向量。对 \(\lambda\in\mathbf F_2^b\) 定双盖
\[
          \widetilde T_\lambda=\{(t,z):z^2=\prod_i t_i^{\lambda_i}\},
\]
指数在 \(0,1\) 取代表。称一份单纯层有型 \(\lambda\)，如果它在
\(\widetilde K\times\widetilde T_\lambda\)
下等变，且两份双盖核分别按负号作用。所有幺幂及有限轨道条件均在复数上。

## 1  提升至加框旗

在 L216 的最大秩开集，负半边是一列单射
\[
        U_{-s}\to\cdots\to U_{-1}\to E,\qquad
            s=(A+b-2)/2 .
\]
维数依次从一增至 \(b\)，然后保持 \(b\)。正半边由斜伴唯一确定。固定各项框架，取
\[
                s_0:\operatorname{GL}(E)\to W_1
\]
将最后箭头置为 \(g\)，其余置为标准初段嵌入。设 \(d_j=\dim U_{-j}\)，令
\(B\subseteq\operatorname{GL}(E)\) 为标准上三角群。于是
\[
        s_0(gb_0)=\big((b_0|_{[d_j]})^{-1}\big)_{j\ge1}
                                      \cdot s_0(g),\qquad b_0\in B.
\]
这里 \(b_0|_{[d_j]}\) 是前 \(d_j\) 坐标子空间上的限制。每个箭头组均可沿其像旗取框作成此式，且所有选择恰差 \(B\)。即
\[
    \Big(\prod_{j\ge1}\operatorname{GL}(U_{-j})\Big)
            \times\operatorname{GL}(E)\longrightarrow W_1
\]
为 \(B\) 主丛。各负次数框架群的双盖按行列式平方根给出，所有符号的乘积作用于系数。由此传至右 \(B\) 的双盖在 \(N\) 上分裂，在 \(T\) 上的指数为
\[
           \lambda_i=\#\{j\ge1:d_j\ge i\}\pmod2 .
\]
因每个 \(1,\ldots,b-1\) 恰出现一次，\(\lambda\) 交错。

这样，\(W_1\) 上的真荷单纯 IC 经 \(s_0\) 拉回去掉光滑因子，再沿 \(N\) 下降，给一份型 \(\lambda\) 的单纯 IC。更具体，在上述主丛上，原层的拉回是各框架因子的行列式 Kummer 系统与 \(s_0^*\) 部分的外积。反过来从后一部分和该右 \(B\) 扭可将外积下降，因为两侧在共同双盖核上的作用相消。故在等变心中为等价，且两边支撑的余法重数逐点保持。也可在开轨纤维上比较稳定子，必得同一双盖核字；沿局部截面是光滑积与局部常系数，均不改变余法重数。

\(X\) 对应自对偶旗闭轨 \(Q\) 的逆像，故所求 \(m(P)\) 正为相应加框旗闭轨余法的重数。闭轨在 \(\operatorname O(E)\) 作用下可能不连通，凡言重数均在每个连通分支分别读取。

## 2  轨道条件

按 T175 §1，底旗的正交轨道由对合排列 \(w\) 标号
\[
         \operatorname{rank}\langle F_i,F_j\rangle
                       =\#\{k\le i:w(k)\le j\}.
\]
闭轨为逆序 \(w_0\)。加框旗在 \(\widetilde K\times\widetilde T_\lambda\) 下轨道不变。型 \(\lambda\) 可出现的必要条件为
\[
              w(i)=j\ne i\quad\Longrightarrow\quad
                         \lambda_i\ne\lambda_j .                    \tag{476}
\]
确每个非对角配对平面给稳定子环面 \(a,a^{-1}\)。其绕行一周在 Pin 中提升终点为 \(\zeta\)，在环面双盖中的终点为 \((-1)^{\lambda_i-\lambda_j}\)。稳定子单位部在纤维上作用平凡，两份负字迫此式。

在 \(w=w_0\) 满足 (476) 时，每一单纯系数必秩一。底旗稳定子模幺幂为各非对角平面的环面之积，及奇维时中间的一份 \(\operatorname O_1\)。加框后各标架由左边旗稳定子的商作用唯一补偿，两份双盖的核均已指定标量。故其单位部和两份核以外的群由至多一个元生成，许用不可约均一维。因闭轨为光滑闭支撑，其 IC 的闭轨余法重数即为一。
