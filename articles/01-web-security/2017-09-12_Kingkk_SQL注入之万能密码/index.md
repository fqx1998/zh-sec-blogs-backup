---
title: SQL注入之万能密码
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2017/09/sql%E6%B3%A8%E5%85%A5%E4%B9%8B%E4%B8%87%E8%83%BD%E5%AF%86%E7%A0%81
published_at: '2017-09-12'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: ‘ or 1=’1 这估计是最最简单的一个万能密码了，原理也就不过多解释，今天就记录刚刚看到的一种万能密码（数据库类型为mysql,并为在其他数据库中进行测试） username= 1’=’0 password= 1’=’0
  username=what’=’ password=what’=’ username:admi...
license: 版权归原作者所有
content_hash: sha256:dfb06736494721ec780f2e42d19e992b10268c20008edbd83e40f16cd328f8b6
---

> **原文标题**：SQL注入之万能密码
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2017/09/sql%E6%B3%A8%E5%85%A5%E4%B9%8B%E4%B8%87%E8%83%BD%E5%AF%86%E7%A0%81>
> **发布日期**：2017-09-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

‘ or 1=’1

这估计是最最简单的一个万能密码了，原理也就不过多解释，今天就记录刚刚看到的一种万能密码（数据库类型为mysql,并为在其他数据库中进行测试）

username= 1’=’0
password= 1’=’0

username=what’=’
password=what’=’

username:admin’=’
password:admin’=’

当or、and以及注释符号被严格过滤时，便可以选择这种万能密码 接下来讲述一下这个万能密码的原理，假设原SQL查询语句为

select * from table where username= ‘username’and password=’password’

以第一个万能密码为例（三个万能密码的原理相同），第一个万能密码插入SQL语句时，语句为

select * from table where username= ‘1’=’0’and password=’1’=’0’

这段代码利用了连等符号，首先对username=‘1’进行判断，返回false,然后在将false与‘0’进行比较，当两种数据类型不同时，会进行强制的类型转换，所以‘0’的返回值也是false，两个false相比较，返回值为true。然后后面password的比较同理 所以，其实上面的这种万能密码还有很多的变换形式，将第一个值设为某个不存在的值，然后将第二个值设为能返回flase的值，如0，‘0’，‘’，flase都可。（下面附上在截图）

![](http://www.kingkk.com/wp-content/uploads/2017/09/EPG53J6XCL2YA0CZSP.png)

---

- [← Previous Post](/2017/12/重新养成写博客的习惯/ "重新养成写博客的习惯")
- [Next Post →](/2017/09/python文件操作之文件指针/ "Python文件操作之文件指针")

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
