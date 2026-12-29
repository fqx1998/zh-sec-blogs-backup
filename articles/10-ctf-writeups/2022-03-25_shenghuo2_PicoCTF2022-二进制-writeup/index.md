---
title: PicoCTF2022 二进制 writeup
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/101
published_at: '2022-03-25'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hugo
- FixIt
- Writeup
summary: '#RE file-run1运行即可 file-run2同上 #GDB Test Drive 按照题干调试 patchme.py将if判断语句段注释掉 运行即可 Safe Opener打开java源码 里面有串base64 是flag
  unpackme.py打开源码 加一行print(plain)即可 bloat.py!...'
license: 版权归原作者所有
content_hash: sha256:8fc737f29e0898285370f52797c454137b91d5e1f58f900d3f43db1a05a16a93
---

> **原文标题**：PicoCTF2022 二进制 writeup
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/101>
> **发布日期**：2022-03-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-29，文中内容可能已过时。

#RE

## file-run1

运行即可

## file-run2

同上

#GDB Test Drive

按照题干调试

## patchme.py

将if判断语句段注释掉

运行即可

[![patchme](http://blog.shenghuo2.top/usr/uploads/2022/03/2952314662.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/2952314662.png?size=large)

## Safe Opener

打开java源码

里面有串base64 是flag

## unpackme.py

打开源码 加一行print(plain)即可

[![unpackme.py](http://blog.shenghuo2.top/usr/uploads/2022/03/1188011463.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/1188011463.png?size=large)

## bloat.py

![OSK3VGZU4R[6QK@B3AQB)GX.png](http://blog.shenghuo2.top/usr/uploads/2022/03/1912602795.png)

打开是一堆被混淆过的文本和混乱命名的函数名

按照逻辑看下去会发现flag在 `arg122`里

print就行

## Fresh Java

其实不用下什么反编译

IDEA就能反编译class

![~%%GLE(6DL%(WO[BFD@@2}3.png](http://blog.shenghuo2.top/usr/uploads/2022/03/1379678844.png)

倒序打出来就行

## bbbbloat

反编译 然后发现输入`549255`就可以

[![bbbbloat](http://blog.shenghuo2.top/usr/uploads/2022/03/2445452439.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/2445452439.png?size=large)

#PWN

## basic-file-exploit

给了一个程序 漏洞点在读取区，长度溢出即可

## buffer overflow 0

nc连接然后输入大量字符溢出即得到flag

## CVE-XXXX-XXXX

根据题干搜索CVE编号

就是flag

## buffer overflow 1

溢出到win函数的基地址即可

## RPS

剪刀石头布 连胜5次得到flag

用脚本爆破

```
    from pwn import *
    #context.log_level = 'normal'
    p = remote ('saturn.picoctf.net','52473')

    for i in range(2000):
    	a = "1"
    	b = "scissors"
    	resu = ""
    	p.sendlineafter("to exit the program",a)
    	p.sendlineafter('paper',b)
    	resu = p.recvuntil("Type '1' to play a game",drop=False)
    	if "flag" in str(resu):
    		print(resu)
    		break
```
