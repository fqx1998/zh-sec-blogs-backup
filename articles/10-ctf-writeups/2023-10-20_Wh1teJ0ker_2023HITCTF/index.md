---
title: 2023HITCTF
author: Wh1teJ0ker
blog_name: Wh1teJ0kerのBlog
blog_url: https://wh1tej0ker.github.io/
source_url: https://wh1tej0ker.github.io/post/2023hitctf-kovrz.html
published_at: '2023-10-20'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Ladder@CTF第一次获得奖金的比赛，也算是比较有纪念意义了
license: 版权归原作者所有
content_hash: sha256:a3680d35c7da9adf275b2c9b6d33c963df30aa9f91ecfc1fc68329b34a536131
---

> **原文标题**：2023HITCTF
> **作者 / 博客**：Wh1teJ0ker（[Wh1teJ0kerのBlog](https://wh1tej0ker.github.io/)）
> **原文链接**：<https://wh1tej0ker.github.io/post/2023hitctf-kovrz.html>
> **发布日期**：2023-10-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

October 20, 2023 ·  ·

目录

# 2023HITCTF

# 前言

希望自己下次能有更大的贡献，太菜啦，哭哭（

​

![We3CjlQpxTPSgcK](./images/01.webp)

​

# Misc

## leftover file

首先查看了一下，发现是modbus协议相关，检查了一下相关功能码

​

![pUu1vYTSV2F8Gwe](./images/02.webp)

​

发现response存在异常

​

![6vpOtLGRNk7WuCS](./images/03.webp)

​

​

![9aefbxp7ENLOMd1](./images/04.webp)

尝试根据flag头寻找相关规律

​

![vkmWO1qZ74jMobi](./images/05.webp)

​

然后每次的功能码3，进行一次新的修改操作

​

![GMP5fUcgob2DmRV](./images/06.png)

​

​

![K1mdlh3nTRjkWJe](./images/07.webp)

​

​

![27M6IRgJvsZUCxy](./images/08.png)

​

到90 93发现flag已经格式完整

完整exp：

```
c = [71, 71, 81, 63, 79, 64, 43, 40, 41, 41, 112, 65, 35, 86, 83, 101, 98, 77, 96, 91, 74, 93, 88, 71, 90, 85, 68, 73, 68, 85, 90, 93]
def decrypt(c, x):
    return ''.join([chr(c[i] + i + x) for i in range(len(c))])
def find(c):
    for i in range(26):
        decrypted = decrypt(c, i)
        if decrypted.startswith("HIT"):
            return i, decrypted
    return None, None
x, flag = find(c)
if x :
    print(f"flag: {x}: {flag}")
```

​

![rz5YT8Ai2fogaIu](./images/09.webp)

​

这是仅完成的一题，剩下的是根据官方wp的思路来学习的

单纯菜，qwq~~

## network-in-network

**考点：神经网络逆向**

先来看一下官方给的

​

![3IeufHGkZVx2Bdw](./images/10.webp)

​

我再研究研究，qwq

## H1F1

**考点：音频反向**

这道题就讲一下思路吧，不想动手复现了

根据官方wp和吉大师傅的简单操作了一下

[2023HITCTF wp (qq.com)](https://mp.weixin.qq.com/s/O14tELa2JCkhJUPA7RNfRw)

只能说学到了一个新的知识：音频diff

首先根据峰值将两端音频对齐，然后对其中一段音频反向

可以发现下图的怪异bit点

​

![hvCyXY5inZpN6fS](./images/11.webp)

​

进行读取二进制0和1，最后转字符串就行了

# 总结

都什么年代了，哪还有什么传统Misc啊（乐

还有这次比赛的web也确实让人有一种脑干缺失的美

出题人太懂出题了（悲

[2023SYCGeekchallenge](https://wh1tej0ker.github.io/post/2023sycgeekchallenge-xn3sx.html)
