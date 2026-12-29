---
title: 【攻防世界】weak_auth 密码爆破
author: '214'
blog_name: 貳壹肆の博客
blog_url: https://www.214polaris.top/
source_url: https://www.214polaris.top/2023/09/18/easy-blast
published_at: '2023-09-18'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- 爆破
summary: 简单密码爆破打开题目后，看到一个登录页面.我们先随机输入一些东西进去，看看效果：看到 login as admin，我们将用户名改为 admin 后，发现弹出窗口不一样。于是就锁定了用户名是 admin，然后对密码进行爆破。使用
  burp 进行爆破，选用爆破字典，更改参数：进行爆破后我们发现，密码“123456”获取到...
license: 版权归原作者所有
content_hash: sha256:e0867a3ffcc99e08fca3887f05ed1e6aca9a38406bd56dd1a6ce0574c83437d7
---

> **原文标题**：【攻防世界】weak_auth 密码爆破
> **作者 / 博客**：214（[貳壹肆の博客](https://www.214polaris.top/)）
> **原文链接**：<https://www.214polaris.top/2023/09/18/easy-blast>
> **发布日期**：2023-09-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 简单密码爆破

打开题目后，看到一个登录页面.

![](./images/01.webp)

我们先随机输入一些东西进去，看看效果：

![](./images/02.webp)

看到 login as admin，我们将用户名改为 admin 后，发现弹出窗口不一样。于是就锁定了用户名是 admin，然后对密码进行爆破。
使用 burp 进行爆破，选用爆破字典，更改参数：

![](./images/03.webp)

![](./images/04.webp)

进行爆破后我们发现，密码“123456”获取到的响应包的长度显著不同，点开查看后，发现已经成功登录并获取到 flag。

![](./images/05.webp)
