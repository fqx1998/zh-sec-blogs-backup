---
title: LAMP服务器报错500调试方法
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/332015673.html
published_at: '2018-06-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- LAMP
- Linux
- PHP
summary: 3个多月没发博文了 过一段时间把i春秋上的文章迁移下。。
license: 版权归原作者所有
content_hash: sha256:e7d91b56717739a68d844ba9b1ea9d03f3e6032a4dda64d023c907c4d859ba10
---

> **原文标题**：LAMP服务器报错500调试方法
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/332015673.html>
> **发布日期**：2018-06-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

3个多月没发博文了 过一段时间把i春秋上的文章迁移下。。

最近在用PHP做课设 本地测试非常完美

![](./images/01.webp)

但是到了远程服务器就报500错误了。。

![](./images/02.webp)

查了一番资料，发现了一个万能调试代码

```php
<?php
register_shutdown_function(
	function(){
		var_dump(error_get_last());
	});
?>
```

把这段直接加到出问题的主文件开头

![](./images/03.webp)

然后访问

![](./images/04.webp)

即可定位错误并解决
