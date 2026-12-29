---
title: CSAPP
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2023/05/csapp
published_at: '2023-05-30'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- PWN
- CS
- OS
summary: lab 拆弹 第一步的exp, 进 ida 一眼顶针发现是个字符串比对 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29
  30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 4...
license: 版权归原作者所有
content_hash: sha256:57fea0f0ecd6aada4d08b114239e9258f9e527aa3ca7419a173e54a0ff1cc80a
---

> **原文标题**：CSAPP
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2023/05/csapp>
> **发布日期**：2023-05-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

May 30, 2023

[#PWN](/tags/PWN/)
[#CS](/tags/CS/)
[#OS](/tags/OS/)

2 min read

目录

# lab

## `拆弹`

##### 第一步的`exp`, 进 `ida` 一眼顶针发现是个字符串比对

```
from pwn import *
import sys
import argparse

context.log_level = 'debug'

path_to_elf = '/home/user/PWN/OS/bomb_XBan/bomb'
elf = ELF(path_to_elf)
libc = elf.libc

ip = sys.argv[1]
# sys.argv[0] 为当前文件名
if len(sys.argv[1]) < 5:
	port = 0
else:
    port = int(sys.argv[2])

if port == 0:
	p = process(path_to_elf)
else:
	p = remote(ip, port)

sla = lambda x,y : p.sendlineafter(x,y)
sa  = lambda x,y : p.sendafter(x,y)
ru  = lambda x   : p.recvuntil(x)

def g(arg=''):
	if port != 0:
		return
	gdb.attach(p, arg)
	raw_input()

def choice(op):
	sla('choice: ', str(op))

def arena(op):
	choice(1)
	choice(str(op))

def buy(obj):
	choice(2)
	sla('want a', obj)

def use(obj):
	choice(3)
	choice(1)
	ru('use?\n')
	sa(']', obj)

def leak_heap(x, y, z):
	ret = (z ^ 0xBAAD)<<16
	ret = (ret + y ^ 0xBAAD)<<16
	ret += x ^ 0xBAAD
	return ret

p.recvuntil('day!\n')
# 传回 'Border relations with Canada have never been better.'
p.sendline(b'Border relations with Canada have never been better.')
p.recvuntil(b'next one?\n')

p.interactive()
```

[#PWN](/tags/PWN/)
[#CS](/tags/CS/)
[#OS](/tags/OS/)

### Similar articles:

- [深渊大学 OS PA](/2023/05/szu-os-pa/)
- [侧信道和嵌入式访问控制](/2023/03/side-channels/)
- [PWN 入门](/2023/03/pwn-newbie/)
- [证书链](/2023/02/zheng-shu-lian/)
- [操作系统：设计与实现 蒋炎岩](/2023/02/os/)
