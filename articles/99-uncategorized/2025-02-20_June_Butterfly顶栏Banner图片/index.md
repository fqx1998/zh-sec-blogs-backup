---
title: Butterfly顶栏Banner图片
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/dfa52aec
published_at: '2025-02-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
- Butterfly美化
summary: 评论区有友友说要写一篇教程，但记得之前这个是参考亦封佬的，跑去看发现文章没了，于是新写一篇教程
license: 版权归原作者所有
content_hash: sha256:1433ca3e4789697b52cae5bb83ec693176ab6e9aa9bbb71c32e951212f03b03e
---

> **原文标题**：Butterfly顶栏Banner图片
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/dfa52aec>
> **发布日期**：2025-02-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

### 美化之前

本站使用 **Hexo 6.0.0 + Butterfly 4.5.1**，其他版本请按实际情况调整。样式、脚本引入及全局变量用法可参考：

[🏠 站内链接，放心访问

Hexo博客添加自定义css和js文件

June's Blog](/posts/2e57d1d6/)

[🏠 站内链接，放心访问

Butterfly自用全局变量

June's Blog](/posts/cc83de85/)

## 效果

![](./images/01.webp)

## 参考链接

原来的文章没了，只有亦封佬的博客地址了

[🔗 站外链接，请注意甄别

爱吃肉的猫

有肉有猫有生活](/go.html?u=aHR0cHM6Ly9tZXVpY2F0LmNvbS8%3D)

## 修改方案

### 1. 修改`page.pug`文件

修改`[blogRoot]\themes\Butterfly\layout\page.pug`

```diff
extends includes/layout.pug

block content
  #page
-   if top_img === false
-     h1.page-title= page.title
+    if page.top_page && page.top_page === true
+      include includes/page/top_page.pug
+    else
+      if top_img === false
+        h1.page-title= page.title

    case page.type
      when 'tags'
```

### 2. 新增`top_page.pug`文件

修改`[blogRoot]\themes\Butterfly\layout\includes\page\top_page.pug`

```
- var pageBackground = 'background: url(' + page.top_bg + ') left 28% / cover no-repeat;'

#june_page
    .june-content.june-content-item.junePage.single(style=pageBackground)
        .june-card-content
            .june-content-item-tips= page.top_item || _p("June's Blog")
            span.june-content-item-title= page.top_title || page.title || _p('该取什么标题呢')
            .june-content-bottom
                .june-tips= page.top_tips || page.description || _p('遇事不决，可问春风')

                - if (typeof page.top_link !== 'undefined' && page.top_link && page.top_link.trim().length > 0)
                  if (page.top_link.startsWith('/'))
                    - var pageLink = '' + page.top_link + ''
                  else if (!page.top_link.startsWith('http') && !page.top_link.startsWith('https'))
                    - var pageLink = 'https://' + page.top_link + ''
                  else
                    - var pageLink = '' + page.top_link + ''
                  .june-change-button-group
                    a.june-change-button(href=pageLink)
                      i.fas.fa-circle-right(style='font-size: 1rem')
                      span.june-change-button-text= page.top_text || _p('关于本页')
```

### 3. 新增`top_page.css`文件

```css
#page:has(#june_page) {
    border: 0;
    box-shadow: none !important;
    padding: 0 !important;
    background: transparent !important;
}
#web_bg ~ .page:has(#june_page) {
    background: var(--card-bg);
}
/* page背景调整 */

.june-content.june-content-item.junePage {
    height: 19rem;
    color: var(--june-white);
    overflow: hidden;
    margin-top: 0;
    border-radius: 24px;
    border: var(--style-border-always);
    box-shadow: var(--june-shadow-border);
}
.june-content-item .june-card-content {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    padding: 1rem 2rem;
}
.june-content-item .june-content-item-tips {
    opacity: .8;
    font-size: 12px;
    margin-bottom: .5rem;
}
.june-content-item .june-card-content .june-content-item-title {
    margin-bottom: .5rem;
}
.june-content-item .june-content-item-title {
    font-size: 36px;
    font-weight: bold;
    line-height: 1;
}
.june-content-item .june-content-bottom {
    margin-top: auto;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.june-content-item .june-content-bottom .june-tips {
    display: flex;
    justify-content: center;
    margin-top: 1rem;
    font-size: var(--global-font-size);
}
.june-content-item .june-card-content .june-change-button-group .june-change-button {
    height: 40px;
    width: auto;
    padding: 0 22px;
    border-radius: 20px;
    justify-content: center;
    background: var(--june-white);
    color: var(--june-black);
    display: flex;
    align-items: center;
    transition: .3s;
    cursor: pointer;
    backdrop-filter: saturate(180%) blur(20px);
    -webkit-backdrop-filter: blur(20px);
    transform: translateZ(0);
    box-shadow: 0 8px 16px -4px rgba(0, 0, 0, 0.2);
}
.june-content-item .june-card-content .june-change-button-group .june-change-button i {
    margin-right: 4px;
    font-weight: bold;
}
#page:has(#june_page) .june-content-item .june-card-content .june-change-button-group .june-change-button:hover {
    background: var(--june-theme);
    color: var(--june-white);
}

@media screen and (max-width: 768px) {
    .june-content-item .june-card-content {
        padding: 1rem 1rem;
    }
    .june-content-item .june-card-content .june-change-button-group .june-change-button {
        width: 60px;
    }
    .june-content-item .june-card-content .june-change-button-group .june-change-button i {
        margin-right: -3px;
    }
    .june-content-item .june-card-content .june-change-button-group .june-change-button-text {
        display: none;
    }
}

/* june-page顶部样式 */
```

## 参考配置

找不到文章了，对比着图片配置试试吧[doge]

![](./images/02.webp)

```markdown
---
title: 碎碎念
date: 2024-01-22 22:13:04
comments: true
aside: false
top_img: false
type: essay
top_page: true
top_bg: https://img.june-pj.cn/img/cover.webp
top_item: 即刻短文
top_title: 碎碎念
top_tips: 我的生活、吐槽、闲话...
top_text: 关于我
top_link: /about
---
```
