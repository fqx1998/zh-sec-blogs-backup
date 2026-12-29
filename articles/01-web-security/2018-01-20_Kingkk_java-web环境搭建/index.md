---
title: java web环境搭建
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/01/java-web%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA
published_at: '2018-01-20'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 系统环境centos6.5 yum install java-1.8.0-openjdk 有点大，等一下就好了，好像有点简单啊。。 检验下是否安装完毕 [root@localhost ]# java -version openjdk
  version “1.8.0161” OpenJDK Runtime Environm...
license: 版权归原作者所有
content_hash: sha256:0f0112f00e8abd7ee963b54509e5a5f85c1fbe54ea7425bc9b581128cde112c6
---

> **原文标题**：java web环境搭建
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/01/java-web%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA>
> **发布日期**：2018-01-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**系统环境centos6.5**

### 安装java包

yum install java-1.8.0-openjdk*

有点大，等一下就好了，好像有点简单啊。。 **检验下是否安装完毕**

[root@localhost ~]# **java -version**
openjdk version “1.8.0_161”
OpenJDK Runtime Environment (build 1.8.0_161-b14)
OpenJDK Server VM (build 25.161-b14, mixed mode)

### 安装tomcat

1、weget下载tomcat包

wget <http://mirrors.shu.edu.cn/apache/tomcat/tomcat-8/v8.5.24/bin/apache-tomcat-8.5.24.tar.gz>

2、解压进入bin目录

tar -xzvf apache-tomcat-8.5.24.tar.gz
cd ~/apache-tomcat-8.5.24/bin

3、启动tomcat

sh startup.sh

这时候就启动了一个tomcat进程，默认端口为8080，通过浏览器访问一下，出现如下画面，就说明启动成功

![](http://blog.kingkk.com/wp-content/uploads/2018/01/cb88847b15efe92c8d39fe12894be169.png)

### Apache 反向代理tomcat

1、确认如下模块，并开启，我这里是默认开启的

- mod_proxy.so
- mod_proxy_ajp.so
- mod_proxy_balancer.so
- mod_proxy_connect.so
- mod_proxy_http.so

2、在httpd.conf文件末尾，加入如下代码（也可以采用include的方式）

 ServerName [www.centos.com](http://www.centos.com)
 ServerAlias [www.centos.com](http://www.centos.com)
 ProxyPass / <http://localhost:8080/>
 ProxyPassReverse / <http://localhost:8080/>

没设置过host的需要设置一下host 3、重启httpd

service httpd restart

运气好的话，重新打开该网页，就可看到tomcat被反向代理了

![](http://blog.kingkk.com/wp-content/uploads/2018/01/6260057703beb1b26904f9176d11ca19.png)

 像我这种运气不好一点的，打开之后就是503，折腾了好久，反向时selinux中的一个设置不对，坑爹呀。。

/usr/sbin/setsebool -PV httpd_can_network_connect=1

这样开启httpd_can_network_connect之后，就能正常访问了

---

nginx的反向代理，那个webserver搭建中有类似的，就不复述

---

- [← Previous Post](/2018/01/python-web环境搭建/ "Python web环境搭建")
- [Next Post →](/2018/01/php5-6安装/ "php5.6 安装")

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
