---
title: i春秋30强部分write-up // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/ichunqiu-30-strong-part-of-the-customs-guide.html
published_at: '2016-07-04'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 很多小伙伴要writeup-up我就大概了写了一下我自己的。
license: 版权归原作者所有
content_hash: sha256:7f71e1aa7c1052bdedd4c0c4ae2a3f33600e2ad6b5da6b97fce8216e8468795d
---

> **原文标题**：i春秋30强部分write-up // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/ichunqiu-30-strong-part-of-the-customs-guide.html>
> **发布日期**：2016-07-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160704

基础题

## 能看到吗？

F12审查元素查看

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichuqiu-30-1.png)

有个事件 点击事件所在的图片 就能弹出flag了。

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/inchuqiu-2.png)

## 加密地址

F12同理使用审查元素 这个好简单

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-3.png)

## 看仔细了

查看源代码 发现是base64编码的密文 解密后填入就好了

[![](./images/04.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-4.png)

[![](./images/05.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-5.png)

## 外表具有迷惑性

查看源代码 发现有unicode加密的密文 解密即可
[解密地址](http://tool.chinaz.com/Tools/Unicode.aspx?jdfwkey=kbpld)

[![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-6.png)

## 洞察力是你取胜的关键

[![](./images/07.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-7.png)

查看源代码发现奇怪的页面点击进去 然后发现是一个熟悉的东西
[解密地址](http://tool.chinaz.com/js.aspx)

[![](./images/08.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-8.png)

[![](./images/09.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-9.png)

# 算法题

**我只记得两个了**

## 单身狗应有的眼力

题目很简单 python简单解决

[![](./images/10.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-10.png)

## 神奇数

懒得贴图了直接贴代码吧

```python
for i in range (31991,99381):
    if len(set(str(i**2)==10:
        print i**2
```

# 计算机原理基础

**要不要这么直接送分阿**

## ASCLL 与二进制

7…

## 算算二进制

2**20-1=1048575 **不想说话**

## 你会吗

# 密码学

## 残缺的base64

跑个脚本 发现原文是镜花水月 所以答案是 6ZWc6Iqx5rC05pyI

## 错误的md5

这个才让我有点收获 我问了下汪神 汪神一脸看智障的和md5算是hex 所以他包含的字母只有**a-f**是没有L的 所以把L→1就Ok了

## 就差一步

[![](./images/11.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-11.png)

## 这句话有点意思

[![](./images/12.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-12.png)

培根密码很简单吧

# 流量分析

## 有选择吗？

选择题 选B

## flag呢

[![](./images/13.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-13.png)

然后简单转码就好了

## 万中有一呢

flag在某个包里

[![](./images/14.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-14.png)

## 大黑阔

广东强网杯的原题 自己看看吧
[传送门](http://blog.csdn.net/u012763794/article/details/50132513)
根据聊天记录找flag

# 漏洞利用

`看看我的另外一篇文章吧`
[飞机票ichunqiu-pwn](http://wing3.cn/2016/07/04/ichunqiu-Pwn/#more)

# 综合渗透

## 整站我也能看到

`Pcat表哥`给的提示
其实就才文件名字和格式 根据形状太长得像压缩包文件 所以猜文件名是gift.rar 然后就拿到flag了

[![](./images/15.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/icnhunqiu-15.png)

## 登录

扫一下目录 发现一个sql.sql的网页 访问就拿到flag了

[![](./images/16.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-16.png)

[![](./images/17.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-17.png)

## flag在哪

上传题目 只需要抓包把后缀改大小即可

## 执行

这也是原题 和上面的`大黑阔`是出自同一个地方 你们可以自己再看看

[![](./images/18.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-18.png)弹弹弹

简单的XSS

[![](./images/19.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-19.png)

## 就在其中

文件包含题目

[![](./images/20.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-20.png)

有兴趣可以看看乌云的文章
[乌云:PHP文件包含](http://drops.wooyun.org/tips/3827)

## 满天过海

修改token的值为admin1的`md5`值即可

[![](./images/21.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-21.png)

## 摄影师的家

我sqlmap跑不出列名和表名不知道你们可以不可以
然后我用其他工具跑出来了列名和表名，然后我用手工的方式将列名和表名写在sqlmap上 成功跑出后台帐号密码

```
账号：linhai
密码：linhai19760812
```

然后用一些奇淫技巧传了个马 falg就在根目录下

[![](./images/22.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/ichunqiu-22.png)

# 小结

本来想吐槽的 想想算了…

EOFCHECKSUM_OK
