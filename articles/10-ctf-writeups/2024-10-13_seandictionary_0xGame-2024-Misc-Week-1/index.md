---
title: 0xGame 2024-Misc-Week 1
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/0xgame-2024-misc-week-1
published_at: '2024-10-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 0xGame
- Misc
- WriteUp
summary: \ Week 1\ 我的世界基岩版 ? 不是基岩版，JAVA版1.21 安装 XWM Xaero的世界地图 和 XMM Xaero的小地图 两个mod 跑图看见flag 0xGame{MC\ SEver\ 4\ CTFers}
  \ Week 1\ 一明一暗 能发现压缩包中有和已知文件一样的文件 尝试明文攻击，构造压缩包
license: 版权归原作者所有
content_hash: sha256:856d925749851cf6ef6df3f473391ab7d27be701052d46c14fe0ffc21c4b4bc5
---

> **原文标题**：0xGame 2024-Misc-Week 1
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/0xgame-2024-misc-week-1>
> **发布日期**：2024-10-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [Week 1] 我的世界基岩版(?

- 不是基岩版，JAVA版1.21
- 安装`**[XWM]**Xaero的世界地图`和`**[XMM]**Xaero的小地图`两个mod
- 跑图看见flag
- 0xGame{MC_SEver_4_CTFers}

## [Week 1] 一明一暗

- 能发现压缩包中有和已知文件一样的文件
- 尝试明文攻击，构造压缩包选用BandiZip>1-快速压缩
- 得到破解后解压压缩包
- hint中提示有水印，且看不见
- 可以联想到盲水印
- 用WaterMark来提取盲水印得到flag
- 0xGame{N0w_st4rt_uR_j0urn3y!!}

## [Week 1] 0xGame2048

- 题干有hint，2048和base
- 搜索Base2048得到[解密工具](https://nerdmosis.com/tools/encode-and-decode-base2048)
- 解密得到0xGame{W3lc0me_t0_0xG4me!!!}

## [Week 1] 加密的压缩包?

- 题干说明压缩包是加密的
- 然而打开查看是没有加密
- 010editor打开手动打上09 00标识位（两个地方都要改
- WinRAR打开能看见有备注password：0xGame2024
- 成功解压得到flag
- 0xGame{M@ybe_y0u_ar2_t4e_mAsTer_0f_Z1p}
