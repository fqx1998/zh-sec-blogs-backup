---
title: 解决 mysql_config not found 的问题
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/5.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 在我使用 pip install MySQL-python 安装 mysqldb 的时候，就出现了下面的问题
license: 版权归原作者所有
content_hash: sha256:824a98e76418ad5125d73dde951bb9f8ef59fc801de9a05dd2dfc6c0a4e72c74
---

> **原文标题**：解决 mysql_config not found 的问题
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/5.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 问题

在我使用 `pip install MySQL-python` 安装 `mysqldb` 的时候，就出现了下面的问题

```
sh: mysql_config: command not found
Traceback (most recent call last):
  File "setup.py", line 15, in <module>
    metadata, options = get_config()
  File "/usr/lib/python2.5/MySQL-python-1.2.3/setup_posix.py", line 43, in get_config
    libs = mysql_config("libs_r")
  File "/usr/lib/python2.5/MySQL-python-1.2.3/setup_posix.py", line 24, in mysql_config
    raise EnvironmentError("%s not found" % (mysql_config.path,))
EnvironmentError: mysql_config not found
```

目测一下错误提示，是因为 `mysql_config` 在环境中没有找到，但是这个时候我们已经是成功安装 MySQL 的了，我们可以使用下面的代码进行问题的解决

## 解决

通过 `apt-get` 安装 MySQL 的几个库即可解决

测试通过的系统 Debian 7 / 8

```
apt-get install -y libmysqlclient-dev
```

安装完后，重新运行一次 `pip install MySQL-python` 即可安装成功！
