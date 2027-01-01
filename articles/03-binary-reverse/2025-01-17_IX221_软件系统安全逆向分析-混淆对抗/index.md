---
title: 软件系统安全逆向分析-混淆对抗
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2025/01/17/%E8%BD%AF%E4%BB%B6%E7%B3%BB%E7%BB%9F%E5%AE%89%E5%85%A8%E9%80%86%E5%90%91%E5%88%86%E6%9E%90-%E6%B7%B7%E6%B7%86%E5%AF%B9%E6%8A%97
published_at: '2025-01-17'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 逆向探究
summary: 在一般的软件中，我们逆向分析时候通常都不能直接看到软件的明文源代码，或多或少存在着混淆对抗的操作。下面，我会实践操作一个例子从无从下手到攻破目标。 1. 花指令对抗 2. 虚函数表 3. RC4 首先拿到这道题目,查壳看架构,elf64
  放到虚拟机中运行一下 ida64反编译，发现软件进行了去符号处理，最直白就是没有m...
license: 版权归原作者所有
content_hash: sha256:0cb221ab6e98a4afe0051c1b075a6814cc49d50e4e3c643a00cf1dba34fd7a83
---

> **原文标题**：软件系统安全逆向分析-混淆对抗
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2025/01/17/%E8%BD%AF%E4%BB%B6%E7%B3%BB%E7%BB%9F%E5%AE%89%E5%85%A8%E9%80%86%E5%90%91%E5%88%86%E6%9E%90-%E6%B7%B7%E6%B7%86%E5%AF%B9%E6%8A%97>
> **发布日期**：2025-01-17 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 1. 概述

在一般的软件中，我们逆向分析时候通常都不能直接看到软件的明文源代码，或多或少存在着混淆对抗的操作。下面，我会实践操作一个例子从无从下手到攻破目标。

1. 花指令对抗
2. 虚函数表
3. RC4

# 2. 实战-donntyousee

> 题目载体为具有漏洞的小型软件，部分题目提供源代码，要求攻击者发现并攻击软件中存在的漏洞。

## 2.1 程序测试

首先拿到这道题目,查壳看架构,elf64

![111](./images/01.webp)

放到虚拟机中运行一下

![gkgh](./images/02.webp)

```c
plz input your flag
8888888888888
wrong
```

ida64反编译，发现软件进行了去符号处理，最直白就是没有main()函数。

但是ida自动帮我们定位到了系统入口函数start()。

![wadawd](./images/03.webp)

然后我们查字符串 plz、wrong，均无法查到相关字符串

![aaaaaaaa](./images/04.webp)

可见程序对静态分析做了很大的操作，防止一眼顶真。

然后我们回到系统入口函数start，F5反编译。

程序无法完全反编译，并且发现init和fini均无法正常识别。

![ddddd](./images/05.webp)

进入main函数，即sub_405559()，无可用信息。

![sadadasdasd](./images/06.webp)

## 2.2 花指令对抗

看汇编

![cccc](./images/07.webp)

![vv](./images/08.webp)

很明显，程序做的混淆对抗是加了花指令。

> 花指令实质就是一串垃圾指令，它与程序本身的功能无关，并不影响程序本身的逻辑。在软件保护中，花指令被作为一种手段来增加静态分析的难度。

花指令关键在于对堆栈变化以及函数调用的操作。~~强硬的动态调试能力也可以无视花，直接en看。~~

对于此花指令，我们只需要将`call $+5`、 `retn` nop 即可

（该软件的每个有用的function都加入了此花指令）

```c
E8 00 00 00 00                call    $+5
C3                            retn
```

![aaaaaaa](./images/09.webp)

![bbbb](./images/10.webp)

此时F5反编译,程序明显可读了

![cxz](./images/11.webp)

![ggg](./images/12.webp)

## 2.3 虚函数

我们重命名一下，方便理解

![zzz](./images/13.webp)

可见程序还使用了虚函数重定位的技术。

下面我们进行动态调试，具体跟进函数。

![nnn](./images/14.webp)

F7进入

![xxzc](./images/15.webp)

又发现了花，我们nop掉

![xxxxx](./images/16.webp)

![hhh](./images/17.webp)

然后进入下一个函数进行重复的操作

![cvcv](./images/18.webp)

再往下程序结束，但是我们并没有看到密文比较的地方。

我们对rc4的两个函数进行交叉引用，看哪里调用了他们呢

![yty](./images/19.webp)

![yyy](./images/20.webp)

`.data.rel.ro`

这个节段是只读数据段的重定位段，在链接时重定位，里面放的就是我们的虚函数表。

看到下面还有一个sub_405CAA(),我们点击跟进。

![uuu](./images/21.webp)

至此，我们找到了程序的所有逻辑。

## 2.4 RC4解密

提取密文

`25CD54AF511C58D3A84B4F56EC835DD4F6474A6FE073B0A5A8C317815E2BF4F671EA2FFFA8639957`

![oo](./images/22.webp)

提取密钥

`921C2B1FBAFBA2FF07697D77188C`

![rr](./images/23.webp)

rc4_enc()函数还有个 `^23`

![ll](./images/24.webp)

得解。
