---
title: Ubuntu git无法push的解决办法
author: Xman
blog_name: Xman
blog_url: https://xiananren.github.io/
source_url: https://xiananren.github.io/2024/03/19/Ubuntu%E7%B3%BB%E7%BB%9Fgit%E6%97%A0%E6%B3%95push%E7%9A%84%E8%A7%A3%E5%86%B3%E5%8A%9E%E6%B3%95
published_at: '2024-03-19'
archived_at: '2026-12-29'
category: 13-network-system
tags: []
summary: 因为想把linux的实验传到github上但是git push一直失败遂进行了一波尝试，最终成功push。 最开始报错如下 在网上查询了一波发现似乎是apt库上的git的ssl库不行，说是要换一个库，比较麻烦 最后采用的这个方法
  先跑第一行 1git config --global url."git@github.co...
license: 版权归原作者所有
content_hash: sha256:0324ee6e82b10e7a701725ab582a0aa25439a2c2ef9f498a9fadacf88f3dafbc
---

> **原文标题**：Ubuntu git无法push的解决办法
> **作者 / 博客**：Xman（[Xman](https://xiananren.github.io/)）
> **原文链接**：<https://xiananren.github.io/2024/03/19/Ubuntu%E7%B3%BB%E7%BB%9Fgit%E6%97%A0%E6%B3%95push%E7%9A%84%E8%A7%A3%E5%86%B3%E5%8A%9E%E6%B3%95>
> **发布日期**：2024-03-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

因为想把linux的实验传到github上但是git push一直失败遂进行了一波尝试，最终成功push。

最开始报错如下

![image-20240319141326615](./images/01.webp)

在网上查询了一波发现似乎是apt库上的git的ssl库不行，说是要换一个库，比较麻烦

最后采用的这个方法

![image-20240319142505919](./images/02.webp)

先跑第一行

```
git config --global url."git@github.com:".insteadOf "https://github.com/"
```

然后直接在虚拟机里生成ssh密钥

```
ssh-keygen -t ed25519 -C "your_email@example.com"
```

保存一下生成的pub文件里的内容，然后在git的ssh密钥里添加

![image-20240319142909668](./images/03.webp)

![image-20240319142847516](./images/04.webp)

然后就可以成功push上去了。这里是因为重复push了啥也没改所以报的错，实际上是可以ssh上了

![image-20240319142831710](./images/05.webp)

可能方法比较蠢，记录一下
