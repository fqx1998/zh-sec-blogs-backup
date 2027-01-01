---
title: MYSQL备份脚本(支持备份多个数据库)
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/a21a6de5
published_at: '2020-04-28'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 数据库
- hihi007
- hihi007's Blog
summary: 用于备份MYSQL数据库的备份脚本，支持备份多个数据库，注意的是数据库需要统一的前缀。没有什么废话详情查看下面内容。
license: 版权归原作者所有
content_hash: sha256:014ed7a6060c6a203c5dfa19ab2a3169f8bdd5d37971d80da341d809648249e0
---

> **原文标题**：MYSQL备份脚本(支持备份多个数据库)
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/a21a6de5>
> **发布日期**：2020-04-28 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2020-04-28Updated2020-04-28Words233Reading2m

**用于备份MYSQL数据库的备份脚本，支持备份多个数据库，注意的是数据库需要统一的前缀。没有什么废话详情查看下面内容。**

```yaml
#!/usr/bin/env bash
# Date    : 2020-04-28 18:33:57
# Author  : master (master95271@protonmail.com)
# Link    : https://www.gov-cn.cn/about
# Introduction: MYSQL Database Backup Script
# PS: Database with multiple uniform prefixes can be backed up, for example: prod_sql1, prod_sql2

MYSQL_HOST="mysql_ip"
MYSQL_USER="backup_user"
MYSQL_PWD="user_passwd"
MYSQL_DB="backup_databases"

gzip="/bin/gzip -9 "
date=`/bin/date '+%Y%m%d-%H%M'`
bakdir="/data/mysql_backup/"

if ! which gzip &>/dev/null; then yum install -y gzip;fi

if [ ! -d "$bakdir" ];then
  mkdir -p "$bakdir"
fi

for db_name in `mysql -h${MYSQL_HOST} -u${MYSQL_USER} -p${MYSQL_PWD} -e "show databases;" | grep ${MYSQL_DB}`
do
    mysqldump -h${MYSQL_HOST} -u${MYSQL_USER} -p${MYSQL_PWD} $db_name | $gzip > $bakdir/$db_name-$date.sql.gz
done

# Delete more than 10 days
/usr/bin/find ${bakdir} -mtime +10  -exec rm -rf {} \;

echo "Done..."
```
