---
title: how to compile WinAFL
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2016/10/29/how-to-compile-WinAFL
published_at: '2016-10-29'
archived_at: '2027-01-02'
category: 04-vuln-research
tags:
- fuzz
- winafl
summary: '0x00: 前言以前给自己挖了好多坑，结果就是现在要一个一个填，比如winafl的改造，需要重新编译，按照github上给出的方案编译遇到了问题，之后填了这个坑，这段时间又接触了相关的东西，就把这些东西拿出来记录一下，方便以后自己查看。'
license: 版权归原作者所有
content_hash: sha256:5f09d9dda8015c677b753b23a5924f4341983608e251f2e5231fb5d37248a3f1
---

> **原文标题**：how to compile WinAFL
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2016/10/29/how-to-compile-WinAFL>
> **发布日期**：2016-10-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 0x00: 前言

以前给自己挖了好多坑，结果就是现在要一个一个填，比如winafl的改造，需要重新编译，按照`github`上给出的方案编译遇到了问题，之后填了这个坑，这段时间又接触了相关的东西，就把这些东西拿出来记录一下，方便以后自己查看。

#### 0x01: 遇到的问题

之前的测试环境：

- windows 10 x64
- vs 2015

编译的方法：

```
For a 32-bit build:
```

```
mkdir build32
cd build32
cmake .. -DDynamoRIO_DIR=..\path\to\DynamoRIO\cmake
cmake --build . --config Release
```

```
For a 64-bit build:
```

```
mkdir build64
cd build64
cmake -G"Visual Studio 10 Win64" .. -DDynamoRIO_DIR=..\path\to\DynamoRIO\cmake
cmake --build . --config Release
```

```
不过要注意，DR的路径一定要是绝对路径。
```

然后遇到了这样的问题

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/compile_winafl/build_failed.png)

一堆的链接错误….

```
出现这样的问题是因为你vs版本的问题，用2010就可以了。
```

#### 0x02: 正确的姿势

首先上测试环境:

- windows7 x64
- vs2010

按照之前的方法编译，遇到了这样的一个问题。

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/compile_winafl/failed.png)

这个是因为`是VS用来进行COFF格式转换的工具cvtres.exe被破坏了。`

```
cvtres.exe被破坏的原因是因为我刚装了.Net Framework，.Net Framework 自带了一个更新的cvtres.exe，却让原来VS2010中的cvtres.exe动不起来了。并且在VS编译时，VS自带的cvtres.exe在PATH环境变量的前面，所以COFF转换失败。
知道原因就很好解决了:把VS2010中的两个cvtres.exe删掉或改名字，让VS可以使用.Net Framework 4.5安装的cvtres.exe，就OK了。
```

再次编译

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/compile_winafl/bingo.png)

搞定了32位的编译，之后是64位的

![](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/compile_winafl/bingo64.png)

#### 0x03 : 结束语

现在已经可以编译了，也可以用vs调试了，这样就可以开始愉快的`winafl`改造工作了吧~
