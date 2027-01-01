---
title: dexguard反混淆-unidbg去除BR寄存器跳转
author: oacia
blog_name: oaciaのBbBlog~
blog_url: https://oacia.dev/
source_url: https://oacia.dev/unidbg-anti-br
published_at: '2024-09-08'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- reverse
- 安卓逆向
- 区块链
- 学习笔记
- 破解实战
- 前端
- CTF
summary: '# 前言 这几天一直在和 so 层的强混淆对抗，前几天有朋友问我有没有试过 IL 层面的反混淆，正好这个月遇到了一个 dexguard 的强混淆样本，所以就想试试 IL 层面的反混淆，ida 中最为出名的应该就是 ida microcode
  了，但即使在两年前曾经为了研究区块链合约的字节码而学习过李樾和谭添老师的静态分...'
license: 版权归原作者所有
content_hash: sha256:9c3d6c8875545c99882ab5dcb28257f27e8856a8f2c0d59b4d4983a16b574a55
---

> **原文标题**：dexguard反混淆-unidbg去除BR寄存器跳转
> **作者 / 博客**：oacia（[oaciaのBbBlog~](https://oacia.dev/)）
> **原文链接**：<https://oacia.dev/unidbg-anti-br>
> **发布日期**：2024-09-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

这几天一直在和 so 层的强混淆对抗，前几天有朋友问我有没有试过 `IL` 层面的反混淆，正好这个月遇到了一个 dexguard 的强混淆样本，所以就想试试 `IL` 层面的反混淆，ida 中最为出名的应该就是 `ida microcode` 了，但即使在两年前曾经为了研究区块链合约的字节码而学习过李樾和谭添老师的静态分析，然而并没有什么太大的进展… 果然 static analysis 是一门大学问呐 ref Hex-Rays Microcode API vs. Obfuscating Compiler

之后又去试了试 `Binary Ninja` , 现在它的 `medium IL` 从编译器层面已经优化已经棒了，甚至有些 br 跳转的地址都可以自动在 IL 中体现出来

![image-20240908134728273](./images/01.webp)

不过还是没有办法直接去操作 IL, 所以最终回归到了 aarch64 汇编层面的 patch, 只是倘若遇到不透明谓词和指令替换的话，bninja 就没有办法自动计算出来这个这个自动计算的地址了

![image-20240908134636750](./images/02.webp)

所以为了可以完整的去除 br 寄存器跳转，还得是 unidbg 呀！

关于 unidbg 的基本用法，可以参考 [unidbg 学习笔记](https://oacia.dev/unidbg-usage/)

一篇非常好的文章 [原创] 记一次基于 unidbg 模拟执行的去除 ollvm 混淆

# unidug 环境搭建

首先在 `unidbg-android/src/test/java` 新建一个我们自己的 package 和类，然后初始化一下

```java
antibr(){
```

接下来，我们将对每一条运行过的指令利用 unidbg 的 unicorn 引擎进行 hook, 基本用法如下

```java
public void code_walk()
```

# 寄存器跳转基本类型

接下来我们考虑寄存器跳转混淆的基本类型，总体可以分为直接跳转和分支跳转这两种类型

## 直接跳转

对于直接跳转来说，我们只需要在 `BR` 或 `BLR` 跳转的地方直接 patch 这一行汇编即可完成去混淆

**BR 直接跳转**

![image-20240908155626078](./images/03.webp)

**BLR 直接跳转**

![image-20240908160041474](./images/04.webp)

## 分支跳转

一个标准的分支跳转由下面的四行指令构成，依次为比较 ( `CMP` 或 `TST` ), 条件赋值 ( `CSEL` ), 地址取值 ( `LDR` ), 跳转 ( `BR` )

![image-20240908160322876](./images/05.webp)

假设条件 `EQ` 满足时赋值为 `[X12]` , 所跳转的地址为 `loc_a` ; 条件 `EQ` 不满足时赋值为 `[X9]` , 所跳转的地址为 `loc_b`

由此我们可以将一个分支跳转还原成如下的指令:

```bash
NOP #原 CMP 或 TST 需要被 NOP
```

这样即可完成一次分支跳转的修复

当然我们需要考虑到一些特殊的情况，例如下图所示

在 `LDR` 指令和 `BR` 指令间包含了其他的运行相关的指令，此时假如我们将 `LDR` 指令 patch 为分支跳转，将会导致参数的丢失，所以我们需要进行指令移动，将 LDR 指令下移到 BR 指令的上一行，同时将 `BR` 和 `LDR` 之间的指令上移一行

![image-20240908161340563](./images/06.webp)

这一种情况经过修复之后的汇编应如下所示

```bash
NOP
```

# unidbg 反混淆

要想对寄存器跳转去混淆，我们首先需要去辩别这个 BR 跳转究竟有没有分支，即判断之前运行过的指令中有没有 `CSEL` 相关的指令，为了实现指令和寄存器的回溯，我们必须要去维护一个数据结构去保存他们，倘若使用 Stack 这种后进先出的模式，那么随着指令的不断运行，这个 stack 会变地越来越大，这其实是我们不希望看到的。而 Queue 这种先进先出的模式，确实可以让我们维护一个最近运行的十条指令的循环队列，但是这也会带来一个问题就是当我们想进行指令回溯的时候，获取到的第一条指令并非 `BR` 跳转指令的上一条指令，所以这里的数据结构我们可以选择 Deque 这种双端队列的结构，来方便的去实现 `添加元素到队尾` ， `取队尾元素并删除` 以及当队列长度达到设定的阈值时，进行 `取队首元素并删除` 的操作

首先定义一个指令类 `InsAndCtx` ，在这个类定义了每运行一条指令后，需要记录的地址，汇编以及寄存器

```java
// 保存指令和寄存器环境类：
```

随后在 `code_walk` 中维护一个大小为 10 的循环双端队列

```java
public void code_walk()
```

而在 br 寄存器跳转去混淆之前，因为所有的 patch 都是在 unidbg 运行结束后进行 patch 的，所以我们需要定义一个 patch 类，用来记录 patch 相关的信息

```java
private List<PatchBR> patch_list;
```

之后便是寄存器跳转核心识别代码的编写了，主要就是将前面找出的基本类型所对应的情况一一判断过去

而 dexguard 的 `BLR` 寄存器跳转，是会跳转到外部的导入函数中去执行的，对于这种情况跳转，待跳转的地址在混淆库的外部，符号是不可知的，具体形如这种样子

![image-20240908225151439](./images/07.png)

在这种情况下，我们可以使用 unidbg 提供的 `findClosestSymbolByAddress` 函数来找到对应的符号

unidbg自实现地址反推符号 findHookedSymbol

自实现地址反推符号被确认其实是非必要的，此处仅作记录用

首先在 `unidbg-api/src/main/java/com/github/unidbg/spi/` 下增加一个 `HookedSymbol` 类

```java
package com.github.unidbg.spi;
```

随后修改 `unidbg-api/src/main/java/com/github/unidbg/spi/AbstractLoader.java` , 修改的部分如图所示

![image-20240908230357126](./images/08.webp)

```java
protected final Map<Long, HookedSymbol> hookedSymbolMap = new HashMap<>();
```

之后在 `unidbg-api/src/main/java/com/github/unidbg/spi/Loader.java` 中加上先前添加的函数 `findHookedSymbol`

![image-20240908230519111](./images/09.webp)

```java
HookedSymbol findHookedSymbol(long address);
```

随后来到 `unidbg-android/src/main/java/com/github/unidbg/linux/LinuxModule.java` , 在此处重载 `findClosestSymbolByAddress` 函数

![image-20240908231130325](./images/10.webp)

```java
@Override
```

通过地址寻找符号的代码如下，但是需要注意的是，其实 JNI 函数的调用也会用到 BLR 寄存器跳转，所以说如果我们发现一个非法地址无法找到对应的符号，那么保留这个 `BLR` 的寄存器跳转就可以啦

```java
if(pb.br_jump_to.get(0)<0||pb.br_jump_to.get(0)>module.size){
```

所以说最终的 br 反混淆代码如下～

```java
package com.test.antibr;
```

# 参考资料

- [原创] 记一次基于 unidbg 模拟执行的去除 ollvm 混淆
- 吾爱破解 2024 春节红包活动 WP (全，含 Android 高级题)
