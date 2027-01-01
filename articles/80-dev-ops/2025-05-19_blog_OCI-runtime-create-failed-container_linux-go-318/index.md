---
title: 'OCI runtime create failed: container_linux.go:318问题及解决方案'
author: blog
blog_name: 袁志蒙个人博客_YzmCMS博客
blog_url: http://blog.yzmcms.com/
source_url: https://blog.yzmcms.com/server/300.html
published_at: '2025-05-19'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- OCI
- runtime
- create
- failed
- container_linux.go
- '318'
summary: '1、问题描述在安装好docker环境后，启动docker容器时报错：Error response from daemon: failed to create shim task: OCI runtime create failed:
  container_li...'
license: 版权归原作者所有
content_hash: sha256:a63eb9e3c12feb53b05e3c550717972d86a38156faabb3417d7c7286e4f2b588
---

> **原文标题**：OCI runtime create failed: container_linux.go:318问题及解决方案
> **作者 / 博客**：blog（[袁志蒙个人博客_YzmCMS博客](http://blog.yzmcms.com/)）
> **原文链接**：<https://blog.yzmcms.com/server/300.html>
> **发布日期**：2025-05-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **摘要：**1、问题描述在安装好docker环境后，启动docker容器时报错：Error response from daemon: failed to create shim task: OCI runtime create failed: container_li...

## 1、问题描述

在安装好docker环境后，启动docker容器时报错：

Error response from daemon: failed to create shim task: OCI runtime create failed: container_linux.go:318: starting container process caused "permission denied": unknown

## 2、问题分析

一般这个异常是因为runc存在多个版本且docker运行时使用的版本选择了低版本导致的。

**查看docker当前使用的runc版本：**

```
docker info |grep runc
```

![OCI runtime create failed: container_linux.go:318问题及解决方案](./images/01.png)

## 3、问题解决

**查看runc 版本号：**

```
runc -v
```

![OCI runtime create failed: container_linux.go:318问题及解决方案](./images/02.png)

**查看runc 位置：**

```
whereis runc
```

![OCI runtime create failed: container_linux.go:318问题及解决方案](./images/03.png)

如果结果有多个位置，需要每个位置单独运行runc -v查看版本，例如：

```
/usr/bin/runc -v
```

![OCI runtime create failed: container_linux.go:318问题及解决方案](./images/04.png)

**把掉低版本的runc重命名成runc.bak后再查看docker runc信息：**

```
docker info |grep runc
```

![OCI runtime create failed: container_linux.go:318问题及解决方案](./images/05.png)

重新启动docker，可以正常启动了。

###### 随机内容

:   [![php数组常用数组函数整理](./images/06.webp)

    php数组常用数组函数整理](https://blog.yzmcms.com/php/23.html "php数组常用数组函数整理")
:   [![mysql全文检索 match() against](./images/07.webp)

    mysql全文检索 match() against](https://blog.yzmcms.com/mysql/102.html "mysql全文检索 match() against")
:   [![mysql的行转列实现方法](./images/07.webp)

    mysql的行转列实现方法](https://blog.yzmcms.com/mysql/260.html "mysql的行转列实现方法")
:   [![YzmCMS默认模板说明](./images/08.webp)

    YzmCMS默认模板说明](https://blog.yzmcms.com/htm/216.html "YzmCMS默认模板说明")
:   [![array+array与array_merge()的区别](./images/09.webp)

    array+array与array_merge()的区别](https://blog.yzmcms.com/php/144.html "array+array与array_merge()的区别")
