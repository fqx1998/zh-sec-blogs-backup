---
title: 在macOS上清理启动项
author: Swizzer
blog_name: Swizzer's Sound
blog_url: https://blog.swizzer.cc/
source_url: https://blog.swizzer.cc/blog/%E5%9C%A8macos%E4%B8%8A%E6%B8%85%E7%90%86%E5%90%AF%E5%8A%A8%E9%A1%B9
published_at: '2026-01-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 好记性不如烂笔头
license: 版权归原作者所有
content_hash: sha256:70b5f377f01316030ea13d9348f7a0cab2629f1ba0019cc07f631185b9cec728
---

> **原文标题**：在macOS上清理启动项
> **作者 / 博客**：Swizzer（[Swizzer's Sound](https://blog.swizzer.cc/)）
> **原文链接**：<https://blog.swizzer.cc/blog/%E5%9C%A8macos%E4%B8%8A%E6%B8%85%E7%90%86%E5%90%AF%E5%8A%A8%E9%A1%B9>
> **发布日期**：2026-01-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Jan 14, 2026

2 min read

[技术](/tags/技术)  /

[macos](/tags/macos)  /

[启动项](/tags/启动项)

> "好记性不如烂笔头"

我常常为macOS上卸载软件后的启动项残留而失望。虽然macOS设置里显示的登录项基本上在`/Library/LaunchAgents`、`/Library/LaunchDaemons`、`~/Library/LaunchAgents`、`/Library/StartupItems`这几个目录下都能找到（尽管除此之外你可能还需要去`/Library/PrivilegedHelperTools`清理掉一些软件残留的自动加载的helper），但现代macOS上你还可以用[SMAppService ↗](https://developer.apple.com/documentation/servicemanagement/smappservice)注册`LoginItems`，`LaunchAgents`和`LaunchDaemons`，至于注册的启动项的位置在哪那可就全凭开发者的习惯了😄

幸好macOS提供一个命令`sfltool dumpbtm`可以[查看后台任务数据库 ↗](https://support.apple.com/zh-cn/guide/deployment/depdca572563/web)，执行这个命令后就能找到你想删除的启动项和具体的文件位置。

就酱。

Want something more?

你怎么知道我花了一个晚上搓了个删除启动项的小工具？ 虽然效果很一坨

 [Swizzzer / login-items-manager

Waiting for api.github.com...

???

???

???

?????](https://github.com/Swizzzer/login-items-manager)
