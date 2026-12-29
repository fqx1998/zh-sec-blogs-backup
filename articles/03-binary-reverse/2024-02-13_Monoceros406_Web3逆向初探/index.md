---
title: Web3逆向初探
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/02/13/Web3%E9%80%86%E5%90%91%E5%88%9D%E6%8E%A2
published_at: '2024-02-13'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Web3
summary: Web3逆向初探holesky.beconcha.in上查询合约字节码，Remix中下方控制台使用web3.eth.getCode(0x…)查询代码。 或者去openchain.xyz/signature查询。 反编译字节码：app.dedaub.com/decompile，如果再次出现字节码则再次反编译。
  可删除下一...
license: 版权归原作者所有
content_hash: sha256:bf8be2e3f06266dccbf91f48185ce7d0238fb07864f50d14864cd4ed290781c3
---

> **原文标题**：Web3逆向初探
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/02/13/Web3%E9%80%86%E5%90%91%E5%88%9D%E6%8E%A2>
> **发布日期**：2024-02-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

holesky.beconcha.in上查询合约字节码，Remix中下方控制台使用web3.eth.getCode(0x…)查询代码。

或者去openchain.xyz/signature查询。

反编译字节码：app.dedaub.com/decompile，如果再次出现字节码则再次反编译。

可删除下一个6080前的字节码。没识别出来的去signature。

刷题去chainflag.org，学习去[www.wtf.academy/solidity-104。](http://www.wtf.academy/solidity-104%E3%80%82)
