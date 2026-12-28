# N142　不预设幂零支撑的专化保紧性

令 $k=\overline{\mathbf F}_q$，$R_0=W(k)$，$K=\overline{\operatorname{Frac}R_0}$，$X/R_0$ 光滑射影几何连通曲线，$G$ 分裂连通约化，$Y=\operatorname{Bun}_G(X/R_0)$。可按 [GR §3.1](https://arxiv.org/pdf/2508.02237v1#page=22) 从闭曲线选这样的提升。采用 [A1 附录 F](https://arxiv.org/pdf/2010.01906v2#page=315) 的 $\mathrm{Shv}$，系数 $\overline{\mathbf Q}_\ell,\ \ell\ne p$。本稿中 A1、A2、A3 分别指 AGKRRV 第一、二、三篇，GR 指 Gaitsgory–Raskin。

**命题。** 取 [GR §4.1](https://arxiv.org/pdf/2508.02237v1#page=28) 的连续专化。则

$$
              \mathrm{Sp}:\mathrm{Shv}(Y_K)\longrightarrow
                                  \mathrm{Shv}(Y_k)
                  \quad\text{保持紧对象} .                         \tag{142.1}
$$

只用全丛叠的专化与收缩开集，结论不含 $p$ 下界。要点是不能仅由专化保持可构造性得出 (142.1)，叠上会有正维自同构。

## 一　有限型上的判据

设 $\mathcal U$ 有限型，有秩 $r$ 向量丛 $V$，其全标架空间是有限型代数空间。则对可构造 $D$，

$$
 D\text{ 紧}\quad\Longleftrightarrow\quad
        c_j(V)^{b_j}:D\longrightarrow D[2jb_j](jb_j)
           \text{ 为零，对每个 }1\le j\le r\text{ 及某个 } b_j>0 . \tag{142.2}
$$


向右，$\operatorname{RHom}(D,D)$ 有上界。确紧对象由有限型仿射概形上的可构造对象沿 $a_!$ 的像作有限锥与直和项生成，见 [A1 附录 F.1.1–2](https://arxiv.org/pdf/2010.01906v2#page=313)。与可构造对象求 Hom 化为仿射概形上与 $a^!D$ 求 Hom，有上界。也可直接在各生成元上用概形上高次 Chern 幂为零，再按三角逐次增加幂次。

向左，令 $\mathcal U_i$ 为 $i$ 标架，$D_i$ 为普通拉回，$V_i$ 为商去已给 $i$ 个向量的秩 $r-i$ 商丛。$D_r$ 紧。设 $D_{i+1}$ 紧。到 $V_i^\times$ 的映射 $\mathcal U_{i+1}\to V_i^\times$ 为秩 $i$ 仿射丛，$V_i^\times$ 指去零截面。沿此仿射丛作 $!$ 推前，得 $D_i$ 到 $V_i^\times$ 的拉回差移位及扭，故该拉回紧。这里及下文可表、有限型的光滑映射的 $!$ 推前保紧，因为右伴随是连续的光滑拉回差移位及扭。

再沿 $V_i^\times\to\mathcal U_i$ 作 $!$ 推前。由零截面定位三角，结果差移位为

$$
          \operatorname{Cone}\big(D_i[-2d](-d)
                          \xrightarrow{c_d(V_i)}D_i\big),\qquad d=r-i .
$$

此箭头是 Euler 类，由向量丛紧支迹识别与零截面自交，张 $D_i$ 即可。它的锥紧。又 $c_d(V_i)$ 是 $c_d(V)$ 的拉回，因商掉的丛平凡。八面体公理给任意正幂的锥仍紧，取作用为零的一个正幂，$D_i$ 成为此锥的直和项。下降即得 (142.2)。

## 二　专化

若 $(\mathcal U,V)$ 定义在 $R_0$ 上且两端满足 §一，则

$$
             \mathrm{Sp}(c_j(V_K)_D)
                       = c_j(V_k)_{\mathrm{Sp}(D)} .               \tag{142.3}
$$

对总空间上任一 $\mathbf1\to\mathbf1[m](a)$ 都有此恒等式。确附近圈有自然态射 $i^*A\otimes\Psi D\to\Psi(j^*A\otimes D)$，在 $A$ 为常层移位与 Tate 扭时为同构。用总空间 Chern 类取自然性方块，并用两端的 Chern 类换底即可。可先在有限系数和有限扩张上作此计算，再按 GR §4.1 取极限、反演系数素数。于是 §一 及专化保可构造性给 $\mathrm{Sp}$ 在此有限型叠上保紧。

这里所需的相对向量丛可在任何相对拟紧有界开 $\mathcal U\subset Y$ 上选取。取 $G\hookrightarrow\mathrm{GL}(W)$ 忠实闭嵌入，对相应万有丛 $\mathcal W$ 取 $V=\mathrm{pr}_*\mathcal W(m)$。相对射影性与有界性给一个 $m$，使之局部自由、与换底相容且求值满射。分秩处理。保标架的自同构在 $\mathcal W(m)$ 上平凡，故平凡，同一论证包括无穷小自同构。全标架叠因此是代数空间。亦可取给 $\mathcal W(m)$ 选全截面基的 Quot 开集，再选 $G$-约化，给出通常的商图。这保证调用 §一 所需的商叠对偶性。

## 三　越过非拟紧性

按连通分支工作。取 [GR §5.2 命题 5.2.3](https://arxiv.org/pdf/2508.02237v1#page=37) 的共尾有界开 $j_\theta:Y^{\le\theta}\hookrightarrow Y$，则

$$
               \mathrm{Sp}(j_{\theta,K,!}D)
                   \simeq j_{\theta,k,!}\mathrm{Sp}(D).
$$

此处只引用全层范畴的几何命题，不用 GR 关于特殊端幂零子范畴的等价。说明界的选择。按 [Drinfeld–Gaitsgory 命题 9.2.2 及 §§10–11](https://arxiv.org/pdf/1112.2402#page=56) 的各 $c_i$ 取 $\theta$ 充分深。对闭、泛纤维取共同的上界。用 $c_i$ 代 §9.3 的 $2g-2$，其引理 9.3.4 的比较只用单根配对不等式。可对所有 $i$ 统一加大到同一数。所用两个消失是远离 Levi 墙时的 $H^1(\mathfrak n_P)=H^0(\mathfrak g/\mathfrak p)=0$，参见该文命题 10.1.3 和 §11.1。它们在族中给开条件，收缩由同一 Levi 中心余标相对定义。按该文 §9.4、附录 B 的分层逐次用 GR 命题 5.2.5 即可。这里无需所有特征都取 $c_i=2g-2$，也无需整个开集差是一块收缩层。

最后，任意紧对象是某充分深开上紧对象的 $j_!$ 延拓。这可由拟紧开穷尽及 $j_!\dashv j^!$ 直接看出。各 $j_!$ 全忠实保紧，各对象由这些开上的限制作零延拓后取滤过余极限。紧对象的恒等通过某一步，且本质像对直和项封闭。在已知位于像内时，原对象在该开上的限制仍紧，用 $j_!$ 全忠实且连续即可。于是 §二 和本节开嵌入交换式给出 (142.1)。

**用途。** 在坏特征不可先用 A1 附录 D。对只在特征零形成的紧对象，可以先沿全层范畴取专化，再为专化后的满子范畴构造对偶与投影。这也是 (142.1) 将要用于的方向。
