# T223　指定实部在各内型上的实际旗与母名

本条对分裂模板的任意中心成立。写 $G$ 为分裂模板，$J$ 为一份内型，$H=\widehat G$，$\kappa:K=H_{\mathrm{der,sc}}\to H$，$Z=Z(K)$。沿 T222 的格配对，用 $h\in X^*(Z)$ 表示内类，方向与后文有序行相同。固定 $r=\lambda\nu^x$ 如 T202，令
\[
  \widehat M=C_H(x),\quad L=\kappa^{-1}(\widehat M),\quad
 K_M=L_{\rm der},\quad U=Z(L)^\circ,\qquad Z_M=Z(K_M).
\]
这里中央实部可单独略去。$L$ 是 $K$ 的 Levi，因交换实环面至中心者其交换差在有限群中，必为幺。故 $K_M$ 是 $\widehat M$ 导群的单连盖，且
\[
        L=K_M U,\qquad Z(L)=ZU=Z_MU.
\]
确 $L$ 除 $Z$ 后是伴随群的 Levi，其中心由删根的自由格给出，故连通。中心的全逆像仍中央，可逐根检验。于是 $U$ 满到该中心。

## 1　旗

写 $\underline M=M/Z(G)$，这是伴随模板 $G_{\rm ad}$ 中相应的 Levi，对偶群为 $L$。实际 $J$ 有此型的相反抛物对，当且仅当
\[
                         h|_{Z\cap U}=1.                    \tag{223.1}
\]
此时定义 $\omega(zu)=h(z)$ 于 $Z(L)$，实际母内类正是
$h_M=\omega|_{Z_M}$。

证明。两旗及其 Levi 同时有理，当且仅当内扭余圈可调入 $\underline M$，由标准对的正规化群即知。以 $B=\underline M_{\rm der}$ 记分裂半单群。因交换商为分裂环面，
$H^1(k,B)\twoheadrightarrow H^1(k,\underline M)$。

由 T222 §4，$H^1(k,B)=X^*(Z(L)/U)$，因为 $\widehat B=L/U$ 且 $Z(L/U)=Z(L)/U$。到 $G_{\rm ad}$ 的诱导映射是沿 $Z\to Z(L)/U$ 的限制。的确 $B_{\rm sc}\to (G_{\rm ad})_{\rm sc}$ 是母导部的标准包含，对应的中心核映射及格的分数配对正是这一限制。同理到 $\underline M_{\rm ad}$ 的映射是沿 $Z_M\to Z(L)/U$ 限制。两映射都单，后者的字由前者唯一确定，存在条件恰为 (223.1)。因有理抛物对在给定实际型内有理共轭，选择不影响实际母内类。证毕。

## 2　分量群

令
\[
   E=\{a\in K:\kappa(a)\in C_H(r)\},\quad
   E_M=\{a\in K_M:\kappa(a)\in C_{\widehat M}(\lambda)\},\qquad
   A=\pi_0 E,\quad A_M=\pi_0 E_M .
\]
则 $E\subset L$，因为实部由 $r$ 内在决定，且 $U$ 中央化母头。故 $E=E_M U$，自然映射 $A_M\to A$ 满，核为 $K_M\cap U$ 在 $A_M$ 中的像。确 $E_M^\circ U=E^\circ$，由有限多个闭陪集的分解即知。若 (223.1) 失败，$\operatorname{Irr}(A,h)$ 为空，因为 $U\subset E^\circ$。若成立，则拉回给保维双射
\[
                \operatorname{Irr}(A,h)
                  \simeq\operatorname{Irr}(A_M,h_M).           \tag{223.2}
\]
确 $h_M$ 在 $K_M\cap U$ 上为一，且 $Z_M$ 与 $Z$ 有相同的像。此处即便有实际旗，仍可能两份允许集合同时为空。


同一母若恰是另一份有界头的最小 Levi，上面计算仍适用。此时用 $C_K$ 的完整逆像中极大环面取代实部中央环面，$U$ 恰为该极大环面，$E_M$ 有限。一般实部的情形不要求此有限性，以上所引群均用分量群。

若使用固定中心补全 $G\hookrightarrow G^+$，$\widehat{G^+}\to H$ 核是中央环面且导部单连，给一份头 $r^+$ 投到 $r$。则
\[
 E=\{a\in K:\ [a,r^+]\subset\ker(\widehat{G^+}\to H)\},\qquad
 N=\pi_0 C_K(r^+)\triangleleft A .
\]
交换差是取值于固定有限中央群的 Weil 字，故 $N$ 自然嵌入，$Y=A/N$ 交换。由于 $U$ 在 $\widehat{G^+}$ 的母内亦中央，$C_K(r^+)=C_{K_M}(\lambda^+) U$，由同一论证 $N_M\to N$ 满，核仍是 $K_M\cap U$ 的像。故 $A_M/N_M=Y$，母荷相容，带荷有限表的限制 Hom 在两层完全一样。分量群、母名和中心荷均未要求 $h$ 在 $\ker\kappa$ 上平凡。

