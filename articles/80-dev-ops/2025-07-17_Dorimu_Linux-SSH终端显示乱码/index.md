---
title: Linux SSH终端显示乱码
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/posts/linux-ssh-encoding
published_at: '2025-07-17'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 解决 Linux SSH 终端由于 locale 设置不当导致的中文乱码问题。
license: 版权归原作者所有
content_hash: sha256:e37e5db13839df1c884a8ba5e33b9789efbc5ec8e4a5db696be79207d92265f5
---

> **原文标题**：Linux SSH终端显示乱码
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/posts/linux-ssh-encoding>
> **发布日期**：2025-07-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

112 字

1 分钟

Linux SSH终端显示乱码

2025-07-17

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [Linux](/archive/?tag=Linux)

/

 [SSH](/archive/?tag=SSH)

/

 [乱码](/archive/?tag=%E4%B9%B1%E7%A0%81)

/

 [Locale](/archive/?tag=Locale)

统计加载中...

## 问题描述

- `locale` 发现 `LANG=C`
- 当 `locale` 设置为 `C` 时，系统不会使用 `UTF-8` 编码，可能导致 GUI 或终端显示异常（如出现 `~A` 等乱码字符）。

## 解决方法

设置正确的 `locale`。运行以下命令生成并启用 `UTF-8` 编码的 `locale`：

```bash
sudo apt update && sudo apt install locales # 确保 locales 已安装sudo dpkg-reconfigure locales
```

在菜单中选择：`en_US.UTF-8`（英文 UTF-8） 或 `zh_CN.UTF-8`（中文 UTF-8）。

然后设置环境变量：

```bash
echo 'export LANG=en_US.UTF-8' >> ~/.bashrcecho 'export LC_ALL=en_US.UTF-8' >> ~/.bashrcsource ~/.bashrc
```

之后重启即可。

分享

如果这篇文章对你有帮助，欢迎分享给更多人！

分享

Linux SSH终端显示乱码

<https://blog.dorimu.cn/posts/linux-ssh-encoding/>

作者

Dorimu

发布于

2025-07-17

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[PVE8更换国内源](/posts/pve-yuan/) [npm安装Koishi监听0.0.0.0](/posts/npm-koishi-listen/)

相关文章   智能推荐

[1

PVE8更换国内源

运维  Proxmox VE 8 (PVE8) 更换国内镜像源及删除订阅弹窗。](/posts/pve-yuan/) [2

解决wsl安装缓慢的问题

教程  在国内环境下加速 WSL 的安装过程。](/posts/wsl-install/) [3

Linux 基本 运维

运维  常用 Linux 换源及 Docker 安装脚本。](/posts/linux-ops/) [4

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

运维  解决 Proxmox VE 容器 (LXC) 运行 Debian 12 时启动缓慢的问题。](/posts/pve-ct-debian-12/) [5

DNS 127.0.0.53 无法访问网络

运维  解决 systemd-resolved 导致的 DNS 无法解析问题，并切换到 unbound。](/posts/dns-stub-resolver/)

随机文章   随机推荐

[1

开源个人相册集 Gallery 部署

教程  2025-02-01](/posts/gallery/) [2

Debian 服务器 DNS 解析故障排查实录

运维  2025-05-12](/posts/debian-dns-error/) [3

PVE CT 运行 Debian 12 启动速度非常慢的解决方法

运维  2025-07-17](/posts/pve-ct-debian-12/) [4

自建Umami访问统计服务并通过分享链接进行博客公开统计

建站  2026-02-16](/posts/umami-share-stats/) [5

Linux 基本 运维

运维  2025-06-29](/posts/linux-ops/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
