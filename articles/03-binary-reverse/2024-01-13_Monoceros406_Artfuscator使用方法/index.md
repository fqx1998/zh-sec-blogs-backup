---
title: Artfuscator使用方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/13/Artfuscator%E4%BD%BF%E7%94%A8%E6%96%B9%E6%B3%95
published_at: '2024-01-13'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: 'Artfuscator使用方法安装123456git clone https://github.com/JuliaPoo/Artfuscatorcd Artfuscatorgit submodule update --recursive
  --init --remotecd elvmmake art #事实证明报错也问题...'
license: 版权归原作者所有
content_hash: sha256:14cf8a441fe8fc72ab082b4b2c9789a70e0c383be3dea40edfcec175184b705d
---

> **原文标题**：Artfuscator使用方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/13/Artfuscator%E4%BD%BF%E7%94%A8%E6%96%B9%E6%B3%95>
> **发布日期**：2024-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 安装

```bash
git clone https://github.com/JuliaPoo/Artfuscator
cd Artfuscator
git submodule update --recursive --init --remote
cd elvm
make art #事实证明报错也问题不大
cd ..
```

## 使用

在Artfuscator的目录下放置C语言文件，例如hewwo.c。再执行：

```bash
make hewwo IMG=etc/niko-grey.png
```

其中，选择的图片为当下目录的etc/niko-grey.png。图片要求单通道灰度图片。

生成的文件在dist文件夹下，名称为hewwo.art的可执行文件。
