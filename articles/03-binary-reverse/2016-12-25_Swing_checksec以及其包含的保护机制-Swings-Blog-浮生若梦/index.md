---
title: checksec以及其包含的保护机制 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/Checksec-and-the-protection-mechanisms-it-contains.html
published_at: '2016-12-25'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 今天在编译一个题目的时候遇到了一些问题，不知道怎么关闭和开启部分保护
license: 版权归原作者所有
content_hash: sha256:88d98f0112f0db22d6f7b9ef41c9d616186560eec3c29defa44211d159c277a2
---

> **原文标题**：checksec以及其包含的保护机制 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/Checksec-and-the-protection-mechanisms-it-contains.html>
> **发布日期**：2016-12-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20161226

checksec及其包含的保护机制

今天由于编译程序的时候，老是不知道怎么只开启自己想要的保护，所以稍微查阅了一些资料。
安全机制包括DEP、ASLR等。在编写漏洞利用代码的时候，需要特别注意目标进程是否开启了DEP（Linux下对应NX）、ASLR（Linux下对应PIE）等机制，例如存在DEP（NX）的话就不能直接执行栈上的数据，存在ASLR的话各个系统调用的地址就是随机化的。

## 一、checksec

checksec是一个脚本软件，也就是用脚本写的一个文件，不到2000行，可用来学习shell。
源码下载地址：
<http://www.trapkit.de/tools/checksec.html>
<https://github.com/slimm609/checksec.sh/>
下载地址：

```bash
wget https://github.com/slimm609/checksec.sh/archive/1.6.tar.gz
```

### 用途：

它是用来检查可执行文件属性，例如PIE, RELRO, PaX, Canaries, ASLR, Fortify Source等等属性。

### 使用方法：

checksec的使用方法：

```bash
checksec –file /usr/sbin/sshd
```

如果是学习二进制漏洞利用的朋友，建议大家使用gdb里peda插件里自带的checksec功能，如下：

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/checksec.png)

## 二、CANNARY(栈保护)

这个选项表示栈保护功能有没有开启。
栈溢出保护是一种缓冲区溢出攻击缓解手段，当函数存在缓冲区溢出攻击漏洞时，攻击者可以覆盖栈上的返回地址来让shellcode能够得到执行。当启用栈保护后，函数开始执行的时候会先往栈里插入cookie信息，当函数真正返回的时候会验证cookie信息是否合法，如果不合法就停止程序运行。攻击者在覆盖返回地址的时候往往也会将cookie信息给覆盖掉，导致栈保护检查失败而阻止shellcode的执行。在Linux中我们将cookie信息称为canary。
gcc在4.2版本中添加了-fstack-protector和-fstack-protector-all编译参数以支持栈保护功能，4.9新增了-fstack-protector-strong编译参数让保护的范围更广。
因此在编译时可以控制是否开启栈保护以及程度，例如：

```bash
gcc -fno-stack-protector -o test test.c  //禁用栈保护
gcc -fstack-protector -o test test.c   //启用堆栈保护，不过只为局部变量中含有 char 数组的函数插入保护代码
gcc -fstack-protector-all -o test test.c //启用堆栈保护，为所有函数插入保护代码
```

## 三、FORTIFY

这个保护机制查了很久都没有个很好的汉语形容，根据我的理解它其实和栈保护都是gcc的新的为了增强保护的一种机制，防止缓冲区溢出攻击。由于并不是太常见，也没有太多的了解。
举个例子可能简单明了一些：
一段简单的存在缓冲区溢出的C代码

```c
void fun(char *s) {
        char buf[0x100];
        strcpy(buf, s);
        /* Don't allow gcc to optimise away the buf */
        asm volatile("" :: "m" (buf));
}
```

用包含参数-U_FORTIFY_SOURCE编译

```
08048450 <fun>:
  push   %ebp               ;
  mov    %esp,%ebp

  sub    $0x118,%esp        ; 将0x118存储到栈上
  mov    0x8(%ebp),%eax     ; 将目标参数载入eax
  mov    %eax,0x4(%esp)     ; 保存目标参数
  lea    -0x108(%ebp),%eax  ; 数组buf
  mov    %eax,(%esp)        ; 保存
  call   8048320 <strcpy@plt>

  leave                     ;
  ret
```

用包含参数-D_FORTIFY_SOURCE=2编译

```
08048470 <fun>:
  push   %ebp               ;
  mov    %esp,%ebp

  sub    $0x118,%esp        ;
  movl   $0x100,0x8(%esp)   ; 把0x100当作目标参数保存
  mov    0x8(%ebp),%eax     ;
  mov    %eax,0x4(%esp)     ;
  lea    -0x108(%ebp),%eax  ;
  mov    %eax,(%esp)        ;
  call   8048370 <__strcpy_chk@plt>

  leave                      ;
  ret
```

我们可以看到gcc生成了一些附加代码，通过对数组大小的判断替换strcpy, memcpy, memset等函数名，达到防止缓冲区溢出的作用。

## 四、NX（DEP）

NX即No-eXecute（不可执行）的意思，NX（DEP）的基本原理是将数据所在内存页标识为不可执行，当程序溢出成功转入shellcode时，程序会尝试在数据页面上执行指令，此时CPU就会抛出异常，而不是去执行恶意指令

gcc编译器默认开启了NX选项，如果需要关闭NX选项，可以给gcc编译器添加-z execstack参数。
例如：

```bash
gcc -z execstack -o test test.c
```

在Windows下，类似的概念为DEP（数据执行保护），在最新版的Visual Studio中默认开启了DEP编译选项。

## 五、PIE（ASLR）

一般情况下NX（Windows平台上称其为DEP）和地址空间分布随机化（ASLR）会同时工作。内存地址随机化机制（address space layout randomization)，有以下三种情况

```bash
0 - 表示关闭进程地址空间随机化。
1 - 表示将mmap的基址，stack和vdso页面随机化。
2 - 表示在1的基础上增加栈（heap）的随机化。
```

可以防范基于Ret2libc方式的针对DEP的攻击。ASLR和DEP配合使用，能有效阻止攻击者在堆栈上运行恶意代码。
Built as PIE：位置独立的可执行区域（position-independent executables）。这样使得在利用缓冲溢出和移动操作系统中存在的其他内存崩溃缺陷时采用面向返回的编程（return-oriented programming）方法变得难得多。
liunx下关闭PIE的命令如下：

```bash
sudo -s echo 0 > /proc/sys/kernel/randomize_va_space
```

单独关掉

EOFCHECKSUM_OK
