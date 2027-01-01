---
title: DNS 127.0.0.53 无法访问网络
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2024/06/14/dns
published_at: '2024-06-14'
archived_at: '2027-01-02'
category: 13-network-system
tags: []
summary: 解决 systemd-resolved 导致的 DNS 无法解析问题，并切换到 unbound。
license: 版权归原作者所有
content_hash: sha256:c6c877f650619b6ec1d9c69821ec5a71759a9894a78889ca3b668c0040ce5bb6
---

> **原文标题**：DNS 127.0.0.53 无法访问网络
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2024/06/14/dns>
> **发布日期**：2024-06-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

155 字

1 分钟

DNS 127.0.0.53 无法访问网络

2024-06-14

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [DNS](/archive/?tag=DNS)

/

 [教程](/archive/?tag=%E6%95%99%E7%A8%8B)

/

 [服务器](/archive/?tag=%E6%9C%8D%E5%8A%A1%E5%99%A8)

/

 [Unbound](/archive/?tag=Unbound)

统计加载中...

## 问题描述

最近更新软件包，发现 apt 无法更新，排查下来发现是 DNS 的问题，在 `/etc/resolv.conf` 中 DNS 变为 `nameserver 127.0.0.53`。

当时直接改为阿里云 DNS `223.5.5.5` 发现一会儿就被覆盖了。

> `127.0.0.53` is the systemd-resolved stub resolver.

大抵是 `systemd-resolved` 的 DNS 服务出问题了，也懒得排查问题，决定换掉 `resolved` 使用 `unbound`。

## 安装配置 unbound

```bash
sudo apt install unboundsudo vim /etc/NetworkManager/NetworkManager.conf
```

在 `NetworkManager.conf` 添加：

```ini
[main]dns=unbound
```

然后 `reboot` 即可。

注意：因为无法解析 DNS 可能无法使用 apt，你可能需要根据 apt 错误提示手动下载 deb 包并使用 `dpkg -i [···].deb` 安装。

DNS 127.0.0.53 无法访问网络

<https://blog.dorimu.cn/2024/06/14/dns/>

作者

Dorimu

发布于

2024-06-14

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[开源个人相册集 Gallery 部署](/posts/gallery/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
