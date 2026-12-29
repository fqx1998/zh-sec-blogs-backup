---
title: Debian 12 bookworm升级13 trixie
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/debian-version-upgrade-13
published_at: '2025-09-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 技术
summary: emm第一次见到这么简单的跨版本升级 先把所有软件包升级到当前最新版 然后把apt源里的bookworm换成trixie 再升级一次 自动删除不需要的 最后reboot重启就好
license: 版权归原作者所有
content_hash: sha256:5c5ab129f2bd9979c67dea5b936589551e2274ce2a4ece607b5c43333412355b
---

> **原文标题**：Debian 12 bookworm升级13 trixie
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/debian-version-upgrade-13>
> **发布日期**：2025-09-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

emm第一次见到这么简单的跨版本升级

先把所有软件包升级到当前最新版

```bash
apt update
apt upgrade -y
apt full-upgrade -y
apt autoclean
apt autoremove -y
```

然后把apt源里的bookworm换成trixie

```bash
sed -i 's/bookworm/trixie/g' /etc/apt/sources.list
sed -i 's/bookworm/trixie/g' /etc/apt/sources.list.d/*.list
sed -i 's/bookworm/trixie/g' /etc/apt/sources.list.d/*.sources
```

再升级一次

```bash
apt update
apt upgrade -y
apt full-upgrade -y
```

自动删除不需要的

```bash
apt autoclean
apt autoremove -y
```

最后`reboot`重启就好

```bash
root@debian ~ $ cat /etc/debian_version
13.0
root@debian ~ $ lsb_release -a
No LSB modules are available.
Distributor ID:	Debian
Description:	Debian GNU/Linux 13 (trixie)
Release:	13
Codename:	trixie
root@debian ~ $ uname -a
Linux upload 6.12.38+deb13-cloud-amd64 #1 SMP PREEMPT_DYNAMIC Debian 6.12.38-1 (2025-07-16) x86_64 GNU/Linux
```
