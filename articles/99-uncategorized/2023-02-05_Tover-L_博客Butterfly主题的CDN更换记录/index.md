---
title: 博客Butterfly主题的CDN更换记录
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/butterfly-cdn-changed
published_at: '2023-02-05'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 由于某些不可抗力因素jsdelivr可能无法在国内访问，所以更换了CDN.
license: 版权归原作者所有
content_hash: sha256:05fa9cb11b50a13afb5be60cfe79f957b995b8fd36f59d69337481a9544d513a
---

> **原文标题**：博客Butterfly主题的CDN更换记录
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/butterfly-cdn-changed>
> **发布日期**：2023-02-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[由于某些不可抗力因素jsdelivr可能无法在国内访问](https://www.mxzi.cc/46.html)，所以更换了CDN。

合理怀疑以前不带代理无法访问博客的情况是CDN造成的，如果以后还有访问不了的情况可以在这个帖子下方留言或者[github](https://github.com/ToverPomelo/ToverPomelo/issues)中留issue。

PS：我域名续了10年，所以肯定不是域名过期问题。

# Log

修改`themes/butterfly/_config.ymal`的内容：

1. 把`https://cdn.jsdelivr.net/npm/`全部替换为`https://npm.elemecdn.com/`（参考了[这里](https://android99.com/2022/05/17/butterfly-replace-cdn/)使用了饿了么的CDN，但是我没用他的脚本）；
2. 由于饿了么的CDN好像没有gitalk，所以需要单独修改gitalk的CDN，使用了[cloudflare的CDN](https://www.cdnpkg.com/gitalk/1.4.0?id=600321)；
3. 搜索`gitalk:` ，把对应值更改为`https://cdnjs.cloudflare.com/ajax/libs/gitalk/1.4.0/gitalk.min.js`；
4. 搜索`gitalk_css:` ，把对应值更改为`https://cdnjs.cloudflare.com/ajax/libs/gitalk/1.4.0/gitalk.min.css`；
5. `hexo clean & hexo g & hexo d`
