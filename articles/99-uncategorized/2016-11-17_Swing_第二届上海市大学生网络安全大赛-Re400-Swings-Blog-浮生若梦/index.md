---
title: 第二届上海市大学生网络安全大赛 Re400 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/second-shanghai-college-network-security-competition.html
published_at: '2016-11-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 之前懒得做，后来发现这是一个很简单的题目 我了个去
license: 版权归原作者所有
content_hash: sha256:ff5b8fdc358a0f052f1c4cffd7261a5ae6a9ccfd437837cc8d6565ad9cd12aec
---

> **原文标题**：第二届上海市大学生网络安全大赛 Re400 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/second-shanghai-college-network-security-competition.html>
> **发布日期**：2016-11-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20161118

用查找关键字符串的方法，很容易就找到了main函数
[![](./images/01.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-ddctf-oline-01.jpg)

程序逻辑很简单，就是check一下输入的函数，正确就Right错误，
 我们进入到**sub_401510**函数里面

[![](./images/02.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-ddctf-oline-02.jpg)

先是判断字符不能为非字母非数字
[![](./images/03.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-ddctf-oline-04.jpg)

再取输入的字符串的前5位为key 作DES的密钥
[![](./images/04.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-ddctf-oline-05.jpg)

之后再做base64编码
与最后main函数里的chekc比较

[![](./images/05.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-ddcff-oline-06.jpg)

所以我们可以做个暴力破解

EOFCHECKSUM_OK
