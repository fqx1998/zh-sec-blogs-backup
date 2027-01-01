---
title: PPO的前身：TRPO 直观理解与算法理论
author: Adam Ben
blog_name: Adam8enの8log
blog_url: https://adamben.top/
source_url: https://adamben.top/posts/5aeb5621609c
published_at: '2026-10-15'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Reinforcement-Learning
- TRPO
summary: 主要详细的介绍了TRPO的数学推导流程
license: 版权归原作者所有
content_hash: sha256:a353a8745c6021cd63c655143c216eb18197b46764c69c49cae5fdab838e664e
---

> **原文标题**：PPO的前身：TRPO 直观理解与算法理论
> **作者 / 博客**：Adam Ben（[Adam8enの8log](https://adamben.top/)）
> **原文链接**：<https://adamben.top/posts/5aeb5621609c>
> **发布日期**：2026-10-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

RL笔记 · 五
PPO的前身：TRPO 直观理解与算法理论

## TRPO

TRPO算法的全称是：**T**rust **R**egion **P**olicy **O**ptimization，翻译一下就是置信域策略优化。

什么是置信域呢？就是旧策略的邻域。

> 邻域的概念学过数学分析的话应该都很熟悉，就是样本点附近的一小块区域。在二维数轴，可以表示为(x−δ,x+δ)(x-\delta,x+\delta)(x−δ,x+δ)，δ\deltaδ是一个很小的实数；在三维空间中，则可以理解为以样本点为中心，半径很小的一个球；多维空间中依此类推。

那么置信域策略优化，顾名思义，就是在旧策略的邻域里优化策略。我们用KL散度来衡量新旧策略的远近，并将其限制在阈值内。关于KL散度的具体信息会在后续介绍。

TRPO最突出的一点在于，它从理论上证明了自己是单调改进的。之前我们学习的很多算法，不管是Q-learning还是QAC，在进行梯度下降/上升时如果更新步长/步子迈得太大的话，是有可能越过极值点导致性能下降的。而TRPO从数学上证明，这套算法的更新改进一定是上升的，这无疑是一块里程碑式的成就。

接下来我们来详细讲解TRPO的推导过程。

## 推导流程

首先，我们需要知道我们的优化目标是什么，在TRPO中，我们的优化目标是新旧策略的期望回报。

### 期望回报

我们定义策略 π\piπ 的期望回报为：

η(π)=Es0,a0,⋯[∑t=0∞γtr(st)]\eta(\pi) = \mathbb{E}_{s_0, a_0, \cdots} \left[ \sum_{t=0}^{\infty} \gamma^t r(s_t) \right]
η(π)=Es0​,a0​,⋯​[t=0∑∞​γtr(st​)]

这个式子不难理解，内部其实就是discounted return折扣回报，外部对其求一次期望。新旧策略的期望是有一个差值的，Kakade & Langford, 2002的工作证明了

新策略的期望回报=旧策略的期望回报+新策略在旧策略优势函数上的累计期望\text{新策略的期望回报} = \text{旧策略的期望回报} + \text{新策略在旧策略优势函数上的累计期望}
新策略的期望回报=旧策略的期望回报+新策略在旧策略优势函数上的累计期望

用数学公式表达如下：

η(π~)=η(π)+Es0,a0,⋯∼π~[∑t=0∞γtAπ(st,at)]\eta(\tilde{\pi}) = \eta(\pi) + \mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} \left[ \sum_{t=0}^{\infty} \gamma^t A_\pi(s_t, a_t) \right]
η(π~)=η(π)+Es0​,a0​,⋯∼π~​[t=0∑∞​γtAπ​(st​,at​)]

对于第二项中的Aπ(st,at)A_\pi(s_t, a_t)Aπ​(st​,at​)，这就是我们先前在Actor-Critic算法中引入的优势函数，其含义是在采取策略π\piπ时，执行动作ata_tat​带来的动作价值与状态sts_tst​下采取所有动作aaa的加权平均值之差，也可以表达为Q(st,at)−V(s)Q(s_t,a_t) - V(s)Q(st​,at​)−V(s)，用于衡量当前动作优于平均表现的程度。

我们知道，期望具有线性性质。若级数收敛，则求期望和求无穷级数可以交换顺序，因此我们可以得到：

Es0,a0,⋯∼π~[∑t=0∞γtAπ(st,at)]=∑t=0∞γt⋅Es0,a0,⋯∼π~[Aπ(st,at)]\mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} \left[ \sum_{t=0}^\infty \gamma^t A_\pi(s_t, a_t) \right] = \sum_{t=0}^\infty \gamma^t \cdot \mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} \left[ A_\pi(s_t, a_t) \right]
Es0​,a0​,⋯∼π~​[t=0∑∞​γtAπ​(st​,at​)]=t=0∑∞​γt⋅Es0​,a0​,⋯∼π~​[Aπ​(st​,at​)]

> 在继续推导TRPO前，这里我们先引入一个概念：折扣访问频率（状态占据度量）
>
> ρπ(s)=P(s0=s)+γP(s1=s)+γ2P(s2=s)+⋯\rho_\pi(s) = P(s_0 = s) + \gamma P(s_1 = s) + \gamma^2 P(s_2 = s) + \cdots
> ρπ​(s)=P(s0​=s)+γP(s1​=s)+γ2P(s2​=s)+⋯
>
> 它其实就是把策略π\piπ下的每个状态出现频率前乘以一个对应的折扣率γ\gammaγ，表示状态 sss 在策略 π\piπ 下的长期权重
>
> 我们把经过 ttt 步后处于状态 sss 的折扣概率求和，就得到这么一个式子：
>
> ρπ~(s)=∑t=0∞γt⋅Ps0∼d,π~[st=s]\rho_{\tilde{\pi}}(s) = \sum_{t=0}^\infty \gamma^t \cdot \mathbb{P}_{s_0 \sim d, \tilde{\pi}} [s_t = s]
> ρπ~​(s)=t=0∑∞​γt⋅Ps0​∼d,π~​[st​=s]

如果我们将 Aπ(st,at)A_\pi(s_t, a_t)Aπ​(st​,at​) 视为随机变量，则它的期望可以分解为：

Es0,a0,⋯∼π~[Aπ(st,at)]=∑s∑aAπ(s,a)⋅Ps0,a0,⋯∼π~(st=s,at=a)\mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} [A_\pi(s_t, a_t)] = \sum_s \sum_a A_\pi(s, a) \cdot \mathbb{P}_{s_0, a_0, \cdots \sim \tilde{\pi}} (s_t = s, a_t = a)
Es0​,a0​,⋯∼π~​[Aπ​(st​,at​)]=s∑​a∑​Aπ​(s,a)⋅Ps0​,a0​,⋯∼π~​(st​=s,at​=a)

对求和部分的第二项，我们把联合概率拆成边缘概率与条件概率的乘积：

P[st=s,at=a]=P[st=s]⋅P[at=a∣st=s]\mathbb{P} [s_t = s, a_t = a] = \mathbb{P} [s_t = s] \cdot \mathbb{P} [a_t = a \mid s_t = s]
P[st​=s,at​=a]=P[st​=s]⋅P[at​=a∣st​=s]

由于强化学习是马尔可夫链，即动作选择仅依赖当前状态，我们尽量用初状态和策略去表示。先说P[at=a∣st=s]\mathbb{P} [a_t = a \mid s_t = s]P[at​=a∣st​=s]，它其实可以直接用策略函数来表示：

P[at=a∣st=s]=π~(a∣s)\mathbb{P} [a_t = a \mid s_t = s] = \tilde{\pi}(a \mid s)
P[at​=a∣st​=s]=π~(a∣s)

我们把P[st=s,at=a]\mathbb{P} [s_t = s, a_t = a]P[st​=s,at​=a]用马尔科夫链的形式表达为Ps0,a0,⋯∼π~(st=s,at=a)\mathbb{P}_{s_0, a_0, \cdots \sim \tilde{\pi}} (s_t = s, a_t = a)Ps0​,a0​,⋯∼π~​(st​=s,at​=a)，再代入上式，就得到了：

Ps0,a0,⋯∼π~(st=s,at=a)=Ps0,a0,⋯∼π~(st=s)⋅π~(a∣s)\mathbb{P}_{s_0, a_0, \cdots \sim \tilde{\pi}} (s_t = s, a_t = a) = \mathbb{P}_{s_0, a_0, \cdots \sim \tilde{\pi}} (s_t = s) \cdot \tilde{\pi}(a \mid s)
Ps0​,a0​,⋯∼π~​(st​=s,at​=a)=Ps0​,a0​,⋯∼π~​(st​=s)⋅π~(a∣s)

把这个式子代回Aπ(st,at)A_\pi(s_t, a_t)Aπ​(st​,at​)优势函数的期望表达式中，就得到了：

Es0,a0,⋯∼π~[Aπ(st,at)]=∑s∑aAπ(s,a)⋅Ps0,a0,⋯∼π~(st=s)⋅π~(a∣s)\mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} [A_\pi(s_t, a_t)] = \sum_s \sum_a A_\pi(s, a) \cdot \mathbb{P}_{s_0, a_0, \cdots \sim \tilde{\pi}} (s_t = s) \cdot \tilde{\pi}(a \mid s)
Es0​,a0​,⋯∼π~​[Aπ​(st​,at​)]=s∑​a∑​Aπ​(s,a)⋅Ps0​,a0​,⋯∼π~​(st​=s)⋅π~(a∣s)

把折扣因子加上，就得到了完整的新策略在旧策略优势函数上的累计期望：

Es0,a0,⋯∼π~[γtAπ(st,at)]=γt⋅(∑s∑aAπ(s,a)⋅P(st=s)⋅π~(a∣s))\mathbb{E}_{s_0, a_0, \cdots \sim \tilde{\pi}} \left[ \gamma^t A_\pi(s_t, a_t) \right] = \gamma^t \cdot \left( \sum_s \sum_a A_\pi(s, a) \cdot \mathbb{P}(s_t = s) \cdot \tilde{\pi}(a \mid s) \right)
Es0​,a0​,⋯∼π~​[γtAπ​(st​,at​)]=γt⋅(s∑​a∑​Aπ​(s,a)⋅P(st​=s)⋅π~(a∣s))

我们把得到的期望关于ttt求和，就得到了：

∑t=0∞∑s∑aγt⋅Aπ(s,a)⋅P(st=s)⋅π~(a∣s)\sum_{t=0}^\infty \sum_s \sum_a \gamma^t \cdot A_\pi(s, a) \cdot \mathbb{P}(s_t = s) \cdot \tilde{\pi}(a \mid s)
t=0∑∞​s∑​a∑​γt⋅Aπ​(s,a)⋅P(st​=s)⋅π~(a∣s)

我们交换一下求和顺序，把关于ttt求和的无穷级数放在里面，得到：

∑s∑a(∑t=0∞γt⋅P(st=s))⋅π~(a∣s)⋅Aπ(s,a)\sum_s \sum_a \left( \sum_{t=0}^\infty \gamma^t \cdot \mathbb{P}(s_t = s) \right) \cdot \tilde{\pi}(a \mid s) \cdot A_\pi(s, a)
s∑​a∑​(t=0∑∞​γt⋅P(st​=s))⋅π~(a∣s)⋅Aπ​(s,a)

注意到(∑t=0∞γt⋅P(st=s))\left( \sum_{t=0}^\infty \gamma^t \cdot \mathbb{P}(s_t = s) \right)(∑t=0∞​γt⋅P(st​=s))就是我们之前定义的折扣访问频率ρπ~(s)\rho_{\tilde{\pi}}(s)ρπ~​(s)，将其代入，得到：

∑sρπ~(s)∑aπ~(a∣s)Aπ(s,a)\sum_s \rho_{\tilde{\pi}}(s) \sum_a \tilde{\pi}(a \mid s) A_\pi(s, a)
s∑​ρπ~​(s)a∑​π~(a∣s)Aπ​(s,a)

因此，新策略的期望回报可以表示为：

η(π~)=η(π)+∑sρπ~(s)∑aπ~(a∣s)Aπ(s,a)\eta(\tilde{\pi}) = \eta(\pi) + \sum_s \rho_{\tilde{\pi}}(s) \sum_a \tilde{\pi}(a \mid s) A_\pi(s, a)
η(π~)=η(π)+s∑​ρπ~​(s)a∑​π~(a∣s)Aπ​(s,a)

但这个式子依旧是不可计算的，因为公式的第二项中包含新策略本身π~\tilde{\pi}π~，我们只能用旧策略π\piπ来计算。因此，我们引入一个代理函数

Lπ(π~)=η(π)+∑sρπ(s)∑aπ~(a∣s)Aπ(s,a)L_\pi(\tilde{\pi}) = \eta(\pi) + \sum_s \rho_\pi(s) \sum_a \tilde{\pi}(a \mid s) A_\pi(s, a)
Lπ​(π~)=η(π)+s∑​ρπ​(s)a∑​π~(a∣s)Aπ​(s,a)

### 代理函数

这个代理函数的实质就是把新策略的折扣访问频率ρπ~(s)\rho_{\tilde{\pi}}(s)ρπ~​(s)替换为旧策略的折扣访问频率ρπ(s)\rho_{\pi}(s)ρπ​(s)，只保留了新策略的动作分布 π~(a∣s)\tilde{\pi}(a \mid s)π~(a∣s)。也就是把折扣访问频率当作固定的（用旧策略算），只让动作选择随着新策略变。这么做是因为折扣访问频率/状态分布对策略的变化不敏感，而动作分布直接决定了优势函数怎么被加权。

注意到，当 π~=π\tilde{\pi} = \piπ~=π 时：

Lπ(π)=η(π)+∑sρπ(s)∑aπ(a∣s)Aπ(s,a)L_\pi(\pi) = \eta(\pi) + \sum_s \rho_\pi(s) \sum_a \pi(a|s) A_\pi(s, a)
Lπ​(π)=η(π)+s∑​ρπ​(s)a∑​π(a∣s)Aπ​(s,a)

而

∑aπ(a∣s)Aπ(s,a)=∑aπ(a∣s)(Qπ(s,a)−Vπ(s))=Vπ(s)−Vπ(s)=0\sum_a \pi(a|s) A_\pi(s, a) = \sum_a \pi(a|s) \left( Q_\pi(s, a) - V_\pi(s) \right) = V_\pi(s) - V_\pi(s) = 0
a∑​π(a∣s)Aπ​(s,a)=a∑​π(a∣s)(Qπ​(s,a)−Vπ​(s))=Vπ​(s)−Vπ​(s)=0

所以：

Lπ(π)=η(π)L_\pi(\pi) = \eta(\pi)
Lπ​(π)=η(π)

说明在旧策略处，代理函数的值等于真实目标函数的值。

对 π~\tilde{\pi}π~ 求梯度，在 π~=π\tilde{\pi} = \piπ~=π 处：

∇π~Lπ(π~)∣π~=π=∇π~η(π~)∣π~=π\nabla_{\tilde{\pi}} L_\pi(\tilde{\pi}) \bigg|_{\tilde{\pi} = \pi} = \nabla_{\tilde{\pi}} \eta(\tilde{\pi}) \bigg|_{\tilde{\pi} = \pi}
∇π~​Lπ​(π~)∣∣∣∣∣​π~=π​=∇π~​η(π~)∣∣∣∣∣​π~=π​

也就是说，在旧策略 π\piπ 处，LπL_\piLπ​ 和 η\etaη 的值相同且一阶梯度相同。那么在旧策略附近优化 LπL_\piLπ​，就近似于优化 η\etaη。

### KL散度与TV散度

我们在上文提到，要在旧策略**附近**优化 LπL_\piLπ​，才能近似于优化 η\etaη。如何定义这个“附近”呢？这里我们需要引入一个概念：KL散度。

对于两个离散的概率分布ppp和qqq，KL散度的定义为：

DKL(P∣∣Q)=Ep[log⁡P(x)Q(x)]=∑ipilog⁡piqiD_{KL}(P||Q) = E_p \left[ \log \frac{P(x)}{Q(x)} \right] = \sum_i p_i \log \frac{p_i}{q_i}
DKL​(P∣∣Q)=Ep​[logQ(x)P(x)​]=i∑​pi​logqi​pi​​

它用于衡量两个概率分布的**远近**，表示用qqq来近似ppp时的信息损失。

> 注意这里我们用词是“远近”而不是“距离”，因为“距离”一般需要满足两边之和大于第三边等定义，而对于概率分布来说并没有这种定义，所以用户“远近”表述更加得体。

除此之外，还有TV散度：

DTV(P∣∣Q)=12∑i∣pi−qi∣D_{TV}(P||Q) = \frac{1}{2} \sum_i |p_i - q_i|
DTV​(P∣∣Q)=21​i∑​∣pi​−qi​∣

根据Pinsker不等式

∥Q−P∥TV≤12DKL(Q∥P)\|Q - P\|_{\text{TV}} \leq \sqrt{\frac{1}{2} D_{\text{KL}}(Q\|P)}
∥Q−P∥TV​≤21​DKL​(Q∥P)​

将该不等式两边分别平方化简，就得到了

DTV(p∥q)2≤DKL(p∥q)D_{TV}(p\|q)^2 \leq D_{KL}(p\|q)
DTV​(p∥q)2≤DKL​(p∥q)

论文证明了代理函数 LπL_\piLπ​ 和真实的性能 η\etaη 存在一个误差下界：

η(πnew)≥Lπold(πnew)−4ϵγ(1−γ)2α2\eta(\pi_{new}) \geq L_{\pi_{old}}(\pi_{new}) - \frac{4\epsilon\gamma}{(1 - \gamma)^2} \alpha^2
η(πnew​)≥Lπold​​(πnew​)−(1−γ)24ϵγ​α2

其中 ϵ\epsilonϵ 为优势函数 Aπ(s,a)A_\pi(s, a)Aπ​(s,a) 在各个 sss 与 aaa 上的最大值。

ϵ=max⁡s,a∣Aπ(s,a)∣\epsilon = \max_{s,a} |A_\pi(s, a)|
ϵ=s,amax​∣Aπ​(s,a)∣

而 α\alphaα 为新旧两个策略在所有状态下的最大总变差散度，就是KL散度。我们把 4ϵγ(1−γ)2\frac{4\epsilon\gamma}{(1 - \gamma)^2}(1−γ)24ϵγ​ 视为一个常数 CCC，就得到了：

η(π~)≥Lπ(π~)−C⋅DKLmax⁡(π,π~)\eta(\tilde{\pi}) \geq L_\pi(\tilde{\pi}) - C \cdot D_{KL}^{\max}(\pi, \tilde{\pi})
η(π~)≥Lπ​(π~)−C⋅DKLmax​(π,π~)

### MM算法

我们把刚刚得到的不等式右边作为新策略的**性能下界**，就有：

M(π)=Lπ(π~)−C⋅DKLmax⁡(π,π~)M(\pi) = L_\pi(\tilde{\pi}) - C \cdot D_{KL}^{\max}(\pi, \tilde{\pi})
M(π)=Lπ​(π~)−C⋅DKLmax​(π,π~)

那么，只要我们提升 M(π)M(\pi)M(π)，或者说最大化 M(π)M(\pi)M(π)，就能保证 η\etaη 的性能单调上升。通过不断提高下界的方式去优化目标函数，这种思想在VAE中也有体现。

这种算法叫做Minorization-Maximization，简称MM算法。它的做法就是每次迭代找到目标函数的一个下界函数，并且不断求这个下界函数的最大值。此时目标函数的性能一定是上升的，因为它必须要大于下界函数。

### 置信域

在下界函数中，我们追求 Lπ(π~)L_\pi(\tilde{\pi})Lπ​(π~) 更大，C⋅DKLmax⁡(π,π~)C \cdot D_{KL}^{\max}(\pi, \tilde{\pi})C⋅DKLmax​(π,π~) 可被视为一个惩罚项。

但是，这个下界函数还是有一个问题。我们知道，C=4ϵγ(1−γ)2C = \frac{4\epsilon\gamma}{(1 - \gamma)^2}C=(1−γ)24ϵγ​，分母中含有 (1−γ)2(1 - \gamma)^2(1−γ)2 。这就导致 CCC 通常很大，也就是惩罚项的权重过高。它会大幅度抑制 DKLmax⁡(π,π~)D_{KL}^{\max}(\pi, \tilde{\pi})DKLmax​(π,π~) 的更新，让每一轮的参数更新幅度过小。

我们的做法是将惩罚项改为置信域。将原来的问题：

maximizeθ[Lθold(θ)−C⋅DKLmax⁡(θold,θ)]\underset{\theta}{\text{maximize}} \left[ L_{\theta_{old}}(\theta) - C \cdot D_{KL}^{\max}(\theta_{old}, \theta) \right]
θmaximize​[Lθold​​(θ)−C⋅DKLmax​(θold​,θ)]

变成：

maximizeθLθold(θ)subject toD‾KLρθold(θold,θ)≤δ\begin{array}{ll}
\underset{\theta}{\text{maximize}} & L_{\theta_{old}}(\theta) \\
\text{subject to} & \overline{D}_{KL}^{\rho_{\theta_{old}}}(\theta_{old}, \theta) \leq \delta
\end{array}
θmaximize​subject to​Lθold​​(θ)DKLρθold​​​(θold​,θ)≤δ​

同样是让 Lθold(θ)L_{\theta_{old}}(\theta)Lθold​​(θ) 最大，我们将其变为了一个带约束条件的最大化问题。这里我们让KL散度小于等于一个阈值 δ\deltaδ，同时把最大KL散度 DKLmax⁡D_{KL}^{\max}DKLmax​，变为了平均KL散度 D‾KLρθold\overline{D}_{KL}^{\rho_{\theta_{old}}}DKLρθold​​​。

之所以这么做，是因为给最大KL散度做约束的话，要求所有状态的KL散度都小于某个值，这是难以实现的。而平均KL散度实际上约束的是旧策略访问到的状态的平均KL散度，相对于最大KL散度的约束没有那么高。平均KL散度的表示如下：

D‾KLρ(θ1,θ2):=Es∼ρ[DKL(πθ1(⋅∣s)∥πθ2(⋅∣s))]\overline{D}_{KL}^{\rho}(\theta_1, \theta_2) := \mathbb{E}_{s \sim \rho} \left[ D_{KL}(\pi_{\theta_1}(\cdot|s) \parallel \pi_{\theta_2}(\cdot|s)) \right]
DKLρ​(θ1​,θ2​):=Es∼ρ​[DKL​(πθ1​​(⋅∣s)∥πθ2​​(⋅∣s))]

它代表 πθ1\pi_{\theta_1}πθ1​​ 与 πθ2\pi_{\theta_2}πθ2​​ 在 ρ\rhoρ 这么一个状态占据度量（即折扣访问频率）上，对它们的KL散度求期望。

### 重要性采样

这里又引入一个新概念：重要性采样

如果我们想计算 EX∼q[f(X)]E_{X \sim q}[f(X)]EX∼q​[f(X)]，但是从qqq上采样可能并不方便。那么，我们可以做一些手脚：

EX∼q[f(X)]=∫f(x)q(x)dx=∫f(x)⋅q(x)p(x)⋅p(x)dx=EX∼p[f(X)⋅q(x)p(x)]\begin{array}{rl}
\mathbb{E}_{X \sim q}[f(X)] &= \int f(x)q(x)dx \\
&= \int f(x) \cdot \frac{q(x)}{p(x)} \cdot p(x)dx \\
&= \mathbb{E}_{X \sim p} \left[ f(X) \cdot \frac{q(x)}{p(x)} \right]
\end{array}
EX∼q​[f(X)]​=∫f(x)q(x)dx=∫f(x)⋅p(x)q(x)​⋅p(x)dx=EX∼p​[f(X)⋅p(x)q(x)​]​

这样XXX 就变成了从ppp上采样，其中 q(x)p(x)\frac{q(x)}{p(x)}p(x)q(x)​ 称为重要性权重。将求期望的函数乘以一个重要性权重，我们就能把从 p(x)p(x)p(x) 采样的样本修正到 q(x)q(x)q(x) 分布下的期望估计。

而对于我们研究的问题

maximizeθLθold(θ)subject toD‾KLρθold(θold,θ)≤δLθold(θ)=Es∼ρθold,a∼πθ[Aπθold(s,a)]\begin{array}{ll}
\underset{\theta}{\text{maximize}} & L_{\theta_{old}}(\theta) \\
\text{subject to} & \overline{D}_{KL}^{\rho_{\theta_{old}}}(\theta_{old}, \theta) \leq \delta
\end{array}
\qquad
L_{\theta_{old}}(\theta) = \mathbb{E}_{s \sim \rho_{\theta_{old}}, a \sim \pi_\theta} \left[ A_{\pi_{\theta_{old}}}(s, a) \right]
θmaximize​subject to​Lθold​​(θ)DKLρθold​​​(θold​,θ)≤δ​Lθold​​(θ)=Es∼ρθold​​,a∼πθ​​[Aπθold​​​(s,a)]

*注：η(π)\eta(\pi)η(π) 与这里研究的 θ\thetaθ 无关，所以我们将其从 Lθold(θ)L_{\theta_{old}}(\theta)Lθold​​(θ) 省略了。*

Lθold(θ)L_{\theta_{old}}(\theta)Lθold​​(θ) 指的是新策略 θ\thetaθ 相比于旧策略 θold\theta_{old}θold​ 的性能改进期望，这里的 aaa 需要从新策略 θ\thetaθ 里采样动作，可我们只能从旧策略 θold\theta_{old}θold​ 里采样动作，因此使用重要性采样：

Ea∼πθ[f(a)]=Ea∼πθold[f(a)⋅πθ(a∣s)πθold(a∣s)]\mathbb{E}_{a \sim \pi_\theta}[f(a)] = \mathbb{E}_{a \sim \pi_{\theta_{old}}} \left[ f(a) \cdot \frac{\pi_\theta(a|s)}{\pi_{\theta_{old}}(a|s)} \right]
Ea∼πθ​​[f(a)]=Ea∼πθold​​​[f(a)⋅πθold​​(a∣s)πθ​(a∣s)​]

因此我们得到：

Lθold(θ)=Es∼ρθold,a∼πθold[πθ(a∣s)πθold(a∣s)⋅Aπθold(s,a)]L_{\theta_{old}}(\theta) = \mathbb{E}_{s \sim \rho_{\theta_{old}}, a \sim \pi_{\theta_{old}}} \left[ \frac{\pi_\theta(a|s)}{\pi_{\theta_{old}}(a|s)} \cdot A_{\pi_{\theta_{old}}}(s, a) \right]
Lθold​​(θ)=Es∼ρθold​​,a∼πθold​​​[πθold​​(a∣s)πθ​(a∣s)​⋅Aπθold​​​(s,a)]

### 基于泰勒展开的近似

TRPO将目标函数LLL 和平均KL散度都在 θ=θold\theta = \theta_{old}θ=θold​ 附近做了近似：

- 目标函数 Lθold(θ)L_{\theta_{old}}(\theta)Lθold​​(θ) 在 θ=θold\theta = \theta_{old}θ=θold​ 做一阶泰勒展开

  Lθold(θ)≈Lθold(θold)+∇θLθold(θold)⋅(θ−θold)L_{\theta_{old}}(\theta) \approx L_{\theta_{old}}(\theta_{old}) + \nabla_\theta L_{\theta_{old}}(\theta_{old}) \cdot (\theta - \theta_{old})
  Lθold​​(θ)≈Lθold​​(θold​)+∇θ​Lθold​​(θold​)⋅(θ−θold​)
- 约束条件（平均KL散度）在 θ=θold\theta = \theta_{old}θ=θold​ 做二阶泰勒展开

  对于平均KL散度泰勒展开的第一项与第二项：

  D‾KL(θold,θold)∇θD‾KL(θold,θ)∣θ=θold\overline{D}_{KL}(\theta_{old}, \theta_{old}) \quad \nabla_\theta \overline{D}_{KL}(\theta_{old}, \theta) \big|_{\theta = \theta_{old}}
  DKL​(θold​,θold​)∇θ​DKL​(θold​,θ)∣∣∣​θ=θold​​

  很容易看出，这两项其实都是0。因此，平均KL散度的二阶泰勒展开只剩下最后一项：

  D‾KLρθold(θold,θ)≈12ΔθTAΔθ\overline{D}_{KL}^{\rho_{\theta_{old}}}(\theta_{old}, \theta) \approx \frac{1}{2} \Delta\theta^T A \Delta\theta
  DKLρθold​​​(θold​,θ)≈21​ΔθTAΔθ

  这里的 Δθ\Delta\thetaΔθ 为参数的更新量，AAA为平均KL散度在 θold\theta_{old}θold​ 处的Hessian矩阵

> Hessian矩阵，其实就是多元函数二阶偏导数构成的一个对称矩阵。
>
> 比如 f(X)f(X)f(X) 在 X(0)X(0)X(0) 处的海森矩阵为
>
> [∂2f∂x12∂2f∂x1∂x2⋯∂2f∂x1∂xn∂2f∂x2∂x1∂2f∂x22⋯∂2f∂x2∂xn⋮⋮⋱⋮∂2f∂xn∂x1∂2f∂xn∂x2⋯∂2f∂xn2]X(0)\begin{bmatrix}
> \frac{\partial^2 f}{\partial x_1^2} & \frac{\partial^2 f}{\partial x_1 \partial x_2} & \cdots & \frac{\partial^2 f}{\partial x_1 \partial x_n} \\
> \frac{\partial^2 f}{\partial x_2 \partial x_1} & \frac{\partial^2 f}{\partial x_2^2} & \cdots & \frac{\partial^2 f}{\partial x_2 \partial x_n} \\
> \vdots & \vdots & \ddots & \vdots \\
> \frac{\partial^2 f}{\partial x_n \partial x_1} & \frac{\partial^2 f}{\partial x_n \partial x_2} & \cdots & \frac{\partial^2 f}{\partial x_n^2}
> \end{bmatrix}_{X^{(0)}}
> ⎣⎢⎢⎢⎢⎢⎢⎡​∂x12​∂2f​∂x2​∂x1​∂2f​⋮∂xn​∂x1​∂2f​​∂x1​∂x2​∂2f​∂x22​∂2f​⋮∂xn​∂x2​∂2f​​⋯⋯⋱⋯​∂x1​∂xn​∂2f​∂x2​∂xn​∂2f​⋮∂xn2​∂2f​​⎦⎥⎥⎥⎥⎥⎥⎤​X(0)​
>
> 因此，AAA 就是
>
> ∂∂θi∂∂θjEs∼ρπ[DKL(π(⋅∣s,θold)∥π(⋅∣s,θ))]∣θ=θold\frac{\partial}{\partial \theta_i} \frac{\partial}{\partial \theta_j} \mathbb{E}_{s \sim \rho_\pi} \left[ D_{KL}(\pi(\cdot|s, \theta_{old}) \parallel \pi(\cdot|s, \theta)) \right] \bigg|_{\theta = \theta_{old}}
> ∂θi​∂​∂θj​∂​Es∼ρπ​​[DKL​(π(⋅∣s,θold​)∥π(⋅∣s,θ))]∣∣∣∣∣​θ=θold​​

由此，原始问题由

max⁡θLθold(θ)s.t.D‾KL(θold,θ)≤δ\begin{array}{ll}
\max_{\theta} & L_{\theta_{\text{old}}}(\theta) \\
\text{s.t.} & \overline{D}_{\text{KL}}(\theta_{\text{old}}, \theta) \leq \delta
\end{array}
maxθ​s.t.​Lθold​​(θ)DKL​(θold​,θ)≤δ​

转化为

max⁡gT(θ−θold)s.t.12(θ−θold)TH(θ−θold)≤δ\begin{array}{ll}
\max & g^T(\theta - \theta_{old}) \\
s.t. & \frac{1}{2}(\theta - \theta_{old})^T H(\theta - \theta_{old}) \leq \delta
\end{array}
maxs.t.​gT(θ−θold​)21​(θ−θold​)TH(θ−θold​)≤δ​

ggg 就是刚才的 ∇θLθold(θold)\nabla_\theta L_{\theta_{old}}(\theta_{old})∇θ​Lθold​​(θold​)，HHH 就是刚才的海森矩阵。它把复杂的非线性优化变成了一个二次规划问题，而这个二次规划可以用拉格朗日法求解。

设 Δθ=θ−θold\Delta\theta = \theta - \theta_{\text{old}}Δθ=θ−θold​，问题变成：

max⁡ΔθgTΔθs.t.12ΔθTHΔθ≤δ\max_{\Delta\theta} g^T \Delta\theta \quad \text{s.t.} \quad \frac{1}{2} \Delta\theta^T H \Delta\theta \leq \delta
Δθmax​gTΔθs.t.21​ΔθTHΔθ≤δ

解是：

Δθ=2δgTH−1g⋅H−1g\Delta\theta = \sqrt{\frac{2\delta}{g^T H^{-1} g}} \cdot H^{-1} g
Δθ=gTH−1g2δ​​⋅H−1g

即：

θ=θold+2δgTH−1g⋅H−1g\theta = \theta_{\text{old}} + \sqrt{\frac{2\delta}{g^T H^{-1} g}} \cdot H^{-1} g
θ=θold​+gTH−1g2δ​​⋅H−1g

这就是 TRPO 的更新公式。

---

![image-20261016142854053](https://adam8en-blog-image.oss-cn-guangzhou.aliyuncs.com/image-20261016142854053.png?x-oss-process=style/blog)
