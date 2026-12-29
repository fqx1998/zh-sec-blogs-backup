---
title: Office 365 免费订阅申请
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/82e6dcea
published_at: '2018-09-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Office
- Freenom
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文介绍如何通过 Office 365 开发人员计划申请免费一年的 Office 365 企业版 E3（开发人员）订阅，含 25 个账户，还讲解设置 Office 域的方法及从 Freenom 申请免费域名的注意事项。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:fcd0750a14801eeb9579f4e53802d732a94f4b8c5cc6cd4f7cddb1dac41d094e
---

> **原文标题**：Office 365 免费订阅申请
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/82e6dcea>
> **发布日期**：2018-09-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **Office 365 开发人员计划** ：通过这个计划可以免费申请到一年 `Office 365 企业版 E3（开发人员）` 订阅。

## 1.Office 365 开发人员计划

[![Office 365](./images/01.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/01.avif)Office 365

➡️ **相关链接**：[Office 365 开发者计划](/link.html?target=https://developer.microsoft.com/zh-cn/office/dev-program)

申请过程这里不多阐述了，登录微软账户后按照提示操作即可，最终能够获得：

[![订阅信息](./images/02.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/02.avif)订阅信息

总共有 25 个账户，24 个可分配用户，每一个用户等同一个 Office 365 家庭版订阅。

[![安装状态](./images/03.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/03.avif)安装状态

## 2.设置 Office 域

在 **Microsoft 365 admin center** 界面，有一个被称作 **域** 的功能：

默认的域名为：`username.onmicrosoft.com` ，用户默认登录名则是：`xxxx.username.onmicrosoft.com` 。

本质上只是一个三级域名，长且繁琐，所以最好使用自己的域名。鉴于成本原因（外加不需要备案），此处推荐从 **Freenom** 处申请。

➡️ **相关链接**：[Freenom](/link.html?target=https://www.freenom.com/zh/index.html)

[![Freenom](./images/04.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/04.avif)Freenom

可以在这个网站上 **以免费的价格申请到最长一年** 的域名（在域名到期前会发邮件通知）。

拿到域名后，回到 Office 设置，添加域信息即可（其中一步需要更改域名的 DNS 解析）。

[![DNS 设置](./images/05.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/05.avif)DNS 设置

在 Office 域中显示如下：

[![Office 域](./images/06.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/18-09@Office-365-免费订阅申请/06.avif)Office 域

## 3.免费域名

虽然 Freenom 提供了免费域名申请，但是其用户协议里也要求域名必须能够正常使用（也就是通过域名必须能够访问成功），否则域名就会被收回。

这里的处理措施是用 Github Page 规避：<https://github.com/July7183/july7183.github.io>

- 通过开发者认证可以申请到一年 25 账户 的 Office 365 E3 订阅。
- Office 365 提供了一个域功能，允许用户使用自有域名设置账户信息。
- Freenom 提供免费域名的申请，但是域名必须能够正常访问，否则域名就会被收回。
- 本域名并未备案，因为域的原因使用了微软 DNS 解析，不确保中国境内的正常访问。
- 微软的 DNS 竟然不能直接解析主域名 `@` 。
