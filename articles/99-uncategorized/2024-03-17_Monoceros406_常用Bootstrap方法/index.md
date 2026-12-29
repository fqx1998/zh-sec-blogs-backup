---
title: 常用Bootstrap方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/17/%E5%B8%B8%E7%94%A8Bootstrap%E6%96%B9%E6%B3%95
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 前端开发
summary: 常用Bootstrap方法开始12345678910111213141516171819202122<!DOCTYPE html><html lang="en"> <head> <meta charset="UTF-8" />
  <meta http-
license: 版权归原作者所有
content_hash: sha256:9388f33780559b2d20d24a47fbb1e14411015f745b00e535ff6e671144a8e607
---

> **原文标题**：常用Bootstrap方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/17/%E5%B8%B8%E7%94%A8Bootstrap%E6%96%B9%E6%B3%95>
> **发布日期**：2024-03-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 开始

```html
<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta
            http-equiv="Content-Security-Policy"
            content="default-src 'self'; script-src 'self'"
        />
        <meta
            http-equiv="X-Content-Security-Policy"
            content="default-src 'self'; script-src 'self'"
        />
        <title>Title</title>
        <link href="./node_modules/bootstrap/dist/css/bootstrap.min.css" rel="stylesheet"/>
    </head>
    <body>
    </body>
    <script>
        window.$=window.jQuery=require('./node_modules/jquery/dist/jquery.min.js');
        require('./node_modules/bootstrap/dist/js/bootstrap.min.js');
    </script>
</html>
```

## 布局

### Grid
