---
title: Code-server 配置
author: weyung
blog_name: 首页 | weyung's Blog
blog_url: https://blog.weyung.cc/
source_url: https://blog.weyung.cc/posts/d14b1897
published_at: '2022-03-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 在 Windows 上使用 WSL ，在 WSL 上使用 VSCode ，在 VSCode 上使用 Code-server。
license: 版权归原作者所有
content_hash: sha256:1a56a71a10efb26ea93062f2a4987b056fbe05c13d04fb47f91e0be065768df3
---

> **原文标题**：Code-server 配置
> **作者 / 博客**：weyung（[首页 | weyung's Blog](https://blog.weyung.cc/)）
> **原文链接**：<https://blog.weyung.cc/posts/d14b1897>
> **发布日期**：2022-03-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Code-server 感觉不错，免去我远程桌面的麻烦。

### 安装

1. 下载 Code-server

<https://github.com/coder/code-server/releases/tag/v4.2.0>

1. 解压 `tar -xvzf code-server.tar.gz`
2. cd 进解压后的目录，`./code-server /home` `/home` 可以替换成你想要的目录(这步不要在 VSCode 的终端执行)

### 配置

找到  /.config/code-server/config.yaml ， `bind-addr` 项可以改你想要的端口，如 `127.0.0.1：8080` ， `password` 项可以改密码。 然后用 Nginx 代理出去就能在局域网上访问了。

*ref:*

<https://www.cnblogs.com/billyme/p/13769847.html> <https://blog.csdn.net/mijichui2153/article/details/18880283>

标签[Windows](/tags/windows/)[WSL](/tags/wsl/)[VSCode](/tags/vscode/)[Code-server](/tags/code-server/)

日期2022 年 3 月 30 日

分类[环境搭建](/categories/环境搭建/)

文章作者weyung

文章链接<https://blog.weyung.cc/posts/d14b1897/>

许可协议[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
