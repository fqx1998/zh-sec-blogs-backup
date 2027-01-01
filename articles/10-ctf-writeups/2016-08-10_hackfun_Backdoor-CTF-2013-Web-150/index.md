---
title: Backdoor CTF 2013 Web 150
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/10/Backdoor-CTF-2013-Web-150
published_at: '2016-08-10'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- sqlite injection
- backdoor ctf 2013
- ctf
- web
summary: '#0X00-题目0X00 题目 现在，你发现了H4x0r的公告网，这个站点在很久之前就建立了，所以有可能存在一些漏洞。 找到网站 [http://hack.bckdr.in/2013-WEB-150/web150.php]管理员密码的MD5值。'
license: 版权归原作者所有
content_hash: sha256:9b590448dfb2531f52063471acf5cd4f195c60bbdea902a110ec339c93fec2be
---

> **原文标题**：Backdoor CTF 2013 Web 150
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/10/Backdoor-CTF-2013-Web-150>
> **发布日期**：2016-08-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

> 现在，你发现了H4x0r的公告网，这个站点在很久之前就建立了，所以有可能存在一些漏洞。
> 找到[网站](http://hack.bckdr.in/2013-WEB-150/web150.php)管理员密码的MD5值。

## 0x01 解题

打开网站，查看源码，POST的是id，输入1返回正常的查询数据，输入`1' and 1=2 --`返回正常没有查询数据，说明`1' and 1=2 --`成功执行，那么题目可能就是POST型的注入。

尝试输入`1' #`结果报错，说明不是MySQL数据库管理系统，由于是网页是PHP的，所以可能是PostgreSQL或者SQLite数据库管理系统(version()等等查询被禁用)，后来用sqlmap测试了一下是SQLite。

先检查当前表的列数，输入`1' order by 3 --`正常，输入`1' order by 4 --`错误，说明有3列。

然后尝试union注入，1’ union select 1,2,3 –

![Backdoor CTF 2013 Web 150 SQLite union injection.gif](https://www.hackfun.org/usr/uploads/2016/08/4252125921.gif)

可知显位是2、3，然后由于手工猜测太慢，所以我们可以用burpsuite来暴力猜解表名。

`1' union select null,null,null from TABLENAME--`

![Backdoor CTF 2013 Web 150 SQLite brute force table name.gif](https://www.hackfun.org/usr/uploads/2016/08/1253716362.gif)

可知表名为users，接下来使用同样的方法猜测列名，得到name、password两个列名。

最后payload为`1' union select null,name,password from users --`

可供参考的文章:[PHP/Sqlite下常见漏洞浅析](http://www.2cto.com/Article/201410/342032.html)，[PHP+Sqlite注入步骤简介](http://blackbap.org/thread-2414-1-1.html)，另外由于sqlmap没有跑出数据就不再演示了。
