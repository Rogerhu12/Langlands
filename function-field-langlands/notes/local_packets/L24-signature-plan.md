# L24  用已知幺性的 Aubert 对偶校准紧签名

这是一条待完成的幺性比较路线。欲把 L16 的实际实切片与同根参数几何模型作幺性比较。分级对合按 [Ciubotaru, Remark 8.5](https://arxiv.org/pdf/2612.27516) 的 Barbasch–Moy 约定，该处限制了现成比较的范围。

## 1  有号比较的抽象引理

设两侧有保简单标签、实扭、抛诱导和 Aubert 对偶的解析 Hermitian 范畴比较，假设以下条件。

1. 两侧的紧签名理论均可在同一个以实支撑温件 \(t\) 为基的空间 \(B\) 中读。记普通紧限制类为 \(c(V)\)，签名为 \(s(V)\)。普通类按 Langlands 标准展开，实扭收缩到零给 \(c\)。对任意 Hermitian 简单 \(V\)，幺化当且仅当其任一非零 Hermitian 形式满足 \(s(V)=\pm c(V)\)。
2. 普通紧限制类在比较下相同。经比较的两个签名只相差固定的对角算子 \(D_\epsilon(t)=\epsilon_t t\)，各 \(\epsilon_t=\pm1\) 为把第一个温件的正形式送到第二个温件时的符号。
3. 每个温件及其 Aubert 对偶在两侧均已知幺化，Aubert 对偶的普通紧限制类由 \(B\) 上的带号算子 \(\mathcal A\) 给出。

则对任意温基 \(t\)，\(\mathcal A t\) 的支撑中所有 \(t'\) 有相同 \(\epsilon_{t'}\)。确把已知幺化的对偶代入签名相等式，得 \(D_\epsilon\mathcal A t=\pm\mathcal A t\) 直接读出。若 \(t\) 是离散系列，则 \(\mathcal A t\) 中 \(t\) 的系数为 \(\pm1\)，其余只能来自真母的温归诱，后者没有离散系列。若 \(\mathcal A t\) 至少有一个其余项，便把该离散系列的校准号归到真母。若 \(\mathcal A t=\pm t\)，需要另证。

## 2  排除有根秩离散系列的孤立情况

若 \(B\) 由有限群 \(W_0\) 的限制实现，\(\mathcal A\) 为总体号乘反射符号，离散系列 \(t\) 不可能满足 \(\mathcal A t=\pm t\)，只要根秩非零。否则看单位元的迹，\(t|_{W_0}\) 必与扭反射符号同构，故所有简单反射的迹为零。分级交叉关系给
\[
  \operatorname{tr}_t(\lambda)=
    \operatorname{tr}_t(N_s\lambda N_s)
    =\operatorname{tr}_t({}^{s}\lambda)+
       k_\alpha\langle\lambda,\alpha^\vee\rangle
           \operatorname{tr}_t(N_s).
\]
于是全部权按重数的和是 \(W_0\) 不动向量。离散系列的严格负室条件与此矛盾。扭正室群存在时只需其 Aubert 算子在 \(W_0\) 上仍给反射符号。

## 3  尚需的输入

L16 尚需与 Casselman 的两面 Jacquet 配对比较，识别对偶函子和正规化后最长零墙元给出的分级对合。温生成的签名变形可参上述预印本 §3。实际端紧限制类的线性无关性、变形相容及真母的各校准号须继续论证。尤其不能单凭 L16 的代数等价宣称幺性传递。
