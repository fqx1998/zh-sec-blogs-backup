---
title: 梯度泄露攻击
author: Samsāra
blog_name: Samsāraのblog
blog_url: https://blog.3amsara.com/
source_url: https://blog.3amsara.com/2025/10/27/%E6%A2%AF%E5%BA%A6%E6%B3%84%E9%9C%B2%E6%94%BB%E5%87%BB
published_at: '2025-10-27'
archived_at: '2027-01-01'
category: 09-ai-llm-security
tags:
- AI安全
summary: 阅读笔记 引言1、深度神经网络（DNNs）面临的两个问题：（i）如何在一个私密敏感数据的集合上训练模型，以便能够安全部署，同时最大限度地减少敏感训练数据的披露？ （ii）使用差分隐私训练的 DNN 模型能否被信任，以防止其输出侵犯隐私？
  2、深度学习的隐私风险深度学习在训练阶段和预测阶段都容易受到多种隐私攻击，这些攻击...
license: 版权归原作者所有
content_hash: sha256:2593808a07273133a423c14d58d326cc0f6ddda2e1dc41ab8e82dc3cbaaffb65
---

> **原文标题**：梯度泄露攻击
> **作者 / 博客**：Samsāra（[Samsāraのblog](https://blog.3amsara.com/)）
> **原文链接**：<https://blog.3amsara.com/2025/10/27/%E6%A2%AF%E5%BA%A6%E6%B3%84%E9%9C%B2%E6%94%BB%E5%87%BB>
> **发布日期**：2025-10-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

阅读笔记

# 引言

## 1、深度神经网络（DNNs）面临的两个问题：

（i）如何在一个私密敏感数据的集合上训练模型，以便能够**安全部署**，同时**最大限度地减少敏感训练数据的披露**？

（ii）使用差分隐私训练的 DNN 模型能否被信任，以**防止其输出侵犯隐私**？

## 2、深度学习的隐私风险

深度学习在训练阶段和预测阶段都**容易受到多种隐私攻击**，这些攻击利用了其庞大的模型参数数量，这些参数足以编码个人数据的细节。在模型训练过程中可以无声地使用相同的监视过程和未经授权的读取操作而不被发现，并且可以使用相同的重建算法**从泄露的梯度中披露私人训练数据**。

## 3、差分隐私深度学习

> **差分隐私:** 差分隐私是一种数学框架，用于确保数据集中个人的隐私。它通过允许对数据进行分析而不泄露数据集中任何个人的敏感信息，从而提供了强有力的隐私保证。
>
> > 简单的例子：有一个村庄里一共有100人，他们分别不是拥有蓝眼睛就是拥有黄眼睛的人，我们首先查询这一百个人分别有多少个黄眼睛的，得到回答：10人；然后查询除了小A以外有多少黄眼睛的，得到49人，这时候小A的隐私就泄露了。而用了差分隐私以后，查询这一百个人分别有多少个黄眼睛的，得到回答：10%；排除小A以后查询，得到回答：9.09%

> 差分隐私：设𝒟为可能的输入数据域，ℛ为所有可能输出的范围。随机机制ℳ:𝒟→ℛ满足(ϵ,δ)-差分隐私，如果对于任意两个仅有一个条目不同的输入集A⊆𝒟和A′⊆𝒟：$‖A−A′‖0=1$，方程 1 在0≤δ<1和ϵ>0下成立。$Pr⁡(ℳ(A)∈ℛ)≤eϵPr⁡(ℳ(A′)∈ℛ)+δ.$
>
> > 这个定义指出，给定δ，一个更小的ϵ将表明ℳ(A)的输出和ℳ(A′)输出之间的差异更小。(ϵ,δ)-差分隐私确保对于任何相邻的A,A′，隐私损失的绝对值被ϵ的概率至少为1−δ。当0≤δ<1时，这个定义意味着观察到的A′的输出最有可能与其相邻输入A的输出相似；而当δ=0时，它表明在A′下观察到的输出高度可能也在下被观察到。由于δ是打破ϵ-差分隐私的上限概率，因此希望δ更小。

差分隐私深度学习是发布具有可证明隐私保证的 DNN 模型的实际标准：**对于使用两个最多相差一个元素的相邻输入训练的任何两个模型，极难描述其输出差异。**

换句话说，仅通过观察使用差分隐私学习算法训练的 DNN 模型的输出，**无法判断是否使用了单个示例进行训练**。[M. Abadi, A. Chu, I. Goodfellow, H. B. McMahan, I. Mironov, K. Talwar, and L. Zhang, “Deep learning with differential privacy,” in *CCS*.   ACM, 2016, pp. 308–318.]首次**使用矩会计方法实现了差分隐私深度学习**，在随机采样下实现了更严格的隐私会计。

为了调节模型在两个相邻输入下的最大影响，传统方法通过首先**裁剪梯度**，然后应用**差分隐私控制的噪声来扰动梯度**，在使用随机梯度下降（SGD）算法之前，确保**每个梯度下降步骤都是差分隐私的**。 基于差分隐私算法的组合特性，在完成所有训练步骤后生成的最终模型提供了一定程度的差分隐私。

# **梯度泄露威胁模型**

梯度泄露攻击是深度学习背景下最相关的隐私威胁，其中好奇或恶意的内部人员可能对梯度进行未经授权的读取，并根据**通过监视每一步 SGD 迭代中使用的逐层梯度获得的梯度来重建私有训练数据**。

此类内部威胁**不会直接损害训练模型的准确性**，因此通过反应性防御方法更难检测和缓解。我们认为，具有差分隐私的深度学习方法可以构建出对抗此类威胁的最佳防御方法之一。

我们的威胁模型对内部对手做出以下**假设**：

(1)内部对手在训练之前无法获得加密的训练数据；

(2)内部对手无意损害训练过程或训练模型的品质；

(3)内部对手可能获得中间模型训练参数，这些参数通常被保存为检查点数据，以允许从给定步骤恢复迭代训练。

**梯度泄露攻击不需要任何关于 DNN 训练算法的先验知识**，它**仅利用泄露的梯度上的独立重建算法**来**推断并披露私有训练数据**，同时保持训练的完整性。

# 文献

[M. Fredrikson, S. Jha, and T. Ristenpart, “Model inversion attacks that exploit confidence information and basic countermeasures,” in CCS. ACM, 2015, pp. 1322–1333](https://ar5iv.labs.arxiv.org/html/2112.13178?_immersive_translate_auto_translate=1)

[L. Zhu, Z. Liu, and S. Han, “Deep leakage from gradients,” in *NeurIPS*, 2019, pp. 14 747–14 756.](https://arxiv.org/abs/1906.08935)
[B. Zhao, K. R. Mopuri, and H. Bilen, “idlg: Improved deep leakage from gradients,” *arXiv preprint arXiv:2001.02610*, 2020.](https://arxiv.org/abs/2001.02610)
Deep Leakage from Gradients
[J. Geiping, H. Bauermeister, H. Dröge, and M. Moeller, “Inverting gradients - how easy is it to break privacy in federated learning?” in *NeurIPS*, 2020, pp. 16 937–16 947.](https://arxiv.org/abs/2003.14053)
[J. Zhu and M. Blaschko, “R-gap: Recursive gradient attack on privacy,” *arXiv preprint arXiv:2010.07733*, 2020.](https://arxiv.org/abs/2010.07733)
[H. Yin, A. Mallya, A. Vahdat, J. M. Alvarez, J. Kautz, and P. Molchanov, “See through gradients: Image batch recovery via gradinversion,” in *CVPR*.   IEEE, 2021.](https://arxiv.org/abs/2104.07586)
[W. Wei, L. Liu, M. Loper, K.-H. Chow, M. E. Gursoy, S. Truex, and Y. Wu, “A framework for evaluating client privacy leakages in federated learning,” in *ESORICS*.   Springer, 2020, pp. 545–566.](https://arxiv.org/abs/2004.10397)
