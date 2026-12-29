---
title: Git 打包命令
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/59d81549
published_at: '2019-12-31'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Git
- Shell
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文整理了多种 Git 打包命令，包括打包最后一次提交文件、指定提交文件、两个版本 / 分支间差异文件，以及打包 Master、Head、Tag 等，在 Windows 下 powershell 测试通过。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:1cfb30fbc0593e4644846d39191a02afce296368ee2a5f048eba3a4c5d3b9b6d
---

> **原文标题**：Git 打包命令
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/59d81549>
> **发布日期**：2019-12-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Windows 下 powershell 测试通过

```sh
git archive --format=zip --output=files.zip HEAD $(git diff-tree -r --no-commit-id --name-only --diff-filter=ACMRT HEAD)
```

```sh
git archive --format=zip --output=files.zip HEAD $(git diff-tree -r --no-commit-id --name-only --diff-filter=ACMRT xxxxxx)
```

```sh
git archive --format=zip --output=files.zip HEAD $(git diff-tree -r xxxxxx1 --name-only --diff-filter=ACMRT xxxxxx2)
```

```sh
git archive --format=zip --output=files.zip HEAD $(git diff-tree -r xxxxxx --name-only --diff-filter=ACMRT HEAD)
```

```sh
git archive --format=zip --output master.zip master
```

```sh
git archive --format=zip --output head.zip HEAD
```

```sh
git archive --format=zip --output v1.0.0.zip v1.0.0
```

```sh
git archive --format=zip -o update.zip HEAD $(git diff --name-only HEAD^)
```

```sh
git archive --format=zip -o update.zip HEAD $(git diff --name-only master 1.0.0)
```

```sh
git archive --format=zip -o update.zip HEAD $(git diff --name-only HEAD~2)
```
