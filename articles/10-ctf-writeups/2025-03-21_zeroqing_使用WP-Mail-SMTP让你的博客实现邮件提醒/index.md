---
title: 使用WP Mail SMTP让你的博客实现邮件提醒
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?p=122
published_at: '2025-03-21'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- SMTP
- 建站
- 技术分享
- 论坛
- 软件分享
- 邮件
summary: 前言 作为站长，我们经常需要审核在文章下的评论。而WP Mail SMTP这个插件可以让别人在你的博客文章下面…
license: 版权归原作者所有
content_hash: sha256:c5c15cf9520c5fa1520e4d50649873e51b964424b326ea874452f89a0221c0dd
---

> **原文标题**：使用WP Mail SMTP让你的博客实现邮件提醒
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?p=122>
> **发布日期**：2025-03-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

作为站长，我们经常需要审核在文章下的评论。而WP Mail SMTP这个插件可以让别人在你的博客文章下面回复消息时通过邮箱提醒你，这样站长也可以和游客及时的进行互动。

## 1、SMTP 授权码获取方法

这里以常用的QQ邮箱为例，在选择邮件程序的时候，点击 其他 SMTP

然后打开你的QQ邮箱，点击右上角的 “ 账号与安全 ”

然后点击左侧的 “ 安全设置 ”，在右侧找到 “ POP3/IMAP/SMTP/Exchange/CardDAV 服务 ” ，开启它（可能需要验证账户安全性，这部分就不用我多说什么了）

然后点击下方生成授权码，在账户认证后获得授权码，这个授权码我们先复制备用

## 2、WP Mail SMTP 配置

回到 WP Mail SMTP 的配置页，按照我下面的配置来填写，请注意，务必要按照我的配置来填写

SMTP 主机： **smtp.qq.com**

SMTP 端口： **587**

自动 TLS 和 认证 应处于 **开启** 状态

SMTP用户名为 **你的QQ邮箱地址** SMTP 密码 填写**刚才复制的授权码**

然后点确定就ok了，这时候系统会自动发送一封测试邮件到你的邮箱，大功告成！
