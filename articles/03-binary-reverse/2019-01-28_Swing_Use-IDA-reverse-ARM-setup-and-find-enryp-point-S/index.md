---
title: Use IDA reverse ARM （setup and find enryp-point） // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/use-ida-reverse-arm.html
published_at: '2019-01-28'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 仅仅一点经验之谈
license: 版权归原作者所有
content_hash: sha256:895609bcd6f48896bf505c39e5e5caf74202d108f03b85e60fd12444adad89a8
---

> **原文标题**：Use IDA reverse ARM （setup and find enryp-point） // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/use-ida-reverse-arm.html>
> **发布日期**：2019-01-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20190129

仅仅一点经验之谈

## 0x01 get u binary

- dump binary from flash
- dump binary when update firmware

  …

## 0x02 loader to ida

like this ，I have a bluetooth binary ..

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129115210.png)

we got a firmware from some one smart door lock, in he firmware upgrade traffic.

When we use ida open it,we can see it .

[![](./images/02.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129115607.png)

- Firstly ,we know it is arm
- Secondlye ,we guess it is arm little-endian

So,we choice Processor type:

[![](./images/03.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129115911.png)

than ,we press ok… we can see:

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129120005.png)

we choice yes, than..

[![](./images/05.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129122829.png)

How to fill this table? Keep the default and press ok.

## 0x03 fix the binary

when the ida auto analysis has been finished.we saw like this.

[![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129123558.png)

what fuck this????

[![](./images/07.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129124202.png)

Only rom segmentation,we should create other segmentation and find the code seg. so we should to find some information and analysis this bin .

we use hot-key “D”,to fix some data.

[![](./images/08.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129125802.png)

Generally peaking ,

`:00000000 DCD 0x20007AD8` after is interupt vector

[![](./images/09.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129125846.png)

In the red box is function pointer. and first function pointer is odd number ,so we can think this bin is 16-bit. So we change it use `alt g` and choice T register value 0 to 1

[![](./images/10.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129130204.png)

> ## 控制位 含义
>
> I I=1 禁用IRO中断
> F F=1 禁用FIQ中断
> T ARMv4以上T版本T=0 执行ARM指令,T=1执行Thumb指令。
>  ARMv5以上非T版本T=0 执行ARM指令,T=1表示下一条指令产生未定义指令中断。M[4:0]

> thumb指令集是arm指令集的一个子集，是针对代码密度问题而提出的，它具有16位的代码宽度。与等价的32位代码相比较，thumb指令集在保留32位代码优势的同时，大大的节省了系统的存储空间。thumb不是一个完整的体系结构，不能指望处理器只执行thumb指令集而不支持arm指令集。

than we should guest the binary base address

we know ,usually the base low 3 bit is zero..and the interupt vector addr after of the base…so we guest the base addr is 0x1b000 ..so we try change base addr.

[![](./images/11.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129144317.png)

set the value equal 0x1b000

[![](./images/12.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129144340.png)

now ,these interrupt is functuon pointer:

[![](./images/13.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129150705.png)

Next step ,we should restore code

use P and C hot-key..

[![](./images/14.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129145126.png)

like this 0x10 data ,it maybe is `push` opcode so we press P to analysis…

[![](./images/15.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/1.gif)

if we finish ,than we shoulde create some seg

[![](./images/16.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129145832.png)

like this url [Setup and Find Entry-point in ARM Firmware - Hardware Wallet Research #4](https://www.youtube.com/watch?v=V6ZySLopflk)

先写到这。。还原 seg 我写脚本 恢复代码去了。

```python
import idaapi

def is_addr_shoulde_P(i):
    if Byte(i) == 0x10:
        MakeFunction(i)

def do_addr_P(va_start,va_end):
    for i in xrange(va_start,va_end):
        is_addr_shoulde_P(i)

if __name__ == '__main__':
    do_addr_P(0x01B5B4,0x02B5B4)
```

run this script we got

[![](./images/17.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/blog-img/20190129154752.png)

EOFCHECKSUM_OK
