---
title: ARM Release
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/12/arm-release
published_at: '2024-12-16'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: yafu 大数分解 https://github.com/bbuhrow/yafu/issues/12 yafu 调用了其作者自己写的 ytools.h, 这个库有很多 Linux/Windows platform 基础工具的宏实现,
  无法运行在 macOS 上, 于是暂且搁置, 需要用就 docker run 1 d...
license: 版权归原作者所有
content_hash: sha256:43e0c8cfb520bdffb00725d0f5a546249b1763d1b5629f92eabc146d01dceb63
---

> **原文标题**：ARM Release
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/12/arm-release>
> **发布日期**：2024-12-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

December 16, 2024

2 min read

# yafu

> 大数分解

<https://github.com/bbuhrow/yafu/issues/12>

yafu 调用了其作者自己写的 `ytools.h`, 这个库有很多 Linux/Windows platform 基础工具的宏实现, 无法运行在 macOS 上, 于是暂且搁置, 需要用就 `docker run`

```shell
docker run -it ssst0n3/yafu:2.10
```

其实有 ARM 的非官方实现: <https://github.com/keens312/yafu_arm>

# flatter & fplll

> 快速格

产物在组织 Github Repo Release, 不过应该是动态链接, 并不一定下载可用, 博客有 make 排错教程

<https://github.com/NormalSubgroup/mac_Artifact/releases/tag/minor>

# Cado-NFS

> 大数分解与DLP

大数分解性能不如 yafu, 但求解 DLP 秒 SageMath 几条街

make 起来比较简单, 直接按照 [官方Repo](https://gitlab.inria.fr/cado-nfs/cado-nfs) 操作即可
