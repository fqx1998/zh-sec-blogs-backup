---
title: 360笔试总结
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/bf99.html
published_at: '2019-04-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 面试
summary: 有东西被加密了, 请输入密码查看.
license: 版权归原作者所有
content_hash: sha256:25354acad58947490abaac227216d5a23abfe5eb3c74fa496a77273e591029e8
---

> **原文标题**：360笔试总结
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/bf99.html>
> **发布日期**：2019-04-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

您好, 这里需要密码.

[面试](/tags/%E9%9D%A2%E8%AF%95/)

[![cover of previous post](./images/01.webp)

上一篇

360企业安全面试总结](/p/cc69.html "360企业安全面试总结")[![cover of next post](./images/02.webp)

下一篇

2019年大学生信息安全竞赛

总的来说 题目质量还是可以的 第一天JustSoSo一道php的文件读取+反序列化利用 文件代码如下 index.php <html><?phperror_reporting(0); $file = $_GET["file"]; $payload = $_GET["payload"];if(!isset($file)){ echo 'Missing parameter'.'<br>';}if(preg_match("/flag/",$file)){ die('hack attacked!!!');}@include($file);if(isset($payload)){ $url = parse_url($_SERVER['REQUEST_URI']); parse_str($url['query'],$query); ...](/p/80e1.html "2019年大学生信息安全竞赛")

相关推荐

[![cover](./images/01.webp)

2019-05-10

360企业安全面试总结](/p/cc69.html "360企业安全面试总结")

---

评论

目录
