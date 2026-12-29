---
title: shell上一些有趣的命令
author: LoRexxar
blog_name: LoRexxar's Blog
blog_url: https://lorexxar.cn/
source_url: https://lorexxar.cn/2016/07/18/cmd-shell
published_at: '2016-07-18'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- LoRexxar
- hexo-blog
- windows
- cmd
- shell
- linux
summary: 有时候能碰到一些有趣的命令，那就记录下来，以后会更新在这里
license: 版权归原作者所有
content_hash: sha256:61f0a74184e1d04d4cc8dccb00384a2de2cebf9ca1fb2f8bb286ef463bbdbde0
---

> **原文标题**：shell上一些有趣的命令
> **作者 / 博客**：LoRexxar（[LoRexxar's Blog](https://lorexxar.cn/)）
> **原文链接**：<https://lorexxar.cn/2016/07/18/cmd-shell>
> **发布日期**：2016-07-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

有时候能碰到一些有趣的命令，那就记录下来，以后会更新在这里

# windows

## cmd

### 看已连接过的wifi密码

windows下cmd只要是root权限跑起来都可以执行

```mel
for /f "skip=9 tokens=1,2 delims=:" %i in ('netsh wlan show profiles') do  @echo %j | findstr -i -v echo | netsh wlan show profiles %j key=clear
```

# linux

### fork bomb

```clojure
(){:|:&};:
```
