---
title: Run-key-hexacorn持久性 2
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/Run-key-hexacorn2.html
published_at: '2019-08-04'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- windows
- ATT&CK
summary: <http://www.hexacorn.com/blog/category/autostart-persistence/page/17/>
license: 版权归原作者所有
content_hash: sha256:2c7eceffe40e4e1aeeda6f37ed9c6be2d70a26e1872aeb410c93da5554cfbf9a
---

> **原文标题**：Run-key-hexacorn持久性 2
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/Run-key-hexacorn2.html>
> **发布日期**：2019-08-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/IMG_20190804_162524.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1564907233275.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1564907037712.jpg)

```tex
HKCR\Directory\Background\shell\test
@=”Launch Chrome”
HKCR\Directory\Background\shell\test\command
@=”c:\\windows\\system32\\calc.exe”
```

<http://www.hexacorn.com/blog/category/autostart-persistence/page/17/>
