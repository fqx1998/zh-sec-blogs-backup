---
title: RL学习笔记-贝尔曼最优方程（BOE）
author: 李三（cl0und）
blog_name: 李三的剑谱
blog_url: http://cl0und.xyz/
source_url: https://cl0und.xyz/2025/08/16/RL%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0-%E8%B4%9D%E5%B0%94%E6%9B%BC%E6%9C%80%E4%BC%98%E6%96%B9%E7%A8%8B%EF%BC%88BOE%EF%BC%89
published_at: '2025-08-16'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- ML
- RL
summary: bellman optimality equation
license: 版权归原作者所有
content_hash: sha256:bd637269cd1b3a1025b1f75e44ce4f90a2057bfc3329a9ca16a9a784471be916
---

> **原文标题**：RL学习笔记-贝尔曼最优方程（BOE）
> **作者 / 博客**：李三（cl0und）（[李三的剑谱](http://cl0und.xyz/)）
> **原文链接**：<https://cl0und.xyz/2025/08/16/RL%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0-%E8%B4%9D%E5%B0%94%E6%9B%BC%E6%9C%80%E4%BC%98%E6%96%B9%E7%A8%8B%EF%BC%88BOE%EF%BC%89>
> **发布日期**：2025-08-16 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-08-16Updated 2025-08-1723 minutes read (About 3523 words)

学习笔记来自西湖大学的RL课程：<https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning>

# 回顾与引入

**贝尔曼方程**

贝尔曼方程描述了在给定策略

![](./images/01.svg)

 下，**状态价值函数**

![](./images/02.svg)

 或 **状态-行为价值函数**

![](./images/03.svg)

 的**自洽性（self-consistency）关系**。

---

**贝尔曼最优方程**

贝尔曼最优方程描述了在**最优策略**

![](./images/04.svg)

 下，**最优状态价值函数**

![](./images/05.svg)

 或 **最优状态-行为价值函数**的**自洽性关系**。

这就引入了几个问题：

1. 什么叫最优？
2. 存在性：最优策略一定存在吗？
3. 唯一性：最优策略是唯一的吗？
4. 随机性：最优策略是确定性的还是随机性的？
5. 求解算法：如何计算最优状态值和最优策略？

# 最优的定义

当且仅当对于所有状态 s∈S 和任何其他策略 π，都满足 vπ∗(s)≥vπ(s) 时，策略 π∗ 被认为是**最优策略**。最优策略所对应的状态价值即为**最优状态价值**。

# 贝尔曼最优方程（BOE）

对于每一个

![](./images/06.svg)

，贝尔曼最优方程（BOE）的元素形式表示为：

![](./images/07.svg)

其中

![](./images/08.svg)

 和

![](./images/09.svg)

 是待求解的未知变量，并且

![](./images/10.svg)

---

然而，要完全理解这个方程并非易事。例如，它包含了两个未知变量：**状态值**v(s) 和**策略**π(a∣s)。这可能会让初学者感到困惑，不知道如何从一个方程中求解两个未知变量。

但实际上事可以解的比如，考虑两个未知变量

![](./images/11.svg)

 和

![](./images/12.svg)

，它们满足以下方程：

![](./images/13.svg)

# 压缩映射定理

由于贝尔曼最优方程（BOE）可以表示为非线性方程

![](./images/14.svg)

，我们接下来介绍压缩映射定理来分析它。压缩映射定理是分析一般非线性方程的强大工具，它也被称为不动点定理。

考虑一个函数

![](./images/15.svg)

，其中

![](./images/16.svg)

 且

![](./images/17.svg)

。如果满足以下条件，则称点

![](./images/18.svg)

 为**不动点**：

![](./images/19.svg)

上述方程的解释是

![](./images/18.svg)

 的映射就是它本身。这就是为什么

![](./images/18.svg)

 被称为“固定”的原因。如果存在

![](./images/20.svg)

 使得：

![](./images/21.svg)

对于任意

![](./images/22.svg)

，函数

![](./images/23.svg)

 则是一个**压缩映射**（或**收缩函数**）。

![](./images/24.svg)

 表示向量或矩阵范数。

它满足如下性质

- **存在性**：存在一个满足

  ![](./images/19.svg)

   的不动点

  ![](./images/18.svg)

  。
- **唯一性**：不动点

  ![](./images/18.svg)

   是唯一的。
- **算法**：考虑迭代过程：

  ![](./images/25.svg)

  其中

  ![](./images/26.svg)

  。然后，对于任何初始猜测

  ![](./images/27.svg)

  ，当

  ![](./images/28.svg)

   时，

  ![](./images/29.svg)

  。此外，收敛速度是指数级的快。

## 柯西序列

该证明依赖于**柯西序列**。如果对于任意小的

![](./images/30.svg)

，存在一个

![](./images/31.svg)

 使得对于**所有**![](./images/32.svg)

，都满足

![](./images/33.svg)

，则称序列

![](./images/34.svg)

 为柯西序列。**直观的解释是存在一个有限整数 **![](./images/35.svg)

**，使得 **![](./images/35.svg)** 之后的所有元素彼此足够接近。柯西序列很重要，因为它保证了会收敛到一个极限。**它的收敛性质将用于证明压缩映射定理。请注意，我们必须有

![](./images/33.svg)

 对于**所有**

![](./images/32.svg)

。如果我们只是有

![](./images/36.svg)

，则不足以声称该序列是柯西序列。例如，对于

![](./images/37.svg)

，它满足

![](./images/36.svg)

，但显然

![](./images/37.svg)

 是发散的。

至于严谨的证明最后收敛到一个极限，这里不给证明，先接受这个结论。

## 压缩映射的迭代收敛性

**当你对一个点反复应用一个压缩映射（即进行迭代**

![](./images/38.svg)

**），所产生的序列**

![](./images/39.svg)

 **必定是一个柯西序列。**

首先，假设

![](./images/23.svg)

 是一个压缩映射，我们有：

![](./images/40.svg)

类似地，我们有

![](./images/41.svg)

，…，

![](./images/42.svg)

。因此，我们有：

![](./images/43.svg)

由于

![](./images/44.svg)

，我们知道当

![](./images/28.svg)

 时，

![](./images/45.svg)

 会以**指数速度收敛到零（exponentially fast convergence）**，给定任意

![](./images/46.svg)

。值得注意的是，

![](./images/47.svg)

 的收敛不足以暗示

![](./images/48.svg)

 的收敛。因此，对于任何

![](./images/49.svg)

，我们需要进一步考虑

![](./images/50.svg)

。特别是：

![](./images/51.svg)

因此，对于任何

![](./images/52.svg)

，我们总是可以找到

![](./images/35.svg)

 使得对于所有

![](./images/32.svg)

，

![](./images/33.svg)

。

**因此，这个序列是柯西序列，并因此收敛到一个极限点，**记为

![](./images/53.svg)

。

## **压缩映射存在性证明**

极限点为不动点的证明

我们证明极限

![](./images/53.svg)

 是一个不动点。* 为此，由于

![](./images/54.svg)

我们知道

![](./images/55.svg)

 以指数速度收敛到零。因此，我们在极限处有

![](./images/19.svg)

。

## **压缩映射**唯一性证明

假设存在另一个不动点

![](./images/56.svg)

 满足

![](./images/57.svg)

。那么，

![](./images/58.svg)

由于

![](./images/44.svg)

，这个不等式成立当且仅当

![](./images/59.svg)

*。因此，*

![](./images/60.svg)

。

# 贝尔曼最优公式的右边是一个压缩映射

考虑任意两个向量

![](./images/61.svg)

，并假设

![](./images/62.svg)

 且

![](./images/63.svg)

。那么，

![](./images/64.svg)

![](./images/65.svg)

其中不等式表示元素级的比较。因此，

![](./images/66.svg)

类似地，可以证明

![](./images/67.svg)

。因此，

![](./images/68.svg)

定义

![](./images/69.svg)

**其中 **![](./images/70.svg)

**、**

![](./images/71.svg)** 和 **![](./images/72.svg)** 都是元素级运算符。**根据定义，

![](./images/73.svg)

。一方面，很容易看出

![](./images/74.svg)

这意味着

![](./images/75.svg)

于是，

![](./images/76.svg)

其中

![](./images/77.svg)

 是最大范数。

另一方面，假设

![](./images/78.svg)

 是

![](./images/79.svg)

 的第

![](./images/80.svg)

 个分量，并且

![](./images/81.svg)

 和

![](./images/82.svg)

 分别是

![](./images/83.svg)

 和

![](./images/84.svg)

 的第

![](./images/80.svg)

 行。那么，

![](./images/85.svg)

由于

![](./images/86.svg)

 是一个所有元素非负且元素之和为一的向量，因此有：

![](./images/87.svg)

类似地，我们有

![](./images/88.svg)

。因此，

![](./images/89.svg)

进而有：

![](./images/90.svg)

将此不等式代入 (3.5) 式，得到：

![](./images/91.svg)

这完成了对

![](./images/92.svg)

 的压缩性质的证明。

# v∗ 和 π∗的最优性

解

![](./images/93.svg)

 是最优状态价值，而

![](./images/04.svg)

 是一个最优策略。也就是说，对于任何策略

![](./images/01.svg)

，都满足：

![](./images/94.svg)

**注：只要v*是最好的就证明了此时对应的π∗是最好的。（因为我们使用state value来评价一个策略的好坏）**

其中

![](./images/95.svg)

 是策略

![](./images/01.svg)

 的状态价值，且不等式表示元素级比较。贝尔曼最优方程（BOE）：它的解对应于最优状态价值和最优策略。下面是证明

对于任何策略

![](./images/01.svg)

，有：

![](./images/96.svg)

由于

![](./images/97.svg)

我们有：

![](./images/98.svg)

重复应用上述不等式得到

![](./images/99.svg)

因此，

![](./images/100.svg)

其中最后一个等式成立是因为

![](./images/44.svg)

 且

![](./images/101.svg)

 是一个非负矩阵，其所有元素都小于或等于 1。

# 贪婪最优策略 - Greedy Optimal Policy

对于任意

![](./images/06.svg)

 (对于状态空间中的任何状态

![](./images/102.svg)

)，确定性贪婪策略

![](./images/04.svg)

 定义如下：

![](./images/103.svg)

这意味着对于任何给定的状态

![](./images/102.svg)

，最优策略

![](./images/04.svg)

 会以概率 1 选择动作

![](./images/104.svg)

，而选择其他任何动作的概率为 0。

这里，

![](./images/104.svg)

 是通过以下方式确定的：

![](./images/105.svg)

这个公式表示，

![](./images/104.svg)

 是在当前状态

![](./images/102.svg)

 下，能够最大化 **最优动作-值函数 (optimal action-value function)**

![](./images/106.svg)

 的动作。简单来说，就是选择在当前状态下，未来预期回报最高的那个动作。

最优动作-值函数

![](./images/107.svg)

 定义如下：

![](./images/108.svg)

这个公式是 **贝尔曼最优方程 (Bellman Optimality Equation)** 的核心部分，它解释了

![](./images/107.svg)

 的含义：

- ![](./images/107.svg)

  代表在状态

  ![](./images/102.svg)

   下执行动作

  ![](./images/109.svg)

  ，然后从下一个状态

  ![](./images/110.svg)

   开始遵循最优策略所能获得的**预期总回报 (expected total return)**。
- ![](./images/111.svg)

  : 这一项表示在状态

  ![](./images/102.svg)

   下执行动作

  ![](./images/109.svg)

   后获得的**即时奖励 (immediate reward)** 的期望值。

  ![](./images/112.svg)

   是在状态

  ![](./images/102.svg)

   执行动作

  ![](./images/109.svg)

   得到奖励

  ![](./images/113.svg)

   的概率。
- ![](./images/114.svg)

  : 这一项表示在状态

  ![](./images/102.svg)

   下执行动作

  ![](./images/109.svg)

   后，到达下一个状态

  ![](./images/110.svg)

  ，并从

  ![](./images/110.svg)

   开始遵循最优策略所能获得的**未来奖励 (future rewards)** 的期望值。

# 最优策略是唯一的吗？

在标准的马尔可夫决策过程（MDP）中，如果最优值函数

![](./images/115.svg)

_ 或最优动作-值函数 _

![](./images/116.svg)

 存在，那么至少存在一个确定性的最优策略。这意味着你总能找到一个确定性的策略来达到最优性能。

然而，如果存在多个动作在某个状态下都能够达到相同的最大

![](./images/117.svg)

 值，那么这些动作的任何概率组合（即随机策略）也都是最优的。

RL学习笔记-贝尔曼最优方程（BOE）

<https://cl0und.xyz/2025/08/16/RL学习笔记-贝尔曼最优方程（BOE）/>

###### Author

李三（cl0und）

###### Posted on

2025-08-16

###### Updated on

2025-08-17

###### Licensed under

#[ML](/tags/ML/)[RL](/tags/RL/)
