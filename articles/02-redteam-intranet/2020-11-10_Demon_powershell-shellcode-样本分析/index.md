---
title: powershell shellcode 样本分析
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/powershell%20shellcode%20%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90.html
published_at: '2020-11-10'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Windows
- 恶意样本分析
summary: 前段时间找了一些样本分析的工具，有时候用起来不是很顺手，当我找到PCsXcetra发布的工具时，感觉比较顺手些。 我在GitHub上同时也找到了PCsXcetra对使用他的工具对样本的分析是如何事半功倍的。 本文将大体讲述相关样本分析工具而本文使用到的工具均为PCsXcetra的所在Derbycon
  2019大会发布的...
license: 版权归原作者所有
content_hash: sha256:e2ca6631b7401034a3a93b5fe6b00adcd28d92fb9ece5f46e4b58db33977edc9
---

> **原文标题**：powershell shellcode 样本分析
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/powershell%20shellcode%20%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90.html>
> **发布日期**：2020-11-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![222](https://demonsec666.oss-cn-qingdao.aliyuncs.com/BDC93AC118C9144F16783F634F3C4F1B.jpg)

## 1.起源

前段时间找了一些样本分析的工具，有时候用起来不是很顺手，当我找到PCsXcetra发布的工具时，感觉比较顺手些。

我在GitHub上同时也找到了PCsXcetra对使用他的工具对样本的分析是如何事半功倍的。

本文将大体讲述相关样本分析工具而本文使用到的工具均为PCsXcetra的所在Derbycon 2019大会发布的相关工具。

<https://github.com/PCsXcetra/DerbyCon-2019Files>

接下来让我们看看PCsXcetra他是如何分析和合理使用他的工具的。

## 2.样本1

接下来我们看一下这个样本在2018年11月份的powershell样本。首先我们可以清楚的看到整段代码为powershell 解码base64执行。

![1](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-1.png)

解码

![2](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-2.png)

代码整理后发现有一段还是有base64字符串

![3](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-3.png)

之后，我们得到一个Powershell脚本Gzip流。解压缩后，我们看到了这一点。

![4](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-4.png)

代码整理后，以及看到base64代码段。

![5](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-5.png)

在这里，我们看到一个base64编码的字符串。这是我们编码的shellcode。它将被加载到虚拟内存中并运行。确切的实现可能会有所不同，但这是我最常看到的。

那把我们带到了我们想要的shellcode。现在我们可以将base64解码为十六进制。

使用PCsXcetra的 base64encode 转换。

![8](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-8.png)

![7](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-7.png)

![6](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-6.png)

这里发现没有任何信息。

尝试CyberChef 并查看程序集

![12](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-12.png)

好吧，这似乎也没有太大帮助。

那么现在怎么办。

新工具。

![9](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-9.png)

这里选择hex ，得到信息为 一个IP地址和端口

![10](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-10.png)

同样我们这里可以使用选择bas64选项，得出来的结果和上面一样

![11](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-11.png)

## 3.样本2

该样本在最初是由Paul Melson（PaulM @pmelson）ScumBots @ScumBots机器人在pastebin上发现的，并上传到Virus Total。

当我们第一次查看此脚本时，我们会注意到的是，它以一个非常大base64字符串。第二件事是将它与字符串“ +”分开，以使自动base64解码器混乱，后者无法处理将字符串放回并先删除它们的情况。

![13](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-13.png)

![14](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-14.png)

清理完base64字符串并进行base64解码后，我们看到了这一点。

![15](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-15.png)

我们可以看到其中嵌入了base64编码的可执行文件。让我们先提取并快速浏览一下。

看来脚本将加载此Dll，这是AMSI Bypass方法，然后将加载shellcode。

![16](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-16.png)

现在，让我们仔细看看这个shellcode。它不是以常规的“ 0xFC”开头。

![17](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-17.png)

这很难看懂，其中发生了什么，那么我们用一款格式化工具看看，所以让我们对其进行一些格式化以更好地去查看代码。

![18](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-18.png)

我们可以看到该shellcode已被拆分为多个数组，如图所示

![19](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-19.png)

并将在运行时重新组合shellcode。

![20](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-20.png)

现在已经重新组合好shellcode了，我们现在可以将其输入到我们的工具中以获取IP/URL。

![21](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-21.png)

![22](https://demonsec666.oss-cn-qingdao.aliyuncs.com/20201110-22.png)

还有API调用。因此它也将帮助您更深入地了解调用的内容，从而可能有助于更好地了解其功能，而不仅仅是在沙盒中运行可能显示的IP或Url。

参考链接：

<https://pcsxcetrasupport3.wordpress.com/2019/07/07/those-pesky-powershell-shellcodes-and-how-to-understand-them/>
