---
title: npm安装Koishi监听0.0.0.0
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/07/17/npm%E5%AE%89%E8%A3%85koishi%E7%9B%91%E5%90%AC0-0-0-0
published_at: '2025-07-17'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 解决 npm 安装的 Koishi 默认只监听 127.0.0.1 的问题。
license: 版权归原作者所有
content_hash: sha256:795214813b4b635b7a4d3c2890fff7ec471d6c3333593be17cabf53d0fab2d64
---

> **原文标题**：npm安装Koishi监听0.0.0.0
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/07/17/npm%E5%AE%89%E8%A3%85koishi%E7%9B%91%E5%90%AC0-0-0-0>
> **发布日期**：2025-07-17 ｜ **归档日期**：2027-01-01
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

npm安装Koishi监听0.0.0.0

<https://blog.dorimu.cn/2025/07/17/npm安装koishi监听0-0-0-0/>

作者

Dorimu

发布于

2025-07-17

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[Linux SSH终端显示乱码](/posts/linux-ssh-encoding/) [PVE CT 运行 Debian 12 启动速度非常慢的解决方法](/posts/pve-ct-debian-12/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
