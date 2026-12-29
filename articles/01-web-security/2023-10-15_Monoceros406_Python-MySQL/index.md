---
title: Python-MySQL
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/15/Python-MySQL
published_at: '2023-10-15'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Python
summary: 'Python-MySQL1234567import sqlite3conn=sqlite3.connect(''*.db'')cursor=conn.cursor()cursor.execute(''...'') #SQL语句cursor.close()conn.commit()
  #提交事务conn.close() 查询信息1...'
license: 版权归原作者所有
content_hash: sha256:ec2dc781a7a93dec06eafb269a00640868e0bd850af475bc9c2b68dc8212fd6d
---

> **原文标题**：Python-MySQL
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/15/Python-MySQL>
> **发布日期**：2023-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```python
import sqlite3
conn=sqlite3.connect('*.db')
cursor=conn.cursor()
cursor.execute('...') #SQL语句
cursor.close()
conn.commit() #提交事务
conn.close()
```

## 查询信息

```python
result1=cursor.fetchone() #返回下一条数据
result2=cursor.fetchmany(size) #返回size个数据
result3=cursor.fetchall() #返回所有数据
    #例如[(1,'MRSOFT'),(2,'Andy'),(3,'...')]
```

## 占位符

```python
cursor.execute('select * from user where id > ?',(1,))
```

```python
import pymysql
db=pymysql.connect("主机名/IP","用户名","密码","数据库名称",...)
    #可选参数：charset
cursor=db.cursor()
cursor.execute("...")
data=cursor.fetchone()
...
db.ping(reconnect=True) #如果断开则重连
db.close()
```

## 批量操作

```python
data=[(...),...]
try:
    cursor.executemany("insert into books(...)values(%s,...)",data)
    db.commit()
except:
    db.rollback()
```
