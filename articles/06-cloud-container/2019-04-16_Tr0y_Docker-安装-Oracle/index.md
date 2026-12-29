---
title: Docker 安装 Oracle
author: Tr0y
blog_name: Tr0y's Blog
blog_url: https://www.tr0y.wang/
source_url: https://www.tr0y.wang/2019/04/16/%E7%94%A8Docker%E5%AE%89%E8%A3%85Oracle
published_at: '2019-04-16'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Tr0y
- Hexo
- Blog
- 博客
- 信息安全
- Linux
- Docker
- Oracle
summary: Oracle 用 Docker 来安装很方便，其他的都麻烦，不省心。但是也有一些坑要踩，故有此文。
license: 版权归原作者所有
content_hash: sha256:ef52c0c761911e71e24a0941241ca6215cf418a071c582d3cbdbae21345dca79
---

> **原文标题**：Docker 安装 Oracle
> **作者 / 博客**：Tr0y（[Tr0y's Blog](https://www.tr0y.wang/)）
> **原文链接**：<https://www.tr0y.wang/2019/04/16/%E7%94%A8Docker%E5%AE%89%E8%A3%85Oracle>
> **发布日期**：2019-04-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Oracle 用 Docker 来安装很方便，其他的都麻烦，不省心。但是也有一些坑要踩，故有此文。

## 安装 Oracle

Docker 自行安装

下载镜像：
`docker pull sath89/oracle-12c`
镜像较大，速度较慢，建议[换源加速](https://cr.console.aliyun.com/cn-qingdao/instances/mirrors)：

![](./images/01.webp)

安装完后启动：

```apache
docker run --name myoracle -d -p 8080:8080 -p 1521:1521 -v /docker_data/oracle:/u01/app/oracle sath89/oracle-12c
```

参数解释如下：

1. `--name`：容器名字
2. `-d`：后台运行容器，并返回容器ID；
3. `-p`：端口映射，`本机:容器`
4. `-v`：挂载本地目录，将数据保留在本机来达到数据持久化的目的，要不每次起的容器都是全新的。`本机:容器`

容器需要初始化，通过 `docker logs -f myoracle` 来查看进度。出现最底下的 `Database ready to use. Enjoy! ;)` 后代表初始化成功。

接下来进入容器：`su oracle`，连接 Oracle：`$ORACLE_HOME/bin/sqlplus / as sysdba`

新建一个表测试一下数据持久化：

```lua
create table student (
   xh number(4), -- 学号
   xm varchar2(20), -- 姓名
   sex char(2), -- 性别
   birthday date, -- 出生日期
   sal number(7,2) -- 奖学金
);
```

退出容器后，停止并删除容器：`docker stop myoracle; docker rm myoracle`

接下来再起一次，`docker logs -f myoracle` 会显示：

```pgsql
found files in /u01/app/oracle/oradata Using them instead of initial database
ORACLE instance started.

Total System Global Area  629145600 bytes
Fixed Size		    2927528 bytes
Variable Size		  306185304 bytes
Database Buffers	  314572800 bytes
Redo Buffers		    5459968 bytes
Database mounted.
Database opened.
Starting web management console

PL/SQL procedure successfully completed.

[IMPORT] Not a first start, SKIPPING Import from Volume '/docker-entrypoint-initdb.d'
[IMPORT] If you want to enable import at any state - add 'IMPORT_FROM_VOLUME=true' variable

Database ready to use. Enjoy! ;)
```

没有再初始化了。进入数据库看看：

```oxygene
SQL> select count(*) from student;

  COUNT(*)
----------
	 0
```

证明数据已经可以持久化，安装完成！

来呀快活呀

![](./images/02.webp)
