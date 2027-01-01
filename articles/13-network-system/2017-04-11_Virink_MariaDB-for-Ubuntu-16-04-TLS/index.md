---
title: MariaDB for Ubuntu 16.04 TLS
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2017/04/11/mariadb_for_ubuntu_16.04_tls.html
published_at: '2017-04-11'
archived_at: '2027-01-02'
category: 13-network-system
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- mysql
- mariadb
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:5db24626c1861ca3c46ba7d2aa53d0464863e46297a1d1682c76198c900ec4c1
---

> **原文标题**：MariaDB for Ubuntu 16.04 TLS
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2017/04/11/mariadb_for_ubuntu_16.04_tls.html>
> **发布日期**：2017-04-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Install

```
apt-get install mariadb-server
```

## Init Set Password

```
mysql_secure_installation
```

- Enter current password for root (enter for none)：Enter
- Set root password? [Y/n] y
- Remove anonymous users? [Y/n] y
- Disallow root login remotely? [Y/n] y
- Remove test database and access to it? [Y/n] y
- Reload privilege tables now? [Y/n] y

## Error #1

**[Warning] ‘user’ entry root@localhost’ has both a password and an authentication plugin specified. The password will be ignored.**

```
update mysql.user set plugin='' where User='root';
flush privileges;
```
