---
title: 记一次艰难的 Clash Verge rev TUN 模式断网问题解决
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/%E8%AE%B0%E4%B8%80%E6%AC%A1%E8%89%B0%E9%9A%BE%E7%9A%84-clash-verge-rev-tun-%E6%A8%A1%E5%BC%8F%E6%96%AD%E7%BD%91%E9%97%AE%E9%A2%98%E8%A7%A3%E5%86%B3
published_at: '2025-02-20'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 计算机基础
- 踩坑
summary: 这是个悲伤且说来话长的故事，2024的12月16日那时的我正在强网杯S8赛场上，莫名其妙发现我的 Clash verge rev TUN 模式用不了，在我盲目的重启了n次之后，问题好像解决了，我就没太在意继续完成比赛。在这之后我的
  Clash TUN 模式就一直处于间歇性可用持续性用不了的状态。 为了解决这个问题，我查...
license: 版权归原作者所有
content_hash: sha256:b80c55e021fcdf379acbf53a23855630281093975781e6b1614975cabe64d2a4
---

> **原文标题**：记一次艰难的 Clash Verge rev TUN 模式断网问题解决
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/%E8%AE%B0%E4%B8%80%E6%AC%A1%E8%89%B0%E9%9A%BE%E7%9A%84-clash-verge-rev-tun-%E6%A8%A1%E5%BC%8F%E6%96%AD%E7%BD%91%E9%97%AE%E9%A2%98%E8%A7%A3%E5%86%B3>
> **发布日期**：2025-02-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这是个悲伤且说来话长的故事，2024的12月16日那时的我正在强网杯S8赛场上，莫名其妙发现我的 Clash verge rev TUN 模式用不了，在我盲目的重启了n次之后，问题好像解决了，我就没太在意继续完成比赛。在这之后我的 Clash TUN 模式就一直处于间歇性可用持续性用不了的状态。

为了解决这个问题，我查看 mihomo (即内核)的日志，日志到处都是 ⇒ `dns resolve failed: couldn't find ip` ,于是我搜索相关 issues 但是这些 issues 显然和我的的问题无关，我的问题是开了 TUN 模式之后直接断网，而且我并没有找到别的类似的情况，一直尝试各种方法解决DNS 问题，均无果（因为 DNS 没问题）。

<https://github.com/clash-verge-rev/clash-verge-rev/issues/882>

<https://github.com/clash-verge-rev/clash-verge-rev/issues/467>

直到今天，我对终端上的网速再次忍无可忍，再次打开日志界面，打开 tun 模式，映入眼帘的是

```bash
default interface changed by monitor,  => utun7
```

utun7 什么东西，不应该是 en0 吗？然后我才恍然大悟，为什么我的 DNS 一堆错，没网 DNS 坤吧。

```yaml
tun:
	auto-detect-interface: false
```

也就是

![image.png](./images/01.webp)

然后再在 全局拓展配置 里设置

```yaml
interface-name: en0
```
