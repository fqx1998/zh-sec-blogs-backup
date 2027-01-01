---
title: Shell脚本创建PostgreSQL用户及数据库
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/e4194eb6
published_at: '2017-11-03'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 数据库
- Shell
- hihi007
- hihi007's Blog
summary: PostgreSQL官方文档 PostgreSQL-10PostgreSQL中文手册 PostgreSQL-10PostgreSQL常见问题手册FAQ [Shell]创建PostgreSQL用户及数据库 Shell脚本内容 请注意：（以下脚本存在一些变量，请根据实际情况使用或修改）12345678
license: 版权归原作者所有
content_hash: sha256:e570eb132f5d61f142afe9274413c6dbbd7a0e8c9ccf6cdd93179b146c0dbbd2
---

> **原文标题**：Shell脚本创建PostgreSQL用户及数据库
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/e4194eb6>
> **发布日期**：2017-11-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2017-11-03Updated2020-04-06Words372Reading3m

PostgreSQL官方文档 [PostgreSQL-10](https://www.postgresql.org/docs/10/index.html)
PostgreSQL中文手册 [PostgreSQL-10](http://www.postgres.cn/docs/10/)
PostgreSQL常见问题手册[FAQ](http://www.postgres.cn/v2/document/faq)

---

## [Shell]创建PostgreSQL用户及数据库

### Shell脚本内容

**请注意：（以下脚本存在一些变量，请根据实际情况使用或修改）**

```
#!/bin/bash
# Create a Database Script by PostgreSQL.

DB_HOST="postgresql.com"
ADMIN_USER="postgres"
ADMIN_PASS="17s1x02kk^s"
ADMIN_DB="postgres"

DEST_USER="test_user"
DEST_PASS="98kav1xz452@"
DEST_DATABASE="test_db"

psql -U $ADMIN_USER -W $ADMIN_PASS -h $DB_HOST -d $ADMIN_DATABASE << EOF 2>/dev/null
export PGPASSWORD=$ADMIN_PASS
psql -U $ADMIN_USER -h $DB_HOST -d $ADMIN_DB << EOF
CREATE USER ${DEST_USER} WITH PASSWORD '${DEST_PASS}';
CREATE DATABASE $DEST_DATABASE;
GRANT ALL PRIVILEGES ON DATABASE $DEST_DATABASE TO ${DEST_USER};
ALTER SCHEMA public OWNER to ${DEST_USER};
alter database $DEST_DATABASE set timezone='PRC';
EOF
```

### 脚本详情讲解

**请注意：（该脚本每次执行都需要修改创建的用户及密码数据库等信息，你可以通过输入赋值到变量进行创建操作）**

```
#!/bin/bash
# Create a Database Script by PostgreSQL.

DB_HOST="postgresql.com"  #远程数据库地址
ADMIN_USER="postgres"  #管理用户
ADMIN_PASS="17s1x02kk^s"  #管理用户密码
ADMIN_DB="postgres"  #管理数用户据库

DEST_USER="test_user"  #需要创建的用户名
DEST_PASS="98kav1xz452@"  #创建用户名密码
DEST_DATABASE="test_db"  #创建数据库

psql -U $ADMIN_USER -W $ADMIN_PASS -h $DB_HOST -d $ADMIN_DATABASE << EOF 2>/dev/null
export PGPASSWORD=$ADMIN_PASS
psql -U $ADMIN_USER -h $DB_HOST -d $ADMIN_DB << EOF
CREATE USER ${DEST_USER} WITH PASSWORD '${DEST_PASS}';
CREATE DATABASE $DEST_DATABASE;
GRANT ALL PRIVILEGES ON DATABASE $DEST_DATABASE TO ${DEST_USER};
ALTER SCHEMA public OWNER to ${DEST_USER};
alter database $DEST_DATABASE set timezone='PRC';
EOF
```

More Info: [PostgreSQL](https://www.postgres.cn/)
