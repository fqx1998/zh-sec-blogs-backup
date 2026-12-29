---
title: 解决CodeBox与Motion配色冲突的方法
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/%E8%A7%A3%E5%86%B3codebox%E4%B8%8Emotion%E9%85%8D%E8%89%B2%E5%86%B2%E7%AA%81%E7%9A%84%E6%96%B9%E6%B3%95
published_at: '2011-10-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '备忘。。。 将Motion/style.css中的 html,body,div,p,span,h1,h2,h3,h4,h5,h6,img,ul,ol,dl,li,dt,dd,blockquote,form,fieldset,pre,
  label,input,table,th,td,a { margin: 0; padd...'
license: 版权归原作者所有
content_hash: sha256:edada39adce1d6e66501f5f24d7370c5a611f846d06d8a7a65fdd93dff57aa85
---

> **原文标题**：解决CodeBox与Motion配色冲突的方法
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/%E8%A7%A3%E5%86%B3codebox%E4%B8%8Emotion%E9%85%8D%E8%89%B2%E5%86%B2%E7%AA%81%E7%9A%84%E6%96%B9%E6%B3%95>
> **发布日期**：2011-10-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

备忘。。。
将Motion/style.css中的

> html,body,div,p,span,h1,h2,h3,h4,h5,h6,img,ul,ol,dl,li,dt,dd,blockquote,form,fieldset,pre,
> label,input,table,th,td,a {
> margin: 0;
> padding: 0;
> border: 0;
> vertical-align: baseline;
> color: #fff;
> }

去掉pre,单独为pre加一个配色方案：

> pre
> {
> color: #000;
> }

即可将代码块的颜色改成黑色，与motion能在一起看。。。

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/%e8%a7%a3%e5%86%b3codebox%e4%b8%8emotion%e9%85%8d%e8%89%b2%e5%86%b2%e7%aa%81%e7%9a%84%e6%96%b9%e6%b3%95/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/%e8%a7%a3%e5%86%b3codebox%e4%b8%8emotion%e9%85%8d%e8%89%b2%e5%86%b2%e7%aa%81%e7%9a%84%e6%96%b9%e6%b3%95/?share=facebook "Click to share on Facebook")
