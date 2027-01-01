---
title: 使用 restic 备份到腾讯云对象存储
author: wd-ljt
blog_name: 问谛居
blog_url: https://www.wd-ljt.com/
source_url: https://www.wd-ljt.com/post/0202/1041.html
published_at: '2025-02-01'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 由于腾讯云的变动，旧的接入方式的文章貌似不好使了，测试的可用方法如下 根据文档，配置环境变量 export R …
license: 版权归原作者所有
content_hash: sha256:8c94e38f69ff4233ffb84db4e85574bf35909d9a485830e839efb4c2f9350eca
---

> **原文标题**：使用 restic 备份到腾讯云对象存储
> **作者 / 博客**：wd-ljt（[问谛居](https://www.wd-ljt.com/)）
> **原文链接**：<https://www.wd-ljt.com/post/0202/1041.html>
> **发布日期**：2025-02-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[LittleC](https://www.wd-ljt.com/post/author/littlec)
•

2025-02-02
•
[技术分享](https://www.wd-ljt.com/category/%e6%8a%80%e6%9c%af%e5%88%86%e4%ba%ab) •
5552 阅读

由于[腾讯云的变动](https://cloud.tencent.com/document/faq/436/102489)，旧的接入方式的文章貌似不好使了，测试的可用方法如下

根据文档，配置环境变量

`export RESTIC_REPOSITORY=s3:https://cos.ap-<地域>.myqcloud.com/test-12345678/
export RESTIC_PASSWORD=
export AWS_ACCESS_KEY_ID=AKIDxxxxxxx
export AWS_SECRET_ACCESS_KEY=xxxxx`

调用时候，加上两个参数`-o s3.bucket-lookup=dns -o s3.region=<bucket name>`，例如

`restic -o s3.bucket-lookup=dns -o s3.region=test-12345678 init`

THE END

xml version="1.0" standalone="no"?

0

分享

二维码

xml version="1.0" standalone="no"?
 海报

使用 restic 备份到腾讯云对象存储

由于腾讯云的变动，旧的接入方式的文章貌似不好使了，测试的可用方法如下
根据文档，配置环境变量
export RESTIC_REPOSITORY=s3:https://cos.ap-<地域>.……

![](./images/01.webp)

[第二届数据安全大赛暨首届“数信杯”数据安全大赛西部赛区半决赛Writeup – babynss 战队](https://www.wd-ljt.com/post/1006/1034.html)

[<<上一篇](https://www.wd-ljt.com/post/1006/1034.html)

[FIC2025 取证赛 互联网部分 Writeup](https://www.wd-ljt.com/post/0426/1051.html)

[下一篇>>](https://www.wd-ljt.com/post/0426/1051.html)

文章目录

关闭

目 录
