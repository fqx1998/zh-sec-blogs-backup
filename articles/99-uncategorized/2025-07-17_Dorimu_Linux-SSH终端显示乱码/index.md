---
title: Linux SSH终端显示乱码
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/07/17/linux-ssh%E7%BB%88%E7%AB%AF%E6%98%BE%E7%A4%BA%E4%B9%B1%E7%A0%81
published_at: '2025-07-17'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 解决 Linux SSH 终端由于 locale 设置不当导致的中文乱码问题。
license: 版权归原作者所有
content_hash: sha256:e9b1dfcb8c9a39c2b475489f572e7ef6a156845bc9e6064a3185e115b7a96a6f
---

> **原文标题**：Linux SSH终端显示乱码
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/07/17/linux-ssh%E7%BB%88%E7%AB%AF%E6%98%BE%E7%A4%BA%E4%B9%B1%E7%A0%81>
> **发布日期**：2025-07-17 ｜ **归档日期**：2027-01-01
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

Linux SSH终端显示乱码

<https://blog.dorimu.cn/2025/07/17/linux-ssh终端显示乱码/>

作者

Dorimu

发布于

2025-07-17

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[PVE8更换国内源](/posts/pve-yuan/) [npm安装Koishi监听0.0.0.0](/posts/npm-koishi-listen/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
