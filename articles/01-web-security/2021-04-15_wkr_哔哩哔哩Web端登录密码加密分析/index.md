---
title: 哔哩哔哩Web端登录密码加密分析
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/study/501.html
published_at: '2021-04-15'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- JS分析
- 哔哩哔哩
- 逛站
summary: 前提 本篇博客写于2021.04.15，博客内容存在时效性，请注意辨析内容是否依旧有效。 正文 抓个包，一眼就看到大大的/x/passport-login/web/login 看看数据，来源+明文账号+密文密码+跳转链接+验证码数据，听标准的一个登陆口子。
  验证码数据token/challenge/v…
license: 版权归原作者所有
content_hash: sha256:9d6caf55669c8b94e758be3ae5773a26a0e6e8bba3897fde6440fdc5ae4f2705
---

> **原文标题**：哔哩哔哩Web端登录密码加密分析
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/study/501.html>
> **发布日期**：2021-04-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前提

本篇博客写于2021.04.15，博客内容存在时效性，请注意辨析内容是否依旧有效。

# 正文

抓个包，一眼就看到大大的`/x/passport-login/web/login`

![file](./images/01.webp)

看看数据，来源+明文账号+密文密码+跳转链接+验证码数据，听标准的一个登陆口子。

![file](./images/02.webp)

验证码数据`token/challenge/validate/seccode`都是联网交互返回的，没啥加密的，不作分析。

直接来看`password`字段。

为了方便追js栈，去DevTools里抓一波，发现调用堆栈还挺多，并且函数名还做了混淆。

![file](./images/03.webp)

不过疑似关键处的地方不知道为啥没混淆。

![file](./images/04.webp)

最开始的那个疑似堆栈如下，目测确实是登录模块的起调入口。

![file](./images/05.webp)

然后跟一下`login`函数，发现DevTools跟偏了，不过问题不大，上下找一下还是可以找到的。

![file](./images/06.webp)

其中很明显的一段字段包装语句。

![file](./images/07.webp)

跟一下`encryptPassword`函数。

![file](./images/08.webp)

发现似乎是服务器实时生成密钥对然后返回公钥的加密方式。

![file](./images/09.webp)

因为RSA用公钥加密后的数据是有随机化处理的，所以并不唯一，而没有私钥又没法解密抓包的数据，所以验证咱们加密思路正确的唯一方法就是写个脚本模拟登录。

但是我懒得去验证了，就把思路发一下吧，基本上可以确定是对的。

接收`hash`和`key`，分别作为盐和公钥，然后将`hash`和密码拼接后RSA一下，就是传递的密码密文。

---

The End
