---
title: WordPress WP Statistics authenticated xss Vulnerability(WP Statistics <=12.0.9)
author: LoRexxar
blog_name: LoRexxar's Blog
blog_url: https://lorexxar.cn/
source_url: https://lorexxar.cn/2017/07/07/WordPress%20WP%20Statistics%20authenticated%20xss%20Vulnerability(WP%20Statistics%20-=12.0.9)
published_at: '2017-07-07'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- LoRexxar
- hexo-blog
- Blogs
- xss
- cve
summary: WordPress WP Statistics authenticated xss Vulnerability(WP Statistics <=12.0.9)
license: 版权归原作者所有
content_hash: sha256:fcddacd5ddeb7305bb8b0e5dff30aa8d674ed7045693d53b1bc04f038e97d0fa
---

> **原文标题**：WordPress WP Statistics authenticated xss Vulnerability(WP Statistics <=12.0.9)
> **作者 / 博客**：LoRexxar（[LoRexxar's Blog](https://lorexxar.cn/)）
> **原文链接**：<https://lorexxar.cn/2017/07/07/WordPress%20WP%20Statistics%20authenticated%20xss%20Vulnerability(WP%20Statistics%20-=12.0.9)>
> **发布日期**：2017-07-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

WordPress WP Statistics authenticated xss Vulnerability(WP Statistics <=12.0.9)

# Description

Version 12.0.9 and below of the WP Statistics WordPress Plugin was found to be vulnerable to Authenticated Reflected Cross-Site Scripting (XSS).The `'rangestart'` and `'rangeend'` GET parameter on page wps_referrers_page is output without validated, sanitised or output encoded. This leads to Authenticated Reflected Cross-Site Scripting (XSS), which could allow attackers to compromise a WordPress application by tricking an authenticated administrator user into clicking on a specially crafted link.

# Technical Description:

file `/includes/log/top-referring.php` line 18-30, the `$_GET['rangestart']` and `$_GET['rangeend']` in `$date_args` variable.

file `/includes/log/top-referring.php` line 86, the `date_args` variable is output in the PHP `echo()` function

# Proof of Concept (PoC)

Click on the following link in the Firefox browser:

```pgsql
http://mywordpress.com/wp-admin/admin.php?page=wps_referrers_page&rangeend=123123"><script>alert(1)</script><a a="
```

CVE-2017-10991

![image.png-80kB](./images/01.webp)
