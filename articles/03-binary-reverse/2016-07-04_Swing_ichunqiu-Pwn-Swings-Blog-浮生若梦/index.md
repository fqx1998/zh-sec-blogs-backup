---
title: ichunqiu-Pwn // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/ichunqiu-Tencent-top30-Pwn.html
published_at: '2016-07-04'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 感谢Chu师傅的栽培...代码依旧是硬伤即使知道怎么做 不知道怎么写代码
license: 版权归原作者所有
content_hash: sha256:3f992bbafcd081b220e518f8b732e3cd5eda62526c02d6c32176f23e67ec0b36
---

> **原文标题**：ichunqiu-Pwn // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/ichunqiu-Tencent-top30-Pwn.html>
> **发布日期**：2016-07-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160704

Pwn1

这个题目是我Yllen师傅提醒了我的，但是我依旧不知道怎么写代码！ 大写的尴尬

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/2016-07-04-15-45-19.jpg)

关键在这 func这个数组可达到越界的效果，v6的下标是可以控制的，最后我们要达到的结果是什么
就是控制的结果到

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/2016-07-04-15-47-02.jpg)

buf里面即可。

# Pwn2

Pwn2 根据我Chu大表哥所说是格式化字符串漏洞。有点难度等我学习一段时间再来写吧。

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/2016-07-04-15-57-01.jpg)

# Pwn3

根据Chu表哥的描述
这个题目是栈溢出,X64 ROP…我也不太清楚，像我这连pwntools的不会用的渣渣。只能多多学习了。
#Pwn4
说时候这个好简单…好傻的题。

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/2016-07-04-16-00-31.jpg)

buf的空间是40，scanf的大小也是40这样就导致了一个问题。去掉尾部的”、00”,然后name2下方相邻的就是flag的每个字节。所以最终可以达到把flag一个一个leak出来。

[![](http://7xt21h.com1.z0.glb.clouddn.com/2016-07-04%2023-48-58.jpg?imageView2/2/w/640/h/427/interlace/1/q/100)](http://7xt21h.com1.z0.glb.clouddn.com/2016-07-04%2023-48-58.jpg?imageView2/2/w/640/h/427/interlace/1/q/100)

#一些相关
[Chu表哥博客文章](http://sh3ll.me/2016/07/04/ichunqiu-tenCentAp/)
[字符串格式化漏洞](http://www.freebuf.com/articles/system/74224.html)
[Pwn题目打包](https://yunpan.cn/cBQHR9WjrI9Ra) PS:（提取码：745c）

EOFCHECKSUM_OK
