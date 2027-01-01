---
title: traffic 1
author: HuAmI
blog_name: HuAmI
blog_url: https://hua-m1.github.io/
source_url: https://hua-m1.github.io/2025/10/28/GFSJ_traffic1
published_at: '2025-10-28'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Hexo Theme Redefine
- CTF
summary: Hexo Theme Redefine, Redefine Your Hexo Journey.
license: 版权归原作者所有
content_hash: sha256:2240d19bd07af800fff7827b496f4a75934ac1459f869e10015fd47e68add0be
---

> **原文标题**：traffic 1
> **作者 / 博客**：HuAmI（[HuAmI](https://hua-m1.github.io/)）
> **原文链接**：<https://hua-m1.github.io/2025/10/28/GFSJ_traffic1>
> **发布日期**：2025-10-28 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

有tcp无http，怀疑tls

![img](./images/01.webp)

过滤tls

![img](./images/02.webp)

大量tlsv1.2协议。

发现Encrypt字段，怀疑解密。

搜索key没有发现，再看了看发现有ftp协议，看看什么模式。

![img](./images/03.webp)

不管了直接搜ftp-data协议（主动模式下无ftp-data数据包，被动模式有）

传输了大量key.log文件

![img](./images/03.webp)

追踪流。

![img](./images/04.webp)

每一行都以 `CLIENT_RANDOM` 开头，后面跟着两个长串的十六进制字符串。这是典型的 **TLS（传输层安全协议）密钥日志格式**，用于解密 加密流量。

我们导出保存为key.log

之后对加密流量包解密。进入***编辑 → 首选项 → 协议 → TLS***

![img](./images/05.webp)

点击应用完成解密。如果解密不成功可以试试把debug file添加上。

解密成功。

![img](./images/06.webp)

导出http。

文件有点多，我们可以选择可疑的导出。

![img](./images/07.webp)

这里有个zip导出一下。发现是一个音频。

![img](./images/08.webp)

尾部有噪音。Audacity打开。

频谱图看一下尾部。

![img](./images/09.webp)

发现是key不是flag，说明我们遗漏了什么东西。回头看看。

不管了，这里直接binwalk+foremost一下。

![img](./images/10.webp)

分理出2个压缩包。

![img](./images/11.webp)

输入刚才的key

![img](./images/12.webp)

得到flag：***flag{4sun0_y0zora_sh0ka1h@n_#>><<#}***

![img](./images/13.webp)

○( ＾皿＾)っHiahiahia…
