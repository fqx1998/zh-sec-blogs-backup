---
title: Doop学习 part 1 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/doop-1
published_at: '2022-09-08'
archived_at: '2026-12-29'
category: 05-code-audit
tags:
- 污点分析
- 自动化
- doop
- Java
summary: 基本使用 doop仓库是一个gradle项目，./doop其实就是一个bash去调用gradle命令。
license: 版权归原作者所有
content_hash: sha256:71dfe799fe46449961146a76f3c210929fe0f721e42f8d94d73bfc913e955e94
---

> **原文标题**：Doop学习 part 1 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/doop-1>
> **发布日期**：2022-09-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Doop学习 part 1

基本使用 doop仓库是一个gradle项目，./doop其实就是一个bash去调用gradle命令。

Y4er2022年9月8日6 分钟阅读

[#污点分析](/tags/%E6%B1%A1%E7%82%B9%E5%88%86%E6%9E%90/)[#自动化](/tags/%E8%87%AA%E5%8A%A8%E5%8C%96/)[#doop](/tags/doop/)[#Java](/tags/Java/)

文章目录

[安装](#安装)[基本使用](#基本使用)[添加自己的规则](#添加自己的规则)[另一种自定义规则的方式](#另一种自定义规则的方式)[可能会碰到的报错](#可能会碰到的报错)[文末](#文末)[参考](#参考)

ByteCodeDL只是doop的一个分支，所以我也来看看doop。

## 安装

先装souffle，然后再装doop，doop直接`git clone https://github.com/plast-lab/doop-mirror`。

运行

```bash
./doop --help all
```

![image.png](./images/01.webp)

## 基本使用

doop仓库是一个gradle项目，`./doop`其实就是一个bash去调用gradle命令

```bash
#!/usr/bin/env bash

ARGS=""
while [ "$1" != "" ]; do
    case "$1" in
        # Quote arguments with spaces.
        *\ * )
            ARGS="${ARGS} '$1'"
            ;;
        *)
            ARGS="${ARGS} $1"
            ;;
    esac
    shift
done

# Export number of terminal columns for help display.
if command -v 'tput' &> /dev/null
then
    export COLUMNS=`tput cols`
fi
eval "./gradlew :run -Pargs=\"$ARGS\""
```

还提供了一个`./doopOffline`，就是离线模式的doop。通常在每次调用Doop时，底层构建系统都会检查所有依赖库的更新版本。有时可能需要在离线模式下调用doop。为此目的有一个替代脚本。

```bash
#!/bin/bash
eval './gradlew :run -Pargs="'$@'" --offline'
```

其实就是gradle加了一个offline参数

Doop 执行流程大致可以分为几步：

1. 使用soot生成jimple文件
2. 使用`--generate-jimple`参数可以输出jimple文件，在`output/$(uuid)/database/jimple`文件夹下
3. 将jimple文件转换为datalog引擎的输入事实（.facts）
4. 使用souffle引擎执行选定的分析，将关系输出为`.csv`，即分析结果

以长城杯b4bycoffee为例，解压springboot项目，将class文件打包为jar包

```bash
unzip b4bycoffee.jar
cd BOOT-INF/classes
jar -cvf classes.jar *
```

然后运行

```bash
./doop -a context-insensitive --information-flow spring --fact-gen-cores 16 --souffle-jobs 16  -i /tmp/BOOT-INF/lib/classes.jar --stats none
```

解释一下各个参数

- `-a context-insensitive` 指定分析模式为上下文无关
- `--information-flow spring` 使用 P/Taint 进行污点分析，指定为spring项目
- `--fact-gen-cores 16 --souffle-jobs 16` fact生成和souffle任务并发数
- `-i /tmp/BOOT-INF/lib/classes.jar` 指定输入文件
- `--stats none` 关闭统计

如果是第一次执行会比较慢，因为他会去`http://centauri.di.uoa.gr:8081/`拉一些jar包，等着就行了，第二次就快了。

![image.png](./images/02.webp)

构建完之后可见整个构建过程分为几部分

1. 先编译项目
2. 运行soot-facts-generator生成事实文件在cache文件夹并且拷贝了一份到`out/uuid/database`文件夹
3. analysis分析阶段 调用souffle运行规则
4. 输出结果并且将最新的结果软连接一份到last-analysis目录

![image.png](./images/03.webp)

分析输出的结果如图

```
ubuntu@ubuntu:~/doop$ cat  last-analysis/MockObject.csv
javax.servlet.http.HttpServletRequest::MockObject       javax.servlet.http.HttpServletRequest
javax.servlet.http.HttpServletResponse::MockObject      javax.servlet.http.HttpServletResponse
com.example.b4bycoffee.controller.indexController::MockObject   com.example.b4bycoffee.controller.indexController
com.example.b4bycoffee.controller.coffeeController::MockObject  com.example.b4bycoffee.controller.coffeeController
com.example.b4bycoffee.model.CoffeeRequest::MockObject  com.example.b4bycoffee.model.CoffeeRequest
```

可见spring的controller会被自动进行污点分析。

![image.png](./images/04.webp)

除去`--information-flow`指定为spring以外还支持一些其他的比如webapps javaee项目，这里不再演示了。

## 添加自己的规则

doop的规则是基础规则，只给你了脚手架，针对我们的实际应用我们不得不写一些自定义规则，比如我们想要调用图，那么可以将如下规则保存为my.dl

```
.decl CG(?caller:Method, ?callee:Method)

CG(?caller, ?callee) :-
  mainAnalysis.AnyCallGraphEdge(?invocation, ?callee),
  Instruction_Method(?invocation, ?caller).

.output CG
```

然后加上参数`--extra-logic my.dl`重新构建，查看last-analysis下的CG.csv即可。

## 另一种自定义规则的方式

加参数`--extra-logic`仍然会很慢，会更新依赖包、重新编译、生成facts等固定步骤，有没有更快的方式？

在doop分析的时候可见是用gcc编译成二进制文件来分析

![image.png](./images/05.webp)

这个二进制文件是souffle编译完的可执行文件。

![image.png](./images/06.webp)

可以直接运行这个可执行文件会按照之前的规则重新输出结果，规则文件是`gen_xxx.dl`

![image.png](./images/07.webp)

我们写的my.dl被追加到最后面去执行了。

那么我们想要改自定义的规则可以直接编辑这个`gen_xx.dl`，在最后面追加即可。然后用souffle去运行，毕竟facts事实文件都有了。

```
souffle -F database/ gen_1755044251944027223.dl -j32
```

这里提到bytecodedl是把doop的几部分拆出来做了。用soot-facts-generator生成facts，编写规则之后直接用souffle进行查询。

而doop的好处就是内置的规则比bytecodedl多。

![image.png](./images/08.webp)

缺点很明显就是慢，每次查询都需要下依赖并重新生成facts。

官方也提到了可以生成facts之后用souffle运行自定义规则，我直接复制过来。

在文件 temp.dl 中放入代码：

```
#!java
.decl Var_DeclaringMethod(v: symbol, m: symbol)
.input Var_DeclaringMethod(IO="file", filename="Var-DeclaringMethod.facts", delimiter="\t")

.decl VarPointsTo(c1: symbol, h: symbol, c2: symbol, v: symbol)
.input VarPointsTo(IO="file", filename="VarPointsTo.csv", delimiter="\t")

.decl Temp(v: symbol, h: symbol)
Temp(v, h) :-
  VarPointsTo(_, h, _, v),
  Var_DeclaringMethod(v, "<Example: void test(int)>").

.output Temp
```

复制 Var-DeclaringMethod.facts，使它们与输出关系 VarPointsTo 位于同一目录中（替换$id为您的分析 ID）：

```
#!bash
$ cp out/$id/facts/Var-DeclaringMethod.facts out/$id/database/
```

运行查询并查看其结果：

```
#!bash
$ souffle -F out/$id/database/ temp.dl
$ cat Temp.csv
<Example: void test(int)>/@this <Example: void main(java.lang.String[])>/new Example/0
<Example: void test(int)>/l0#_0 <Example: void main(java.lang.String[])>/new Example/0
<Example: void test(int)>/l3#_32        <Example: void test(int)>/new Cat/1
<Example: void test(int)>/l4#_33        <Example: void test(int)>/new Cat/2
<Example: void test(int)>/$stack5       <Example: void test(int)>/new Dog/0
<Example: void test(int)>/$stack6       <Example: void test(int)>/new Cat/1
<Example: void test(int)>/$stack7       <Example: void test(int)>/new Cat/2
<Example: void test(int)>/$stack8       <Example: void test(int)>/new Cat/0
<Example: void test(int)>/l2#_26        <Example: void test(int)>/new Cat/0
<Example: void test(int)>/l2_$$A_1#_28  <Example: void test(int)>/new Dog/0
<Example: void test(int)>/l2_$$A_2#_29  <Example: void test(int)>/new Cat/0
<Example: void test(int)>/l2_$$A_2#_29  <Example: void test(int)>/new Dog/0
```

这种方式需要你写import facts的规则，比较麻烦。bytecodedl就是这样。

## 可能会碰到的报错

soot生成facts事实的时候可能会报oom异常，这是因为内存给小了，修改build.gradle中

```
def factGenXmx='32G'
def factGenStack='16G'
```

给大一点就行了。

## 文末

其实doop最精华的应该是他的dl规则，我再看明白一点再写文章把。

说是最牛逼的指针分析框架，但实际学习的时候文档不全、资料太少、莫名其妙的报错等各种原因导致学习门槛太高了。

对实际挖洞而言，具体怎么用得再学一学再写，个人倾向于像bytecodedl那样拆出来改一改，加上危险函数sink规则，配合doop原有的spring、webapp的source，输出一条准确的污点分析过后的路径图是最好的。

学无止境啊，共勉吧。

## 参考

下面的链接建议全部看一遍。

1. [Datalog 引擎 Soufflé 指南](https://jckling.github.io/2021/11/22/Other/Datalog%20%E5%BC%95%E6%93%8E%20Souffl%C3%A9%20%E6%8C%87%E5%8D%97/)
2. [指针分析工具 Doop 使用指南](https://jckling.github.io/2021/12/17/Security/%E6%8C%87%E9%92%88%E5%88%86%E6%9E%90%E5%B7%A5%E5%85%B7%20Doop%20%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97/)
3. [Java和Android应用points-to analysis工具Doop的基本使用方法](https://blog.csdn.net/qysh123/article/details/122769061)
4. [Points-to analysis工具Doop的基本使用（2）](https://blog.csdn.net/qysh123/article/details/122773908)
5. [Pointer Analysis](http://yanniss.github.io/points-to-tutorial15.pdf)
6. [doop 101](https://github.com/plast-lab/doop-mirror/blob/master/docs/doop-101.md)

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**fastjson 1.2.80 漏洞分析**](/posts/fastjson-1280/)

[下一篇 →**ByteCodeDL 学习**](/posts/bytecodedl/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年1月18日12 分钟阅读

## [Java静态分析框架Tai-e的简单使用](/posts/simple-use-of-the-java-static-analysis-framework-tai-e/)

思考很久，发现还是自己底子不扎实，于是学了很长一段时间的静态软件分析，看了很多的论文（折磨）和视频，其中包括南京大学谭添、李樾两位老师的课，北大熊英飞老师的课等等，今天就简单写一下谭添、李樾两位老师开发的tai-e指针分析框架的简单使用。

[#tai-e](/tags/tai-e/)[#Java](/tags/Java/)[#污点分析](/tags/%E6%B1%A1%E7%82%B9%E5%88%86%E6%9E%90/)[#自动化](/tags/%E8%87%AA%E5%8A%A8%E5%8C%96/)

[→](/posts/simple-use-of-the-java-static-analysis-framework-tai-e/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2022年9月1日9 分钟阅读

## [ByteCodeDL 学习](/posts/bytecodedl/)

ByteCodeDL也是一款java字节码静态分析工具，它借助了soot-fact-generator + Souffle 两个工具实现了一款声明式的静态分析工具。

[#ByteCodeDL](/tags/ByteCodeDL/)[#Java](/tags/Java/)[#静态分析](/tags/%E9%9D%99%E6%80%81%E5%88%86%E6%9E%90/)[#Datalog](/tags/Datalog/)[#污点分析](/tags/%E6%B1%A1%E7%82%B9%E5%88%86%E6%9E%90/)

[→](/posts/bytecodedl/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年6月8日4 分钟阅读

## [VMware VRealize Network Insight 命令注入和目录穿越及补丁绕过](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)

本文分为两部分，前半部分主要是对VMSA-2022-0031的分析，后半部分是我挖的补丁绕过，官方公告是VMSA-2023-0012。

[#vRNI](/tags/vRNI/)[#Java](/tags/Java/)[#RCE](/tags/RCE/)

[→](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)
