---
title: GitHacker工具
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2024/10/27/GitHacker%E5%B7%A5%E5%85%B7%E5%AE%89%E8%A3%85%E4%B8%8E%E4%BD%BF%E7%94%A8
published_at: '2024-10-26'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 前言：遇到了写一下 GitHacker:下载地址WangYihang/GitHacker 下载好后再GitHacker目录下的命令行执行 python -m pip install -i https://pypi.org/simple/
  GitHacker 安装好环境后，尝试执行命令githacker或githacke...
license: 版权归原作者所有
content_hash: sha256:ca3937a7645f6a091bae76667682bdc85692fe2c4858eace3d3e1630b1e3130d
---

> **原文标题**：GitHacker工具
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2024/10/27/GitHacker%E5%B7%A5%E5%85%B7%E5%AE%89%E8%A3%85%E4%B8%8E%E4%BD%BF%E7%94%A8>
> **发布日期**：2024-10-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 前言：

遇到了写一下

#### GitHacker:

下载地址[WangYihang/GitHacker](https://github.com/WangYihang/GitHacker)

下载好后再GitHacker目录下的命令行执行

`python -m pip install -i https://pypi.org/simple/ GitHacker`

![](./images/01.webp)

安装好环境后，尝试执行命令`githacker`或`githacker -h`，看看能不能行

![](./images/02.webp)

常用命令`--url`，`--output-folder`

#### do

**Shctf [Week1] ez_gittt**

执行命令`githacker --url http://xxxx/.git --output-folder shctf`

获得文件shctf

打开文件，打开cmd，执行`git log`

![](./images/03.webp)

可以看到有`add flag` 和`remove flag`

使用命令`git diff + 版本commit`，查看信息改动，获得flag

![](./images/04.webp)

#### 结语：

确实挺不错的
