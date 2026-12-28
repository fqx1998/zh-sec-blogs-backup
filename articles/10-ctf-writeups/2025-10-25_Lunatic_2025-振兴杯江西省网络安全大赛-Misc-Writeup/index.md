---
title: 2025 振兴杯江西省网络安全大赛 Misc Writeup
author: Lunatic
blog_name: Lunatic BLOG
blog_url: https://goodlunatic.github.io/
source_url: https://goodlunatic.github.io/posts/16c4937
published_at: '2025-10-25'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Misc
- Writeup
- CTF
summary: 2025 振兴杯网络安全大赛 Misc Writeup
license: 版权归原作者所有
content_hash: sha256:3de21a95d8a38a5895664079d5c494658750a955e9d34d2ebcac0b6f9f5f0af5
---

> **原文标题**：2025 振兴杯江西省网络安全大赛 Misc Writeup
> **作者 / 博客**：Lunatic（[Lunatic BLOG](https://goodlunatic.github.io/)）
> **原文链接**：<https://goodlunatic.github.io/posts/16c4937>
> **发布日期**：2025-10-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**2025 振兴杯网络安全大赛 Misc Writeup**

## 题目名称 checkin

附件给了一个 txt 文件，里面都是二进制字符串，CyberChef 一把梭了

![/posts/16c4937/imgs/image-20251025193710811.png](./images/01.webp)

`flag{730b3805-f606-8faa-6e3d-768453b53b94}`

## 题目名称 go

附件给了下面这张图片，发现 flag 若隐若现的就在图里，但是经过了某种变换

![/posts/16c4937/imgs/image-20251025211112792.png](./images/02.webp)

感觉是考察选手 PS 的功底，我 PS 水平一般，就只能一圈一圈的画圆然后手搓旋转的角度了

![/posts/16c4937/imgs/image-20251025211210586.png](./images/03.webp)

`flag{M@g1c_0f_Code}`

> 如果有 PS 大佬知道更快速的做法，也欢迎分享一下，每个同心圆的间距是一样的，因此猜测 PS 肯定有更便捷的做法

## 题目名称 Magic

附件给了下面这张 PNG 图片

![/posts/16c4937/imgs/image-20251025193810406.png](./images/04.webp)

zsteg 扫一下可以得到：`th1sisn0tp4ssw0rd`

![/posts/16c4937/imgs/image-20251025193902681.png](./images/05.webp)

stegsolve 中翻看了一下发现 RGB 的 Plane1 有明显的隐写痕迹

| ![/posts/16c4937/imgs/image-20251025211701957.png](./images/06.webp) | ![/posts/16c4937/imgs/image-20251025211758774.png](./images/07.webp) | ![/posts/16c4937/imgs/image-20251025211811820.png](./images/08.webp) |
| --- | --- | --- |

用 stegsolve 提取可以得到一个加密的 rar 压缩包，解压密码就是之前得到的：`th1sisn0tp4ssw0rd`

![/posts/16c4937/imgs/image-20251025211952521.png](./images/09.webp)

解压 rar 压缩包后可以得到下面这张 JPG 图片

![/posts/16c4937/imgs/image-20251025212146377.png](./images/10.webp)

本人以前也没遇到过这种，和别的师傅交流后知道了是`Stereogram(立体图)`

在 stegsolve 里用`Stereogram Solver(立体视图)`查看，发现偏移量为 171 时可以得到 flag

![/posts/16c4937/imgs/image-20251025213155222.png](./images/11.webp)

`flag{th1s_is_s0sos0_34sy}`
