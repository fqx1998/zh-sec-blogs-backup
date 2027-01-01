---
title: unlink
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/unlink
published_at: '2018-06-14'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: 发表于 2018-06-14 更新于 2023-04- 22 作者 mian 79 分钟 阅读 一些堆溢出方面的关于unlink的知识 glibc中间维护的bins其实是用来存放malloc时从heap中割下来的堆,为了避免在heap中割下了太多的连续的free
  chunk，系统会将free chunk自动合并到top...
license: 版权归原作者所有
content_hash: sha256:ddcf5b7db1c4fca2e7bd240f9c684be5a95088eacaab05b9a818a85ccbcb99ca
---

> **原文标题**：unlink
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/unlink>
> **发布日期**：2018-06-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2018-06-14*

更新于
*2023-04-
22*

作者
*mian*

*7~9 分钟*
阅读

一些堆溢出方面的关于unlink的知识

## 原理

glibc中间维护的bins其实是用来存放malloc时从heap中割下来的堆,为了避免在heap中割下了太多的连续的free chunk，系统会将free chunk自动合并到top chunk中去（top chunk指系统heap中最高位未分配的那个chunk）或者合并成为更大的一个chunk。

## 条件：

相邻的两块chunk 一块为top chunk 一块为free chunk 或者两块两块 free chunk。所以我们要做的是先连续割两块chunk，保证他们是连续的，以保证他们会unlink。

> 在溢出时之所以要覆写p位，就是为了能够触发unlink

## 流程：

如果上一块是free chunk
  合并上一块chunk并对上一块做unlink
如果下一块是
  top：合并到top
  一般chunk：
    是free chunk：合并下一块chunk，并对下一块做unlin。最终加入unsortedbin
    正在使用中：加入unsortedbin

## 最终结果

所有的同样大小的free chunk递归合并

## 例子

假定有三块连续的smallchunk
第一块第二块freed，第三块issued。
***********************************
prevsize = 0
size = 0x80
fd = &smallbin
bk = &smallbin
***********************************
prevsize = 0
size = 0x80
***********************************
prevsize = 0
size = 0x81(p位+1代表上一块已经使用已经使用)
***********************************

free(p)(第二块),就会导致一二两块合并，从而触发unlink
系统检验p+size 与p-prevsize得到了上下两个块的头

> p+0x10为FD，p+0x18为BK

```
unlink(P,FD,BK)
{
    P = p
    FD = P -> BK
    BK = P -> FD
    FD -> BK = BK
    BK -> FD = FD
}
```

相当于将这个块从bin中脱链。然后系统会将上一个块更改size之类的，然后链到unsortedbin上。

## 预期利用方式

将程序劫持到shellcode中

> shellcode是一段用于利用软件漏洞而执行的代码，以其经常让攻击者获得shell而得名。 shellcode常常使用机器语言编写。

利用unlink导致返回了weichunk中指向的地址。最后触发任意写，将必须触发的函数在got表中值改到shellcode，或者更改函数指针变量的值导致触发system()。

## 利用思路:

首先很直观地想到通过堆溢出q堆盖掉后面的FD和BK，将fd改为gou entry -12，将bk 改为 shellcode 的地址，将size低位改为1。在free(q)时会发生如下过程：

```
free(q)
FD = P->fd = got entry -12
BK = P->bk =sc(shellcode) addr
FD->bk=BK(got hijacking)
got entry -12 +12 = sc addr
BK->fd=FD
sc addr+8=got entry -12
```

在此过程后，会会进行一次任意写将FD+0x10的地方写入shellcode
然而在现实情况中，现代的glibc会有着针对chunk的检查以及其他保护机制，使得该方法无法使用。
因此我们的利用方式是
***********************************
prevsize = 0
size = 0x80

***********************************
prevsize = 0
size = 0x91
< r指向此处>
***********************************
prevsize = 0
size = 0x80(p位+1代表上一块已经使用已经使用)
< q指向此处>
***********************************
通过对于第二个chunk进行堆溢出将第二个块整体盖掉然后在其中伪造一个chunk并且改写第三个堆块的prev_size
最后变为
***********************************
prevsize = 0
size = 0x80

***********************************
prevsize = 0
size = 0x91
fake prev_size = 0x90< r指向此处>
fake size = 0x80
fake fd = &r-0x18
fake bk = &r-0x10
***********************************
prevsize = 0x80
size = 0x80(p位+1代表上一块已经使用已经使用)
< q指向此处>
***********************************
这样子在可以绕过两个检查，成功将r并入了chunk中从而进行任意写。
具体流程：
free(q)
找到q与r都是freed
找到了最下面的q，通过q-0x10找到的prev_size。q-0x10-prev_size找到r。对于r执行unlink
跳过了check：
r->fd->bk == r = *(&r-0x18+0x18) ==r
f->bk->fd == r = *(&r-0x18+0x18) ==r

FD->bk = BK =》*（&r-0x18+0x18）=&r-0x10
BK->fd = FD =》*（&r-0x10+0x10）=&r-0x18

大功告成

[从零开始的ctf之路](/categories/从零开始的ctf之路)

[pwn](/tags/pwn)[堆](/tags/堆)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[7月 15, 2018

#### ROP与ROP的实践](/archives/rop%E4%B8%8Erop%E7%9A%84%E5%AE%9E%E8%B7%B5)

[6月 15, 2018

#### 巧绕NX与ascii armoring-ret2plt](/archives/%E5%B7%A7%E7%BB%95nx%E4%B8%8Easciiarmoring-ret2plt)

[6月 14, 2018

#### linux上的链接](/archives/linux%E4%B8%8A%E7%9A%84%E9%93%BE%E6%8E%A5)

[下一篇

格式化字符串漏洞](/archives/%E6%A0%BC%E5%BC%8F%E5%8C%96%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%BC%8F%E6%B4%9E)
[上一篇

pwn的杂记](/archives/pwn%E7%9A%84%E6%9D%82%E8%AE%B0)
