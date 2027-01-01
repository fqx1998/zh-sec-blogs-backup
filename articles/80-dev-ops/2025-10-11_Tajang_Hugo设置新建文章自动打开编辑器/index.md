---
title: Hugo设置新建文章自动打开编辑器
author: Tajang
blog_name: Hack Your Heart
blog_url: https://h4cker.zip/
source_url: https://h4cker.zip/f692b7
published_at: '2025-10-11'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Hugo
summary: 临渊羡鱼，不如退而结网
license: 版权归原作者所有
content_hash: sha256:004198e9335bef373e10580e42a19b6cc21dff3c7a3b85b1e69defd2b7f864b6
---

> **原文标题**：Hugo设置新建文章自动打开编辑器
> **作者 / 博客**：Tajang（[Hack Your Heart](https://h4cker.zip/)）
> **原文链接**：<https://h4cker.zip/f692b7>
> **发布日期**：2025-10-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Oct 11, 2025

4 min

中文

[Hugo](/tags/hugo/)

以前设置过Hexo的自动打开编辑器，改用Hugo后一直手动新建文章，手动打开Typora。很麻烦。

但是没找到Hugo的设置方式，我就在论坛里问了，[jmooring ↗](https://discourse.gohugo.io/u/jmooring/summary)
和 [irkode ↗](https://discourse.gohugo.io/u/irkode/summary)
回复了我，这两位也是非常活跃于社区的开发者。

原提问链接：[Can we configure the Markdown editor to automatically open this file when creating a new article? ↗](https://discourse.gohugo.io/t/can-we-configure-the-markdown-editor-to-automatically-open-this-file-when-creating-a-new-article/56065?u=tajangsec)

以Typora为例，你可以自由选择 VSCode、Obsidian 等等

首先你的编辑器要在环境变量里，可以通过终端直接启动。

然后在Hugo的配置文件中，设置编辑器：

```toml
newContentEditor = "Typora"
```

这个配置是根级别设置，必须在所有分层配置之前，就是在那种中括号（ [、] ）包裹的配置之前。

然后Hugo是不能随便启动用户文件的，他有[安全策略 ↗](https://gohugo.io/configuration/security/)
，需要加白编辑器：

```toml
[security.exec]
    allow = ['^(dart-)?sass(-embedded)?$', '^go$', '^git$', '^npx$', '^postcss$', '^tailwindcss$','^[Tt]ypora$']
```

在末尾补上编辑器即可，Hugo是大小写敏感的，所以我这个正则适用于 Typora 和 typora，两种写法。

前面那些是默认的，不能删掉。

作者也提供了不修改任何配置文件的方式，使用命令行参数：

```cmd
hugo new text.md --editor Typora
```

这样就可以直接启动 Typora 编辑
