# P040　由模函子性得到有限常值元的特征零迹消失

设 \(k=\mathbf F_Q((t))\)，\(B\) 为分裂约化群，\(G=B_{\rm der}\) 半单单连。允许 \(B=G\)。取 \(G(k)\) 的一份超尖 \(\pi\)，假设半单 FS 标记驯。令 \(T\subset G\) 为未歧极大环面，\(\widetilde T=Z_B(T)\)。取其公寓中一点 \(x\) 由 Frobenius 固定。记 \(T_1,\widetilde T_1\) 为主单位群。取素于 \(p\) 的有限阶元 \(a\in T(k)\)。

**定理。** 设有若干充分大的素数 \(\lambda\ne p\)，每个给出 \(s_\lambda\in\langle a\rangle\) 阶为 \(\lambda\)。假设
\[
 \begin{split}
    H_\lambda=Z_B(s_\lambda)&\text{ 为真未歧扭 Levi 子群},\\
    \widetilde T_1&=\prod_\lambda S_{\lambda,1},
            \qquad S_\lambda=Z(H_\lambda)_{\rm red}^{\circ}.
 \end{split}                                                       \tag{40.1}
\]
若 \(\pi\) 为正深度，且 \(a\) 模剩余域在环境中根值全非一，则
\[
             \operatorname{tr}\left(a\mid\pi^{G_{x,n+}}\right)=0
                                               \quad(n\in\mathbf Z_{\ge0}).
                                                                    \tag{40.2}
\]
特别在 [P034](P034-elliptic-two-point-trace.md) 的未歧椭圆情形 \(\Theta_\pi(a)=0\)。所用素数 \(\lambda\) 可与原题指定的系数素数不同。

## 1　提升与整格

由 [N005 定理 2](N005-local-restriction.md) 可取 \(B(k)\) 的不可约 \(\Pi\)，其限制有限半单且含 \(\pi\)。它也是超尖，因真抛物幺根与导群内相同。可使 \(\Pi\) 的半单标记驯。确写 \(D=B/G\)，有对偶中心扩张
\[
                 1\to \widehat D\to \widehat B\to\widehat G\to1.
\]
下方驯惯性生成元的像 \(u\) 有有限素于 \(p\) 的阶 \(e\)，与 Frobenius 值 \(v\) 满足 \(vuv^{-1}=u^Q\)，取算术 Frobenius 约定。可先提起至 \(\tilde u^e=1\) 及半单 \(\tilde v\)，再将 \(\tilde u\) 乘以中央根单位修正关系。偏差在 \(\widehat D[e]\)，取 \(Q-1\) 次根仍为素于 \(p\) 的有限阶。这样得到半单驯提起。它与原提起相差 \(\widehat D\) 值的字，可由环面扭修正。这里用了 [Fargues–Scholze 定理 I.9.6 (i)、(ii)、(v)](https://arxiv.org/pdf/2102.13459#page=36)。再用 \(D\) 的未歧字使中央字有限阶。

由 [Scholze 定理 1.1](https://arxiv.org/pdf/2501.07944#page=2)，\(\Pi\) 的半单标记在所有 \(\lambda\ne p\) 上都驯。固定其中一个 \(\lambda\)，按 [P021 §2](P021-elliptic-neutral-trace.md) 取 \(\Pi\) 在一有限 \(\lambda\) 进域 \(L\) 上的模型和稳定格 \(\Lambda\)。可使它按 \(G(k)\) 等型分解。只需在该处的矩阵系数构造中，取被平移向量 \(v\) 属于一个 \(G(k)\) 等型。每个平移仍在某个等型中，所以它们的整张成已经直和分解。

令 \(\mathscr U\) 为包含 \(\pi\) 的等型在 \(\widetilde T_1\) 下所有搬运之和。对任一 \(\widetilde T_1\) 光滑字 \(\chi\) 置
\[
                     M_\chi=\mathscr U^{G_{x,n+}}[\chi].
\]
这是有限维空间，因 \(\Pi|_{G(k)}\) 为有限半单可容表示。可扩大 \(L\) 使此处出现的有限多个字在 \(L\) 中取值。求 \(\mathscr U\) 的投影是整的，求 \(G_{x,n+}\) 不变和求 \(\chi\) 等型的投影也是整的，因均为 pro-\(p\) 紧群上的投影。这些投影均与 \(a\) 交换，\(\widetilde T_1\) 正规化 \(G_{x,n+}\)。在 \(M_\chi\) 中得到的格有限自由，因其在矩阵系数模型中可由有限个取值点嵌入 \(L^b\)，且格中所有函数在这些点的取值一致有界。取 \(\lambda\) 进约化时，它因而给出 \(\bar\Lambda\) 作为 \(\langle a\rangle\) 模的直和项。这里即使 \(G_{x,n+}\) 在 \(B(k)\) 中不开，平均仍然有效。

## 2　Tate 上同调的中央字

写 \(s=s_\lambda,H=H_\lambda,S=S_\lambda\)，令 \(\sigma=\operatorname{Int}(s)\)。在 \(\bar\Lambda=\Lambda\otimes\overline{\mathbf F}_\lambda\) 上，以 \(s\) 的实际作用给出 \(\sigma\) 的扩张作用。断言
\[
                  S_1\text{ 平凡作用在 }
                    \widehat H^j(\langle s\rangle,\bar\Lambda)
                    \quad(j=0,1).                                 \tag{40.3}
\]

给出所用模函子性的精确范围。[Cotner–Feng II 引理 9.1.1 及证明](https://arxiv.org/pdf/2609.16387#page=38) 的整 excursion 作用在 \(\Lambda\) 上按标量作用，约化后 \(\bar\Lambda\) 支撑在 \(\Pi\) 的约化半单点。也可以只用该证明中的整测试检测野惯性。对每个野元素与忠实代数表示，其特征多项式恒为单位阵的特征多项式，等式在约化后保持，故支撑中每个半单标记都驯。野像为有限 \(p\) 群，各元素在特征 \(\lambda\) 仍半单。

现在对 \(\bar\Lambda\) 直接用 [Feng 定理 9.1.1 和例 9.1.3](https://arxiv.org/pdf/2312.12542#page=53) 的支撑断言。这一步不要求格的约化不可约。任取上述 Tate 上同调的 \(H(k)\) 不可约子商。其半单标记经 \(\sigma\) 对偶同态送出再半单化后为驯，因系数 Frobenius 扭不改变驯性。由 [Cotner–Feng II 设定 4.1.1](https://arxiv.org/pdf/2609.16387#page=13) 及 [命题 4.4.1 (1)](https://arxiv.org/pdf/2609.16387#page=16)，在惯性上该同态是未歧扭 Levi 的标准嵌入再合成系数 Frobenius，至多差共轭。它在几何点上单射，且未歧 \(\chi\) 数据在惯性上平凡。半单化不能把非平凡有限 \(p\) 群送到幺元，因为半单化所去的幺根只含 \(\lambda\) 幂阶挠元。故 \(H\) 的标记本身驯。以上只用该文第 4 节的模命题，不用对 \(p\) 有限制的 Yu 资料下降定理。

由中央字相容，限制至未歧中央环面 \(S\) 也驯。此处还可将 [FS I.9.6 (i)、(v)、(vi)](https://arxiv.org/pdf/2102.13459#page=36) 用于乘法 \(S\times H\to H\)，其伴随群映射为同构。由未歧环面的类域论，这个字在 \(S_1\) 上平凡。在未歧分裂域上从主单位取范数即见此事，逐层的迹满射也适用于 \(p\) 整除分裂次数。若 (40.3) 失败，则有非平凡 \(S_1\) 字等型。其内一个非零向量在 \(H(k)\) 下的循环模有非零单商，因 \(S_1\) 中央，在该商上仍取此字，矛盾。

## 3　从模自由到精确零迹

若 \(\chi\ne1\)，由 (40.1) 可挑 \(\lambda\) 使 \(\chi|_{S_{\lambda,1}}\ne1\)。其约化仍非平凡。由 §1 中直和项及 (40.3)，\(\bar M_\chi\) 对 \(\langle s_\lambda\rangle\) 的 Tate 上同调为零。故它在该阶 \(\lambda\) 子群上自由。确在特征 \(\lambda\)，生成元的每个大小严格小于 \(\lambda\) 的 Jordan 块都贡献一维零次 Tate 上同调。

写 \(a=a_\lambda a'\) 按 \(\lambda\) 部和素于 \(\lambda\) 部分解，\(\operatorname{ord}(a_\lambda)=\lambda^b\)。将 \(M_\chi\) 的格再按 \(a'\) 的字整分解。每项约化后作为整个 \(\langle a_\lambda\rangle\) 的模也自由。因为将一个大小 \(u<\lambda^b\) 的非零 Jordan 块限制到阶 \(\lambda\) 子群，就是把幂零算子升至 \(\lambda^{b-1}\) 次幂，必有非空且长小于 \(\lambda\) 的链。于是每项格由 Nakayama 提升一组基后，在 \(\mathcal O_L[\langle a_\lambda\rangle]\) 上自由，所给满射由两边整秩相同即为同构。故
\[
                          \operatorname{tr}(a\mid M_\chi)=0 .
\]
这是特征零的精确等式。

对 \(\chi=1\)，先取 \(T_1\) 不变。[P035 (35.2)](P035-regular-trace-divisibility.md) 逐份给出
\(\operatorname{tr}(a\mid\mathscr U^{G_{x,n+}T_1})=0\)，因 \(G_{x,0+}\) 不变量为零。该空间内所有非平凡 \(\widetilde T_1\) 字的迹已为零，故平凡字也为零。最后 \(\mathscr U\) 中的各份导群表示在 \(a\) 及 \(G_{x,n+}\) 不变量上的迹均与 \(\pi\) 相同，因全部搬运来自 \(\widetilde T_1\)。正整数倍的和为零，得 (40.2)。

