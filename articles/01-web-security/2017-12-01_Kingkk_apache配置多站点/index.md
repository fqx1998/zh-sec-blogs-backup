---
title: apache配置多站点
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2017/12/apache%E9%85%8D%E7%BD%AE%E5%A4%9A%E7%AB%99%E7%82%B9
published_at: '2017-12-01'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 由于最近需要搭建一个自己的xss平台，想用一个xss.kingkk.com的子域名，由于之前自己也一直好奇，是怎么把一个服务器下的不同站点指向不同的域名。今天就花了一个下午的时间去弄了下这件事，顺便记录下。 1. 1. 找到域名解析这里
  2. 点击进去之后添加解析，主机记录填写自己想分配的子域名，记录值处填写你的ip地...
license: 版权归原作者所有
content_hash: sha256:8b354266a50822a4a9cba99d8a13e69f543168cf09e60efb87b04a598be6452e
---

> **原文标题**：apache配置多站点
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2017/12/apache%E9%85%8D%E7%BD%AE%E5%A4%9A%E7%AB%99%E7%82%B9>
> **发布日期**：2017-12-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

由于最近需要搭建一个自己的xss平台，想用一个xss.kingkk.com的子域名，由于之前自己也一直好奇，是怎么把一个服务器下的不同站点指向不同的域名。今天就花了一个下午的时间去弄了下这件事，顺便记录下。

1. 1. 找到域名解析这里

      ![](http://blog.kingkk.com/wp-content/uploads/2017/12/c85d3a23c68f4fc57c327d25ea296c61.png)
   2. 点击进去之后添加解析，主机记录填写自己想分配的子域名，记录值处填写你的ip地址

      ![](http://blog.kingkk.com/wp-content/uploads/2017/12/2f9f4962b358123203ae97ba8ba0faa5.png)
   3. 接下来，连上自己的云服务器，我的是lamp的环境，所以找到`/alidata/server/httpd-2.4.10/conf/vhosts` 这个路径下，新建一个xxx.conf文件，写入如下代码（由于格式话不了，只能放截图，懒得敲字的可以直接[下载](http://blog.kingkk.com/wp-content/uploads/2017/12/xss_conf.txt)，然后改下后缀即可）ServerName为域名，ServerAlias为子域名，DirectoryIndex为默认首页，不设置就是index.php。MirectoryMatch以及DocumentRoot、Directory路径为网站的路径，都需要修改

      ![](http://blog.kingkk.com/wp-content/uploads/2017/12/bf19c854beda3dad61376fa7a7e03905.png)
   4. 最后再在httpd.conf中修改一下配置，将网站根目录改为www目录，修改这两个地方就可以

      ![](http://blog.kingkk.com/wp-content/uploads/2017/12/ec346d4fa787c7cdb608a11b28dd05fd.png)
   5. 最后再加上一句

      ![](http://blog.kingkk.com/wp-content/uploads/2017/12/bebcb12c563aa012ca503c4abe560766.png)

      即可
   6. 最后service httpd restart 重启一下httpd服务就好了，就可以解析到不同的子域名了

![](http://blog.kingkk.com/wp-content/uploads/2017/12/81e11e52eb6f2eae6bd1ca92c6a460c9.png)

 后期还要加不同的子域名的话，就修改另存为一下那个xss.conf文件，然后再将该文件Include进httpd的配置文件就好啦，是不是很方便

---

- [← Previous Post](/2018/01/生无所息/ "生无所息")
- [Next Post →](/2017/12/进入期末准备/ "进入期末准备")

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
