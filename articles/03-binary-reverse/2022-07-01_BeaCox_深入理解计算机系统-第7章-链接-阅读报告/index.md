---
title: 《深入理解计算机系统》第7章：链接 阅读报告
author: BeaCox
blog_name: BeaCox's Blog
blog_url: https://blog.beacox.space/
source_url: https://blog.beacox.space/posts/csapp-7
published_at: '2022-07-01'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- CSAPP
- 系统
summary: tech & life
license: 版权归原作者所有
content_hash: sha256:9d8b2baf88b679f7f4304676eeac826bfe81857ffd953bd6e2e947305180a063
---

> **原文标题**：《深入理解计算机系统》第7章：链接 阅读报告
> **作者 / 博客**：BeaCox（[BeaCox's Blog](https://blog.beacox.space/)）
> **原文链接**：<https://blog.beacox.space/posts/csapp-7>
> **发布日期**：2022-07-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这篇文章是阅读《深入理解计算机系统》第7章：链接后写下的，很多地方写得并不详细，也无法保证完全正确。主要是为了记录我学习链接相关知识的过程，仅供参考。

## 什么是链接？ [#](#%e4%bb%80%e4%b9%88%e6%98%af%e9%93%be%e6%8e%a5)

> 链接是将各种代码和数据片段收集并组合成为一个单一文件的过程，这个文件可被加载（复制）到内存并执行。

链接可以执行于编译时、加载时、运行时。

## 编译器驱动程序 [#](#%e7%bc%96%e8%af%91%e5%99%a8%e9%a9%b1%e5%8a%a8%e7%a8%8b%e5%ba%8f)

> 大多数编译系统提供*编译器驱动程序*(compile driver)，它代表用户在需要时调用语言预处理器、编译器、汇编器和链接器。

用GNU编译系统构造程序时，我们调用*GCC*(GNU Compiler Collection)驱动程序。

GCC有几个常用的参数：

| 参数 | 功能 |
| --- | --- |
| -c | 将源文件编译成目标文件但不链接 |
| -d | 在执行过程中打印出所有的调试信息 |
| -S | 将源文件编译成汇编代码，不进行汇编和链接 |
| -E | 只对源文件进行预处理，不进行编译、汇编、链接 |
| -o | 指明输出文件名为file |
| -g | 打开调试开关，让编译的目标文件有调试信息 |
| -O0, -O1, -O2, -O3 | 控制代码优化强度，-O3最强 |

### 举个例子 [#](#%e4%b8%be%e4%b8%aa%e4%be%8b%e5%ad%90)

![](https://blog.beacox.space/posts/img001.png)

要通过上图源程序一步步构造成一个完全链接的可执行目标文件，需要以下几步：

![](https://blog.beacox.space/posts/img002.png)

每一步对应如下代码：

```shell
gcc -E -o main.i main.c # 预处理
gcc -S -o main.s main.i # 编译
as -o main.o main.s # 汇编
ld -static -o prog main.o sum.o # 链接
```

## 可重定位目标文件 [#](#%e5%8f%af%e9%87%8d%e5%ae%9a%e4%bd%8d%e7%9b%ae%e6%a0%87%e6%96%87%e4%bb%b6)

如图所示是典型的ELF可重定位目标文件的格式。

![](https://blog.beacox.space/posts/img003.png)

ELF：Executable and Linkable Format(可执行可链接格式)

ELF头以一个16字节的序列开始，前四个字节被称为魔数，用来确认文件类型；第5个字节表示ELF文件类型：0x1代表32位，0x2代表64位；第6个字节表示字节序：0x1代表小端法，0x2代表大端法；第7个字表示ELF的版本号，通常都是0x1；剩余的字节填充为0。ELF头剩下的部分包含帮助链接器语法分析和解释目标文件的信息。

夹在ELF头和节头部表之间的都是节。较为重要的节如下：

| 名称 | 内容 | 备注 |
| --- | --- | --- |
| .text | 已编译程序的机器代码 |  |
| .rodata | read-only data。比如printf语句中的格式串 |  |
| .data | 已初始化的全局和静态变量 | 局部变量不在.data也不在.bss，保存在栈中 |
| .bss | 未初始化以及初始化为0的的全局和静态变量 | 不占据空间，仅是占位符 |
| .symtab | **符号表**，包含在程序中定义和引用的函数和全局变量的信息 |  |
| .rel.text | 机器代码的重定位信息 |  |
| .rel.data | 被模块引用或定义的所有全局变量的重定位信息 |  |

## 符号和符号表 [#](#%e7%ac%a6%e5%8f%b7%e5%92%8c%e7%ac%a6%e5%8f%b7%e8%a1%a8)

链接过程的本质就是将不同的目标文件粘合在一起，而**符号**则可以看作是链接过程的**粘合剂**。

下图为ELF符号表的条目：

![](https://blog.beacox.space/posts/img004.png)

在使用`readelf -s main.o`命令查看`main.o`程序的符号表时，要注意section字段有3个特殊的伪节：

| 名称 | 含义 |
| --- | --- |
| ABS | 代表不被重定位的符号 |
| UNDEF | 代表未定义的符号，即在本目标模块中引用、在别处定义的符号 |
| COMMON | 表示还未被分配位置的未初始化的数据目标 |

**注意：只有可重定位目标文件中才有这些伪节，可执行目标文件中没有。**

`COMMON`和`.bss`的区别：

- COMMON: 未初始化的全局变量
- .bss: 未初始化的静态变量，以及初始化为0的全局或静态变量

## 符号解析与静态库 [#](#%e7%ac%a6%e5%8f%b7%e8%a7%a3%e6%9e%90%e4%b8%8e%e9%9d%99%e6%80%81%e5%ba%93)

### 符号解析 [#](#%e7%ac%a6%e5%8f%b7%e8%a7%a3%e6%9e%90)

> 链接器解析符号引用的方法是将每个引用与它的可重定位目标文件的符号表中的一个确定的符号定义关联起来。

换言之，一个符号至少要对应一个定义，无论两者是在同一模块还是不同模块。(每个模块中每个局部符号只有一个定义，全局符号引用解析的情况较为复杂，因为多个目标文件可能会定义相同名字的全局符号)

- 强符号：函数和已初始化的全局变量
- 弱符号：未初始化的全局变量

编译器解析多重定义的全局符号有以下三条规则：

- 不允许有多个同名的强符号
- 如果有一个强符号和多个弱符号同名，那么选择强符号
- 如果有多个弱符号同名，那么从这些弱符号中任意选择一个

规则2和规则3常常引发一些不易察觉的错误。为了避免此类错误，可以在编译时添加`-fno-common`选项，该选项会使得链接器在 遇到多重定义的全局符号时触发一个错误；或者添加`-Werror`选项，该选项会把所有的警告变成错误。

### 静态库 [#](#%e9%9d%99%e6%80%81%e5%ba%93)

> 所有的编译系统都提供一种机制，将所有相关的目标模块打包成为一个单独的文件，称为*静态库*。

静态库文件，又称存档(archive)文件。

![](https://blog.beacox.space/posts/img005.png)

将上图`addvec.c`和`multvec.c`构造成一个静态库：

```shell
gcc -c addvec.c multvec.c
ar rcs libvector.a addvec.o multvec.o
```

第一行代码得到两个目标文件`addvec.o`和`multvec.o`，再输入第二行代码就构造了一个名为`libvector.a`的静态库。下图程序可以调用这个静态库，其中`vector.h`定义了这个静态库`libvector.a`中的函数原型。

![](https://blog.beacox.space/posts/img006.png)

```
gcc -c main2.c
gcc -static -o prog2c main2.o ./libvector.a
```

上述代码将源文件`main2.c`编译为目标文件`main2.o`，然后链接目标文件`main2.o`和静态库文件`libvector.a`，创建了可执行文件`prog2c`。过程如下图所示：

![](https://blog.beacox.space/posts/img007.png)

由于链接器判定`main2.o`只引用了`libvector.a`中`addvec.o`的`addvec`符号，因此只复制`addvec.o`到可执行文件，而不复制`multvec.o`。

## 静态库的解析过程 [#](#%e9%9d%99%e6%80%81%e5%ba%93%e7%9a%84%e8%a7%a3%e6%9e%90%e8%bf%87%e7%a8%8b)

```shell
gcc -static -o prog2c main2.o ./libvector.a
```

上一节中使用上式链接源文件和静态库，其中涉及到利用静态库解析符号引用。具体过程如下：
链接器维护3个集合，分别为：

- E，输入的可重定位目标文件集合
- U，引用了但是尚未定义的符号的集合
- D，已定义的符号的集合

链接器从左到右扫描可重定位目标文件和存档（静态库）文件，因此首先输入可重定位目标文件`main.o`。`main.o`进入集合E；`addvec`和`printf`符号没有在`main.o`中被定义，因此进入集合U；剩余的进入集合D。

![](https://blog.beacox.space/posts/img008.png)

接着，继续扫描到存档文件`libvector.a`，存档文件不进入集合E。链接器尝试匹配U中未解析的符号和由存档文件成员定义的符号，链接器发现`libvector.a`的成员`addvec.o`中存在符号`addvec`的定义，因此将`addvec.o`加入集合E，并将`addvec`从集合U中删除，另外`addvec.o`中定义的其他符号，即`addcnt`会被加入到集合D中。对静态库中每个成员目标文件都会进行上述过程，此例中另一个成员`multvec.o`没有定义U中的符号，因此集合U和D不发生变化，链接器继续处理下一个输入的文件。

![](https://blog.beacox.space/posts/img009.png)

上面的代码实际上隐式执行了对静态库`libc.a`的链接，实际上会输入`libc.a`，执行上述过程后集合情况如下：

![](https://blog.beacox.space/posts/img010.png)

此时集合U为空，说明没有未定义的符号，链接器将合并和重定位E中的目标文件，构造可执行目标文件。若集合U非空，则说明有未定义的符号，链接器将输出一个错误并终止。

这个过程也解释了命令行输入文件的顺序的重要性，例如将`main2.o`与`./libvector.a`互换位置，由于输入`libvector`时集合U为空，因此`addvec.o`不会被加入集合E，因此最后集合U中会存在未定义符号`addvec`，从而导致错误。

## 重定位 [#](#%e9%87%8d%e5%ae%9a%e4%bd%8d)

在上一节中链接器确定了一个集合E，即要合并的目标文件，接下来就需要进行重定位操作。重定位分为两步：

- 重定位节和符号定义
- 重定位节中的符号引用

### 重定位节和符号引用 [#](#%e9%87%8d%e5%ae%9a%e4%bd%8d%e8%8a%82%e5%92%8c%e7%ac%a6%e5%8f%b7%e5%bc%95%e7%94%a8)

示意图如下：

![](https://blog.beacox.space/posts/img011.png)

这一步完成后，程序中每条指令和全局变量都有唯一的运行时内存地址了。

### 重定位节中的符号引用 [#](#%e9%87%8d%e5%ae%9a%e4%bd%8d%e8%8a%82%e4%b8%ad%e7%9a%84%e7%ac%a6%e5%8f%b7%e5%bc%95%e7%94%a8)

这一步依赖重定位条目，对于代码的重定位条目位于`.rel.text`，对于已初始化数据的重定位条目位于`.rel.data`。

![](https://blog.beacox.space/posts/img012.png)

上图展示了ELF重定位条目的结构体定义。其中`type`（重定位类型)有32种，需要知道的有两种：

- R_X86_64_PC32（PC相对地址，PC值通常是下一条指令在内存中的地址）
- R_X86_64_32（绝对地址）

关于重定位的计算，可以参考[【CSAPP-深入理解计算机系统】7-6. 重定位_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1JL411L7ku/?spm_id_from=333.788&vd_source=4e92f73cbc9617a81ba285264ffa8b21)

## 可执行目标文件 [#](#%e5%8f%af%e6%89%a7%e8%a1%8c%e7%9b%ae%e6%a0%87%e6%96%87%e4%bb%b6)

![](https://blog.beacox.space/posts/img013.png)

如图所示为典型的ELF可执行目标文件
ELF可执行文件的连续的片被映射到连续的内存段，程序头部表描述了这种映射关系。

将程序从磁盘复制到内存的过程叫做**加载**。加载器运行时，创建内存映像，在程序头部表的引导下，加载器将可执行文件的片复制到代码段和数据段，然后加载器跳转到程序的入口点。

![](https://blog.beacox.space/posts/img014.png)

如图所示为Linux x86-64运行时的内存映像。

## 动态链接共享库 [#](#%e5%8a%a8%e6%80%81%e9%93%be%e6%8e%a5%e5%85%b1%e4%ba%ab%e5%ba%93)

> *共享库*是一个目标模块，在运行或加载时，可以加载到任意的内存地址，并和一个在内存中的程序链接起来。这个过程称为*动态链接*，是由一个叫做*动态链接器*的程序来执行的。

构造共享库的方式与构造静态库的方式很相似，只需将构造静态库的代码修改为：

```shell
gcc -shared -fpic -o libvector.so addvec.c multvec.c
```

动态链接共享库的过程如图所示：

![](https://blog.beacox.space/posts/img015.png)

此外，还可以从应用程序中加载和链接共享库。

![](https://blog.beacox.space/posts/img016.png)

`dlopen`函数加载和链接共享库`filename`

![](https://blog.beacox.space/posts/img017.png)

`dlsym`函数返回输入符号的地址

![](https://blog.beacox.space/posts/img018.png)

如果没有其他共享库还在使用该共享库，`dlclose`函数就卸载该共享库

![](https://blog.beacox.space/posts/img019.png)

`dlerror`函数返回`dlopen`、`dlsym`或`dlclose`函数的错误信息。

### *库打桩机制 [#](#%e5%ba%93%e6%89%93%e6%a1%a9%e6%9c%ba%e5%88%b6)

作用：截获对共享库函数的调用，用其他代码取代

- 编译时打桩
- 链接时打桩
- 运行时打桩
