---
title: Linux 基本 运维
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/posts/linux-ops
published_at: '2025-06-29'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 常用 Linux 换源及 Docker 安装脚本。
license: 版权归原作者所有
content_hash: sha256:2798fb1ad5210dc994686e2c6a608c2bb52b5024d41c3578857f2b4c5f77bcf2
---

> **原文标题**：Linux 基本 运维
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/posts/linux-ops>
> **发布日期**：2025-06-29 ｜ **归档日期**：2027-01-02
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

分享

如果这篇文章对你有帮助，欢迎分享给更多人！

分享

Linux 基本 运维

<https://blog.dorimu.cn/posts/linux-ops/>

作者

Dorimu

发布于

2025-06-29

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[PVE CT 运行 Debian 12 启动速度非常慢的解决方法](/posts/pve-ct-debian-12/) [解决wsl安装缓慢的问题](/posts/wsl-install/)

相关文章   智能推荐

[1

部署k8s

运维  在内网环境下部署 Kubernetes (k8s) 的详细步骤。](/posts/install-k8s/) [2

迁移blog

建站  迁移到新的blog啦。](/posts/new-blog/) [3

Linux SSH终端显示乱码

运维  解决 Linux SSH 终端由于 locale 设置不当导致的中文乱码问题。](/posts/linux-ssh-encoding/) [4

PVE8更换国内源

运维  Proxmox VE 8 (PVE8) 更换国内镜像源及删除订阅弹窗。](/posts/pve-yuan/) [5

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

运维  解决 Proxmox VE 容器 (LXC) 运行 Debian 12 时启动缓慢的问题。](/posts/pve-ct-debian-12/)

随机文章   随机推荐

[1

迁移blog

建站  2026-02-16](/posts/new-blog/) [2

愉快地捞人之旅

日记  2025-03-30](/posts/laoren/) [3

自建Umami访问统计服务并通过分享链接进行博客公开统计

建站  2026-02-16](/posts/umami-share-stats/) [4

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

运维  2025-07-17](/posts/pve-ct-debian-12/) [5

对编程语言的一些思考

杂谈  2026-03-04](/posts/codethought/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
