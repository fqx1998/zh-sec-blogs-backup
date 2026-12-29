---
title: HDR 图片测试
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/hdr
published_at: '2026-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 这页用来确认 HDR 图片在博客上能“正常显示”（不支持 HDR 的设备/浏览器至少要能显示 SDR；支持 HDR 的情况下应有更亮的高光与更丰富的层次）。 Ultra HDR（JPEG + Gain Map） 下面三张是 Ultra
  HDR 的 JPG：在不支持 Ultra HDR 的环境下它们会以普通 JPG（SD...
license: 版权归原作者所有
content_hash: sha256:e520f8a00c551bf0a722780d7a8416767decd421a47ecf94f494e2a0f14052a6
---

> **原文标题**：HDR 图片测试
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/hdr>
> **发布日期**：2026-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

January 21, 2026

1 min read

目录

这页用来确认 HDR 图片在博客上能“正常显示”（不支持 HDR 的设备/浏览器至少要能显示 SDR；支持 HDR 的情况下应有更亮的高光与更丰富的层次）。

## Ultra HDR（JPEG + Gain Map）

下面三张是 Ultra HDR 的 JPG：在不支持 Ultra HDR 的环境下它们会以普通 JPG（SDR）显示；在支持 Ultra HDR 的环境下会显示 HDR（通常在手机/部分浏览器上更明显）。

![Ultra HDR sample 01](./images/01.webp)

![Ultra HDR sample 02](./images/02.webp)

![Ultra HDR sample 03](./images/03.webp)

来源与版权说明：图片来自 `MishaalRahmanGH/Ultra_HDR_Samples`（CC BY 4.0），EXIF 中也包含作者信息（Mishaal Rahman & Dylan Raga）。

## HDR AVIF（更偏桌面端）

很多桌面浏览器目前对「Ultra HDR（JPG + Gain Map）」的支持并不一致，但对「HDR AVIF」的支持相对更有希望（前提是显示器与系统已开启 HDR）。

![HDR AVIF sample (Rec.2020)](./images/04.webp)

来源与版权说明：上图的 AVIF 样例来自 `AOMediaCodec/libavif` 测试数据（项目本身为 BSD-2-Clause），用于验证浏览器对 HDR AVIF 的解码与显示路径。
