---
title: WordPress的argon主题文章目录无法显示的解决办法 – Snk0xHeart
author: snk0xheart
blog_name: Snk0xHeart
blog_url: https://snk0xheart.top/
source_url: https://snk0xheart.top/wordpress%E7%9A%84argon%E4%B8%BB%E9%A2%98%E6%96%87%E7%AB%A0%E7%9B%AE%E5%BD%95%E6%97%A0%E6%B3%95%E6%98%BE%E7%A4%BA
published_at: '2026-02-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- argon
- WordPress
- 个人博客
- 文章目录
summary: 解决方法 在文章编辑器中（无论是 Gutenberg 的「自定义 HTML」块，还是经典编辑器） 不要用纯 M…
license: 版权归原作者所有
content_hash: sha256:fdc167d1db9b9f7fb57bf85d60a8aa7e252bd526fc737fdad5362d5cb4e40024
---

> **原文标题**：WordPress的argon主题文章目录无法显示的解决办法 – Snk0xHeart
> **作者 / 博客**：snk0xheart（[Snk0xHeart](https://snk0xheart.top/)）
> **原文链接**：<https://snk0xheart.top/wordpress%E7%9A%84argon%E4%B8%BB%E9%A2%98%E6%96%87%E7%AB%A0%E7%9B%AE%E5%BD%95%E6%97%A0%E6%B3%95%E6%98%BE%E7%A4%BA>
> **发布日期**：2026-02-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文最后更新于 270 天前，其中的信息可能已经有所发展或是发生改变。

# 解决方法

在文章编辑器中（无论是 Gutenberg 的「自定义 HTML」块，还是经典编辑器）
**不要用纯 Markdown `# 题目`**，而是改用 **HTML 写法**

e.g.
把 “# 题目”改成

```
<h1 id="ti-mu" class="wp-block-heading">题目</h1>
```

## 注：

（1）h1=# h2=## 以此类推

（2）id看你喜欢，你也可以像我一样改成对应标题名的拼音，或者你喜欢的任何，只需要注意一个问题：**HTML 的 `id` 需在「当前页面」内唯一**，不同页面可以重复。
就是说你这篇文章的id不重复使用即可

（3）class就不用变了

# 懒人方案

只要有一个标题替换，其他标题也会跟着出来
（前提得支持markdown，没有的话自行下载一个插件启用即可）

因此，懒且不用给自己图片换url的话，想发文章时直接把原文章复制粘贴后把其中一个标题改一下即可（没试过其他主题，不知道其他主题会不会跟argon一样，只要换一个就其他都有，自己考虑一下，不放心就推荐全改了，详看下面的推荐）

# 推荐

写个python脚本，把标题全改了，然后图片在本地等需要换url的可以一并让ai写进去
然后自行测试调整一下脚本
最后就大功告成了

本地图片换URL的脚本可以移步至我另一篇文章 [个人博客图床 and 批量换URL教程——阿里云对象存储oss+CDN+Picgo-core+Python脚本](个人博客图床 and 批量换URL教程——阿里云对象存储oss+CDN+Picgo-core+Python脚本)
