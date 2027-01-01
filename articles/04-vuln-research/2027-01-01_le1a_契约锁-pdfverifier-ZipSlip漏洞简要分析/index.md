---
title: 契约锁 pdfverifier ZipSlip漏洞简要分析
author: le1a
blog_name: Le1a的菜园坝 | 一个NotionNext搭建的博客
blog_url: https://le1a.github.io/
source_url: https://le1a.github.io/article/2247c031-1dd6-804a-b694-f259cff19044
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- Notion
- 博客
summary: 一个NotionNext搭建的博客
license: 版权归原作者所有
content_hash: sha256:07e971717c121664da8d0bf876f97ce6fe1069e879720a4428a50cb1452bcf28
---

> **原文标题**：契约锁 pdfverifier ZipSlip漏洞简要分析
> **作者 / 博客**：le1a（[Le1a的菜园坝 | 一个NotionNext搭建的博客](https://le1a.github.io/)）
> **原文链接**：<https://le1a.github.io/article/2247c031-1dd6-804a-b694-f259cff19044>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[![Le1a](./images/01.webp)

Le1a](#) /

2025-7-2

type

status

date

slug

summary

tags

category

icon

password

AI summary

## 漏洞分析

漏洞入口位于：`com.qiyuesuo.api.PdfVerifierController#verify()`

这里的`verify`方法接收一个上传的文件对象，获取内容和文件类型后，传入`doVerify`

如果类型为ofd的话，即可调用`gjzwOfdVerifyHandler.verify()`

跟进`isOfd()`

这里把上传的内容写到临时ofd文件中并解压，这里没有对压缩包内部的文件名做安全校验，导致Zipslip漏洞，可以上传任意文件。

由于契约锁的安全补丁是热更新。根据这个机制，我们可以上传恶意jar包覆盖`private-security-patch.jar`

## 漏洞复现

1.网站首页如下图：

![notion image](./images/02.webp)

![notion image](./images/03.webp)

在官网下载一个补丁包，然后在补丁jar的clas中插入恶意代码即可。

或者按照<https://mp.weixin.qq.com/s/u--mcFjhYly74q-Qg3D7jQ>提到的操作，制作一个`com.qiyuesuo.security.patch.filter.logic.AAAA`的class拖入正常补丁jar包中

使用以下脚本构造路径穿越的压缩包：

使用以下PoC上传zip，有的版本路径是/api/pdfverifier

Loading...

← 返回上页↑ 回到顶部

[漏洞分析](#2247c0311dd68048a39ccd37b89aab0b)[漏洞复现](#2247c0311dd68077b7bbf917754f8351)
