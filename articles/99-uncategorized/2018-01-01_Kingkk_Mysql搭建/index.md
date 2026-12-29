---
title: Mysql搭建
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/mysql%E6%90%AD%E5%BB%BA
published_at: '2018-01-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '1、由于我是CentOs6.5的版本，直接用yum就可以了 yum install mysql-server 假如是CentOs7及以上的版本，默认数据库为mariadb，要先移除mariadb，然后再进行安装 yum remove
  mariadb-libs.x8664 #版本号视具体版本而定 wget <http:/...'
license: 版权归原作者所有
content_hash: sha256:e970f57cf022dc629e7cc744c9a042fd64ccc271ce7a218c8ec02bc1cf9e7562
---

> **原文标题**：Mysql搭建
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/mysql%E6%90%AD%E5%BB%BA>
> **发布日期**：2018-01-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Mysql安装

1、由于我是CentOs6.5的版本，直接用yum就可以了

yum install mysql-server

假如是CentOs7及以上的版本，默认数据库为mariadb，要先移除mariadb，然后再进行安装

yum remove mariadb-libs.x86_64 #版本号视具体版本而定
wget <http://dev.mysql.com/get/mysql57-community-release-el7-8.noarch.rpm>
yum localinstall mysql57-community-release-el7-8.noarch.rpm
yum install mysql-community-server

2、启动mysql

service mysqld start

3、登录mysql，我这密码默认为空

mysql -u root -p

若是centos7安装的社区版的话，可能初始密码不为空，那起始密码保存在/var/log/mysqld.log中，可通过如下命令查看

cat /var/log/mysqld.log |grep password

### Mysql的一些基本操作

##### 修改密码

进入mysql终端后输入

mysql> SET PASSWORD = PASSWORD(‘123456’); #将密码设置为123456

##### 设置远程连接

1、先进入mysql终端 2、选择mysql库，并修改user表

mysql> use mysql;
mysql> update user set host = ‘%’ where user = ‘root’ and host=’localhost’;

3、刷新权限

mysql> flush privileges;

这时候应该就可以通过navicat等工具远程连接上了，假如还不行，试试关闭防火墙

##### 新建用户

mysql> create user ‘kingkk‘@’%’ identified by ‘123456’;

create user 用户名@主机 identified by‘密码’

##### 赋予权限

可以赋予的权限有 all / select / insert /delete / update *.* 处表示 库.表

mysql> grant all privileges on *.* to ‘kingkk‘@’%’ identified by ‘123456’ with grant option;

grant 权限 privileges on 库.表 to ‘用户名‘@’主机’ identified by ‘密码’ with grant option; 刷新权限

mysql> flush privileges;

##### 移除权限

mysql> revoke all privileges on *.* from kingkk

revoke 权限 privileges on 库.表 from kingkk 刷新权限

mysql> flush privileges;

---

- [← Previous Post](/2018/01/redis缓存服务搭建/ "Redis 缓存服务搭建")
- [Next Post →](/2018/01/webserver搭建/ "Webserver 搭建")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
