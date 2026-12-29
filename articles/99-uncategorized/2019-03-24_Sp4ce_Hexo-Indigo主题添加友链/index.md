---
title: Hexo Indigo主题添加友链
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/fa5b.html
published_at: '2019-03-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Hexo
summary: Indigo主题是一款HEXO的基于material设计的主题，个人比较喜欢material设计的主题，由于之前硬盘损坏且没有备份原主题material，于是换上了Indigo，但是没有友链功能，抽了点时间加上了。
license: 版权归原作者所有
content_hash: sha256:9161ed07004b8175dde506bd8882a9a8d605af49721ba2f548ea1f75c376305c
---

> **原文标题**：Hexo Indigo主题添加友链
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/fa5b.html>
> **发布日期**：2019-03-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Indigo主题是一款HEXO的基于material设计的主题，个人比较喜欢material设计的主题，由于之前硬盘损坏且没有备份原主题`material`，于是换上了Indigo，但是没有友链功能，抽了点时间加上了。

# 新建文件

首先，在`\hexo\blog\themes\indigo\layout`下新建`links.ejs`和`link.ejs`

代码如下

`links.ejs`

```html
<%- partial('_partial/header', {
    title: locals.title || theme.links_title,
    hdClass: 'links-header'
}) %>
<div class="container body-wrap fade">
    <% if (theme.links && theme.links.length) { %>
    <h3 class="archive-separator">
        <%=theme.links_title%>
    </h3>
    <div class="waterfall">
        <% theme.links.forEach(function(links) { %>
        <div class="waterfall-item">
            <article class="article-card archive-article">
                <h3 class="post-title" itemprop="name">
                    <a class="post-title-link" href="<%- links.url %>" target="_blank" itemprop="url">
                        <%- links.name %></a>
                </h3>
            </article>
        </div>
        <%})%>
    </div>
    <% }%>
    <%- partial('_partial/paginator') %>
</div>
```

![如图](./images/01.webp)

`link.ejs`

```
<%- partial('links', {
    title: theme.links_title + ': '+ page.tag
}) %>
```

![如图](./images/02.webp)

# 更改CSS

然后在`cmd/shell`中执行`hexo new page 'Links'`，然后到`\hexo\blog\source\Links`更改`index.md`为如下内容

```markdown
layout: links
comments: false

---
```

接着在`\hexo\blog\themes\indigo\source\css\_partial`的`header.less`搜索

```css
.tags-header,
.categories-header
```

更改为

```css
.tags-header,
.categories-header,
.links-header
```

![如图](./images/03.webp)

# config.yml设置

在**主题**的`config.yml`中设置`menu`项，去除`link`前面的注释

```yaml
link:
  text: 测试
  url: /Links
```

![如图](./images/04.webp)

在**主题**的`config.yml`中设置`# 页面标题`项，添加

```yaml
links_title: 友情链接
```

![如图](./images/05.webp)

最后，在**主题**的`config.yml`最后添加`links`项目，格式如下

```yaml
#友链
#links:
#  - name: 名称
#  - url: 链接
links:
  - name: "名称"
    url: "链接"
  - name: "名称"
    url: "链接"
  - name: "名称"
    url: "链接"
  - name: "名称"
    url: "链接"
```

![如图](./images/06.webp)

最终修改的文件如下

![](./images/07.webp)

然后`cmd/shell`执行`hexo g`重新生成页面

预览截图

![预览截图](./images/08.webp)
