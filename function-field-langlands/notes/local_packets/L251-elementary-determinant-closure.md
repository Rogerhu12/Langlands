# L251　只用同一偶 Satake 表示的矩阵闭合，不需 GIT 的延拓

在 R174 最后一段其实不必作闭轨上等变函数延拓。可将全部用到的左侧表示限制到 \(V\) 及其对偶的张量、外积和直和、直和项。尤其每个标号都杀掉对偶群中心，奇偶修正全为偶。这里 \(V\) 对最终所取全域半单标记的限制为半单线性表示即可。

设普通全域游程共同特征向量给出的标记为 \(\sigma\)，记
\[
    R(\delta)=V(\sigma(\delta)),\qquad
    A=\operatorname{span}_{\overline E}
            \{R(\delta):\delta\in W_F\}\subset\operatorname{End}(V).
\]
这是含幺结合代数。其自然模半单且忠实，故 \(A\) 为有限维半单代数。确群的 Zariski 闭包约化，故 \(V\) 半单；群不变子空间与其线性张成的不变子空间相同。若全域半单标记在 Galois 群上给定，先限制至稠密的 Weil 群不改变张成。对给定 \((\gamma_i)\) 设
\[
                 M_i=R(\gamma_i)-\chi(\gamma_i){\rm id}.
\]
若 \(\sum_i M_i V=V\)，则存在 \(B_i\in A\) 使得
\[
                           \sum_i M_i B_i={\rm id}.                \tag{510}
\]
证明如下。将 \(A\) 写成各矩阵块的直积，\(V\) 为各自标准模带非零重数的直和。原满性迫每块上的横矩阵满秩，故逐块选其右逆即可。

取有限元组 \((\delta_j)\) 使 \(R(\delta_j)\) 张成 \(A\)。对任意标量 \(c_{ij}\) 作对角等变函数
\[
  B(h)=\left[
      \bigwedge^r\left(
       V \xrightarrow{\ (\sum_j c_{ij}V(h_j))_i\ } V^{\oplus I}
                       \right)
               \right]^{\otimes b}
             \in U^\vee,\quad
      U=\operatorname{Hom}(\wedge^r(V^{\oplus I}),\det V)^{\otimes b}.
\]
每个 \(V(h_j)\) 由一对 \(V,V^\vee\) 腿和恒等锚给出。将此 \(B\) 用于 (174.6)，得到
\[
               \det\left(\sum_i M_i\sum_j c_{ij} R(\delta_j)\right)^b=0.
                                                               \tag{511}
\]
一切 \(c_{ij}\) 甚至只需在 \(\mathbf Q\) 中取，因为等式为多项式恒等式。若 (510) 成立，取 \(c_{ij}\) 实现相应 \(B_i\) 即得 \(1=0\)。所以 \(\sum_iM_iV\ne V\)。所得共同商按 R172 或 L246 使用即可。

这里真正借助全域的只有 \(A\) 半单。若改在地方线性张成内求右逆，实际局部惯性幺幂可能给非半单代数，此论证不能照搬。全域的伴随投影或 \(V\) 不忠实均不妨碍，因为 \(A\) 已定义成其作用像。
