---
title: 【MySQL】数据库的事务使用
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/mysql-shu-ju-ku-de-shi-wu-shi-yong
published_at: '2021-02-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: MySQL的事务...
license: 版权归原作者所有
content_hash: sha256:8ec4e12a2355c954632e1379885c9d70ffefdff85edd5d2f002bb96a9e8e2c3a
---

> **原文标题**：【MySQL】数据库的事务使用
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/mysql-shu-ju-ku-de-shi-wu-shi-yong>
> **发布日期**：2021-02-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# MySQL事务（Transaction）

## 前言

这一章学习的是MySQL事务使用，有关概念的笔记参考了[MySQL事务](https://www.runoob.com/mysql/mysql-transaction.html)。

## 1、什么是事务

MySQL 事务主要用于处理操作量大，复杂度高的数据。比如说，在人员管理系统中，你删除一个人员，你既需要删除人员的基本资料，也要删除和该人员相关的信息，如信箱，文章等等，这样，这些数据库操作语句就构成一个事务！

- 在 MySQL 中只有使用了 Innodb 数据库引擎的数据库或表才支持事务。
- 事务处理可以用来维护数据库的完整性，保证成批的 SQL 语句要么全部执行，要么全部不执行。
- 事务用来管理 insert,update,delete 语句

一般来说，事务是必须满足4个条件（ACID）：：原子性（**A**tomicity，或称不可分割性）、一致性（**C**onsistency）、隔离性（**I**solation，又称独立性）、持久性（**D**urability）。

- **原子性**：一个事务（transaction）中的所有操作，要么全部完成，要么全部不完成，不会结束在中间某个环节。事务在执行过程中发生错误，会被回滚（Rollback）到事务开始前的状态，就像这个事务从来没有执行过一样。
- **一致性**：在事务开始之前和事务结束以后，数据库的完整性没有被破坏。这表示写入的资料必须完全符合所有的预设规则，这包含资料的精确度、串联性以及后续数据库可以自发性地完成预定的工作。
- **隔离性**：数据库允许多个并发事务同时对其数据进行读写和修改的能力，隔离性可以防止多个事务并发执行时由于交叉执行而导致数据的不一致。事务隔离分为不同级别，包括读未提交（Read uncommitted）、读提交（read committed）、可重复读（repeatable read）和串行化（Serializable）。
- **持久性**：事务处理结束后，对数据的修改就是永久的，即便系统故障也不会丢失。

> 隔离所导致的一些问题

**脏读：**

指一个事务读取了另外一个事务未提交的数据

**虚读(幻读)：**

指一个事务内读取到了别的事物插入的数据，导致前后读取不一致

**不可重复读：**

在一个事务内读取表中的某一行数据，多次读取结果不同

## 2、怎么执行事务

MySQL是默认开启事务自动提交的

### 执行事务原理:

```sql
set autocommit = 0 --关闭
set autocommit = 1 --开启(默认的)

--手动处理事务

--事务开启
start transaction	--标记一个事务的开启,从这个之后的sql都在同一个事务内

-- 提交:持久化(成功就提交)
commit
--回滚:回到原来的样子(失败就回滚)
rollback
--事务保存点
savepoint 保存点名	--设置一个事务的保存点
rollback 保存点名	--回滚到事务的保存点
release 保存点名	--撤销指定的保存点
```

### 步骤：

1、关闭自动提交

2、开启一个事务

3、成功--> 提交 失败--> 回滚

### 代码实验阶段：

下面进行代码实验：

```sql
--创建转账数据库
create database shop character set utf8 collate utf8_general_ci
use shop

create table `account`(
	`id` int(3) not null auto_increment,
    `name` varchar(30) not null,
    `money` decimal(9,2) not null,
    primary key (`id`)
)engine=innodb default charset=utf8

insert into account(`name`,`money`)
values('A',2000.00),('B',1000.00)

--模拟转账
set autocommit = 0	--关闭自动提交
start transaction	--开启一个事务
update account set money=money-500 where `name`='A'	--A减去500
update account set money=money+500 where `name`='B'	--B增加500
commit;		--提交事务,一旦提交就被持久化了
rollback;	--回滚
set autocommit = 1	--恢复默认值
```

## 后话

MySQL事务的简单了解到这里就结束了，如果有任何的问题和错误，欢迎在评论区指出，我会一一回复！
