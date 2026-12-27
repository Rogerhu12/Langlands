# L337　全部目标支撑上的 Ext 返回标记

沿 L335，固定 \(V,j,i,\tau\in\mathscr D\)。缩记 \(J'=J_V\)，抛物 \(P\subset J'\) 有母 \(N_J\)，对抛物为 \(\bar P\)。\(H=H_V=i_PY\)，\(I_\tau=I_{\tau,V}=i_P\tau\)，\(Q'=Q_V\)，\(\mathfrak a=\mathfrak a_V\)。中央字 \(\eta\) 固定在 \(Z(J')\)，在 \(Z(N_J)\) 的指定字记 \(\eta_N\)。各 \(q\tau\) 与 \(Y\) 的 \(\eta_N\) 相同。置
\[
                  \mathscr H={\rm Ext}_{J',\eta}^\ast(H,I_\tau).
\]
则有分解
\[
 \begin{split}
        \mathscr H&=\bigoplus_{q\in Q'}\mathscr H_q,\\
        \mathscr H_q&\simeq
          {\rm Ext}_{N_J,\eta}^\ast(Y,q\tau)
           \simeq\bigwedge\nolimits^\ast\mathfrak a\otimes
                         {\rm Ext}_{N_J,\eta_N}^\ast(Y,q\tau).
 \end{split}                                                       \tag{692}
\]
若 \(q\tau\) 与 \(q'\tau\) 同构，仍保留不同的 \(q,q'\)。这里给出所需标记及其自然性。

## 1　由第一、第二伴随定义投影

对 \(q\in Q'\)，取实际标准交织
\[
                  J_q^-\colon i_P\tau\to i_{\bar P}(q\tau)
\]
为正则可逆归一。它是先作位置 \(q\) 的标准交织再换到 \(\bar P\)，两步均在幺正无零墙位置。用 R255 §1 的逐根延拓，它对每个未歧双数扭有相应的提升，将源方向 \(a\) 送至靶方向 \(qa\)。具体只需在秩一对原来平方可积资料取一份在该幺正点正则可逆的归一化，复合后固定母上的搬运同构。归一化多出的非零标量可在每个 \(q\) 独立选择。

第一伴随给 \(p_q:r_{\bar P} I_\tau\to q\tau\)。由第二伴随
\[
        {\rm Ext}_{J',\eta}^\ast(i_PY,I_\tau)
                    ={\rm Ext}_{N_J,\eta}^\ast(Y,r_{\bar P}I_\tau)
\]
后合成 \(p_q\) 给 (692) 第一行的各个投影。需要的第二伴随及 Jacquet 正合见 [DHKM, Corollaries 1.3、1.5](https://arxiv.org/abs/2203.04929)，在固定共同中央字时由同一对函子限制，保投射性也是伴随与正合的直接结果。

在 \(r_{\bar P}I_\tau\) 中，非幺正指数部分由中心字与 \(Y\) 分离，无任何 Ext。弱部按 R254 半单，组成是平方可积搬运，若半单头在 \(D_U\) 中与 \(r\) 异，则游程中心与 \(Y\) 分离，仍无任何 Ext。这里中心按同一自然变换在 Ext 两侧的作用相同，且有限长表示可按广义特征分解。余下平方可积搬运对应同一个完整头，由 R226；对齐后相对位置属于 \(Q'\)。对每个这样的 \(\tau'\)，到 \(\tau'\) 的 Hom 经第一伴随是
\({\rm Hom}_{J'}(i_P\tau,i_{\bar P}\tau')\)，以全部 \(q\tau=\tau'\) 的 \(J_q^-\) 为基。确用 \(\bar P\) 换回 \(P\) 的同一可逆交织即得通常的 R255 交织基。故各 \(p_q\) 在上述弱部给完整投影，(692) 成立，末一步用 L336。

## 2　两种外代数作用

在第 \(m\) 次的 \(f\in\mathscr H\) 上记
\[
       A(a)f=(-1)^m f\,j_H(a),\qquad
       B(a)f=j_{I_\tau}(a)\,f.
\]
式 (692) 在 \(\mathscr H_q\) 上把 \(A(a)\) 变为外乘 \(a\)，且
\[
                          B(a)f=A(qa)f,\qquad f\in\mathscr H_q.       \tag{693}
\]
确 \(j_H(a)=i_Pj_Y(a)\)，故经第二伴随，源端就是在 Ext 上预合成 \(j_Y(a)\)，带符号后由 (690) 成为外乘。对靶端，双数提升和第一伴随给

\[
      p_q[1]\ r_{\bar P}(j_{I_\tau}(a))
                                    =j_{q\tau}(qa)\ p_q.
\]
这可在 \(r_{\bar P}\) 取完整短正合列后，用 \(J_q^-\) 的双数提升作到 \(q\tau\) 的双数列的箭头，源靶两端同为 \(p_q\)。通过 (689) 即得 (693)。因而两种外代数的正次数理想作用的像相同。这里的不同 Weyl 位置由两个线性外乘之间的关系定义，无须关于一般非温表示的 Jacquet 半单性。

下文用
\[
              \overline{\mathscr H}
                    =\mathscr H/A(\mathfrak a)\mathscr H,\qquad
              \overline{\mathscr H}_q
                    =\mathscr H_q/A(\mathfrak a)\mathscr H_q .
\]
它们是有限维分次向量空间。末一项即 (692) 的固定大中央字 Ext。
