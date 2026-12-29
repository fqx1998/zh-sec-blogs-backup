---
title: URL 采集(Google)
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/URL.html
published_at: '2017-03-07'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Red Team
- Hack
- 半吊子程序猿
- web
summary: google:12345var h3 = document.getElementsByTagName('h3');for(var i=0;i<h3.length;i++){ var a = h3[i]. getElementsByTagName('a');
  console.log(a[0].href);} bing:1...
license: 版权归原作者所有
content_hash: sha256:b6443a36a12ea9231e9b82db415351a50be99206612146d01a23142bfc2ff61e
---

> **原文标题**：URL 采集(Google)
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/URL.html>
> **发布日期**：2017-03-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

google:

```matlab
var h3 = document.getElementsByTagName('h3');
for(var i=0;i<h3.length;i++){
    var a = h3[i]. getElementsByTagName('a');
    console.log(a[0].href);
}
```

bing:

```matlab
var h3 = document.getElementsByTagName('h2');
for(var i=0;i<h3.length;i++){
    var a = h3[i]. getElementsByTagName('a');
    console.log(a[0].href);
}
```
