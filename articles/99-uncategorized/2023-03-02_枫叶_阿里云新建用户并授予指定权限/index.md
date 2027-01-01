---
title: 阿里云新建用户并授予指定权限
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/eeb9c508
published_at: '2023-03-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 阿里云
summary: 在使用阿里云系列产品，需要用到账户密钥时，为确保安全，一般只是使用只有某种权限的用户，以保证泄露密钥后不会危及到其他产品系列的资源，达到损失可控，本教程旨在如何创建用户并授予指定权限，最后并拿到AccessKey安全使用API。
license: 版权归原作者所有
content_hash: sha256:f40d00822e7a081907a7638ceae3e2330305f3bb2773f04dcd027ed81ef2b14b
---

> **原文标题**：阿里云新建用户并授予指定权限
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/eeb9c508>
> **发布日期**：2023-03-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

在使用阿里云系列产品，需要用到账户密钥时，为确保安全，一般只是使用只有某种权限的用户，以保证泄露密钥后不会危及到其他产品系列的资源，达到损失可控，本教程旨在如何创建用户并授予指定权限，最后并拿到AccessKey安全使用API。

## 创建用户

登录阿里云：<https://www.aliyun.com/>

创建用户：<https://ram.console.aliyun.com/users/>

图解：

![创建用户-1](./images/01.webp)

创建用户需要注意：如果只用于访问API，则访问方式只选择OpenAPI调用访问

![创建用户-2](./images/02.webp)

创建成功记得复制`AccessKey ID`和`AccessKey Secret`

![创建成功](./images/03.webp)

然后选择该用户，添加权限：

![添加权限](./images/04.webp)

授权用户访问CDN系列产品，则搜索cdn，选择管理xxxx的权限即可，一般第一个权限是拥有产品系列全部权限的选项，例如CDN全部权限（如上图）。

如果想授权DNS系列产品的权限，则添加以下权限：

![dns](./images/05.webp)

## 获取AccessKey

上一步成功创建用户时已经拿到了AccessKey，如果忘记了点进用户详情重新生成即可。
