---
title: WebPocket渗透测试辅助框架
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/hacker/262.html
published_at: '2019-03-04'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- hexo
- hexo-theme
- hexo-blog
- WebPocket
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:b87c1d8de07adbca68611c19300569eedeba39ab1e9c2c9637a29ab394ea79ab
---

> **原文标题**：WebPocket渗透测试辅助框架
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/hacker/262.html>
> **发布日期**：2019-03-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**WebPocket** 是一个轻量级渗透测试辅助框架，使用Python3.7构建，整体思路借鉴自 [Metasploit](https://www.metasploit.com/) 。

包含 `use`, `search`, `list`, `show`, `exploit` 等命令，可通过`help`命令查看全部命令。

本框架仅为沉淀安全研究成果，方便甲方公司及安全人员自测漏洞使用，请勿用于非授权的渗透测试，请使用者遵守《中华人民共和国网络安全法》，本人及公司不负任何连带法律责任

[![asciicast](./images/01.svg)](https://asciinema.org/a/Oe4dZp79yllpda95vPNit9ft5)

项目地址：<https://github.com/TuuuNya/WebPocket>
中文文档：<https://webpocket.readthedocs.io/zh_CN/latest/>

# 关于本项目

该项目目前还处于测试阶段，开发思路或框架将来可能会有大的变动。

开发思路均是我个人想法，是否稳定有待实践来验证。

欢迎大家对整体框架提出建议，非常感谢！

也欢迎大家可以在日常分析完漏洞后随手写一份模块给我们，感激不尽！

# 联系我

- ID：Tuuu Nya
- Email：[song@secbox.cn](mailto:song@secbox.cn)
