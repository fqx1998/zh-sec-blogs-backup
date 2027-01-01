---
title: jsEncrypter 加密
author: vuln
blog_name: Ca1s1'Blog
blog_url: https://vuln.top/
source_url: https://vuln.top/posts/burpjsencrypt
published_at: '2020-08-04'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags:
- burpsuite
summary: burp 爆破 JS加密 首先右键登录按钮属性查看html源代码，发现id=‘rsa’ ctrl+shift+f 查找rsa描点，发现调用了strEnr 继续查找strEnr，并进入函数 对加密函数添加断点进行判断，发现123123账号密码进入了此处，且3个key分别为1，2，3。
  我们直接控制台调用，尝试加密解密 保...
license: 版权归原作者所有
content_hash: sha256:151ef547f69a331eafb9784eed636f531bb7e98400de92c695a97a852fe23b85
---

> **原文标题**：jsEncrypter 加密
> **作者 / 博客**：vuln（[Ca1s1'Blog](https://vuln.top/)）
> **原文链接**：<https://vuln.top/posts/burpjsencrypt>
> **发布日期**：2020-08-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# burp 爆破 JS加密[⌗](#burp-爆破-js加密)

首先右键登录按钮属性查看html源代码，发现id=‘rsa’

![/img/burpjs/Untitled.png](./images/01.webp)

ctrl+shift+f 查找rsa描点，发现调用了strEnr

![/img/burpjs/Untitled%201.png](./images/02.webp)

继续查找strEnr，并进入函数

![/img/burpjs/Untitled%202.png](./images/03.webp)

对加密函数添加断点进行判断，发现123123账号密码进入了此处，且3个key分别为1，2，3。

![/img/burpjs/Untitled%203.png](./images/04.webp)

我们直接控制台调用，尝试加密解密

![/img/burpjs/Untitled%204.png](./images/05.webp)

保存des.js到本地

![/img/burpjs/Untitled%205.png](./images/06.webp)

既然找到了加密解密函数现在就是通过burp调用函数使其加解密,修改phantomjs_server.js

![/img/burpjs/Untitled%206.png](./images/07.webp)

载入server.js

![/img/burpjs/Untitled%207.png](./images/08.webp)

burp连接server端口，test，我们现在已经可以成功加密了

![/img/burpjs/Untitled%208.png](./images/09.webp)

配置burp intruder，添加变量

![/img/burpjs/Untitled%209.png](./images/10.webp)

选择Custom ，1为用户

![/img/burpjs/Untitled%2010.png](./images/11.webp)

2为密码

![/img/burpjs/Untitled%2011.png](./images/12.webp)

添加payload加密

![/img/burpjs/Untitled%2012.png](./images/13.webp)

start attack，成功爆破

![/img/burpjs/Untitled%2013.png](./images/14.webp)

尝试解密下加密字符串，成功

![/img/burpjs/Untitled%2014.png](./images/15.webp)
