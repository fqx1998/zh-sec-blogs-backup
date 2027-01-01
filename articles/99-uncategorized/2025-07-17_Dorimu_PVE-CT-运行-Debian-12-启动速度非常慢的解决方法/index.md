---
title: PVE CT 运行 Debian 12 启动速度非常慢的解决方法
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/07/17/pve-ct-debian-12
published_at: '2025-07-17'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 解决 Proxmox VE 容器 (LXC) 运行 Debian 12 时启动缓慢的问题。
license: 版权归原作者所有
content_hash: sha256:1e9dac8b03035f672bc9e1e6fcf92be3357764acf2deba17c742bfd9d2f4aea9
---

> **原文标题**：PVE CT 运行 Debian 12 启动速度非常慢的解决方法
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/07/17/pve-ct-debian-12>
> **发布日期**：2025-07-17 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

50 字

1 分钟

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

2025-07-17

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [PVE](/archive/?tag=PVE)

/

 [LXC](/archive/?tag=LXC)

/

 [Debian](/archive/?tag=Debian)

/

 [IPv6](/archive/?tag=IPv6)

统计加载中...

## 解决方法

在容器的网络配置里面，将 `IPv6` 的模式设置成 `SLAAC`，然后重启容器即可。

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

<https://blog.dorimu.cn/2025/07/17/pve-ct-debian-12/>

作者

Dorimu

发布于

2025-07-17

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[npm安装Koishi监听0.0.0.0](/posts/npm-koishi-listen/) [Linux 基本 运维](/posts/linux-ops/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
