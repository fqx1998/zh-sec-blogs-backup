---
title: 3 月, 2025
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2025/03
published_at: '2025-03-26'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- 工具
summary: 月度归档： 2025 年 3 月 - 正汰的学习笔记
license: 版权归原作者所有
content_hash: sha256:fa2e0e078984c117cc3800b03a3cbe0e0d7967ed643ee08dae1b18051cbc01e1
---

> **原文标题**：3 月, 2025
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2025/03>
> **发布日期**：2025-03-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在制作Cloud Init云镜像之前，我们需要下载一份打包好的空的云镜像，镜像一般选用bios+cloudinit+qcow2标签的 Ubuntu：http://cloud-images.ubuntu.com/releasesDebian：https://cloud.debian.org/images/cloud/CentOS：https://cloud.centos.org/centos/Alpine：https://dl-cdn.alpinelinux.org/alpine/v<版本号>/releases/<架构>/ 一、导入云镜像 首先我们需要导入我们的云镜像，以PVE为例 $ qm importdisk 101…
