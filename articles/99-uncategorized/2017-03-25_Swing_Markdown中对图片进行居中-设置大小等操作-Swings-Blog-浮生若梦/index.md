---
title: Markdown中对图片进行居中,设置大小等操作 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/markdown-image-settings.html
published_at: '2017-03-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Markdown中对图片进行居中,设置大小等操作
license: 版权归原作者所有
content_hash: sha256:fba80e2684792222a38d7ab895d65c7af154fb35af0c0a4e22ce527803cc935e
---

> **原文标题**：Markdown中对图片进行居中,设置大小等操作 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/markdown-image-settings.html>
> **发布日期**：2017-03-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170326

设置图片居中

```
<div align=center>
![]()
</div>
```

# 设置图片大小

```
<img src="/Users/soindy/Desktop/app-components-short-look_2x.png" width="100" height="100" />
```

如果使用七牛的图床.比如说按比例缩小50%:

```
url + ?imageMogr2/thumbnail/!50p
```

[七牛API](http://developer.qiniu.com/docs/v6/api/reference/fop/image/imagemogr2.html)

EOFCHECKSUM_OK
