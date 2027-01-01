---
title: Telegram Bot创建
author: blog
blog_name: Easton Man's Blog
blog_url: https://blog.eastonman.com/
source_url: https://blog.eastonman.com/posts/create-telegram-bot
published_at: '2018-02-05'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- application
summary: 在telegram中找到@Botfather （他是所有bot的爸爸所以叫botfather） 所有的bot都要通过他产生
license: 版权归原作者所有
content_hash: sha256:987bd5bf32013e349c9052f2d7ac0e94a55e2426570dfe6f2d2b12bfbe69c721
---

> **原文标题**：Telegram Bot创建
> **作者 / 博客**：blog（[Easton Man's Blog](https://blog.eastonman.com/)）
> **原文链接**：<https://blog.eastonman.com/posts/create-telegram-bot>
> **发布日期**：2018-02-05 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Tools](/categories/tools/) · 2018-02-05 · zh

[#application](/tags/application/) · 1 min

# written in 2018 — details may be outdated

## Telegram Bot 创建[#](#telegram-bot-创建)

在telegram中找到[@Botfather](https://t.me/botfather)
（他是所有bot的爸爸所以叫botfather）
所有的bot都要通过他产生

给他发 `/newbot`就可以开始创建一个bot

跟随指引输入bot名字和用户名就成功了

*(image unavailable: Screenshot_20180205-224610__01.jpg)*

随后你会获得一个webapi的token

拿着这个token就可以开始玩耍了

## 获取自己的Chat Id[#](#获取自己的chat-id)

很多情况下若是给自己使用的bot都会需要自己的chat id
这里提供一个简单的获取办法
[@userinfobot](https://t.me/userinfobot) --- 获取chat id 的bot

发任意内容即可获得自己的chat id

## bot 能干什么呢？[#](#bot-能干什么呢)

可以用来提醒

*(image unavailable: Screenshot_20180205-225452__01.jpg)*

还有很多功能
比如teleshell，可以通过telegram远程在服务器上执行shell命令。
