---
title: BP靶场之身份认证漏洞
author: Lwwww
blog_name: Lwwww's Blog
blog_url: https://lwwww.top/
source_url: https://lwwww.top/2025/05/22/BP%E9%9D%B6%E5%9C%BA%E4%B9%8B%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E6%BC%8F%E6%B4%9E
published_at: '2025-05-22'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hexo Theme Keep
summary: Hexo Theme Keep
license: 版权归原作者所有
content_hash: sha256:e5eff85cc674261d6ac50762569bfdbd2f622007e0559372b8c3b9bbfdbcf7cb
---

> **原文标题**：BP靶场之身份认证漏洞
> **作者 / 博客**：Lwwww（[Lwwww's Blog](https://lwwww.top/)）
> **原文链接**：<https://lwwww.top/2025/05/22/BP%E9%9D%B6%E5%9C%BA%E4%B9%8B%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E6%BC%8F%E6%B4%9E>
> **发布日期**：2025-05-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 身份验证漏洞

从概念上讲,身份验证漏洞很容易理解。然而,由于身份验证与安全之间的明确关系,它们通常至关重要。 身份验证漏洞可以让攻击者访问敏感数据和功能。它们还暴露了额外的攻击面,以便进一步利用。因此,了解如何识别和利用身份验证漏洞以及如何绕过常见的保护措施非常重要。

![image](http://images.lwwww.top/images/20250522210059037.svg)

```
认证和授权的区别：
	身份验证是验证用户是否是他们声称是谁的过程。
	授权涉及验证用户是否被允许做某事。
```

#### Lab: Username enumeration via different responses

![image](http://images.lwwww.top/images/20250522214546197.png)

进行一个爆破

用户名和密码的列表已经给出

一开始的思路是，集群炸弹直接梭哈

但是wp是狙击手去遍历，这里我就直接梭哈了

![image](http://images.lwwww.top/images/20250522231417554.png)

筛选长度 这个就是密码了

直接登录进去就欧克了

### 绕过双因素身份验证

​ 有时,双因素身份验证的实现存在缺陷,以至于可以完全绕过它。

​ 如果用户首先被提示输入密码,然后提示在单独的页面上输入验证码,则用户在输入验证码之前实际上处于“登录”状态。在这种情况下,值得测试的是,在完成第一个身份验证步骤后,是否可以直接跳到“仅登录”页面。偶尔,你会发现一个网站实际上并没有在加载页面之前检查你是否完成了第二步。

#### Lab: 2FA simple bypass

![image](http://images.lwwww.top/images/20250524133630462.png)

先用题目给的账号登录进去然后会自动发送邮件 这个时候你去退出/返回页面的时候 再进去账户就已经是登录的状态了 也就是说验证码其实没有用到 只是发送了

那么依据这个情况 可以直接访问carlos的账户 登录然后直接进入账户页面即可

![image](http://images.lwwww.top/images/20250523121208589.png)

### SSRF

​ 服务器端请求伪造是一个Web安全漏洞,允许攻击者导致服务器端应用程序向意外位置发出请求。

​ 在典型的 SSRF 攻击中,攻击者可能导致服务器连接到组织基础架构内的内部服务。在其他情况下,它们可能能够强制服务器连接到任意外部系统。这可能会泄露敏感数据,例如授权凭据。

##### 对服务器的 SSRF 攻击

​ 在针对服务器的 SSRF 攻击中,攻击者通过其环回网络接口,使应用程序向托管应用程序的服务器发出 HTTP 请求。这通常涉及提供一个包含主机名的URL,例如`127.0.0.1`(指向环回适配器的保留 IP 地址)或`localhost`(同一适配器常用的名称)。

​ 例如,想象一个购物应用程序,让用户查看特定商店中是否有库存的物品。要提供库存信息,应用程序必须查询各种后端 REST API。它通过前端HTTP请求将URL传递给相关的后端API端点来做到这一点。当用户查看某个项目的库存状态时,其浏览器会提出以下请求:

```
POST /product/stock HTTP/1.0
Content-Type: application/x-www-form-urlencoded
Content-Length: 118

stockApi=http://stock.weliketoshop.net:8080/product/stock/check%3Fp
roductId%3D6%26storeId%3D1
```

​ 这导致服务器向指定的URL发出请求,检索库存状态,并将其返回给用户。

​ 在本例中,攻击者可以修改请求以指定服务器本地的 URL:

```
POST /product/stock HTTP/1.0
Content-Type: application/x-www-form-urlencoded
Content-Length: 118

stockApi=http://localhost/admin
```

​ 服务器获取内容`/admin`URL 并返回给用户。

​ 攻击者可以访问`/admin`URL,但管理功能通常只对经过身份验证的用户访问。这意味着攻击者不会看到任何感兴趣的东西。但是,如果请求`/admin`URL来自本地机器,正常的访问控制被绕过。应用程序授予对管理功能的完全访问权限,因为该请求似乎来自受信任的位置。

#### Lab: Basic SSRF against the local server

实验室商品有一个查看库存 有一个api接口

![image](http://images.lwwww.top/images/20250524132117956.png)

是通过这一个地方去进行一个调用

正常的管理员页面是/admin

我们是访问不到的

![](<http://images.lwwww.top/images/20250524132944426.png>

然后修改一下api去调用的传参 访问 `http://localhost/admin`

![image](http://images.lwwww.top/images/20250524133623188.png)

然后我们访问到这个页面看一下 找到删除的链接

![image](http://images.lwwww.top/images/20250524133620747.png)

![image](http://images.lwwww.top/images/20250524133618115.png)

`/admin/delete?username=carlos`

然后就很显而易见了 直接整一个payload就是

![image](http://images.lwwww.top/images/20250524133612755.png)

解决

#### Lab: Basic SSRF against another back-end system

这个和前面一样 只不过不是固定的localhost和127.0.0.1了 变成内网的某个地址了 多了一步探测内网的步骤

剩下的没啥好记录的了-~~还是懒，嗯就先到这了~~
