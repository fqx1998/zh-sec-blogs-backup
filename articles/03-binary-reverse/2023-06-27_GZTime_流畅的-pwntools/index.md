---
title: 流畅的 pwntools
author: GZTime
blog_name: GZTime's Blog
blog_url: https://blog.gzti.me/
source_url: https://blog.gzti.me/posts/2023/1f0e6c20
published_at: '2023-06-27'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- 教程
summary: 如何让你的 pwntools 使用体验更加流畅（手动狗头）—— 其实是记录一些我自己的配置。
license: 版权归原作者所有
content_hash: sha256:efb3014bb11f35a98d0c3ce2641eeaea4bbc1638ca98e891a537200fbd176830
---

> **原文标题**：流畅的 pwntools
> **作者 / 博客**：GZTime（[GZTime's Blog](https://blog.gzti.me/)）
> **原文链接**：<https://blog.gzti.me/posts/2023/1f0e6c20>
> **发布日期**：2023-06-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这只是一个记录我自己的配置的笔记，不是教程。
其中提到的配置文件仅仅为了服务我自己的体验，如有需求请自行修改。

思考，如何才能在 ssh 中流畅地使用 pwntools 及相关脚本、还能方便挂载 `gdb` 调试呢？

首先，要有 `tmux`……（`.tmux.conf`）

```conf
setw -g mouse on
setw -g xterm-keys on
set -s escape-time 10     # faster command sequences
set -sg repeat-time 600   # increase repeat timeout
set -s focus-events on

setw -q -g utf8 on
set -g history-limit 5000
```

然后，要有 `pwndbg` 或者 `gef`，同时简单配置下 `pwntools`……（`.pwn.conf`）

```conf
[context]
terminal=["tmux", "splitw", "-h"]
```

最后在 `~/.*shrc` 中加入

```bash
alias pwn='tmux new -- python'
```

这样就可以在 ssh 中愉快地使用 pwntools 了。使用 `pwn <script.py>` 即可……

个人觉得这样配置好了很舒服，如果有什么更好的建议欢迎评论……
