---
title: 博客Hexo的toc链接问题修复记录
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/hexo-toc-href
published_at: '2023-09-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 修复了一级标题的url显示#null导致toc无法跳转的问题.
license: 版权归原作者所有
content_hash: sha256:1d74ad9416e06ea33f019da4085b58262751f82a0e6e58df011f3f04fa7c9ecb
---

> **原文标题**：博客Hexo的toc链接问题修复记录
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/hexo-toc-href>
> **发布日期**：2023-09-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本来Hexo在url中通过#标记可以跳转到对应的章节，但之前我的标记是`#null`，导致无法跳转，如

![](./images/01.webp)

今天参考了[这篇文章](https://blog.cxplay.org/works/hexo-renderer-markdown-it_and_plugins_config/)，删除了`hexo-renderer-marked`

```
npm un hexo-renderer-marked --save
```

安装了`hexo-renderer-markdown-it`

```
npm i hexo-renderer-markdown-it --save
```

然后在Hexo的`_config.yml`配置文件（不是主题的）中加入他的推荐配置后完美修复。

最后记得

```
hexo clean & hexo g & hexo d
```

后来发现我在装`Katex`的时候已经装过`hexo-renderer-markdown-it`了，盲猜应该是配置里没加`render`的原因

参考：

- https://qmike.top/posts/7e01226e
- https://blog.cxplay.org/works/hexo-renderer-markdown-it_and_plugins_config/#%E5%AE%89%E8%A3%85
- https://github.com/CHENXCHEN/hexo-renderer-markdown-it-plus/issues/4
