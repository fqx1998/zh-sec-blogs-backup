---
title: MySQL基本操作
author: W4ke
blog_name: W4ke
blog_url: http://www.w4ke.cn/
source_url: http://www.w4ke.cn/2020/11/21/MySQL%E5%9F%BA%E6%9C%AC%E6%93%8D%E4%BD%9C
published_at: '2020-11-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- MySQL
summary: 菜鸟教程传送门 这里只做一些简单的摘记，如果想系统的学习或者针对某个模块进行学习还请参考菜鸟教程的链接。对数据库的操作主要讲究增、删、改、查，这里也以这个为大纲进行讲解。 MySQL基本结构数据库首先要讲的是数据库，一个服务器往往有好几个数据库，像information_schema,mysql,performace_...
license: 版权归原作者所有
content_hash: sha256:b2ba41f8aa05e6969586d70dc8a67125cc0dbf77ca16fa70459470b603355e35
---

> **原文标题**：MySQL基本操作
> **作者 / 博客**：W4ke（[W4ke](http://www.w4ke.cn/)）
> **原文链接**：<http://www.w4ke.cn/2020/11/21/MySQL%E5%9F%BA%E6%9C%AC%E6%93%8D%E4%BD%9C>
> **发布日期**：2020-11-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[菜鸟教程传送门](https://www.runoob.com/mysql/mysql-tutorial.html)

这里只做一些简单的摘记，如果想系统的学习或者针对某个模块进行学习还请参考菜鸟教程的链接。
对数据库的操作主要讲究增、删、改、查，这里也以这个为大纲进行讲解。

---

# MySQL基本结构

## 数据库

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927150142276.png?x-oss-process=image)

首先要讲的是数据库，一个服务器往往有好几个数据库，像`information_schema`,`mysql`,`performace_schema`,`phpmyadmin`,`sys`是内置的库，然后像`employ`,`wordfriend`这两个数据库是我自己创建的。一个库里面可以放很多个表，是MySQL最大的一个存储单位。

## 表

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927150728815.png?x-oss-process=image)

这里的`emai`l等四个就是表，一个表里可以装好几个字段。

## 字段

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927151441445.png?x-oss-process=image)

一个表里可以有好几个字段，`email`表里有两个字段，一个字段叫 `id`，另一个叫`email`，每个字段下面都有很多内容。

MySQL结构介绍完毕，接下来介绍MySQL的一些基本语法。

---

# MySQL基本语法

## 登录MySQL

```
mysql -u username -p   回车
密码

eg：mysql -u root -p
root
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927145457482.png?x-oss-process=image)

输入密码的时候看不到，不要以为自己键盘坏了。

## 增

这里的增主要是新建数据库、数据库内添加表、表内添加字段，字段里面添加内容。

- **新建数据库**

  ```
  create database 数据库名;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927152221205.png#pic_center)

  创建了一个数据库叫`wake`。

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927152307292.png#pic_center)
- **创建表**
  首先`use wake;` => 使用`wake`数据库。
  只有进入了该数据库以后接下来的操作才有效，不然会报错。

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927161240631.png#pic_center)

```
create table table_name (column_name column_type);
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/202009271613204.png?x-oss-process=image)

这里我创建了一个叫`wake_table`的表，然后还创建了两个字段，一个叫`wake_column1`，是字符型，长度为100；另一个叫`wake_column2`，是数值型。

- **创建字段**

  ```
  alter table table_name add column_name column_type;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927175402251.png#pic_center)
- **给字段赋值**

  ```
  INSERT INTO table_name (字段1 , 字段2 , 字段3) values (value1 , value2 , value3 );
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927180314339.png?x-oss-process=image)

## 删

- **删数据库**

  ```
  drop database <数据库名>;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927180626600.png?x-oss-process=image)
- **删表**

  ```
  DROP TABLE table_name ;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927181235966.png?x-oss-process=image)
- **删字段**

  ```
  ALTER TABLE 表名 DROP 字段名;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927181402432.png?x-oss-process=image)
- **删内容**

  ```
  DELETE FROM table_name +条件
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927181743179.png?x-oss-process=image)

## 改

- **改表名**

  ```
  rename table oldtable to newtable;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927191851470.png?x-oss-process=image)
- **改字段名**

  ```
  alter table table_name change column old_name new_name type;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927192314234.png?x-oss-process=image)
- **改内容**

  ```
  UPDATE table_name SET field1=new-value1, field2=new-value2 +条件
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927192745274.png?x-oss-process=image)

## 查

- **查库名**

  ```
  show databases;        #查看该服务器一共有几个数据库
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/2020092719295387.png?x-oss-process=image)

  ```
  select database();        #查看当前使用的数据库
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927193103248.png#pic_center)

- **查表名**

  ```
  show tables;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927193233336.png#pic_center)

  ```
  select table_name from information_schema.tables where table_schema = database();
  select table_name from information_schema.tables where table_schema = 'wake';
  #这里 database() 等效于 ‘wake’，都是表示数据库名
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927193426376.png#pic_center)

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/2020092719353524.png#pic_center)

  这个操作能实现的原理是，`information_schema`库里面存放了当前服务器的所有库名、表名、字段名，便于管理。

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927194416396.png?x-oss-process=image)

  这里在左边可以看到`page`和`word`表是在wordfriend里面的，然后在`information_schema`数据库的`tables`数据库中，可以看到这两个表的`TABLE_SCHEMA`字段就是`wordfriend`，所以可以根据这个进行查询。
- **查字段名**

  ```
  select * from awake_table;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/2020092720050956.png#pic_center)

```
select column_name from information_schema.columns where table_name = 'awake_table';
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927194927535.png#pic_center)

此处于上面的`table_schema`同理，在`information_schema`数据库中的`COLUMNS`表中放了所有的字段名。其中`COLUMN_NAME`字段放了所有的字段名，与之对应的`TABLE_NAME`就是该字段的所对应的表的名字。

- **查内容**

  ```
  select column_name from table_name;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927195725341.png#pic_center)

  ```
  select * from table_name;
  ```

  ![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927200334675.png#pic_center)

  这个列出该表的所有内容。

在这里还能加`order by` 根据哪个字段排序:

```
select * from awake_table order by 1;
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927201114529.png?x-oss-process=image)

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927201129515.png?x-oss-process=image)

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927201139759.png?x-oss-process=image)

比较之下应该可以看出排序的效果~

还可以根据某个字段逆序排序：

```
select * from table_name order by 1 desc;
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/20200927201340815.png?x-oss-process=image)

目前就整理那么多，这些都是比较基本的需要掌握的，多练习，你会发现更多神奇的骚操作~
