---
title: 【攻防世界】mysql 注入 1
author: '214'
blog_name: 貳壹肆の博客
blog_url: https://www.214polaris.top/
source_url: https://www.214polaris.top/2023/09/19/mysql-inject1
published_at: '2023-09-19'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- SQL 注入
summary: 'SQL注入-更改表打开题目，我们看到：猜测是考察 sql 注入，我们输入1’查看是否有注入机会：可以看到成功执行了，所以我们要查看能在这个数据库中获取到什么信息，执行语句：“1’;show tables #”这里的用单引号将查询语句结束，并用#注释掉后面的引号防止报错，这里的
  show databases 就会执行了。...'
license: 版权归原作者所有
content_hash: sha256:d1c80983126cec78765e39ef398adf512aee71647162a4bf6a16dd0b6d74e1fb
---

> **原文标题**：【攻防世界】mysql 注入 1
> **作者 / 博客**：214（[貳壹肆の博客](https://www.214polaris.top/)）
> **原文链接**：<https://www.214polaris.top/2023/09/19/mysql-inject1>
> **发布日期**：2023-09-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### SQL注入-更改表

打开题目，我们看到：

![](./images/01.webp)

猜测是考察 sql 注入，我们输入1’查看是否有注入机会：

![](./images/02.webp)

可以看到成功执行了，所以我们要查看能在这个数据库中获取到什么信息，执行语句：
“1’;show tables #”
这里的用单引号将查询语句结束，并用#注释掉后面的引号防止报错，这里的 show databases 就会执行了。

![](./images/03.webp)

可以看到两个表，”1919810931114514”和“words”，我们先试一下能不能直接查询表，使用：
“1’;select * from `1919810931114514` # 发现：

![](./images/04.webp)

禁用了以上语句，那我们就要想办法怎么拿到信息了，我们看到窗口有一个功能，这个功能多半是查询语句构造1’ or 1=1 #查询表内所有内容，没有发现 flag，说明不在这个表，这代表我们要替换表，构造：
“1’;show columns from `1919810931114514` #
发现了 flag：

![](./images/05.webp)

那说明这个查询语句默认在表 word 里，题目似乎没有禁用 rename 和 alter，我们采取更改预设表的形式来获取 flag，构造：
1’; rename tables `words` to `words1`; rename tables `1919810931114514` to `words`;
alter tables `words` change `flag` `id` varchar(100); #
去更改flag 在的表，并按照根据id 的格式去更改 flag，让查询语句对 flag 生效，更改后，构造：
1’ or 1=1 #
查询所有内容即可获取到 flag。

![](./images/06.webp)
