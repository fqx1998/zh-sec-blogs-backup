---
title: 第六章 流量特征分析-waf 上的截获的黑客攻击流量
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/8cf1620
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:0dba3bcb67403bb2123a66372c298fcd54f31b62a560a12ef69034c68a2aea30
---

> **原文标题**：第六章 流量特征分析-waf 上的截获的黑客攻击流量
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/8cf1620>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
1.黑客成功登录系统的密码 flag{xxxxxxxxxxxxxxx}
2.黑客发现的关键字符串 flag{xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx}
3.黑客找到的数据库密码 flag{xxxxxxxxxxxxxxxx}
```

成功登录，通常会发送带有认证信息的http请求，用`POST`筛选一下，筛选掉账号信息不正确的，并按照登陆的url过滤

```
!(http contains "您输入的账号信息不正确") && http.request.method == "POST" && http.request.uri contains "/admin/login.php?rec=login"
```

![/posts/8cf1620/images/f2ee7c03ad0e7debe835653565f7ca1d.png](./images/01.webp)

第一问：flag{admin!@#pass123}

查找一下含有关键字`flag`的包。并且返回值为`200`

```
http contains "flag"
```

翻了一遍，还是按照时间排序，从大的开始找，192.168.94.59和192.168.32.189的请求报文和回显报文

![/posts/8cf1620/images/f2ee7c03ad0e7debe835653565f7ca1d.png](./images/01.webp)

第二问：flag{87b7cb79481f317bde90c116cf36084b}

顺着第二问，过滤http，在No.734555和No.734560有POST a.php，猜测应该是webshell，让我们查找数据库的密码，直接过滤包含`database`参数，而且访问返回值是成功的

```
http contains "database" && http contains "200"
```

![/posts/8cf1620/images/826a2b500ab863c44849e683f6460d31.png](./images/02.webp)

第三问：flag{e667jUPvJjXHvEUv}
