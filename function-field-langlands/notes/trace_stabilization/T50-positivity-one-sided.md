# T50　真低已知时由普通非负性得到的单向误差控制

保留 T40–49。$G$ 分裂物理中心连通，$K=\widehat G_{\rm der}$，$Z=Z(K)$。先设每一命中真第一层的稳定转移均已由 T46 逐个局部张量定出。特别在指定的原球弱类及下文的有限个额外弱块中，无须从待求的主稳定标量推定真低。这里给出何时能够**完全避开上层域相位**的判据。

## 1　单个严格来源

设球弱类中只有一个严格来源 $\psi$，$S=C_K(\psi)$，$\mathcal S=S/Z$。定义
$$
 \begin{split}
    V_\psi&=\bigotimes_{v\in\Sigma} A_{v,\psi,1},\\
    P_\psi&={1\over|S|}\sum_{s\in S}\epsilon_\psi(st_A)
                                      \bigotimes_{v\in\Sigma} A_{v,\psi,s},\\
    T_{\mathcal C}&=P_\psi+\Delta_\psi V_\psi .
 \end{split}                                                        \tag{1}
$$
最后一式定义的差标量确实存在，因为 T40、T41 和真低输入已经证明未知处只在 $s\in Z$ 的主稳定项。沿 T46 (3) 取泛母端件，有
$$
                 \Delta_\psi=m_\psi-1_{\epsilon_\psi=1},              \tag{2}
$$
其中 $m_\psi$ 为真实普通端件重数。特别 $\Delta_\psi$ 是整数，且若 $\epsilon_\psi\ne1$ 则 $\Delta_\psi\ge0$。

若 $\epsilon_\psi=1$，只需在一处或有限处有一份局部张量 $\pi$ 满足
$$
               [V_\psi:\pi]>0,\qquad [P_\psi:\pi]<[V_\psi:\pi].       \tag{3}
$$
由真实重数非负和整性，仍得 $\Delta_\psi\ge0$。其它位置可取泛母端件，因为全部有序行在相应端件上为一。也可加入原来的好点作为额外测试，$\Delta_\psi$ 不变，因在该处原球单位上各有序行的读数都是一。若局部普通行的 $\operatorname{Irr}S$ 增强有效，(3) 只要求某个局部增强表示对 $S$ 作用非平凡。无需已经检测全部 $S$、无需忠实或每个不可约字符都出现。

这里须先加一个符号修正。按 L01 (10)、L09 (48)，在其反温有效性输入下，$A_{v,\psi,x}$ 在 $\pi_v$ 的系数是
$$
  \operatorname{Tr}\big((xt_A)^{-1}\mid \rho_{\pi_v}\big),
$$
其中 $\rho_{\pi_v}$ 是真正的不可约增强。故在 (3) 中须取的是 $\rho(t_A)=+1$，并且对 $S$ 不平凡的一份增强张量。$t_A$ 非平凡时不能只检验对 $S$ 是否非平凡。以下给出精确的替代版本。

## 2　正规表示给出的全部整性区间

令
$$
   \mathcal S_v=\pi_0 C_K(\psi_v)/\operatorname{im}Z,\qquad
   H=\operatorname{im}\big(\mathcal S\to\prod_{v\in\Sigma}\mathcal S_v\big),
   \qquad d=|H|,\quad k=\ker(\mathcal S\to H).
$$
可扩大 $\Sigma$ 使 $k$ 等于所有位置的共同核，因原群有限。原局部头固定时，纯反温的单值三元组沿 L01 的开轨唯一，故映射的共轭类不依额外局部选择。设沿 L09 和温增强完整性，每个 $\mathcal S_v$ 的所有不可约表示均由一份实际局部件给出。不须已有其可幺化或全域出现。对相应的局部不可约张量 $\rho=\bigotimes_v\rho_v$，取每个局部件的系数得
$$
                 m(\rho)
                 =\dim\operatorname{Hom}_{\mathcal S}(\epsilon_\psi,\rho)
                      +\Delta_\psi\operatorname{Tr}(t_A|\rho)
                 \quad\in\mathbb Z_{\ge0}.                              \tag{4}
$$
把全乘积群的正规表示限制到 $H$，是正整数重的 $H$ 正规表示。因 $t_A$ 在每个 $\mathcal S_v$ 中为中央元，可按其本征号分别对 (4) 以局部维数的积加权求和。除掉上述公共正整数即得

* 若 $t_A\in k$，则 $0\le1_{\epsilon_\psi|_k=1}+d\Delta_\psi$。
* 若 $t_A\notin k$，则两式同时成立
$$
   0\le 1_{\epsilon_\psi|_k=1,\ \epsilon_\psi(t_A)=+1}
                                  +\tfrac12 d\Delta_\psi,\qquad
   0\le 1_{\epsilon_\psi|_k=1,\ \epsilon_\psi(t_A)=-1}
                                  -\tfrac12 d\Delta_\psi .              \tag{5}
$$
这是因非单位二阶元在正规表示上两种号各占一半。$\operatorname{Hom}$ 重数为一当且仅当字下到 $H$，且落在该号中。

特别，若 $t_A$ 在至少一处有效，并满足下列任一条件，原域完整普通公式 $T_{\mathcal C}=P_\psi$ 已证，无需域作用相位：

1. 所有位置共同看见的 $H$ 阶大于二。
2. $\epsilon_\psi$ 在共同核 $k$ 上非平凡。

另若 $t_A\in k$，只要 $H\ne1$ 或 $\epsilon_\psi\ne1$，均有 $\Delta_\psi\ge0$。若 $H=1$ 且 $\epsilon_\psi=1$，则尚有 $\Delta_\psi=-1$ 的可能。若 $t_A\notin k$、$d=2$ 且根数字下到 $H$，则还允许 $\Delta_\psi=-\epsilon_\psi(t_A)$，对应把二阶分量群的两个字交换。此处错误选择会保留每一张量重数的非负性，不能省掉最后的判断。

## 3　同一弱类内的多个严格来源

若真低普通已逐张量确定，可将 (1) 写为
$$
     T_{\mathcal C}
       =\sum_{\alpha\in\mathcal C}P_\alpha
                  +\sum_{\lambda} \Delta_\lambda V_\lambda ,
$$
$\lambda$ 按所测位置的全组地方半单头取值。各 $\Delta_\lambda$ 仍为整数。在各处取相应地方指定头的端点系数即可，因这些头的不可约支撑互斥。对同一 $\lambda$，$t_A$ 是共同的局部中央元，令 $H_\alpha,k_\alpha,d_\alpha$ 各按该严格来源定义。若 $t_A$ 在其中一处有效，便同时在每个 $H_\alpha$ 有效。用同一正规表示除以**全乘积群的阶**，得到
$$
  -\!\!\sum_{\alpha:\lambda,\ \epsilon_\alpha|_{k_\alpha}=1,\
                         \epsilon_\alpha(t_A)=+1}\!\!\frac{2}{d_\alpha}
      \le\Delta_\lambda\le
   \!\!\sum_{\alpha:\lambda,\ \epsilon_\alpha|_{k_\alpha}=1,\
                         \epsilon_\alpha(t_A)=-1}\!\!\frac{2}{d_\alpha}. \tag{6}
$$
若 $t_A$ 无效，则下界换为 $-\sum_{\alpha:\lambda,\epsilon_\alpha|_{k_\alpha}=1} 1/d_\alpha$，不主张上界。因而当 (6) 两端绝对值都严格小于一时直接解决该地方头组。若每组下界绝对值严格小于一，且已知 T46 的**总和**，则所有 $\Delta_\lambda\ge0$ 且总和零，亦得完整普通公式。这里无须把真实谱按各个严格来源作先验分解。

