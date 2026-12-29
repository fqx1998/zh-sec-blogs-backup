---
title: MongoDB加固策略
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2020/02/17/MongoDB%E5%8A%A0%E5%9B%BA%E7%AD%96%E7%95%A5
published_at: '2020-02-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 安全运维
summary: MongoDB加固策略防火墙端口MongoDB的默认监听端口为27017，且启动时默认不需要认证。因此，如果是架设在云端的MongoDB服务，在不需要远程连接进行管理的情况下，可以直接在防火墙规则里关闭该默认端口。 版本升级3.0版本以前的MongoDB有较大的安全隐患，如存在一个包含服务器配置层面操作的admin数据...
license: 版权归原作者所有
content_hash: sha256:d28e4b14787c6a63cf35c618d46d236a2768ebed94077152a404754872f13ad0
---

> **原文标题**：MongoDB加固策略
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2020/02/17/MongoDB%E5%8A%A0%E5%9B%BA%E7%AD%96%E7%95%A5>
> **发布日期**：2020-02-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 防火墙端口

MongoDB的默认监听端口为`27017`，且启动时默认不需要认证。因此，如果是架设在云端的MongoDB服务，在不需要远程连接进行管理的情况下，可以直接在防火墙规则里关闭该默认端口。

## 版本升级

3.0版本以前的MongoDB有较大的安全隐患，如存在一个包含服务器配置层面操作的`admin`数据库。因此，不建议使用3.0及以前版本。

## 权限管理

> 参考：<https://www.jianshu.com/p/5f60db122f7f>
>
> 《Mongodb 权限管理》

## 启用权限认证

1. 修改`/etc/mongodb.conf`，取消注释`auth = true`或`authorization: enable`。
2. 重新启动MongoDB

```bash
$ service mongod restart
```
