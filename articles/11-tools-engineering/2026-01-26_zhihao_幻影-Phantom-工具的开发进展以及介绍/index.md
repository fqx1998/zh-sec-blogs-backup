---
title: 幻影（Phantom）工具的开发进展以及介绍
author: zhihao
blog_name: Phantom blog
blog_url: https://zhihao.org.cn/
source_url: https://zhihao.org.cn/?p=244
published_at: '2026-01-26'
archived_at: '2027-01-01'
category: 11-tools-engineering
tags:
- 开发日志
summary: Phantom是由我与好友yihuo一起开发的一款面向 SRC 场景的浏览器扩展，当然也有其他不少朋友参与了帮…
license: 版权归原作者所有
content_hash: sha256:505851545c55e9a3e3ca0c000c5fe32e1815dce4f5e3a10fc549f151bc0398b9
---

> **原文标题**：幻影（Phantom）工具的开发进展以及介绍
> **作者 / 博客**：zhihao（[Phantom blog](https://zhihao.org.cn/)）
> **原文链接**：<https://zhihao.org.cn/?p=244>
> **发布日期**：2026-01-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Phantom](https://github.com/Team-intN18-SoybeanSeclab/Phantom/)是由我与好友[yihuo](https://github.com/yiyihuohuo)一起开发的一款面向 SRC 场景的浏览器扩展，当然也有其他不少朋友参与了帮助，经过一代又一代更新，目前已经相对成熟了。这款工具用于自动收集页面及相关资源中的敏感信息与可疑线索，支持基础扫描、深度递归扫描、批量 API 测试 信息分类展示 及结果导出与自定义正则配置。以及js脚本hook注入，vue路由测试等等功能。

基础的被动扫描

![](./images/01.webp)

深度扫描配置

![](./images/02.webp)

演示

![](./images/03.webp)

api测试

![](./images/04.webp)

演示

![](./images/05.webp)

预览响应

![](./images/06.webp)

hook脚本

内置了大量的js hook脚本

![](./images/07.webp)

![](./images/08.webp)

这是我的第一个开源工具，目前在github获得了接近600的star，对我而言，我对于这款工具还是比较满意的，大家可以去下载体验一下，如果觉得好用可以帮我点点star

如果遇到bug或者有其他问题与，大家可以提Issues，我们会尽快处理

![](./images/09.webp)
