---
title: npm安装Koishi监听0.0.0.0
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/posts/npm-koishi-listen
published_at: '2025-07-17'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 解决 npm 安装的 Koishi 默认只监听 127.0.0.1 的问题。
license: 版权归原作者所有
content_hash: sha256:f0a22599324e4e34261c56944c5cb30183b4c1358b7dcdce8771981461d8ccd5
---

> **原文标题**：npm安装Koishi监听0.0.0.0
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/posts/npm-koishi-listen>
> **发布日期**：2025-07-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

14 字

1 分钟

npm安装Koishi监听0.0.0.0

2025-07-17

[教程](/archive/?category=%E6%95%99%E7%A8%8B)

/

 [Koishi](/archive/?tag=Koishi)

/

 [Node.js](/archive/?tag=Node.js)

/

 [npm](/archive/?tag=npm)

统计加载中...

## 解决办法

更改 `koishi.yml`：

```yaml
plugins:  group:server:    server:heulh5:      host: 0.0.0.0 # 添加这行      port: 5140      maxPort: 5149
```

分享

如果这篇文章对你有帮助，欢迎分享给更多人！

分享

npm安装Koishi监听0.0.0.0

<https://blog.dorimu.cn/posts/npm-koishi-listen/>

作者

Dorimu

发布于

2025-07-17

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[Linux SSH终端显示乱码](/posts/linux-ssh-encoding/) [PVE CT 运行 Debian 12 启动速度非常慢的解决方法](/posts/pve-ct-debian-12/)

相关文章   智能推荐

[1

解决wsl安装缓慢的问题

教程  在国内环境下加速 WSL 的安装过程。](/posts/wsl-install/) [2

实战还原 V8 bytenode 保护 JS（V8 字节码分析记录）

教程  记录一次 bytenode .jsc 逆向实战，涵盖 V8 9.4 字节码定位、工具踩坑、源码 patch 与 d8 反编译流程。](/posts/jsc-decompilation/) [3

Matrix Synapse 去中心化加密聊天服务器部署教程（开源 no IM）

教程  详细记录如何使用 Docker 部署 Matrix Synapse 服务器并实现 Federation 联邦。](/posts/matrix-synapse/) [4

开源个人相册集 Gallery 部署

教程  改造 picsite 开源项目，打造个人相册集。](/posts/gallery/) [5

面向 CTF / 流量分析 / 信息收集的网络基础总览

Ctf  Ctf组会-网络基础，一篇总览基本的网络知识](/posts/ctf-week/)

随机文章   随机推荐

[1

实战还原 V8 bytenode 保护 JS（V8 字节码分析记录）

教程  2026-03-03](/posts/jsc-decompilation/) [2

愉快地捞人之旅

日记  2025-03-30](/posts/laoren/) [3

部署k8s

运维  2025-07-26](/posts/install-k8s/) [4

Matrix Synapse 去中心化加密聊天服务器部署教程（开源 no IM）

教程  2025-02-02](/posts/matrix-synapse/) [5

迁移blog

建站  2026-02-16](/posts/new-blog/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
