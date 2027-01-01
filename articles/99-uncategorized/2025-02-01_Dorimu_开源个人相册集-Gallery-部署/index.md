---
title: 开源个人相册集 Gallery 部署
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/02/01/gallery
published_at: '2025-02-01'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 改造 picsite 开源项目，打造个人相册集。
license: 版权归原作者所有
content_hash: sha256:4d745fd1832fd9d09389fff474ffeec94abf9b4e9970f98fa2a0ffec0a42a0ec
---

> **原文标题**：开源个人相册集 Gallery 部署
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/02/01/gallery>
> **发布日期**：2025-02-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

212 字

1 分钟

开源个人相册集 Gallery 部署

2025-02-01

[教程](/archive/?category=%E6%95%99%E7%A8%8B)

/

 [开源](/archive/?tag=%E5%BC%80%E6%BA%90)

/

 [教程](/archive/?tag=%E6%95%99%E7%A8%8B)

/

 [服务器](/archive/?tag=%E6%9C%8D%E5%8A%A1%E5%99%A8)

/

 [相册](/archive/?tag=%E7%9B%B8%E5%86%8C)

/

 [相册集](/archive/?tag=%E7%9B%B8%E5%86%8C%E9%9B%86)

统计加载中...

> 心血来潮想弄一个相册集展示一下自己收藏图片。翻了一遍 github，都比较复杂没找到合适的，只能自己弄啦~

看上了 `picsite` 这个开源项目，无奈有一些功能没有，只能自己写了…（其实我对编写网页不是很熟悉）

## 改造

- 图片展示不仅限于本地
- 可以为每张照片添加标题
- 添加灯箱功能
- 优化图片展示页 lazyloading

## 效果

[我的相册集](https://pic.dorimu.cn/)

![](./images/01.webp)

## 部署

Github：[picsite](https://github.com/Dorimui/picsite)

建议直接使用 vercel 部署。

## 后话

用了好几个灯箱，结果不支持 react18，也不知道为什么（我也不是这专业的）。
还有为什么预览没 bug，编译项目就有 bug 啊…

开源个人相册集 Gallery 部署

<https://blog.dorimu.cn/2025/02/01/gallery/>

作者

Dorimu

发布于

2025-02-01

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[Matrix Synapse 去中心化加密聊天服务器部署教程（开源 no IM）](/posts/matrix-synapse/) [DNS 127.0.0.53 无法访问网络](/posts/dns-stub-resolver/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
