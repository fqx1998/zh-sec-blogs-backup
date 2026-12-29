---
title: Recon-ng初探
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/01/13/Recon-ng%E5%88%9D%E6%8E%A2
published_at: '2024-01-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 渗透测试
summary: Recon-ng初探模块安装Kali自带Recon-ng，但模块一个没装，得科学上网，然后recon-ng的shell中执行： 1marketplace install all 示例选择模块： 1modules load recon/domains-hosts/hackertarget
  查看模块信息： 1info 设置...
license: 版权归原作者所有
content_hash: sha256:fe2a3fc3811a4eaa6e0fc516e7778b98214a807e350d8af103ba703625467e84
---

> **原文标题**：Recon-ng初探
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/01/13/Recon-ng%E5%88%9D%E6%8E%A2>
> **发布日期**：2024-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 模块安装

Kali自带Recon-ng，但模块一个没装，得科学上网，然后recon-ng的shell中执行：

```bash
marketplace install all
```

## 示例

选择模块：

```bash
modules load recon/domains-hosts/hackertarget
```

查看模块信息：

```bash
info
```

设置目标：

```bash
options set SOURCE blog.bbskali.cn
```

运行模块：

```bash
show hosts
```

## 实战

枚举百度网站子域名，并导出为csv。

```
help
show modules
use recon/domains-hosts/baidu_site
show options
set SOURCE baidu.com
run
use reporting/csv
run
```
