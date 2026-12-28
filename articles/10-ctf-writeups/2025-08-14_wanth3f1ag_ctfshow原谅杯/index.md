---
title: ctfshow原谅杯
author: wanth3f1ag
blog_name: root@wanth3f1ag
blog_url: https://wanth3f1ag.top/
source_url: https://wanth3f1ag.top/posts/ctfshow%E5%8E%9F%E8%B0%85%E6%9D%AF
published_at: '2025-08-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 原谅杯
summary: ctfshow原谅杯
license: 版权归原作者所有
content_hash: sha256:c2295b697d586442d40ecde223fe27fb3cdca4b56051f1c742cd9bb6a874ea22
---

> **原文标题**：ctfshow原谅杯
> **作者 / 博客**：wanth3f1ag（[root@wanth3f1ag](https://wanth3f1ag.top/)）
> **原文链接**：<https://wanth3f1ag.top/posts/ctfshow%E5%8E%9F%E8%B0%85%E6%9D%AF>
> **发布日期**：2025-08-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 原谅4

```php
<?php isset($_GET['xbx'])?system($_GET['xbx']):highlight_file(__FILE__);
```

传入?xbx=ls，根目录看到一个flag，但是好像权限很低，读不出来

看到一个yuanliang_4_xxx.zip，访问之后把zip下下来

一个图片和一个txt文件，emmmm这个打比赛还有瓜吃

回头看命令好像很多都不能用，看一下bin文件下发现只有ls rm sh能用
