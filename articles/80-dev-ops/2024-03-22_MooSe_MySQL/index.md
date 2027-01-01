---
title: MySQL
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/03/22/MySQL
published_at: '2024-03-22'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 前端
- 数据库
summary: MySQL概述 为了更好的理解这些概念，首先我们来思考一下： 什么是数据库? 什么是数据库管理系统? 什么是SQL? 他们之间的关系是什么? 数据库：英文单词DataBase， 简称DB。按照一定格式存储数据的一些文件的组合。顾名思义：存储数据的仓库，实际上就是一堆文件。这些文件中存储了具有特定
license: 版权归原作者所有
content_hash: sha256:a08bfeb3fc9d1bbb7c8a9d8c50a2a4fd489a7f7c7ce5234b237e6ad6bab33ab7
---

> **原文标题**：MySQL
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/03/22/MySQL>
> **发布日期**：2024-03-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[前端](/tags/%E5%89%8D%E7%AB%AF/)[数据库](/tags/%E6%95%B0%E6%8D%AE%E5%BA%93/)MooSe2024-03-222024-03-25

## MySQL

### 概述

为了更好的理解这些概念，首先我们来思考一下：

- 什么是数据库?
- 什么是数据库管理系统?
- 什么是SQL?
- 他们之间的关系是什么?

#### 数据库：

英文单词**DataBase**， 简称DB。按照一定格式存储数据的一些文件的组合。顾名思义：存储数据的仓库，实际上就是一堆文件。这些文件中存储了具有特定格式的数据。

#### 数据库管理系统：

DataBaseManagement，简称**DBMS**。
12 数据库管理系统是专门用来管理数据库中数据的，数据库管理系统可以对数据库当中的数据进行增删改查。
常见的数据库管理系统：
**MySQL**、Oracle、 MS Sqlserver、DB2、sybase等….

#### 结构化查询语言：SQL

程序员需要学习SQL语句，程序员通过编写SQL语句，然后DBMS负责执行SQL 语句，最终来完成数据库中数据的增删改查操作。

#### 三者之间的关系

DBMS–执行–> SRL –操作–> DB

也就是说：

- MySQL通过执行SQL语句，来操作数据库

可以先安装数据库管理系统MySQL，然后学习SQL语句怎么写，编写SQL语句之后，DBMS 对SQL语句进行执行，最终来完成数据库的数据管理。

### 关系模型

关系数据库是建立在关系模型上的。而关系模型本质上就是若干个存储数据的**二维表**，可以把它们看作很多Excel表。

- 表的每一行称为**记录**（Record），记录是一个逻辑意义上的数据。
- 表的每一列称为**字段**（Column），同一个表的每一行记录都拥有相同的若干字段。

#### 主键

主键最好是完全业务无关的字段，我们一般把这个字段命名为`id`。常见的可作为`id`字段的类型有：

1. **自增**整数类型：数据库会在插入数据时自动为每一条记录分配一个自增整数，这样我们就完全不用担心主键重复，也不用自己预先生成主键；
2. 全局**唯一**GUID类型：使用一种全局唯一的字符串作为主键，类似`8f55d96b-8acc-4636-8cb8-76bf8abc2f57`。GUID算法通过网卡MAC地址、时间戳和随机数保证任意计算机在任意时间生成的字符串都是不同的，大部分编程语言都内置了GUID算法，可以自己预算出主键。

##### 联合主键

关系数据库实际上还允许通过多个字段唯一标识记录，即两个或更多的字段都设置为主键，这种主键被称为联合主键。

- 对于联合主键，允许一列有重复，只要不是所有主键列都重复即可
- 通过使用联合主键，可以使得关系表变得更加复杂

##### 小结

**主键**是关系表中记录的唯一标识。

主键的选取非常重要：

- 主键不要带有业务含义，而应该使用BIGINT自增或者GUID类型。
- 主键也不应该允许`NULL`。

可以使用多个列作为**联合主键**，但联合主键并不常用

#### 外键

#### 一对多

通过使用外键，可以实现表与表之间的联系

例如：

- 小明的`class_id`是`1`，因此，对应的`classes`表的记录是`id=1`的一班；
- 小红的`class_id`是`1`，因此，对应的`classes`表的记录是`id=1`的一班；
- 小白的`class_id`是`2`，因此，对应的`classes`表的记录是`id=2`的二班。

在`students`表中，通过`class_id`的字段，可以把数据与另一张表关联起来，这种列称为**外键**。

注：**外键**并不是通过**列名**实现的，而是通过**定义外键约束**实现的

#### 多对多

多对多关系实际上是通过两个一对多关系实现的，即通过一个**中间表**，关联两个一对多关系，就形成了多对多关系：

`teachers`表：

| id | name |
| --- | --- |
| 1 | 张老师 |
| 2 | 王老师 |
| 3 | 李老师 |
| 4 | 赵老师 |

`classes`表：

| id | name |
| --- | --- |
| 1 | 一班 |
| 2 | 二班 |

中间表`teacher_class`关联两个一对多关系：

| id | teacher_id | class_id |
| --- | --- | --- |
| 1 | 1 | 1 |
| 2 | 1 | 2 |
| 3 | 2 | 1 |
| 4 | 2 | 2 |
| 5 | 3 | 1 |
| 6 | 4 | 2 |

通过中间表`teacher_class`可知`teachers`到`classes`的关系：

- `id=1`的张老师对应`id=1,2`的一班和二班；
- `id=2`的王老师对应`id=1,2`的一班和二班；
- `id=3`的李老师对应`id=1`的一班；
- `id=4`的赵老师对应`id=2`的二班。

同理可知`classes`到`teachers`的关系：

- `id=1`的一班对应`id=1,2,3`的张老师、王老师和李老师；
- `id=2`的二班对应`id=1,2,4`的张老师、王老师和赵老师；

因此，通过中间表，我们就定义了一个“多对多”关系。

### 索引

**索引**是关系数据库中对某一列或多个列的值进行预排序的数据结构。

- 通过使用索引，可以让数据库系统不必扫描整个表，而是直接定位到符合条件的记录，这样就大大加快了查询速度。

下面举个例子，对`score`创建索引：

- 如果要经常根据`score`列进行查询，就可以对`score`列创建索引：

```
ALTER TABLE students
ADD INDEX idx_score (score);
```

使用`ADD INDEX idx_score (score)`就创建了一个

- 名称为`idx_score`
- 使用列`score`的索引。

  索引名称是任意的，索引如果有多列，可以在括号里依次写上，例如：

```
ALTER TABLE students
ADD INDEX idx_name_score (name, score);
```

#### 唯一索引

在设计关系数据表的时候，看上去唯一的列，例如身份证号、邮箱地址等，因为他们具有业务含义，因此不宜作为主键。

但是，这些列根据业务要求，又具有唯一性约束：即不能出现两条记录存储了同一个身份证号。这个时候，就可以给该列添加一个唯一索引。例如，我们假设`students`表的`name`不能重复：

```
ALTER TABLE students
ADD UNIQUE INDEX uni_name (name);
```

- 通过`UNIQUE`关键字我们就添加了一个唯一索引。

也可以只对某一列添加一个唯一约束而不创建唯一索引：

```
ALTER TABLE students
ADD CONSTRAINT uni_name UNIQUE (name);
```

这种情况下，`name`列没有索引，但仍然具有唯一性保证。

#### 小结

- 通过对数据库表创建索引，可以提高查询速度。
- 通过创建唯一索引，可以保证某一列的值具有唯一性。

### 查询数据

#### 基本查询

要查询数据库表的数据，我们使用如下的SQL语句：

```
SELECT * FROM <表名>
```

假设表名是`students`，要查询`students`表的所有行，我们用如下SQL语句：

```
SELECT * FROM students;
```

运行结果如下：

| id | name |
| --- | --- |
| 1 | 一班 |
| 2 | 二班 |
| 3 | 三班 |
| 4 | 四班 |

---

`SELECT`语句其实并不要求一定要有`FROM`子句。我们来试试下面的`SELECT`语句：

```
SELECT 100+200;
```

运行结果如下：

| 100 + 200 |
| --- |
| 300 |

- 上述查询会直接计算出表达式的结果。

虽然`SELECT`可以用作计算，但它并不是SQL的强项,不带`FROM`子句的`SELECT`语句有一个有用的用途:

- 就是用来判断**当前到数据库的连接是否有效**。许多检测工具会执行一条`SELECT 1;`来测试数据库连接。

##### 小结

使用SELECT查询的基本语句`SELECT * FROM <表名>`可以查询一个表的所有行和所有列的数据。

SELECT查询的结果是一个**二维表**。

#### 条件查询

##### where

SELECT语句可以通过`WHERE`条件来设定查询条件，查询结果是满足查询条件的记录。

例如，要指定条件“分数在80分或以上的学生”

- 写成`WHERE`条件就是`SELECT * FROM students WHERE score >= 80`。

其中，`WHERE`关键字后面的`score >= 80`就是条件。

- `score`是列名，该列存储了学生的成绩
- 因此，`score >= 80`就筛选出了指定条件的记录

实操如下：

```
SELECT * FROM students WHERE score >= 80;
```

运行结果：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 小明 | M | 90 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 5 | 2 | 小白 | F | 81 |
| 7 | 2 | 小林 | M | 85 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

因此，条件查询的语法就是：

```
SELECT * FROM <表名> WHERE <条件表达式>
```

##### and

条件表达式可以用`<条件1> AND <条件2>`表达满足条件1并且满足条件2。

例如，符合条件“分数在80分或以上”，并且还符合条件“男生”，把这两个条件写出来：

- 条件1：根据score列的数据判断：`score >= 80`；
- 条件2：根据gender列的数据判断：`gender = 'M'`，注意`gender`列存储的是字符串，需要用单引号括起来。

就可以写出`WHERE`条件：`score >= 80 AND gender = 'M'`：

实操如下：

```
SELECT * FROM students WHERE score >= 80 AND gender = 'M';
```

运行结果:

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 小明 | M | 90 |
| 3 | 1 | 小军 | M | 88 |
| 7 | 2 | 小林 | M | 85 |
| 9 | 3 | 小王 | M | 89 |

##### or

第二种条件是`<条件1> OR <条件2>`，表示满足条件1或者满足条件2。

例如，把上述`AND`查询的两个条件改为`OR`，查询结果就是

- “分数在80分或以上”
- “男生”

满足任意之一的条件即选出该记录

实操如下：

```
SELECT * FROM students WHERE score >= 80 OR gender = 'M';
```

运行如下：

| 88 |  |  |  |  |
| --- | --- | --- | --- | --- |
| 5 | 2 | 小白 | F | 81 |
| 6 | 2 | 小兵 | M | 55 |
| 7 | 2 | 小林 | M | 85 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

很显然`OR`条件要比`AND`条件宽松，返回的符合条件的记录也更多。

##### not

第三种条件是`NOT <条件>`，表示“不符合该条件”的记录。

例如，写一个“不是2班的学生”这个条件，可以

- 先写出“是2班的学生”：`class_id = 2`
- 再加上`NOT`：`NOT class_id = 2`：

实操如下：

```
SELECT * FROM students WHERE NOT class_id = 2;
```

运行如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 小明 | M | 90 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

上述`NOT`条件`NOT class_id = 2`其实等价于`class_id <> 2`，因此，`NOT`查询不是很常用。

##### （ ）

要组合三个或者更多的条件，就需要用小括号`()`表示如何进行条件运算。

例如，编写一个复杂的条件：分数在80以下或者90以上，并且是男生,代码如下：

```
SELECT * FROM students WHERE (score < 80 OR score > 90) AND gender = 'M';
```

运行结果：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 6 | 2 | 小兵 | M | 55 |

##### 优先级

如果不加括号，条件运算按照以下优先级：

- `NOT`
- `AND`
- `OR`

即`NOT`优先级最高，其次是`AND`，最后是`OR`。但加上括号可以改变优先级。

###### 常用的条件表达式

| 条件 | 表达式举例1 | 表达式举例2 | 说明 |
| --- | --- | --- | --- |
| 使用=判断相等 | score = 80 | name = ‘abc’ | 字符串需要用单引号括起来 |
| 使用>判断大于 | score > 80 | name > ‘abc’ | 字符串比较根据ASCII码，中文字符比较根据数据库设置 |
| 使用>=判断大于或相等 | score >= 80 | name >= ‘abc’ |  |
| 使用<判断小于 | score < 80 | name <= ‘abc’ |  |
| 使用<=判断小于或相等 | score <= 80 | name <= ‘abc’ |  |
| 使用<>判断不相等 | score <> 80 | name <> ‘abc’ |  |
| 使用LIKE判断相似 | name LIKE ‘ab%’ | name LIKE ‘%bc%’ | %表示任意字符，例如’ab%’将匹配’ab’，’abc’，’abcd’ |

##### 小练习

查询分数在60分(含)～90分(含)之间的学生可以使用的WHERE语句是哪些：

1. WHERE score >= 60 OR score <= 90
2. WHERE score >= 60 AND score <= 90
3. WHERE score IN (60, 90)
4. WHERE score BETWEEN 60 AND 90
5. WHERE 60 <= score <= 90

```
答案是2和4
```

#### 投影查询

##### 投影

使用`SELECT * FROM <表名> WHERE <条件>`可以选出表中的若干条记录。我们注意到返回的二维表结构和原表是相同的，即结果集的所有列与原表的所有列都**一一对应**。

如果我们**只希望返回某些列的数据**，而不是所有列的数据，我们可以用`SELECT 列1, 列2, 列3 FROM ...`，让结果集仅包含指定列。这种操作称为投影查询。

---

例如，从`students`表中返回`id`、`score`和`name`这三列：

```
SELECT id, score, name FROM students;
```

运行结果：

| id | score | name |
| --- | --- | --- |
| 1 | 90 | 小明 |
| 2 | 95 | 小红 |
| 3 | 88 | 小军 |
| 4 | 73 | 小米 |
| 5 | 81 | 小白 |
| 6 | 55 | 小兵 |
| 7 | 85 | 小林 |
| 8 | 91 | 小新 |
| 9 | 89 | 小王 |
| 10 | 88 | 小丽 |

这样返回的结果集就只包含了我们指定的列

- 并且**结果集的列的顺序和原表可以不一样**。

使用`SELECT 列1, 列2, 列3 FROM ...`时，还可以给每一列起个别名，这样，结果集的列名就可以与原表的列名不同。

- 它的语法是

```
SELECT 列1 别名1, 列2 别名2, 列3 别名3 FROM······
```

---

例如，以下`SELECT`语句将列名`score`重命名为`points`，而`id`和`name`列名保持不变：

```
SELECT id, score points, name FROM students;
```

| id | points | name |
| --- | --- | --- |
| 1 | 90 | 小明 |
| 2 | 95 | 小红 |
| 3 | 88 | 小军 |
| 4 | 73 | 小米 |
| 5 | 81 | 小白 |
| 6 | 55 | 小兵 |
| 7 | 85 | 小林 |
| 8 | 91 | 小新 |
| 9 | 89 | 小王 |
| 10 | 88 | 小丽 |

---

投影查询同样可以接`WHERE`条件，实现复杂的查询：

```
SELECT id, score points, name FROM students WHERE gender = 'M';
```

结果如下：

| id | points | name |
| --- | --- | --- |
| 1 | 90 | 小明 |
| 3 | 88 | 小军 |
| 6 | 55 | 小兵 |
| 7 | 85 | 小林 |
| 9 | 89 | 小王 |

##### 小结

使用`SELECT *`表示查询表的所有列

- 使用`SELECT 列1, 列2, 列3`则可以仅返回指定列，这种操作称为**投影**。
- `SELECT`语句可以对结果集的列进行**重命名**。

#### 排序

##### 升序（从小到大）

一般来说，查询结果集通常是按照`id`排序的，也就是根据主键排序。

- 我们可以加上`ORDER BY`子句，对数据进行排序

---

例如按照成绩从低到高进行排序：

```
SELECT id, name, gender, score FROM students ORDER BY score;
```

运行结果：

| id | name | gender | score |
| --- | --- | --- | --- |
| 6 | 小兵 | M | 55 |
| 4 | 小米 | F | 73 |
| 5 | 小白 | F | 81 |
| 7 | 小林 | M | 85 |
| 3 | 小军 | M | 88 |
| 10 | 小丽 | F | 88 |
| 9 | 小王 | M | 89 |
| 1 | 小明 | M | 90 |
| 8 | 小新 | F | 91 |
| 2 | 小红 | F | 95 |

##### 倒序

如果要反过来，按照成绩从高到底排序

- 我们可以加上`DESC`表示“倒序”：

```
SELECT id, name, gender, score FROM students ORDER BY score DESC;
```

结果如下：

| id | name | gender | score |
| --- | --- | --- | --- |
| 2 | 小红 | F | 95 |
| 8 | 小新 | F | 91 |
| 1 | 小明 | M | 90 |
| 9 | 小王 | M | 89 |
| 3 | 小军 | M | 88 |
| 10 | 小丽 | F | 88 |
| 7 | 小林 | M | 85 |
| 5 | 小白 | F | 81 |
| 4 | 小米 | F | 73 |
| 6 | 小兵 | M | 55 |

##### 二级排序

如果`score`列有相同的数据，要进一步排序，可以**继续添加列名**。

例如，使用`ORDER BY score DESC, gender`表示

- 先按`score`列倒序
- 如果有相同分数的，再按`gender`列排序：

实操如下：

```
SELECT id, name, gender, score FROM students ORDER BY score DESC, gender;
```

运行结果：

| id | name | gender | score |
| --- | --- | --- | --- |
| 2 | 小红 | F | 95 |
| 8 | 小新 | F | 91 |
| 1 | 小明 | M | 90 |
| 9 | 小王 | M | 89 |
| 10 | 小丽 | F | 88 |
| 3 | 小军 | M | 88 |
| 7 | 小林 | M | 85 |
| 5 | 小白 | F | 81 |
| 4 | 小米 | F | 73 |
| 6 | 小兵 | M | 55 |

**注：**默认的排序规则是`ASC`：“升序”，即从小到大。`ASC`可以省略，即下面良种写法效果一样

- `ORDER BY score ASC`
- `ORDER BY score`

如果有`WHERE`子句，那么`ORDER BY`子句要放到`WHERE`子句后面。

- 例如，查询一班的学生成绩，并按照倒序排序：

```
SELECT id, name, gender, score
FROM students
WHERE class_id = 1
ORDER BY score DESC;
```

##### 小结

- 使用`ORDER BY`可以对结果集进行排序；
- 可以对多列进行**升序**、**倒序**排序。

#### 分页查询

##### 分页

使用SELECT查询时，如果结果集数据量很大，比如几万行数据，放在一个页面显示的话数据量太大，不如分页显示，每次显示100条。

- 要实现分页功能，实际上就是从结果集中显示第1~~100条记录作为第1页，显示第101~~200条记录作为第2页，以此类推。
- 因此，分页实际上就是从结果集中“截取”出第M~N条记录。

这个查询可以通过`LIMIT <N-M> OFFSET <M>`子句实现。我们先把所有学生按照成绩从高到低进行排序：

```
SELECT id, name, gender, score FROM students ORDER BY score DESC;
```

| id | name | gender | score |
| --- | --- | --- | --- |
| 2 | 小红 | F | 95 |
| 8 | 小新 | F | 91 |
| 1 | 小明 | M | 90 |
| 9 | 小王 | M | 89 |
| 3 | 小军 | M | 88 |
| 10 | 小丽 | F | 88 |
| 7 | 小林 | M | 85 |
| 5 | 小白 | F | 81 |
| 4 | 小米 | F | 73 |
| 6 | 小兵 | M | 55 |

现在，我们把结果集分页，每页3条记录。要获取**第1页**的记录，可以使用`LIMIT 3 OFFSET 0`：

下面查询第1页：

```
SELECT id, name, gender, score
FROM students
ORDER BY score DESC
LIMIT 3 OFFSET 0;
```

运行结果如下：

| id | name | gender | score |
| --- | --- | --- | --- |
| 2 | 小红 | F | 95 |
| 8 | 小新 | F | 91 |
| 1 | 小明 | M | 90 |

上述查询`LIMIT 3 OFFSET 0`表示，对结果集从0号记录开始，最多取3条。注意SQL记录集的索引从0开始。

如果要查询**第2页**，那么我们只需要“跳过”头3条记录，也就是对结果集**从3号记录**开始查询，把`OFFSET`设定为3：

```
SELECT id, name, gender, score
FROM students
ORDER BY score DESC
LIMIT 3 OFFSET 3;
```

结果如下：

| id | name | gender | score |
| --- | --- | --- | --- |
| 9 | 小王 | M | 89 |
| 3 | 小军 | M | 88 |
| 10 | 小丽 | F | 88 |

类似的，查询**第3页**的时候，`OFFSET`应该设定为6:

```
SELECT id, name, gender, score
FROM students
ORDER BY score DESC
LIMIT 3 OFFSET 6;
```

查询**第4页**的时候，`OFFSET`应该设定为9:

```
SELECT id, name, gender, score
FROM students
ORDER BY score DESC
LIMIT 3 OFFSET 9;xxxxxxxxxx SELECT id, name, gender, scoreFROM studentsORDER BY score DESCLIMIT 3 OFFSET 9;-- 查询第4页
```

---

##### 技巧

可见，分页查询的关键在于

- 首先要确定每页需要显示的结果数量`pageSize`（这里是3）
- 然后根据当前页的索引`pageIndex`（从1开始），确定`LIMIT`和`OFFSET`应该设定的值：

总结出以下公式：

- `LIMIT`总是设定为`pageSize`，也就是每一页有多少条记录；
- `OFFSET`计算公式为`pageSize * (pageIndex - 1)`。

例如：每一页要包含4条记录，那么limit就是4

- 查询第1页是，就是LIMIT 4 OFFSET 0；
- 查询第2页是，就是LIMIT 4 OFFSET 4；
- 查询第3页是，就是LIMIT 4 OFFSET 8；
- 查询第4页是，就是LIMIT 4 OFFSET 12；
- 查询第5页是，就是LIMIT 4 OFFSET 16；

以此类推，这样就能正确查询出第N页的记录集啦

---

**注**：

`OFFSET`超过了查询的最大数量并不会报错，而是得到一个空的结果集。

#### 聚合查询

##### 计数

情景：

​ 假设我们要统计一张表的**数据量**，例如：想查询`students`表一共有多少条记录，难道必须用`SELECT * FROM students`查出来然后再数一数有多少行吗？

​ 显然不太可行，对于**统计总数**、**平均数**这类计算，SQL提供了专门的**聚合函数**

- 使用**聚合函数**进行查询，就是**聚合查询**，它可以快速获得结果。

仍然以查询`students`表一共有多少条记录为例，我们可以使用SQL内置的`COUNT()`函数查询：

```
SELECT COUNT(*) FROM students;
```

结果如下：

| COUNT(*) |
| --- |
| 10 |

**注：**

`COUNT(*)`表示查询所有列的行数，要注意聚合的计算结果虽然是一个数字，但查询的结果仍然是一个**二维表**

- 只是这个二维表只有一行一列
- 并且列名是`COUNT(*)`。

通常，使用聚合查询时，我们应该给列名设置一个别名，便于处理结果：

例如，使用聚合查询并设置结果集的列名为num:

```
SELECT COUNT(*) num FROM students;
```

结果如下：

| num |
| --- |
| 10 |

---

`COUNT(*)`和`COUNT(id)`实际上是一样的效果。

- 此外，聚合查询同样可以使用`WHERE`条件

因此我们可以方便地统计出有多少男生、多少女生、多少80分以上的学生等：

```
SELECT COUNT(*) boys FROM students WHERE gender = 'M';
```

结果如下：

| boys |
| --- |
| 5 |

---

##### 其他聚合函数

除了`COUNT()`函数外，SQL还提供了如下聚合函数：

| 函数 | 说明 |
| --- | --- |
| SUM | 计算某一列的合计值，该列必须为数值类型 |
| AVG | 计算某一列的平均值，该列必须为数值类型 |
| MAX | 计算某一列的最大值 |
| MIN | 计算某一列的最小值 |

注意

- `MAX()`和`MIN()`函数并不限于数值类型。
- 如果是字符类型，`MAX()`和`MIN()`会返回排序**最后**和排序**最前**的字符。

##### 平均数avg

要统计男生的平均成绩，我们用下面的聚合查询：

```
SELECT AVG(score) average FROM students WHERE gender = 'M';
```

```
SELECT AVG(score) average FROM students WHERE gender = 'M';
```

**注：**

要特别注意：如果聚合查询的`WHERE`条件没有匹配到任何行

- `COUNT()`会返回0
- `SUM()`、`AVG()`、`MAX()`和`MIN()`会返回`NULL`：

例如：

```
SELECT AVG(score) average FROM students WHERE gender = 'X';
```

匹配不到gender为X的数据，于是：

| average |
| --- |
| NULL |

##### 小练习1

每页3条记录，如何通过聚合查询获得总页数？

1. SELECT COUNT(*) / 3 FROM students;
2. SELECT FLOOR(COUNT(*) / 3) FROM students;
3. SELECT CEILING(COUNT(*) / 3) FROM students；

答案：选3.

##### 分组

如果我们要统计一班的学生数量，我们知道，可以用`SELECT COUNT(*) num FROM students WHERE class_id = 1;`。

- 那如果要继续统计二班、三班的学生数量，难道必须不断修改`WHERE`条件来执行`SELECT`语句吗？

对于聚合查询，SQL还提供了“**分组聚合**”的功能。

- 我们观察下面的聚合查询：按class_id分组:：

```
SELECT COUNT(*) num FROM students GROUP BY class_id;
```

结果如下：

| num |
| --- |
| 4 |
| 3 |
| 3 |

执行这个查询，`COUNT()`的结果不再是一个，而是3个

- 这是因为，`GROUP BY`子句指定了按`class_id`分组
- 因此，执行该`SELECT`语句时，会把`class_id`相同的列**先分组**，再**分别计算**
- 于是得到了3行结果。

但是这3行结果分别是哪三个班级的，不好看出来，所以我们可以把`class_id`列也放入结果集中：

**按class_id分组:**

```
SELECT class_id, COUNT(*) num FROM students GROUP BY class_id;
```

结果如下：

| class_id | num |
| --- | --- |
| 1 | 4 |
| 2 | 3 |
| 3 | 3 |

- 这下结果集就可以一目了然地看出各个班级的学生人数。

**重点**：**我们再试试把`name`放入结果集：**

```
SELECT name, class_id, COUNT(*) num FROM students GROUP BY class_id;
```

结果如下：

| name | class_id | num |
| --- | --- | --- |
| NULL | 1 | 4 |
| NULL | 2 | 3 |
| NULL | 3 | 3 |

！！！可以看到，执行这条查询我们会得到一个语法错误

- 因为在任意一个分组中，只有`class_id`都相同，`name`是不同的
- SQL引擎不能把多个`name`的值放入一行记录中
- 因此，聚合查询的列中，只能放入分组的列。

---

也可以使用多个列进行分组。例如，我们想统计各班的男生和女生人数：

```
SELECT class_id, gender, COUNT(*) num FROM students GROUP BY class_id, gender;
```

结果如下：

| class_id | gender | num |
| --- | --- | --- |
| 1 | M | 2 |
| 1 | F | 2 |
| 2 | F | 1 |
| 2 | M | 2 |
| 3 | F | 2 |
| 3 | M | 1 |

- 上述查询结果集一共有6条记录，分别对应各班级的男生和女生人数

---

##### 小练习2

- 使用一条SELECT查询查出每个班级的平均分：

```
SELECT AVG(score) average FROM students GROUP BY class_id;
```

结果：

| average |
| --- |
| 86.5 |
| 73.66666666666667 |
| 89.33333333333333 |

- 使用一条SELECT查询查出每个班级男生和女生的平均分：

  ```
  SELECT class_id,gender,avg(score)
  FROM students
  GROUP BY class_id,gender;
  ```

**细节：**

- 第一行的class_id和gender相当于是在表里找这两列，所以必须是已经存在的
- class_id和gender之间用”**，**“隔开
- 每一个分语句之间用**空格**隔开（换行不影响）
- 最后一行就是根据班级**和**性别来分组：也是用”**，**“隔开

结果如下：

| class_id | gender | average |
| --- | --- | --- |
| 1 | M | 89 |
| 1 | F | 84 |
| 2 | F | 81 |
| 2 | M | 70 |
| 3 | F | 89.5 |
| 3 | M | 89 |

##### 小结

使用SQL提供的**聚合查询**，我们可以通过**函数**，方便地计算

- 总数count
- 合计值sum
- 平均值avg
- 最大值max
- 最小值min

#### 多表查询

SELECT查询不但可以从一张表查询数据，还可以从多张表同时查询数据。查询多张表的语法是：

```
SELECT * FROM <表1> <表2>
```

例如，同时从`students`表和`classes`表的“乘积”查询数据，可以这么写：

```
SELECT * FROM students, classes;
```

这种一次查询两个表的数据，查询的结果也是一个二维表

- 它是`students`表和`classes`表的“乘积”
- 即`students`表的每一行与`classes`表的每一行都两两拼在一起返回
- 结果集的**列数**是`students`表和`classes`表的**列数之和**
- 而**行数**则是`students`表和`classes`表的**行数之积**

---

值得一提的是，上述查询的结果集有两列`id`和两列`name`

- 两列`id`是因为其中一列是`students`表的`id`
- 而另一列是`classes`表的`id`
- 但是在结果集中，不好区分
- 两列`name`同理

要解决这个问题，我们仍然可以利用投影查询的“**设置列的别名**”来给两个表各自的`id`和`name`列**起别名**：

```
SELECT
    students.id sid,
    students.name,
    students.gender,
    students.score,
    classes.id cid,
    classes.name cname
FROM students, classes;
```

多表查询时，要使用`表名.列名`这样的方式来引用列和设置别名，这样就避免了结果集的列名重复问题。

- 但是，用`表名.列名`这种方式列举两个表的所有列实在是很麻烦
- 所以SQL还允许给**表**设置一个别名，让我们在投影查询中引用起来稍微简洁一点：

```
    s.id sid,
    s.name,
    s.gender,
    s.score,
    c.id cid,
    c.name cname
FROM students s, classes c;
```

**重点**：从最后一行我们可以看到：

- `FROM`子句给表设置别名的语法是`FROM <表名1> <别名1>, <表名2> <别名2>`
- 这样我们用别名`s`和`c`分别表示`students`表和`classes`表。

---

此外，多表查询也是可以添加`WHERE`条件的

```
SELECT
    s.id sid,
    s.name,
    s.gender,
    s.score,
    c.id cid,
    c.name cname
FROM students s, classes c
WHERE s.gender = 'M' AND c.id = 1;
```

结果如下：

| sid | name | gender | score | cid | cname |
| --- | --- | --- | --- | --- | --- |
| 1 | 小明 | M | 90 | 1 | 一班 |
| 3 | 小军 | M | 88 | 1 | 一班 |
| 6 | 小兵 | M | 55 | 1 | 一班 |
| 7 | 小林 | M | 85 | 1 | 一班 |
| 9 | 小王 | M | 89 | 1 | 一班 |

这个查询的结果集每行记录都满足条件`s.gender = 'M'`和`c.id = 1`。添加`WHERE`条件后结果集的数量大大减少了。

##### 小结

使用多表查询可以获取**M x N**行记录；

多表查询的结果集可能非常巨大，要小心使用。

#### 连接查询

连接查询是另一种类型的多表查询。连接查询对多个表进行JOIN运算，简单地说，就是先确定一个主表作为结果集，然后，把其他表的行有选择性地“连接”在主表结果集上。

选出所有学生：

```
SELECT s.id, s.name, s.class_id, s.gender, s.score
FROM students s;
```

结果如下：

| id | name | class_id | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 小明 | 1 | M | 90 |
| 2 | 小红 | 1 | F | 95 |
| 3 | 小军 | 1 | M | 88 |
| 4 | 小米 | 1 | F | 73 |
| 5 | 小白 | 2 | F | 81 |
| 6 | 小兵 | 2 | M | 55 |
| 7 | 小林 | 2 | M | 85 |
| 8 | 小新 | 3 | F | 91 |
| 9 | 小王 | 3 | M | 89 |
| 10 | 小丽 | 3 | F | 88 |

假设我们希望结果集同时包含所在班级的名称，上面的结果集只有`class_id`列，缺少对应班级的`name`列。

现在问题来了，存放班级名称的`name`列存储在`classes`表中，只要根据`students`表的`class_id`，找到`classes`表对应的行，再取出`name`列，就可以获得班级名称。

这时，连接查询就派上了用场。我们先使用最常用的一种内连接——**INNER JOIN**来实现：

选出所有学生，同时返回班级名称：

```
SELECT s.id, s.name, s.class_id, c.name class_name, s.gender, s.score
FROM students s
INNER JOIN classes c
ON s.class_id = c.id;
```

结果如下：

| id | name | class_id | class_name | gender | score |
| --- | --- | --- | --- | --- | --- |
| 1 | 小明 | 1 | 一班 | M | 90 |
| 2 | 小红 | 1 | 一班 | F | 95 |
| 3 | 小军 | 1 | 一班 | M | 88 |
| 4 | 小米 | 1 | 一班 | F | 73 |
| 5 | 小白 | 2 | 二班 | F | 81 |
| 6 | 小兵 | 2 | 二班 | M | 55 |
| 7 | 小林 | 2 | 二班 | M | 85 |
| 8 | 小新 | 3 | 三班 | F | 91 |
| 9 | 小王 | 3 | 三班 | M | 89 |
| 10 | 小丽 | 3 | 三班 | F | 88 |

**INNER JOIN查询的写法是：**

1. 先确定主表，仍然使用`FROM <表1>`的语法；
2. 再确定需要连接的表，使用`INNER JOIN <表2>`的语法；
3. 然后确定连接条件，使用`ON <条件...>`，这里的条件是`s.class_id = c.id`，表示`students`表的`class_id`列与`classes`表的`id`列相同的行需要连接；
4. 可选：加上`WHERE`子句、`ORDER BY`等子句。

使用别名不是必须的，但可以更好地简化查询语句。

---

那什么是内连接（INNER JOIN）呢？先别着急，有内连接（INNER JOIN）就有外连接（OUTER JOIN）。我们把内连接查询改成外连接查询，看看效果：

使用OUTER JOIN：

```
SELECT s.id, s.name, s.class_id, c.name class_name, s.gender, s.score
FROM students s
RIGHT OUTER JOIN classes c
ON s.class_id = c.id;
```

| id | name | class_id | class_name | gender | score |
| --- | --- | --- | --- | --- | --- |
| 1 | 小明 | 1 | 一班 | M | 90 |
| 2 | 小红 | 1 | 一班 | F | 95 |
| 3 | 小军 | 1 | 一班 | M | 88 |
| 4 | 小米 | 1 | 一班 | F | 73 |
| 5 | 小白 | 2 | 二班 | F | 81 |
| 6 | 小兵 | 2 | 二班 | M | 55 |
| 7 | 小林 | 2 | 二班 | M | 85 |
| 8 | 小新 | 3 | 三班 | F | 91 |
| 9 | 小王 | 3 | 三班 | M | 89 |
| 10 | 小丽 | 3 | 三班 | F | 88 |
| NULL | NULL | NULL | 四班 | NULL | NULL |

执行上述RIGHT OUTER JOIN可以看到，和INNER JOIN相比，RIGHT OUTER JOIN多了一行，多出来的一行是“四班”，但是，学生相关的列如`name`、`gender`、`score`都为`NULL`。

这也容易理解，因为根据`ON`条件`s.class_id = c.id`，`classes`表的id=4的行正是“四班”，但是，`students`表中并不存在class_id=4的行。

有RIGHT OUTER JOIN，就有LEFT OUTER JOIN，以及FULL OUTER JOIN。它们的区别是：

INNER JOIN只返回同时存在于两张表的行数据，由于`students`表的`class_id`包含1，2，3，`classes`表的`id`包含1，2，3，4，所以，INNER JOIN根据条件`s.class_id = c.id`返回的结果集仅包含1，2，3。

RIGHT OUTER JOIN返回右表都存在的行。如果某一行仅在右表存在，那么结果集就会以`NULL`填充剩下的字段。

LEFT OUTER JOIN则返回左表都存在的行。如果我们给students表增加一行，并添加class_id=5，由于classes表并不存在id=5的行，所以，LEFT OUTER JOIN的结果会增加一行，对应的`class_name`是`NULL`：

- 先增加一列class_id=5: INSERT INTO students (class_id, name, gender, score) values (5, ‘新生’, ‘M’, 88);
- 使用LEFT OUTER JOIN

```
SELECT s.id, s.name, s.class_id, c.name class_name, s.gender, s.score
FROM students s
LEFT OUTER JOIN classes c
ON s.class_id = c.id;
```

结果如下：

| id | name | class_id | class_name | gender | score |
| --- | --- | --- | --- | --- | --- |
| 1 | 小明 | 1 | 一班 | M | 90 |
| 2 | 小红 | 1 | 一班 | F | 95 |
| 3 | 小军 | 1 | 一班 | M | 88 |
| 4 | 小米 | 1 | 一班 | F | 73 |
| 5 | 小白 | 2 | 二班 | F | 81 |
| 6 | 小兵 | 2 | 二班 | M | 55 |
| 7 | 小林 | 2 | 二班 | M | 85 |
| 8 | 小新 | 3 | 三班 | F | 91 |
| 9 | 小王 | 3 | 三班 | M | 89 |
| 10 | 小丽 | 3 | 三班 | F | 88 |
| 11 | 新生 | 5 | NULL | M | 88 |

---

最后，我们使用FULL OUTER JOIN，它会把两张表的所有记录全部选择出来，并且，自动把对方不存在的列填充为NULL：

使用FULL OUTER JOIN

```
SELECT s.id, s.name, s.class_id, c.name class_name, s.gender, s.score
FROM students s
FULL OUTER JOIN classes c
ON s.class_id = c.id;
```

结果如下:

| id | name | class_id | class_name | gender | score |
| --- | --- | --- | --- | --- | --- |
| 1 | 小明 | 1 | 一班 | M | 90 |
| 2 | 小红 | 1 | 一班 | F | 95 |
| 3 | 小军 | 1 | 一班 | M | 88 |
| 4 | 小米 | 1 | 一班 | F | 73 |
| 5 | 小白 | 2 | 二班 | F | 81 |
| 6 | 小兵 | 2 | 二班 | M | 55 |
| 7 | 小林 | 2 | 二班 | M | 85 |
| 8 | 小新 | 3 | 三班 | F | 91 |
| 9 | 小王 | 3 | 三班 | M | 89 |
| 10 | 小丽 | 3 | 三班 | F | 88 |
| 11 | 新生 | 5 | NULL | M | 88 |
| NULL | NULL | NULL | 四班 | NULL | NULL |

对于这么多种JOIN查询，到底什么使用应该用哪种呢？其实我们用图来表示结果集就一目了然了。

假设查询语句是：

```
SELECT ... FROM tableA ??? JOIN tableB ON tableA.column1 = tableB.column2;
```

我们把tableA看作左表，把tableB看成右表，那么INNER JOIN是选出两张表都存在的记录：

![inner-join](./images/01.webp)

LEFT OUTER JOIN是选出左表存在的记录：

![left-outer-join](./images/02.webp)

RIGHT OUTER JOIN是选出右表存在的记录：

![right-outer-join](./images/03.webp)

FULL OUTER JOIN则是选出左右表都存在的记录：

![full-outer-join](./images/04.webp)

##### 小结

JOIN查询需要先确定主表，然后把另一个表的数据“附加”到结果集上；

INNER JOIN是最常用的一种JOIN查询,它的语法是:

```
SELECT ...
FROM <表1>
INNER JOIN <表2>
ON <条件...>
```

- JOIN查询仍然可以使用`WHERE`条件和`ORDER BY`排序。

### 修改 数据

关系数据库的基本操作就是增删改查，即CRUD：Create、Retrieve、Update、Delete。其中，对于查询，我们已经详细讲述了`SELECT`语句的详细用法。

而对于增、删、改，对应的SQL语句分别是：

- INSERT：插入新记录；
- UPDATE：更新已有记录；
- DELETE：删除已有记录。

### insert

当我们需要向数据库表中插入一条新记录时，就必须使用`INSERT`语句。

#### 语法

`INSERT`语句的基本语法是：

```
INSERT INTO <表名> (字段1, 字段2, ...) VALUES (值1, 值2, ...);
```

例如，我们向`students`表插入一条新记录，先列举出需要插入的字段名称，然后在`VALUES`子句中依次写出对应字段的值：

例如：添加一条新记录：

```
INSERT INTO students (class_id, name, gender, score) VALUES (2, '大牛', 'M', 80);
-- 查询并观察结果:
SELECT * FROM students;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 小明 | M | 90 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 5 | 2 | 小白 | F | 81 |
| 6 | 2 | 小兵 | M | 55 |
| 7 | 2 | 小林 | M | 85 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |
| 11 | 2 | 大牛 | M | 80 |

可见，增加了一行字段 也就是第11行

可以注意到我们并没有列出`id`字段，也没有列出`id`字段对应的值，这是因为`id`字段是一个**自增**主键，它的值可以由数据库自己推算出来。此外，如果一个字段有默认值，那么在`INSERT`语句中也可以不出现。

---

注：

- 字段顺序不必和数据库表的字段顺序一致，但值的顺序必须和字段顺序一致。
- 也就是说，可以写`INSERT INTO students (score, gender, name, class_id) ...`
- 但是对应的`VALUES`就得变成`(80, 'M', '大牛', 2)`。

还可以一次性添加多条记录，只需要在`VALUES`子句中指定多个记录值，每个记录是由`(...)`包含的一组值：

例如：

```
INSERT INTO students (class_id, name, gender, score) VALUES
  (1, '大宝', 'M', 87),
  (2, '二宝', 'M', 81);
--查看一下插入后的数据
SELECT * FROM students;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 小明 | M | 90 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 5 | 2 | 小白 | F | 81 |
| 6 | 2 | 小兵 | M | 55 |
| 7 | 2 | 小林 | M | 85 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |
| 11 | 2 | 大牛 | M | 80 |
| 12 | 1 | 大宝 | M | 87 |
| 13 | 2 | 二宝 | M | 81 |

#### 小结

使用`INSERT`，我们就可以一次向一个表中插入**一条**或**多条**记录。

### update

若要更新数据库表中的记录，我们就必须使用`UPDATE`语句。

#### 语法

`UPDATE`语句的基本语法是：

```
UPDATE <表名> SET 字段1=值1, 字段2=值2, ... WHERE ...;
```

例如，我们想更新`students`表`id=1`的记录的`name`和`score`这两个字段

- 先写出`UPDATE students SET name='大牛', score=66`
- 然后在`WHERE`子句中写出需要更新的行的筛选条件`id=1`

更新id=1的记录如下：

```
UPDATE students SET name='大牛', score=66 WHERE id=1;
-- 查询并观察结果:
SELECT * FROM students WHERE id=1;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 大牛 | M | 66 |

---

注意到`UPDATE`语句的`WHERE`条件和`SELECT`语句的`WHERE`条件其实是一样的，因此完全可以一次更新多条记录：

例如更新id=5,6,7的记录：

```
UPDATE students SET name='小牛'，score=77
WHERE id >=5 AND id <=7;
-- 查询并观察结果:
SELECT * FROM students;
```

结果如下:

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 大牛 | M | 66 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 5 | 2 | 小牛 | F | 77 |
| 6 | 2 | 小牛 | M | 77 |
| 7 | 2 | 小牛 | M | 77 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

---

在`UPDATE`语句中，更新字段时可以使用**表达式**。

- 例如，把所有80分以下的同学的成绩加10分：

```
UPDATE students SET score=score+10
WHERE score<=80;
-- 查询并观察结果:
SELECT * FROM students;
```

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 1 | 1 | 大牛 | M | 76 |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 83 |
| 5 | 2 | 小牛 | F | 87 |
| 6 | 2 | 小牛 | M | 87 |
| 7 | 2 | 小牛 | M | 87 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

其中，`SET score=score+10`就是给当前行的`score`字段的值加上了10。

#### 没有匹配的记录时

如果`WHERE`条件没有匹配到任何记录，`UPDATE`语句不会报错，也不会有任何记录被更新。例如：

更新id=999的记录：

```
UPDATE students SET score=100 WHERE id=999;
-- 查询并观察结果:
SELECT * FROM students;
```

---

#### 注意！

最后，要特别小心的是，`UPDATE`语句可以没有`WHERE`条件，例如：

```
UPDATE students SET score=60;
```

这时，整个表的所有记录都会被更新**！！！**

所以，在执行`UPDATE`语句时要非常小心，最好先用`SELECT`语句来测试`WHERE`条件是否筛选出了期望的记录集，然后再用`UPDATE`更新。

### delete

若要删除数据库表中的记录，我们可以使用`DELETE`语句。

#### 语法

`DELETE`语句的基本语法是：

```
DELETE FROM <表名> WHERE ...;
```

例如，我们想删除`students`表中`id=1`的记录，就需要这么写：

```
DELETE FROM students WHERE id=1;
-- 查询并观察结果:
SELECT * FROM students;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 5 | 2 | 小白 | F | 81 |
| 6 | 2 | 小兵 | M | 55 |
| 7 | 2 | 小林 | M | 85 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

注意到`DELETE`语句的`WHERE`条件也是用来筛选需要删除的行，因此和`UPDATE`类似，`DELETE`语句也可以一次删除多条记录：

删除id=5,6,7的记录：

```
DELETE FROM students WHERE id>=5 AND id<=7;
-- 查询并观察结果:
SELECT * FROM students;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

#### 没有匹配结果时

如果`WHERE`条件没有匹配到任何记录，`DELETE`语句不会报错，也不会有任何记录被删除。例如：

删除id=999的记录：

```
DELETE FROM students WHERE id=999;
-- 查询并观察结果:
SELECT * FROM students;
```

结果如下：

| id | class_id | name | gender | score |
| --- | --- | --- | --- | --- |
| 2 | 1 | 小红 | F | 95 |
| 3 | 1 | 小军 | M | 88 |
| 4 | 1 | 小米 | F | 73 |
| 8 | 3 | 小新 | F | 91 |
| 9 | 3 | 小王 | M | 89 |
| 10 | 3 | 小丽 | F | 88 |

---

#### 注意！

最后，要特别小心的是，和`UPDATE`类似，不带`WHERE`条件的`DELETE`语句会删除整个表的数据：

```
DELETE FROM students;
```

这时，**整个表的所有记录都会被删除**。所以，在执行`DELETE`语句时也要非常小心

- 最好**先用`SELECT`语句来测试`WHERE`条件是否筛选出了期望的记录集**
- 然后**再用`DELETE`删除**。

##
