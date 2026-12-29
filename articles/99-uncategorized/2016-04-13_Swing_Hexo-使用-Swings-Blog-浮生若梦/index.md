---
title: Hexo 使用 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/Hexo-Use.html
published_at: '2016-04-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 这是我的学习笔记，不作详细介绍
license: 版权归原作者所有
content_hash: sha256:47926cf49e83f29252f63306523dedeec110884cc143500e29fa6b58c4de93b9
---

> **原文标题**：Hexo 使用 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/Hexo-Use.html>
> **发布日期**：2016-04-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160414

写文章

```bash
文章开头：
tile: name
date: 2016-04-14 00:26:19
description: #描述
categories: #分类
tags: #标签
- 博客
- hexo
toc: true #生成目录
author:
comments:
original:
permalink: # 指定链接
---

   以上为摘要
 <!--more-->

       正文

```

## 文章图片路径

Hexo如何方式图片，图片应该放置到哪里，不会应为上传而覆盖掉。然后把文章里的index.md删除，将文件存放在resource文件夹中间。

```
发布页面
$ hexo new page "name"

    uuhike@uuhike-pc mingw64 /d/hexo (master)
$ hexo new page "resoures"
   INFO Creatd: D:\Hexo\Hexo\source\resoures\index.md
```

参考资料：
 [使用HEXO](http://luuman.github.io/2015/12/25/Hexo/#u6587_u7AE0_u56FE_u7247_u8DEF_u5F84)

EOFCHECKSUM_OK
