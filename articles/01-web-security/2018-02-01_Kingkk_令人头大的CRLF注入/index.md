---
title: 令人头大的CRLF注入
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/%E4%BB%A4%E4%BA%BA%E5%A4%B4%E5%A4%A7%E7%9A%84crlf%E6%B3%A8%E5%85%A5
published_at: '2018-02-01'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 由于在重温《白帽子讲web安全》这本书，在注入攻击一章发现了这个新奇的crlf注入攻击，甚至可以改变http的报文，并将http头的部分当成httpbody输出。先大致解释下原理把。 就是在可以控制http的一些地方，插入%0d%0a，转义后就是\r\n，也就是换行符，从而破坏http报文。
  例如在set-cookie...
license: 版权归原作者所有
content_hash: sha256:247a793eaa55cbcb3b931051775d91d6879bbc947eff73c588198c3fe6661a4a
---

> **原文标题**：令人头大的CRLF注入
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/%E4%BB%A4%E4%BA%BA%E5%A4%B4%E5%A4%A7%E7%9A%84crlf%E6%B3%A8%E5%85%A5>
> **发布日期**：2018-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

由于在重温《白帽子讲web安全》这本书，在注入攻击一章发现了这个新奇的crlf注入攻击，甚至可以改变http的报文，并将http头的部分当成httpbody输出。先大致解释下原理把。 就是在可以控制http的一些地方，插入%0d%0a，转义后就是\r\n，也就是换行符，从而破坏http报文。 例如在set-cookie后插入1%0d%0a%0d%0aalert(/xss/)，在返回的报文中就可以加j将set-cookie之后的http头当作body部分输出，甚至可以在这之后加上xss，造成反射性xss攻击

```yaml
HTTP/1.1 200 OK
Date: Wed, 07 Feb 2018 05:41:05
GMT Server: Apache/2.4.9 (Win64) PHP/5.5.12
X-Powered-By: PHP/5.5.12
Set-Cookie: name=1

<script>alert(/xss/)</script>
Content-Length: 5
Connection: close
Content-Type: text/html
```

当时想着，这玩意也太牛逼了把，现在本地测试一下。 然而和我想象的根本不一样。。测试代码如下

<?php
 setcookie(‘name’,$_GET[‘name’]);
?>

然而

![](http://blog.kingkk.com/wp-content/uploads/2018/02/dc9b3bdb7f43e8d023036069a304951d.png)

。。 根本就是原样输出。。。 然后想着是不是函数的问题，于是再测试了下header函数

<?php
 header(‘Location: ‘.$_GET[‘name’]);
?>

抛出了个warning，说只能添加一行

![](http://blog.kingkk.com/wp-content/uploads/2018/02/f29b3f149c8dafd203cde4675232eafd.png)

 后来也试着换过nginx，换过各种浏览器，也还是这个样子。 今天仔细看了下php的官方手册，貌似php官方对函数进行了安全过滤 如下是header的官方文档

![](http://blog.kingkk.com/wp-content/uploads/2018/02/K3_@1SQ9NANAT8YDN12.png)

 官方都出手了，这还能怎么办。。。

---

- [← Previous Post](/2018/02/php的伪随机数/ "php的伪随机数")
- [Next Post →](/2018/02/一次失败的代码审计74cms/ "一次失败的代码审计-74cms")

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
