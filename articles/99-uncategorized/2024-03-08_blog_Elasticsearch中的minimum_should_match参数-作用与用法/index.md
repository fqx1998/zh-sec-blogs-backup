---
title: Elasticsearch中的minimum_should_match参数：作用与用法
author: blog
blog_name: 袁志蒙个人博客_YzmCMS博客
blog_url: http://blog.yzmcms.com/
source_url: https://blog.yzmcms.com/elasticsearch/288.html
published_at: '2024-03-08'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- minimum_should_match
- Elasticsearch
- 作用
summary: 在布尔查询中，minimum_should_match参数扮演着重要的角色，它可以帮助我们调整搜索结果的准确性和召回率。本文将深入探讨minimum_should_match参数的作用和用法，帮助读者更好地理解并应用于实际项目中。
license: 版权归原作者所有
content_hash: sha256:2fafd47f4be77beaba20aa940a4cf8e2164fb3f1fbdf8b5187c7a620ac8e72da
---

> **原文标题**：Elasticsearch中的minimum_should_match参数：作用与用法
> **作者 / 博客**：blog（[袁志蒙个人博客_YzmCMS博客](http://blog.yzmcms.com/)）
> **原文链接**：<https://blog.yzmcms.com/elasticsearch/288.html>
> **发布日期**：2024-03-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **摘要：**在布尔查询中，minimum_should_match参数扮演着重要的角色，它可以帮助我们调整搜索结果的准确性和召回率。本文将深入探讨minimum_should_match参数的作用和用法，帮助读者更好地理解并应用于实际项目中。

**Elasticsearch**是一个功能强大的搜索引擎，布尔查询是其核心功能之一。在布尔查询中，minimum_should_match 参数扮演着重要的角色，它可以帮助我们调整搜索结果的准确性和召回率。本文将深入探讨 minimum_should_match 参数的作用和用法，帮助读者更好地理解并应用于实际项目中。

## 介绍

在Elasticsearch中，布尔查询允许我们结合多个查询条件以满足不同的搜索需求。而minimum_should_match参数则是布尔查询中一个非常重要的设置，它决定了至少需要匹配的should查询子句数量。

## 作用

minimum_should_match 参数的作用**在于控制布尔查询中should子句的匹配数量**。

在布尔查询中，should子句表示多个条件中的任意一个条件满足即可匹配的情况。如果没有指定minimum_should_match参数，Elasticsearch 会默认要求至少有一个should子句匹配成功。但是，通过设置minimum_should_match参数，我们可以调整匹配要求，以适应不同的搜索场景。

## 用法

### 1. 指定具体数量

您可以直接指定minimum_should_match参数的具体数量，表示至少需要匹配的should子句数量。例如：

```
{
  "query": {
    "bool": {
      "should": [
        { "term": { "field1": "value1" } },
        { "term": { "field2": "value2" } },
        { "term": { "field3": "value3" } }
      ],
      "minimum_should_match": 2
    }
  }
}
```

以上示例中，minimum_should_match设置为2，表示至少需要匹配两个should子句才能返回匹配的文档。

### 2. 使用百分比

除了指定具体数量外，还可以使用百分比来表示应匹配的should子句比例。例如：

```
{
  "query": {
    "bool": {
      "should": [
        { "term": { "field1": "value1" } },
        { "term": { "field2": "value2" } },
        { "term": { "field3": "value3" } }
      ],
      "minimum_should_match": "75%"
    }
  }
}
```

以上示例中，minimum_should_match设置为"75%"，表示至少需要匹配总should子句数量的75%才能返回匹配的文档。

### 3. 应用场景

提高准确性：通过增加minimum_should_match的值，可以确保返回的结果更加精确，因为只有满足更多条件的文档才会被返回。

提高召回率：相反，减少minimum_should_match的值可以增加搜索的灵活性，因为更多的文档可能符合至少一部分条件。

**需要注意：**

**如果bool查询包含至少一个 should 子句，而没有 must或 filter 子句，则默认值为1。**

即此时 minimum_should_match 如果没有配置，should 子句中的条件必须至少满足一个。

**如果bool查询包包含 must 或 filter 子句，则 minimum_should_match 默认值为0。**

即：此时 minimum_should_match 如果没有配置，此时 should 子句中可以不满足任何条件。

###### 随机内容

:   [![PHP+Swoole 打造高性能异步任务处理系统](./images/01.webp)

    PHP+Swoole 打造高性能异步任务处理系统](https://blog.yzmcms.com/php/307.html "PHP+Swoole 打造高性能异步任务处理系统")
:   [![CSS3弹性Flex布局](./images/02.webp)

    CSS3弹性Flex布局](https://blog.yzmcms.com/css/188.html "CSS3弹性Flex布局")
:   [![jquery遍历方法 nextUntil() 和 prevUntil()](./images/03.webp)

    jquery遍历方法 nextUntil() 和 prevUntil()](https://blog.yzmcms.com/js/207.html "jquery遍历方法 nextUntil() 和 prevUntil()")
:   [![馬說](./images/04.webp)

    馬說](https://blog.yzmcms.com/shenghuo/127.html "馬說")
:   [![PHP -S命令 PHP内置web服务器](./images/01.webp)

    PHP -S命令 PHP内置web服务器](https://blog.yzmcms.com/php/202.html "PHP -S命令 PHP内置web服务器")
