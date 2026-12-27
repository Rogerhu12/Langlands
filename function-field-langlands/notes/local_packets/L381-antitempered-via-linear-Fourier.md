# L381　反温校准仅需线性 Fourier 公式

L227 的辅助 \(w\) 需反温包覆盖全部精细不可约。这里给 L09 (48) 在此处的短证明，不用一般双轴交换恒等式 (40)，也不要求先有 (415)。前提为完整温表、(409) 的线性 Aubert–Hermitian 公式，以及已由 L378 处理的温超尖中央号。

给一份有界完整温头 \(\Phi\)，置
\(H=h_\iota,\ X=d\iota(e),\ Y=d\iota(f),\ n=\dim V,\ t=\iota(-I)\)。
取 \(X\) 的开轨标签 \(\rho\)，对应温件 \(\tau\)。记
\[
 a=\dim Z(D)^\circ+\operatorname{rk}R^\circ,\qquad
 a_\tau=\text{实际超尖支撑母的分裂中心维数}.
\]
\(\mathfrak F\) 从负分次送到正分次。把 (409) 用于开轨的对偶 IC 基 \(b_{X,\rho}\)，得到一个负分次的标签 \((z,\rho')\) 满足
\[
     \mathfrak F\mathcal I_{z,\rho'}\simeq
                     \mathcal I_{X,\rho\otimes\Delta_R},\qquad
     \mathcal D_J\mathcal J_+(b_{X,\rho})=
                           (-1)^{a+n}\mathcal J_-(b_{z,\rho'}).      \tag{763}
\]
转置与平方为一的 \(\Delta_R\) 扭交换。因 \(b_{X,\rho}=(-1)^n\ell_{X,\rho}\)，左侧为 \((-1)^{n+a_\tau}\pi^\star\)，\(\pi^\star\) 为 \(\tau\) 的普通 Aubert 对偶去号。右侧的首项只可能是标签 \(z,\rho'\) 的 Langlands 商，系数为 \((-1)^{a+n+\dim Cz}\)。故
\[
     \pi^\star=J_{z,\rho'},\qquad
     \mathcal J_-(b_{z,\rho'})=(-1)^{\dim Cz}\pi^\star,\qquad
                    \dim Cz\equiv a+a_\tau\pmod 2 .                 \tag{764}
\]
由 L378 及 L09 §五 的温归纳，
\(\rho(t)=(-1)^{a+a_\tau}\operatorname{Id}\)。
其中超尖支撑非幺正时，归纳用的真母就是 (764) 对应的母。只要 Aubert 对偶非温，\(z\) 即非开，故确为真母。\(t\) 在正负分次空间上的作用都平凡，且 \(\Delta_R(t)=1\)，故 (763) 把原 \(t\) 标量传到 \(\rho'\) 上。再剥去母中心方向即可用归纳，没有用反温公式证明温归纳。

现在反温参数取 \((u,1,\iota')\)，\(\iota'\) 是 \(\iota\) 经标准内共轭使对角为 \(-H\) 者，故反温在负分次中底点为零，余法向可取 \(X\)（符号由对角缩放调整）。Hessian 维数零。(2.5) 在此为
\[
                   \sigma_t I_{0,X}(\mathcal B_\pi).
\]
按 L377 §一，\(I_{0,X}\) 就是 \((-1)^n\) 乘 \(\mathfrak F\) 后 \(X\) 的交错茎。对任何简单 perverse 层，若其 Fourier 后没有开支撑，则贡献为零；若 Fourier 后为 \({\rm IC}(CX,\eta)\)，则贡献为 \(\eta\)，因为开茎的 \((-1)^n\) 与 Fourier 移位相消。

按未移位茎的定义，
\[
        b_{z,\rho'}([\mathcal B_\pi])
                    =[\,\mathcal J_-(b_{z,\rho'}):\pi\,].
\]
由 (763)–(764)，\(\eta=\rho\otimes\Delta_R\) 的所求系数恰为
\((-1)^{\dim Cz}(\rho\otimes\Delta_R)(t)\)
在唯一的 \(\pi=\pi^\star\) 上出现，读中心元的标量。由上段和 (764) 此值为 \(+1\)。不同温行给不同普通 Aubert 对偶，故反温行逐个为
\[
       M_{(u,1,\iota'),J}(\pi^\star)=\rho\otimes\Delta_R,\qquad
                  \tau=\pi_\rho .                                  \tag{765}
\]
其余普通件的反温增强为零。每个精细不可约由此出现一次。这一结论只限 Arthur 单轴，未据此断言一般双轴有相同的不可约性或单重性。
