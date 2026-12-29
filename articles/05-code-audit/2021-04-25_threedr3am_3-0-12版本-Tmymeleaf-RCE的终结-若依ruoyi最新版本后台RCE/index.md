---
title: 3.0.12版本 Tmymeleaf RCE的终结？（若依ruoyi最新版本后台RCE）
author: threedr3am
blog_name: 大彩笔threedr3am
blog_url: https://threedr3am.github.io/
source_url: https://threedr3am.github.io/2021/04/25/3.0.12%E7%89%88%E6%9C%AC%20Tmymeleaf%20RCE%E7%9A%84%E7%BB%88%E7%BB%93%EF%BC%9F%EF%BC%88%E8%8B%A5%E4%BE%9Druoyi%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC%E5%90%8E%E5%8F%B0RCE%EF%BC%89
published_at: '2021-04-25'
archived_at: '2026-12-29'
category: 05-code-audit
tags:
- Thymeleaf
- RCE
- Spring
- 若依ruoyi
summary: 前段时间看到很多小伙伴研究若依这个系统的漏洞，让我想起若干年前在CNVD交的一个若依任意修改密码洞。 还有之前屯的若依后台Thymeleaf的RCE洞，所以把最新的若依代码拉了下来，用华佗扫了一下，发现漏洞貌似还存在。就是个简单的Thymeleaf
  ViewName注入RCE。
license: 版权归原作者所有
content_hash: sha256:17340133a67006b26fcef7c100ffdb383c0ee297454302762691eb38f84c6e56
---

> **原文标题**：3.0.12版本 Tmymeleaf RCE的终结？（若依ruoyi最新版本后台RCE）
> **作者 / 博客**：threedr3am（[大彩笔threedr3am](https://threedr3am.github.io/)）
> **原文链接**：<https://threedr3am.github.io/2021/04/25/3.0.12%E7%89%88%E6%9C%AC%20Tmymeleaf%20RCE%E7%9A%84%E7%BB%88%E7%BB%93%EF%BC%9F%EF%BC%88%E8%8B%A5%E4%BE%9Druoyi%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC%E5%90%8E%E5%8F%B0RCE%EF%BC%89>
> **发布日期**：2021-04-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前段时间看到很多小伙伴研究若依这个系统的漏洞，让我想起若干年前在CNVD交的一个若依任意修改密码洞。

![image](./images/01.webp)

还有之前屯的若依后台Thymeleaf的RCE洞，所以把最新的若依代码拉了下来，用华佗扫了一下，发现漏洞貌似还存在。就是个简单的Thymeleaf ViewName注入RCE。

![image](./images/02.webp)

![image](./images/03.webp)

但是，当我拿出payload测试的时候，却发现，怎么也弹不出计算器了。。。

![image](./images/04.webp)

百思不得其解，所以决定debug一下thymeleaf源码，结果发现，好好的payload居然执行报错了。

![image](./images/05.webp)

然后把报错信息copy出来google了一下，发现，居然Thymeleaf 3.0.12版本，对其进行了限制，静态方法调用、new实例化都不被允许执行了。<https://github.com/thymeleaf/thymeleaf/issues/809>

![image](./images/06.webp)

然后我看了下，若依在2021/2/20把spring-boot依赖升级到了2.2.13.RELEASE，凉凉，Thymeleaf RCE的终结？

![image](./images/07.webp)

![image](./images/08.webp)

![image](./images/09.webp)
