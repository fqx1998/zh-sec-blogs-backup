---
title: 记一次流量解密并挖掘出任意密码重置漏洞
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/1138
published_at: '2023-05-08'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- js逆向
- 任意密码重置
summary: 0x00前言本篇文章作者YanXia，本文属i春秋原创奖励计划，未经许可禁止转载。地址https://bbs.ichunqiu.com/thread-63328-1-1.html在某次项目中遇到...
license: 版权归原作者所有
content_hash: sha256:40f9f2dc56ac998daf4336aa6bf4eb537e66b331d93596e47ba7ee88a7ccbd4f
---

> **原文标题**：记一次流量解密并挖掘出任意密码重置漏洞
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/1138>
> **发布日期**：2023-05-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x00前言

**本篇文章作者YanXia，本文属i春秋原创奖励计划，未经许可禁止转载。地址<https://bbs.ichunqiu.com/thread-63328-1-1.html>**
在某次项目中遇到了一个请求包与返回包数据加密的情况。相信各位在平常也可能会遇到，随写下此文与诸君分享(请原谅厚码)

# 0X01正文

我们先随便找一处功能点在下断点前我先抓个包给你们看看

![68281-mji3rducb5.png](./images/01.webp)

平常遇到了是不是就想放弃了？莫慌，待我操作一番。

我们先在功能中下个断点

![04872-5n7h3iot8pd.png](./images/02.webp)

![02010-gku368kk1i.png](./images/03.webp)

点击获取验证码

可以发现已经在断点处暂停了

![20218-jdhd5qgpme.png](./images/04.webp)

![18371-9vz9bnbidaf.png](./images/05.webp)

分别为

- 继续执行F8
- 跳过下一个函数调用F10
- 进入下一个函数调用F11
- 跳出当前函数SHIFT+F11
- 单步调试F9

这里我们直接先跳到下个函数调用

![38552-03sk4yszrtm8.png](./images/06.webp)

一直F10一直到看起来像加密的函数

![35660-irm4qjar41.png](./images/07.webp)

从名字上看就可以知道这是个DES加密

跟进去看看

![00907-hpb0vr1dyg8.png](./images/08.webp)

这里直接就知道了。这个网站是用DES加密，模式为ECB padding为Pkcs7以及key的值。并且加解密函数也都有了，也就不用继续再跟了。

![37246-x0kdnpj5na.png](./images/09.webp)

我们用console控制台调试一下

![15923-ptwrv5eiel.png](./images/10.webp)

可以发现成功解密了

再试试调用下加密模块

![45079-7nmw2xfhi9s.png](./images/11.webp)

可以发现是一样的。

那么这个网站的加密对于我们来说跟没有是一样的了，似入无人之境。我们再解密下刚才的返回包看看说了什么

![51973-6vqjg0e9af.png](./images/12.webp)

可以发现也成功的解密了出来。

一般这种加密的网站只要能解密出来就很容易存在些漏洞。of course这里也是有滴。

我就直接开讲了，不多逼逼废话了。

这里我们来到修改密码的功能点

![12701-6o798pa8et3.png](./images/13.webp)

有一个很经典的resetPwdstep1.jsp

尝试改成2看看

![57667-wh2vwy268e.png](./images/14.webp)

可以，很经典。不过就算这样抓包，我们还是不知道请求包该怎么构造(看上面就知道比较复杂)。我们先正常请求获取波构造

![28790-u6nar5t0gal.png](./images/15.webp)

可以看到这里头待有个个加密data解密下看看

![05146-ryjrapd2xr.png](./images/16.webp)

sjh000代表了手机号 yzm000则是验证码。不过问题不大。我们把验证码修改成000000看看

![81519-v06xe5fu9aa.png](./images/17.webp)

666直接注册成功了(其实经过测试。在resetPwdstep2.jsp下只要验证码不为空。任意六位数字都可以导致密码修改成功，也是醉了 )

![62959-hup3kgdd3rm.png](./images/18.webp)

为了更方便点呢。其实直接抓修改密码的包进行重复发包即可(对于验证码的校验仅在step1)

dlmm00是设置的密码 利用md5进行加密

![97572-dudvnuwrp17.png](./images/19.webp)

![68420-6uvqo7y5zze.png](./images/20.webp)

LIKE THIS

![65410-iffk0iaue5.png](./images/21.webp)

![21229-xlnrzf6fxee.png](./images/22.webp)

而且在该注册处还存在用户枚举以及横向手机号短信轰炸漏洞，可以利用这个地方对已注册手机号进行枚举，然后搭配任意密码修改即可~~~

![19234-iwvhvktubfm.png](./images/23.webp)

# 0x02结尾

本次分享就到这里。

本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！**

本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！

本文章仅供安全人员学习攻防技术，请勿用于任何非法行为！！！
