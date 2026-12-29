---
title: CSS选择器优先级
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/study/115.html
published_at: '2016-03-31'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- css
- css选择器
- css选择器优先级
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:efa3c9bf32f17eab8742fc919cb414358f8bb09eb195a4dff5a46c18f8fdf13b
---

> **原文标题**：CSS选择器优先级
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/study/115.html>
> **发布日期**：2016-03-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前段时间搬家了 然后隔壁搬来了一个前端妹纸,

然而跟着妹纸学到了很多知识，比如：本文，嘿嘿嘿你懂得～

## 问题

有如下html代码：

```
        ALink
```

如果设置css样式：

```
#b a{
    color:red;
}
#a{

    color: green;
}
```

问题：`#b a`生效，还是`#a`生效～

然而我的回答是：`#a`

但是结果是：

![2966578506](./images/01.webp)

呵呵

## 原理

以下全部是我家隔壁那个亲爱的可爱的萌萌哒的前端妹纸科普的知识，

css的选择器优先级分别为：

- 标签选择器：1
- 类选择器：10
- ID选择器：100

现在来解释上面为何打脸了，

**因为`#b a`中选择器权重一共是`101`,而`#a`的权重为`100` 故`#b a`生效。**

## 特例

如果我们给`#a`的css后加上`!important`

那么`#a`的优先级变为最高，甚至比在html标签上加style的优先级还要高。

比如如下代码：

​
​
​
​ CSS Test
​
 #a{

```
            color: green !important;
        }
```

​
​
​
​ ALink

​
​

显示的结果是加了`!important`设置的颜色

![1914603397](./images/02.webp)

**感谢我家隔壁的前端妹纸,给我科普前端知识～**
