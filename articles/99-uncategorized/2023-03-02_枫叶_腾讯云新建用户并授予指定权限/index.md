---
title: 腾讯云新建用户并授予指定权限
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/338bc34e
published_at: '2023-03-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 腾讯云
summary: 在使用腾讯云系列产品，需要用到账户密钥时，为确保安全，一般只是使用只有某种权限的用户，以保证泄露密钥后不会危及到其他产品系列的资源，达到损失可控，本教程旨在如何创建用户并授予指定权限，最后并拿到AccessKey安全使用API。
license: 版权归原作者所有
content_hash: sha256:e4f0bd368837e20a34ea5e20627547ffdf50a69d83b801bd40183f57f23a2948
---

> **原文标题**：腾讯云新建用户并授予指定权限
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/338bc34e>
> **发布日期**：2023-03-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

在使用腾讯云系列产品，需要用到账户密钥时，为确保安全，一般只是使用只有某种权限的用户，以保证泄露密钥后不会危及到其他产品系列的资源，达到损失可控，本教程旨在如何创建用户并授予指定权限，最后并拿到AccessKey安全使用API。

## 创建用户

登录腾讯云：<https://cloud.tencent.com/>

创建用户：<https://console.cloud.tencent.com/cam/user/userType>

图解：

访问方式选择编程访问

![创建用户](./images/01.webp)

用户权限如果选择DNS系列产品则选择`DNSPod全读写访问权限`：

![DNSPod全读写访问权限](./images/02.webp)

如果选择DNS系列产品则选择`内容分发网络（CDN）全读写访问权限`：

![内容分发网络（CDN）全读写访问权限](./images/03.webp)

创建成功即可获取到`SecretId`和`SecretKey`：

![创建成功](./images/04.webp)
