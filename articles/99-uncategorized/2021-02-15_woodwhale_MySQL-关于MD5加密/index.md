---
title: 【MySQL】关于MD5加密
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/mysql-guan-yu-md5-jia-mi
published_at: '2021-02-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: MySQL居然能进行md5加密...
license: 版权归原作者所有
content_hash: sha256:211a4cd05d4b4386fae0130a28c470e75861c798e21982f9474a9afa857e924f
---

> **原文标题**：【MySQL】关于MD5加密
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/mysql-guan-yu-md5-jia-mi>
> **发布日期**：2021-02-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 数据库级别的MD5加密

## 前言

该内容为拓展内容，主要是补充关于数据库MD5加密的内容

## 1、什么是MD5？

**MD5信息摘要算法**（英语：MD5 Message-Digest Algorithm），一种被广泛使用的[密码散列函数](https://baike.baidu.com/item/%E5%AF%86%E7%A0%81%E6%95%A3%E5%88%97%E5%87%BD%E6%95%B0/14937715)，可以产生出一个128位（16[字节](https://baike.baidu.com/item/%E5%AD%97%E8%8A%82/1096318)）的散列值（hash value），用于确保信息传输完整一致。MD5由美国密码学家[罗纳德·李维斯特](https://baike.baidu.com/item/%E7%BD%97%E7%BA%B3%E5%BE%B7%C2%B7%E6%9D%8E%E7%BB%B4%E6%96%AF%E7%89%B9/700199)（Ronald Linn Rivest）设计，于1992年公开，用以取代[MD4](https://baike.baidu.com/item/MD4/8090275)算法。这套算法的程序在 RFC 1321 标准中被加以规范。1996年后该算法被证实存在弱点，可以被加以破解，对于需要高度安全性的数据，专家一般建议改用其他算法，如[SHA-2](https://baike.baidu.com/item/SHA-2/22718180)。2004年，证实MD5算法无法防止碰撞（collision），因此不适用于安全性认证，如[SSL](https://baike.baidu.com/item/SSL/320778)公开密钥认证或是[数字签名](https://baike.baidu.com/item/%E6%95%B0%E5%AD%97%E7%AD%BE%E5%90%8D/212550)等用途。

MD5不可逆！具体的值的MD5是一样的

MD5破解网站的原理，网站背后有个字典，输入MD5加密后的值，直到循环到该值，返回字典中对应的值。

## 2、SQLyog中的自动MD5加密

SQLyog使用后，关于密码栏会自动进行MD5加密

![](./images/01.webp)

## 3、测试MD5加密

```sql
--测试MD5加密

create table 'testMD5'(
	`id` int(4) not null,
    `name` varchar(20) not null,
    `pwd` varchar(20) not null,
    primary key(`id`)
)engine=innodb default charset=utf8

--明文密码
insert into testMD5 values(1,'张三','123456'),(2,'李四','123456'),(3,'王五','123456')

--加密
update testMD5 set pwd=MD5(pwd) where id=1	--加密id为1的用户的秘密

update testMD5 set pwd=MD5(pwd) 	--加密全部密码

--插入的时候加密
insert into testMD5 values(4,'小吴',MD5('123456'))

--如何校验:将用户传递竟来的密码,进行MD5加密,然后对比加密后的值
select * from testMD5 where `name` = '小吴' and pwd=MD5('123456')
```

## 后话

关于数据库级别的MD5加密拓展内容就这么多，供小伙伴学习和参考。若有任何问题或错误，可以在下方评论区留言！
