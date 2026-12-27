# L350　忘掉母中心格再张未歧整族，逐层保紧

本条起服务于去掉 L335 (687) 的通用未歧族论证。只设 \(G\) 分裂层模板中心连通，\(M\) 是任一 Levi，\(P\) 为相应抛物。基本及非基本 Newton 层全部包括。按 L315–316 记
\[
       \mathcal C_{M,\Xi}
        =D(\operatorname{Bun}_M,L)\otimes_{D(L[\Xi])}D(L)
\]
为中心自由格取增广的系数范畴，\(L=\overline{\mathbf Q}_\ell\)。系数理论用 [Li-Huerta, Appendix B.4](https://math.mit.edu/~sdlh/papers/hp.pdf) 的动机换底。母中心和高中心分别记 \(Z_M,Z_G\)。

## 1　相对次数格

设 \(\Xi_G\subset Z_G(k)\) 是满次数格，在 \(Z_M(k)\) 内选相对满格 \(\Xi'\)，使
\[
                     \Xi_M=\Xi_G\times\Xi'
\]
仍为 \(Z_M(k)\) 满次数格。可令局部所需的有限阶中央字在两格上都平凡。取 \(\Lambda\) 为母上去掉高中心的未歧方向的赋值格，\(\kappa:M^{\rm ab}(k)\to\Lambda\) 为次数同态。具体可将 \(M^{\rm ab}\) 的分裂赋值格模去 \(Z_G\) 的有理张成后取像。\(Z_M\to M^{\rm ab}\) 等源，故
\[
          \kappa|_{\Xi_G}=0,\qquad
          \kappa|_{\Xi'}:\Xi'\hookrightarrow\Lambda
                                  \text{ 的指数有限}.                 \tag{710}
\]

也可取与这一未歧环面有限等源的一份参数环面，只需 (710)，不要求指数一。写
\(A=L[\Lambda]\)，\(\mathfrak m=\ker(A\to L)\)，\([v]\) 表群环基元。令 \(\Delta_A\) 为 \(\operatorname{Bun}_{M^{\rm ab}}\) 上的普遍字层，在每一次数成分的 \([*/M^{\rm ab}(k)]\) 范畴中由
\[
                    z\longmapsto [\kappa(z)]\in A^\times
\]
给出，亦记其到 \(\operatorname{Bun}_M\) 的拉回。它是一条秩一 \(A\) 线；作为 \(L\) 层允许无限维。中心 \(\Xi_G\) 作用平凡，故张这份层保留增广 \(\Xi_G\) 的相干模结构。设
\[
    {\rm Tw}_A:\mathcal C_{M,\Xi_M}\longrightarrow\mathcal C_{M,\Xi_G},
       \qquad Y\longmapsto
                 {\rm For}_{\Xi_M/\Xi_G}(Y)\otimes_L\Delta_A .       \tag{711}
\]
\({\rm For}\) 是忘掉额外增广模结构，而**不是**再次取格余不变。函子精确、保余极限，输出带 \(A\) 作用。对每个 Newton 层，按 \(M_b(k)\to M^{\rm ab}(k)\) 读出同一字。确 abelianization 可沿 \(M\) 丛及其自同构群同时作，纤维上的中心元始终是原来 \(Z_M(k)\) 的同一个元。非基本层也没有引入额外中心次数字。

## 2　保紧证明

**命题。** (711) 将紧对象送到紧对象，指忘掉 \(A\) 作用后在 \(\mathcal C_{M,\Xi_G}\) 中紧，不只是在 \(A\) 模范畴中紧。

证明。L315 §2、L316 §2 给出下述准则：对象紧当且仅当支撑在有限多个 Newton 层，且每层 \(*\) 限制紧。为回忆充分性，在包含支撑的一个有限开子叠内，对闭层的 \(*\) 限制取 \(i_\sharp\) 后减去，其余纤维来自开补。由于 \(i_\sharp\) 保紧且其各层限制紧，归纳开补，再用开延拓保紧即可。必要性见上述两条的生成元计算。这里有限多个层在一个有限开子叠内，因为每层有拟紧开邻域。格换底不增加支撑。

取任一 \(b\)，置 \(J=M_b(k)/\Xi_G\)，\(D=\Xi_M/\Xi_G\subset J\)。在这层上 (711) 是 \(J/D\) 模的膨胀后外张 \(A\)，取对角作用，\(g\in J\) 在后者上乘 \([\kappa(g)]\)。任一紧开 \(K\subset J\) 都在 \(\kappa\) 的核内，故与 \(D\) 交平凡。以 \(L[J/DK]\) 为 \(J/D\) 的紧生成元，取任意小的 \(K\) 即够。则

\[
 \begin{split}
    L[J/DK]\otimes_L A
      &\simeq {\rm c\!-\!Ind}_{DK}^{J}(A|_{DK})\\
      &\simeq L[J/K]^{\oplus[\Lambda:\kappa(D)]}.                    \tag{712}
 \end{split}
\]
首式是紧诱导张量恒等式。后式因 \(A\) 对 \(DK\) 分解成 \(\Lambda/\kappa(D)\) 个自由 \(D\) 轨，每个是 \(L[DK/K]\)；余下用紧诱导传递。于是保这一层的全部紧对象。按上述有限层准则，得命题。

此处仅用 \({\rm For}_{\Xi_M/\Xi_G}\) 也保紧，因余格自由有限秩，用其 Koszul 分辨可将 \(L[J/DK]\) 写成有限个 \(L[J/K]\) 的迭代锥，详见 L443。张整个普遍族还将受限的额外中心方向恢复成自由次数，故另要上面的保紧计算。式 (712) 的有限指数出现在整族中；L353 将证明只取 \(\mathfrak m\) 的广义分量后不会重复读取相同的固定中央字。
