---
title: 优化一些 msys2 上 git-sdk 冗余的东西
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2025/03/11/gitsdkOptimization
published_at: '2025-03-11'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- Windows
- non-ctf
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:19df4deecf4519f019fb0c457117548e0253b066a9c7294dea26e76dff9969be
---

> **原文标题**：优化一些 msys2 上 git-sdk 冗余的东西
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2025/03/11/gitsdkOptimization>
> **发布日期**：2025-03-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如果下载git for Windows sdk，那么每次启动shell都会尝试在桌面上创建快捷方式。
我的桌面上一般什么都没有，因此我把创建快捷方式的程序`create-shortcut.exe`删了。
然而，这又导致每次启动时都会显示错误，未找到这个exe。并且由于我使用zsh，
还会显示一个zsh不应该加载bash的git补全的错误。于是我把所有相关的profile全删了，
终于清净了。

直到我执行`pacman -Syu`后，这些错误突然又回来了：

```iseeu
ERROR: this script is obsolete, please see git-completion.zsh
sdk:484: command not found: create-shortcut.exe
sdk:484: command not found: create-shortcut.exe
Welcome to the Git for Windows SDK!

The common tasks are automated via the `sdk` function;
See `sdk help` for details.
```

经过查找，这些profile都来自`*git-extra`包中，我担心直接把包删了会出bug，
又为了快速清除这些错误信息，并且保持shell整洁（反正我也用不到`sdk`命令），
我写了一个函数来删除产生错误的profile：

```iseeu
rm-git-sdk () {
    rm /etc/profile.d/git-prompt.sh /etc/profile.d/git-sdk.sh
}
```
