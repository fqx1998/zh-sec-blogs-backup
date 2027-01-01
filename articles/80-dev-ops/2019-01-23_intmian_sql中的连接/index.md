---
title: sql中的连接
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/sql%E4%B8%AD%E7%9A%84%E8%BF%9E%E6%8E%A5
published_at: '2019-01-23'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 发表于 2019-01-23 更新于 2023-04- 22 作者 mian 810 分钟 阅读 一些关于sql语句的连接的小知识 下面我举个例子 有这样两张表 student class 如果我们需要查询每个学生选的课，按照传统的方法我们可以
  但是如果熟悉sql原理的同学就会知道这样的 from student,cl...
license: 版权归原作者所有
content_hash: sha256:d515b6baec24fc5d96dbf8e5a0db960f3cd3e669e54dd317ebd7c2658751a46b
---

> **原文标题**：sql中的连接
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/sql%E4%B8%AD%E7%9A%84%E8%BF%9E%E6%8E%A5>
> **发布日期**：2019-01-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2019-01-23*

更新于
*2023-04-
22*

作者
*mian*

*8~10 分钟*
阅读

一些关于sql语句的连接的小知识

# 为什么要用连接

## 查询例子

下面我举个例子

有这样两张表

**student**

| id | name | class_id |
| --- | --- | --- |
| 1 | mian | 1 |
| 2 | mki |  |

**class**

| id | name |
| --- | --- |
| 1 | cs |
| 2 |  |

如果**我们需要查询每个学生选的课**，按照传统的方法我们可以

```sql
select student.name,class.name
from student,class
where student.class_id = class.id
```

但是如果熟悉sql原理的同学就会知道这样的 `from student,class` 这样的语句本质上是求
$$
student \times class
$$
（笛卡尔积）

生成了这样一张表

| id | name | class_id | id | name |
| --- | --- | --- | --- | --- |
| 1 | mian | 1 | 1 | cs |
| 1 | mian | 1 | 2 |  |
| 2 | mki |  | 1 | cs |
| 2 | mki |  | 2 |  |

再从中选择
$$
\sigma _{student.class_id=class.id}
$$
这样子显然当student和class非常大时，查询效率太低。

# 连接

## 数学

既然**笛卡尔迪**行不通，我们就想到了我们的老朋友连接（*join*）
$$
student\Join class
$$
这样子就可以衍生出一张不比代查询的两张表大的表的。

## 用法

此处我们就应该用 **join** 这种sql语法

join跟据匹配生成元组的方式分为四种

- 内连接 *inner join*
- 左连接 *left join*
- 右连接 *right join*
- 全连接 *full join*

### 内连接

#### 定义

生成的行数为左表右表全部匹配的行

#### 用法

```sql
from sdudent
inner join class
on student.class_id = class.id
```

#### 结果

| id | name | class_id | id | name |
| --- | --- | --- | --- | --- |
| 1 | mian | 1 | 1 | cs |

### 左连接

#### 定义

左表的所有元组加上匹配的右表元组

#### 用法

```sql
from sdudent
left join class
on student.class_id = class.id
```

#### 结果

| id | name | class_id | id | name |
| --- | --- | --- | --- | --- |
| 1 | mian | 1 | 1 | cs |
| 2 | mki |  |  |  |

### 右连接

#### 定义

右表的所有元组加上匹配的左表元组

#### 用法

```sql
from sdudent
right join class
on student.class_id = class.id
```

#### 结果

| id | name | class_id | id | name |
| --- | --- | --- | --- | --- |
| 1 | mian | 1 | 1 | cs |
|  |  |  | 2 |  |

### 全连接

#### 定义

所有左右表的元组相互匹配

#### 用法

```sql
from sdudent
full join class
on student.class_id = class.id
```

#### 结果

| id | name | class_id | id | name |
| --- | --- | --- | --- | --- |
| 1 | mian | 1 | 1 | cs |
| 2 | mki |  |  |  |
|  |  |  | 2 |  |

# 后话

~~Typora 真香~~

~~Latex 真香~~

[从零开始的编程之路](/categories/从零开始的编程之路)

[编程](/tags/编程)[sql](/tags/sql)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[11月 8, 2019

#### 右值、右值引用、移动语义与完美转发](/archives/%E5%8F%B3%E5%80%BC%E5%8F%B3%E5%80%BC%E5%BC%95%E7%94%A8%E7%A7%BB%E5%8A%A8%E8%AF%AD%E4%B9%89%E4%B8%8E%E5%AE%8C%E7%BE%8E%E8%BD%AC%E5%8F%91)

[9月 23, 2019

#### leetcode contest 155 writeup](/archives/leetcodecontest155writeup)

[9月 20, 2019

#### leetcode contest 154 writeup](/archives/leetcodecontest154writeup)

[下一篇

在vs2017进行泛型模板编程的一些笔记](/archives/%E5%9C%A8vs2017%E8%BF%9B%E8%A1%8C%E6%B3%9B%E5%9E%8B%E6%A8%A1%E6%9D%BF%E7%BC%96%E7%A8%8B%E7%9A%84%E4%B8%80%E4%BA%9B%E7%AC%94%E8%AE%B0)
[上一篇

如何重装系统](/archives/%E5%A6%82%E4%BD%95%E9%87%8D%E8%A3%85%E7%B3%BB%E7%BB%9F)
