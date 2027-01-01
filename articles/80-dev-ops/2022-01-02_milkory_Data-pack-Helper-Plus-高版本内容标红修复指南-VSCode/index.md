---
title: Data-pack Helper Plus 高版本内容标红修复指南（VSCode）
author: milkory
blog_name: gh-blog.milkory.com
blog_url: https://gh-blog.milkory.com/
source_url: https://gh-blog.milkory.com/posts/adfbda5479ee
published_at: '2022-01-02'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Hexo Theme Keep
summary: 梦幻兔之宇宙
license: 版权归原作者所有
content_hash: sha256:412be15a215684140e6c89c2d4d3a430fdd77204a60c60177d788a5d8d1ddc43
---

> **原文标题**：Data-pack Helper Plus 高版本内容标红修复指南（VSCode）
> **作者 / 博客**：milkory（[gh-blog.milkory.com](https://gh-blog.milkory.com/)）
> **原文链接**：<https://gh-blog.milkory.com/posts/adfbda5479ee>
> **发布日期**：2022-01-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 问题

很多 *Minecraft: Java Edition* 的数据包开发者会使用 VSCode 上的 **Data-pack Helper Plus**（下简称 **DHP**）拓展来辅助开发。然而，有的时候它会对一些高版本的内容标红。通常情况下，这是由于伟大的防火长城致使网络不畅，导致部分必要文件无法被下载而造成的。

![image](./images/01.webp)

1.18 新增音乐唱片被标红

# 解决方案

## 使用 jsDelivr

由于 DHP 是从 Github 上下载这些文件的，所以我们可以将下载链接改为 jsDelivr 进行 CDN 加速下载。

首先，用 VSCode 打开 DHP 拓展中的 `server.js` 文件，其路径如下。

（注意：请将以下路径其中的 `<VERSION>` 替换为 DHP 版本）

- Windows：`%USERPROFILE%\.vscode\extensions\spgoding.datapack-language-server-<VERSION>\dist\server.js`
- Linux / macOS：`~/.vscode/extensions/spgoding.datapack-language-server-<VERSION>/dist/server.js`

通过快捷键 `Ctrl+F` 打开搜索界面，点击界面左侧小图标切换为替换模式。

在第一个框（搜索框）内填入以下内容。

```
`https://raw.githubusercontent.com/(\$\{.\})/(\$\{.\})/(\$\{.\})`
```

在第二个框（替换框）内填入以下内容。

```
`https://cdn.jsdelivr.net/gh/$1/$2@$3`
```

点击第一个框内的第三个图标打开正则表达式模式，再点击第二行的最后一个按钮进行替换，过程如图所示。

![image](./images/02.webp)

完整过程

保存此文件，重新启动 VSCode，保证设备处于联网状态。

至此，DHP 应该不会错误标红了。
