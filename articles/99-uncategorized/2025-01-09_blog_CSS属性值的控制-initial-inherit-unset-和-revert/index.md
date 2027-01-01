---
title: CSS属性值的控制：initial、inherit、unset 和 revert
author: blog
blog_name: 袁志蒙个人博客_YzmCMS博客
blog_url: http://blog.yzmcms.com/
source_url: https://blog.yzmcms.com/css/297.html
published_at: '2025-01-09'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- CSS
- 属性
- initial
- inherit
- unset
- revert
summary: 在 CSS 中，我们经常需要控制元素的样式属性，并且有时候我们希望某些属性能够重置、继承或恢复为默认值。为了解决这些需求，CSS 提供了四个非常实用的关键字：initial、inherit、unset 和 revert...
license: 版权归原作者所有
content_hash: sha256:eb86a4bb23d12f41c20194149fe079f39ff71355c099d79f584599f19f266e7a
---

> **原文标题**：CSS属性值的控制：initial、inherit、unset 和 revert
> **作者 / 博客**：blog（[袁志蒙个人博客_YzmCMS博客](http://blog.yzmcms.com/)）
> **原文链接**：<https://blog.yzmcms.com/css/297.html>
> **发布日期**：2025-01-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **摘要：**在 CSS 中，我们经常需要控制元素的样式属性，并且有时候我们希望某些属性能够重置、继承或恢复为默认值。为了解决这些需求，CSS 提供了四个非常实用的关键字：initial、inherit、unset 和 revert...

在 CSS 中，我们经常需要控制元素的样式属性，并且有时候我们希望某些属性能够重置、继承或恢复为默认值。为了解决这些需求，CSS 提供了四个非常实用的关键字：initial、inherit、unset 和 revert。

这篇文章将详细讲解这四个关键字的使用方式、区别以及实际应用场景，帮助你在开发中更灵活地控制样式。

## 1. initial —— 重置为初始值

**含义：**

initial 将属性值重置为该属性的初始值。对于每个 CSS 属性，浏览器都有一个默认的初始值，使用 initial 可以让属性恢复为这个默认值。

**用法**：

initial 适用于任何属性，可以显式地将属性值重置为浏览器的默认值。

**例子：**

```
/* 假设有以下规则 */
div {
  color: blue;       /* 设置文本颜色为蓝色 */
  font-size: 18px;   /* 设置字体大小为18px */
}

p {
  color: initial;    /* 将文本颜色重置为初始值（通常为黑色） */
  font-size: initial; /* 将字体大小重置为初始值（通常为16px或auto） */
}
```

**说明：**

在上面的例子中，p 元素的 color 和 font-size 将恢复为它们的初始值，通常 color 会是黑色，而 font-size 则恢复为浏览器默认的字体大小。

**适用场景：**

当你希望某个元素的样式不受任何父元素或全局样式影响，并重置为该属性的默认值时，使用 initial 很方便。

## 2. inherit —— 强制继承

**含义：**

inherit 让属性值从父元素继承，即使该属性通常不继承。

**用法：**

inherit 强制元素从它的父元素继承样式属性，适用于任何属性，尤其是那些默认不继承的属性（如 color、font-size 等）。

**例子：**

```
div {
  color: blue;   /* 设置文本颜色为蓝色 */
}

p {
  color: inherit;  /* 强制p元素继承父元素的color值，即蓝色 */
}
```

**说明：**

在这个例子中，p 元素的 color 将会继承自它的父元素 div，即 blue。

**适用场景：**

如果你希望某个元素强制继承其父元素的特定样式，即使该样式通常是非继承性的，可以使用 inherit。

例如，确保所有子元素都使用相同的字体颜色或字体大小等。

## 3. unset —— 根据情况决定继承还是初始值

**含义：**

unset 会根据属性是否支持继承来决定其行为。如果属性是继承的（如 color、font-size 等），则使用 inherit；如果属性不是继承的（如 border、margin 等），则使用 initial。

**用法：**

unset 适用于任何属性，能够动态决定是否继承或使用初始值。

**例子：**

```
div {
  color: red;      /* 设置文本颜色为红色 */
  font-size: 20px; /* 设置字体大小为20px */
}

p {
  color: unset;    /* 继承父元素的color值（即红色） */
  font-size: unset; /* 使用font-size的初始值（通常为16px） */
}
```

**说明：**

在这个例子中，p 元素的 color 会继承父元素 div 的 color（即 red），而 font-size 会使用 unset，其初始值通常是浏览器默认的 16px。

**适用场景：**

如果你不确定某个属性是否应该继承，可以使用 unset，它会根据属性的特性自动决定。

在清除不必要的样式时，unset 是一个非常方便的选择。

## 4. revert —— 恢复到默认样式

**含义：**

revert 会将属性值恢复为浏览器默认的样式，或者如果用户已经定义了样式，则恢复为用户定义的样式。它是基于层叠顺序的，首先会尝试使用用户的样式表，如果没有，则使用浏览器的默认值。

**用法：**

revert 适用于任何属性，可以用于恢复到浏览器默认或用户设置的样式。

**例子：**

```
div {
  color: red;      /* 设置文本颜色为红色 */
}

p {
  color: revert;   /* 恢复为浏览器默认的color样式（通常是黑色） */
}
```

**说明：**

在这个例子中，p 元素的 color 将会恢复为浏览器默认的颜色（通常是黑色），而不是 div 中的 red。

**适用场景：**

当你想忽略当前样式，恢复元素的默认样式时，revert 很有用。

特别是在处理用户自定义样式时，如果你不希望某些样式被覆盖，可以使用 revert。

**对比总结：**

| 关键字 | 作用 | 适用场景 |
| --- | --- | --- |
| `initial` | 将属性重置为初始值 | 需要恢复为该属性的初始默认值时使用（如：颜色、字体大小等）。 |
| `inherit` | 强制从父元素继承该属性值 | 希望强制继承父元素的属性值时使用，尤其是非继承属性。 |
| `unset` | 继承或初始值（根据属性决定） | 动态决定是否继承或使用初始值，清除不必要的样式时很有用。 |
| `revert` | 恢复为浏览器或用户默认样式 | 恢复为浏览器默认样式或用户定义的样式，常用于忽略当前样式。 |

掌握 initial、inherit、unset 和 revert 可以帮助你在 CSS 中更精确地控制元素的样式。这些关键字不仅让你在复杂的层叠和继承关系中获得更高的灵活性，也能够在实际开发中简化样式重置、继承和恢复的工作。在开发过程中，根据实际需求合理选择这四个关键字，能够让你的代码更加简洁、有效，避免不必要的样式冲突。

###### 随机内容

:   [![Elasticsearch 聚合查询（二）](./images/01.webp)

    Elasticsearch 聚合查询（二）](https://blog.yzmcms.com/elasticsearch/249.html "Elasticsearch 聚合查询（二）")
:   [![YzmCMS v6.3正式版发布](./images/02.webp)

    YzmCMS v6.3正式版发布](https://blog.yzmcms.com/php/246.html "YzmCMS v6.3正式版发布")
:   [![宝塔面板【一键部署】YzmCMS内容管理系统](./images/03.webp)

    宝塔面板【一键部署】YzmCMS内容管理系统](https://blog.yzmcms.com/php/231.html "宝塔面板【一键部署】YzmCMS内容管理系统")
:   [![今年我二十三岁](./images/04.webp)

    今年我二十三岁](https://blog.yzmcms.com/shenghuo/64.html "今年我二十三岁")
:   [![ElasticSearch 深度分页解决方案](./images/01.webp)

    ElasticSearch 深度分页解决方案](https://blog.yzmcms.com/elasticsearch/239.html "ElasticSearch 深度分页解决方案")
