---
title: php5.6 安装
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/php5-6%E5%AE%89%E8%A3%85
published_at: '2018-01-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 一开始想试着装下php7.0的，后来编译安装搞得有点头大，转向5.6了，直接开始吧 由于yum中自带的时php5.3，要重新配置下yum源 追加CentOS 6.5的epel及remi源。 以下是CentOS 7.0的源。 使用yum
  list命令查看可安装的包(Packege)。 yum源配置好了，下一步就安装PHP...
license: 版权归原作者所有
content_hash: sha256:4c888d18969cc9d34efd4a49b278e185674b6cb9a797d0ceefe82a0b93c28475
---

> **原文标题**：php5.6 安装
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/php5-6%E5%AE%89%E8%A3%85>
> **发布日期**：2018-01-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一开始想试着装下php7.0的，后来编译安装搞得有点头大，转向5.6了，直接开始吧 由于yum中自带的时php5.3，要重新配置下yum源

### 配置yum源

**追加CentOS 6.5的epel及remi源。**

# rpm -Uvh <http://ftp.iij.ad.jp/pub/linux/fedora/epel/6/x86_64/epel-release-6-8.noarch.rpm>
# rpm -Uvh <http://rpms.famillecollet.com/enterprise/remi-release-6.rpm>

**以下是CentOS 7.0的源。**

# yum install epel-release
# rpm -ivh <http://rpms.famillecollet.com/enterprise/remi-release-7.rpm>

**使用yum list命令查看可安装的包(Packege)。**

# yum list –enablerepo=remi –enablerepo=remi-php56 | grep php

### 安装php

**yum源配置好了，下一步就安装PHP5.6。**

# yum install –enablerepo=remi –enablerepo=remi-php56 php php-opcache php-devel php-mbstring php-mcrypt php-mysqlnd php-phpunit-PHPUnit php-pecl-xdebug php-pecl-xhprof

**用PHP命令查看版本。**

# php –version
PHP 5.6.0 (cli) (built: Sep 3 2014 19:51:31)
Copyright (c) 1997-2014 The PHP Group
Zend Engine v2.6.0, Copyright (c) 1998-2014 Zend Technologies
 with Zend OPcache v7.0.4-dev, Copyright (c) 1999-2014, by Zend Technologies
 with Xdebug v2.2.5, Copyright (c) 2002-2014, by Derick Rethans

若成功就说明安装完成了 **安装PHP-fpm(增加php并发量的，可选)**

yum install –enablerepo=remi –enablerepo=remi-php56 php-fpm

**启动php-fpm**

service php-fpm start

### 检测

在搭建好apahce或者nginx的情况下 在网站目录下新建个phpinfo.php，写入如下

<?php
phpinfo();
?>

访问，出现如下就说明可以正常解析php语言了

![](http://blog.kingkk.com/wp-content/uploads/2018/01/5938f0a38454b7f53fb8b8e5ce1cf5ba.png)

---

来源于网上…… 有一些教程貌似行不通，我也不知道是什么原因，至少如上教程在我电脑中可以成功运行

---

- [← Previous Post](/2018/01/java-web环境搭建/ "java web环境搭建")
- [Next Post →](/2018/01/git安装与操作/ "Git 安装与操作")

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
