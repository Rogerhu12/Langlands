# L166  第五轴外像、两对互配线的三块符号

沿 L165 剩余情形，\(Y=X,\ Y_\gamma=X\)，\(P\) 逐对反演，\(D=Qd\) 外实施保持每一对。先设 \(W_o\) 是两条正交线。则 \(B=\langle b\rangle\) 如 L152。乘 \(D\) 以 \(b,P\) 的乘积使之严格。负荷核名稳定要求 \([P,D],[b,D]\in T\)，因 \(N=\langle z,[D]\rangle\) 交换，且中心 \(-1\) 作用为负。前一个交换差可调成一，左乘 \(D\) 以 \(T\) 中适当元即可。后一个交换差要求 \(Q_o\) 交换两正交线。

## 1  Weil 二次字约束

在 \(\Gamma_0\) 上写三份块为
\[
 (\theta,\theta\beta),\qquad
 (\lambda_1,\lambda_1\beta),\qquad
 (\lambda_2,\lambda_2\beta).
\]
确 \(P\) 给 \(\beta\) 平移而在三块上各换两线。所有字在 \(z\) 上负，同一对内、不同对间的比均为对应二次扩张 \(k_\alpha/k\) 的 Weil 字，此点不需选择线性 Weil 升。取 \(\tau=Gd\in\Gamma-\Gamma_0\)，\(G\) 在首块对角，在后两块反对角，由正交线和互配线的定义。于是
\[
   \theta^\tau=\theta^{-1},\qquad
   \lambda_i^\tau=\lambda_i^{-1}\beta,\qquad
   \theta^2=\beta,\quad \lambda_i^2\in\{1,\beta\}.
\]
末两条来自 \(D\) 与 \(\Gamma_0\) 严格交换。

任一奇剩余特征局部域的一切二次字在二次扩张后不一定被非幺自同构固定。这里须检查这个细节。设 \(L=k_\alpha\)，其二次字空间秩二。限制自 \(k\) 的字只有 \(\langle\beta\rangle\)，所以若 \(\tau\) 有非平凡作用，全部不动字恰为 \(\langle\beta\rangle\)。若两份 \(\lambda_i^2\) 相同，则 \(\delta=\lambda_1/\lambda_2\) 是 \(\tau\) 不动二次字且不在 \(\langle\beta\rangle\) 内，因为四种互异。两份平方确实相同，因为对角元素的行列式给
\[
                   1=(\theta^2\beta)(\lambda_1^2\beta)
                                   (\lambda_2^2\beta)=\lambda_1^2\lambda_2^2 .
\]
故 \(\tau\) 在全部二次字上平凡。若 \(\lambda_i^2=\beta\)，则 \(\lambda_i/\theta\) 二次，受 \(\tau\) 乘以 \(\beta\)，矛盾。故两平方均一，\(Q_i\) 均为对角，\(D\) 反演两圆。并且
\[
                            \delta(\tau^2)=-1 ,
\]
否则 \(\delta\) 可指定 \(\tau\) 值为一延拓成 \(k\) 的二次字，仍矛盾。这里 \(\tau^2\) 任取原 Weil 提升的平方，其不同中央标号不影响比值。

## 2  有限实施提升

记 \(P_j^2=c_j I_2\)，其中 \(j=0,1,2\)，首块为 \(W_o\)。因 \(P\) 在每块都是反对角，这是标量。由 \(P\) 严格交换 \(D\) 得 \(P_jQ_jP_j^t=Q_j\)，故 \(c_j=\pm1\)。又
\[
            \tau^2=zGG^{-t},\qquad
            c_iG_i^t=P_iG_iP_i^t=\beta(\tau)G_i\quad(i=1,2).
\]
于是 \(\delta(\tau^2)=-1\) 强迫 \(c_1=-c_2\)。按 \(\det P=1\) 得 \(c_0=1\)。由
\(c_0 Q_o^t=P_oQ_oP_o^t=Q_o\)
得首块也为对称型，所以 \(D^2=z\)。

令 \(s_j\) 为第 \(j\) 块的负标量、余块幺，置
\[
   a=\operatorname{diag}(-i,i,-1,1,-1,1),\qquad
   a^2=s_0,\quad P^2=s_j\ (c_j=-1),\quad
   [P,a]=z,\quad [D,a]=[D,P]=1 .                                  \tag{371}
\]
确 \(a\in Tb\)，\(Q_o\) 交换两线，\(Q_i\) 在各自两线上对角。全部 \(s_j\) 与 \(\Gamma,P,a,D\) 逐点交换。精细群代表 \(\Pi=\langle P,a,D,z\rangle\) 因而有限，命题 L150 (358) 适用，得
\[
           A=T[2]\Pi,\qquad
           B_0=\ker(A\to S_v)=\langle s_1,s_2\rangle.              \tag{372}
\]

在 \(S_v\) 中，\(N_v=\langle D\rangle\) 中央四阶，在实际 \(A\) 中取其同名升严格交换全域像，包含 \(z=D^2\)。\(X\) 的两方向由 \(a,P\) 给出，负荷双字非幺。故需 L151 的负荷伙伴。仅用 L161 的辅助处会把 \(s_1,s_2\) 各自映成一份非幺严格内分量，下一条用第三处把它们的两份取值同时消去。
