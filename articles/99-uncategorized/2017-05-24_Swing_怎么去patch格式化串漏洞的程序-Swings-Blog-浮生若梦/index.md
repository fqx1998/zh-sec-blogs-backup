---
title: 怎么去patch格式化串漏洞的程序 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/How-to-patch-fmt.html
published_at: '2017-05-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 纠结好久的东西~
license: 版权归原作者所有
content_hash: sha256:ef3b4580d8661bee70465fe8550ff40bb685ca5a5856a9e61f3ce4db0e01591c
---

> **原文标题**：怎么去patch格式化串漏洞的程序 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/How-to-patch-fmt.html>
> **发布日期**：2017-05-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170525

CTF 中Patch 格式化字符串简便的方法

# 方法 —–> 替换printf 为puts

[![](./images/01.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-01.jpg)

## 0x1 确定计算方法

由于地址是相对的 所以

`新地址 = 目标地址（这里即为 puts的plt地址） - 当前修改指令地址的下一指令地址`

## 0x02 确定目标地址

在plt 段 可以看到 puts_plt 地址为 0x08048410

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-02.jpg)

## 0x03 确定当前地址

[![](./images/03.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-03.jpg)

当前指令 `call _printf`的地址为 0x08048618 下一指令地址为 0x0804861D

## 0x04 计算

计算结果 如果为负数 记得补码~

```python
>>> puts_plt = 0x8048410
>>> call_net_addr = 0x0804861d
>>> offset = puts_plt - call_next_addr
>>> offset
-525
>>> hex(offset)
'-0x20d'
>>> hex(0xffffffff-0x20d+1)
'0xfffffdf3L'
```

## 0x05 修改

Edit –> Patch Program –> Change Byte

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-04.jpg)

E8 是操作码 后四位是偏移 即 又因为高字节在后面~

[![](http://oayoilchh.bkt.clouddn.com/17-5-25/54216390.jpg)](http://oayoilchh.bkt.clouddn.com/17-5-25/54216390.jpg)

`E8 C3 FD FF FF C7 04 24 72 87 04 08 E8 E7 FD FF`

我们需要修改 `C3 FD FF FF` —> `F3 FD FF FF`

修改后 F5 伪代码~

[![](./images/05.jpg)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-05.jpg)

## 0x06 保存

Edit –> Patch Program –> Apply patches to input file

[![](./images/06.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/patch-fmt-06.png)

运行情况~

EOFCHECKSUM_OK
