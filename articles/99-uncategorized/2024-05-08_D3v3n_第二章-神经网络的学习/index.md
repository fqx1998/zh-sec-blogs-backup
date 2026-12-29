---
title: 第二章 神经网络的学习
author: D3v3n
blog_name: D3v3n's Blog
blog_url: https://d3v3nlxk.github.io/
source_url: https://d3v3nlxk.github.io/2024/05/08/%E7%AC%AC%E4%BA%8C%E7%AB%A0%20%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E7%9A%84%E5%AD%A6%E4%B9%A0
published_at: '2024-05-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- AI
summary: 数据处理机器学习中一般将数据分为训练数据和测试数据（也称监督数据）来进行学习和实验，顾名思义就是提取特征参数以及验证准确率（正确的评价模型，称为泛化能力），特别的，对于某一个数据集进行过度拟合称之为过拟合，而关键就在于如何对这些数据进行处理从而能够划分绝大部分未知数据。
  损失函数查找最优权重参数的就是损失函数，它能够用...
license: 版权归原作者所有
content_hash: sha256:9ca30e03ea974c36156fc9ce2cf21b187cc36b2fd1deb9f43689301eb6a4db08
---

> **原文标题**：第二章 神经网络的学习
> **作者 / 博客**：D3v3n（[D3v3n's Blog](https://d3v3nlxk.github.io/)）
> **原文链接**：<https://d3v3nlxk.github.io/2024/05/08/%E7%AC%AC%E4%BA%8C%E7%AB%A0%20%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E7%9A%84%E5%AD%A6%E4%B9%A0>
> **发布日期**：2024-05-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 数据处理

机器学习中一般将数据分为**训练数据**和**测试数据**（也称监督数据）来进行学习和实验，顾名思义就是提取特征参数以及验证准确率（正确的评价模型，称为**泛化能力**），特别的，对于某一个数据集进行过度拟合称之为**过拟合**，而关键就在于如何对这些数据进行处理从而能够划分绝大部分未知数据。

## 损失函数

查找最优权重参数的就是损失函数，它能够用来判断一个神经网络功能的准确性。

- 均方方差

$k$表示数据维度，$y_k$表示输出数据，$t_k$表示监督数据。

代码表示：

```python
def mean_squarred_error(y,t):
    return np.sum((y-t)**2)/2
```

- 交叉熵误差

$y_k$表示输出数据，$t_k$表示正确解标签。正确解标签用$one-hot$​表示（即正确的为1，其余的都为0）。

```python
def cross_entropy_error(y,t):
    delta = 1e-7
    return -np.sum(t*np.log(y+delta))#保护性政策防止log负无限大
```

- mini-batch学习从训练数据中随机抽取$N$个数据进行学习，平均化后获得与数量无关的统一标准。
