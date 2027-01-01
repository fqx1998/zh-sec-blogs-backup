---
title: Linux 基本 运维
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/06/29/linux
published_at: '2025-06-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 常用 Linux 换源及 Docker 安装脚本。
license: 版权归原作者所有
content_hash: sha256:cae48bb9e5858cdc12a41730482561a062441940c43b0760170e840461e18a19
---

> **原文标题**：Linux 基本 运维
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/06/29/linux>
> **发布日期**：2025-06-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

21 字

1 分钟

Linux 基本 运维

2025-06-29

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [LINUX](/archive/?tag=LINUX)

/

 [运维](/archive/?tag=%E8%BF%90%E7%BB%B4)

/

 [Docker](/archive/?tag=Docker)

统计加载中...

## 换源

```bash
bash <(curl -sSL https://linuxmirrors.cn/main.sh)
```

一句话手动换源（Debian）：

```bash
sudo sed -i 's|^deb http://.*debian.org|deb https://mirrors.tuna.tsinghua.edu.cn|g; s|^deb http://security.debian.org|deb https://mirrors.tuna.tsinghua.edu.cn/debian-security|g' /etc/apt/sources.list && sudo apt update
```

## Docker安装

```bash
bash <(curl -sSL https://linuxmirrors.cn/docker.sh)
```

Linux 基本 运维

<https://blog.dorimu.cn/2025/06/29/linux/>

作者

Dorimu

发布于

2025-06-29

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[PVE CT 运行 Debian 12 启动速度非常慢的解决方法](/posts/pve-ct-debian-12/) [解决wsl安装缓慢的问题](/posts/wsl-install/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
