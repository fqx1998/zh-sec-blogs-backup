---
title: LilCTF2025misc全解
author: MetaVi
blog_name: MetaVi
blog_url: https://metaviii.github.io/
source_url: https://metaviii.github.io/2025/08/LilCTF2025misc%E5%85%A8%E8%A7%A3
published_at: '2025-08-16'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- WP
summary: 这次比赛出的还是挺好的，学到了不少东西，质量挺高的。 最开始的本质仅仅是大家一起互嗨 for fun 而已 是谁没有阅读参赛须知？如题，直接找flag PNG Master不得不佩服温✌的手速啊，一血就是快 题目提醒了我们最低有效位隐写，直接上zsteg
  base64一下直接拿到两个flag了 123让你难过的事情，有...
license: 版权归原作者所有
content_hash: sha256:b7dfbb26b442ed4e43e79ccdda843fb2141afaffeb473e779da309947079f63e
---

> **原文标题**：LilCTF2025misc全解
> **作者 / 博客**：MetaVi（[MetaVi](https://metaviii.github.io/)）
> **原文链接**：<https://metaviii.github.io/2025/08/LilCTF2025misc%E5%85%A8%E8%A7%A3>
> **发布日期**：2025-08-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这次比赛出的还是挺好的，学到了不少东西，质量挺高的。

> 最开始的本质仅仅是大家一起互嗨 **for fun** 而已

# 是谁没有阅读参赛须知？

如题，直接找flag

![1755508136692](./images/01.webp)

# PNG Master

不得不佩服温✌的手速啊，一血就是快

题目提醒了我们最低有效位隐写，直接上zsteg

![1755508245672](./images/02.webp)

base64一下直接拿到两个flag了

```
让你难过的事情，有一天，你一定会笑着说出来flag1:4c494c4354467b

在我们心里，有一块地方是无法锁住的，那块地方叫做希望flag2:5930755f3472335f4d
```

然后010发现有一段IDET块不对，猜测是IDET块隐写

![1755508292669](./images/03.webp)

cyberchef解压发现是压缩包

![1755508327674](./images/04.webp)

包里面的hint是零宽字符隐写，得到：与文件名xor，xor一下得到flag3

![1755508357323](./images/05.webp)

最后拼在一起就得到flag

![1755789914938](./images/06.webp)

# v我50(R)MB

这题我一开始死活出不来，一直想找原图。最后被我非预期解了。。

这题是webp强行截断了，只要重新发包，重新请求png就行

我是打开f12发现只有一点点图，直接抓访问png的包。

在history里发现有传输长度为1087432的，疑似为原图，看看hex

![1755508615354](./images/07.webp)

hex里发现png头，往下滑拉一段复制到010转图片就能发现flag

![1755508644028](./images/08.webp)

# 提前放出附件

讲的就是CISCN那个事情。。因为做的时候突然对明文攻击产生了很大的疑问导致卡了挺久的，不过现在已经明白了。这题出的挺好的，让我重温并且细致学习了一下明文攻击（这里贴一个挺好的博客：[ZIP 明文攻击原理 - Re: Memory](https://flandre-scarlet.moe/blog/1685/)）

得到的zip是加密过的，我们要利用12连续字节来明文攻击，而tar的已知字节的偏移是从0开始的，可以造一个tar自己看看就明白了

![1755508806234](./images/09.webp)

（造的tar发现连续字节从0开始）

然后这里需要猜测tar是直接用flag.txt压缩得到的，也就是明文是flag.txt的16进制版本，接下来上bkcrack，就能正常爆破+解压了

![1755508831911](./images/10.webp)

得到flag

![1755508854310](./images/11.webp)
