---
title: Cobalt Strike Aggressor Script （第一课）
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2020-03-02/4
published_at: '2020-03-02'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 前言 在后渗透阶段，目前较为流行的C2平台就属Cobalt Strike做的比较优秀了；目前国内的论坛、网站上已经放出很多版本，最新的为Cobalt Strike 3.14，目前最新版本4.0已不再有试用版。 起初我刚接触Cobalt
  Strike时，觉得非常不习惯，从Metasploit萌新走来，觉得这个图形化软件远...
license: 版权归原作者所有
content_hash: sha256:0e04a2f5d7df8332cbdb46c9d533ef920ac4c0d709240af6c74c81b1c7ac1569
---

> **原文标题**：Cobalt Strike Aggressor Script （第一课）
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2020-03-02/4>
> **发布日期**：2020-03-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2020.03.02·
倾旋

本文目录

- - [前言](#前言)
  - [Aggressor Script](#aggressor-script)
  - [安装Sleep语言环境](#安装sleep语言环境)
  - [Sleep语言数据类型](#sleep语言数据类型)
  - [创建一个与用户交互的函数](#创建一个与用户交互的函数)

## 前言

在后渗透阶段，目前较为流行的C2平台就属Cobalt Strike做的比较优秀了；目前国内的论坛、网站上已经放出很多版本，最新的为Cobalt Strike 3.14，目前最新版本4.0已不再有试用版。

起初我刚接触Cobalt Strike时，觉得非常不习惯，从Metasploit萌新走来，觉得这个图形化软件远远比不上Metasploit的模块丰富，后经过长时间的使用以及研究，从这个项目中学习到了很多技术，被开发者的思想所折服，应该算比较超前的一款值得学习的平台了。

## Aggressor Script

Aggressor Script是Cobalt Strike 3.0版本以上的一个内置脚本语言，由[Sleep语言](http://sleep.dashnine.org/manual)解析，Cobalt Strike 3.0以上版本的菜单、选项、事件都由default.cna构建。红队人员可以通过它来调用一些IRC、Webhook接口去对接机器人，实现自动化渗透与监控，Aggressor Script是Cobalt Strike这款C2平台的画龙点睛之笔。

对于Python、C/C++爱好者来说，Sleep语言一开始接触的时候感觉很奇怪，会有很多想吐槽的点，但久而久之，就会发现它的便捷之处。

## 安装Sleep语言环境

为了快速掌握Aggressor Script，需要先掌握和熟悉一些Sleep的语法，不然遇到错误无法发现自己错在哪里。

Sleep语言下载地址：http://sleep.dashnine.org/download/sleep.jar

启动Sleep脚本语言解释器：

`java -jar sleep.jar`

[![2020-03-01-11-37-38](./images/01.webp)](https://images.payloads.online/9112d6ca-4f5f-11ec-9f40-00d861bf4abb.png)

## Sleep语言数据类型

- 数字
- 字符串
- Arrays
- Lists
- Stacks
- Sets
- Hashs

Sleep语法手册：http://sleep.dashnine.org/manual/

这里主要介绍一些特殊的数据类型：Stacks、Lists、Hashs

Array数据类型支持多种数据存放在一起，也就是说Array是一个复合数据类型；

例如：

```
# create a  List
@foo = @('foo',123.0,'bar');
println(@foo[0])
```

[![2020-03-01-11-37-53](./images/02.webp)](https://images.payloads.online/914ebd7a-4f5f-11ec-929e-00d861bf4abb.png)

遍历：

```
@foo = @('foo',123.0,'bar');
foreach $var (@foo)
{
   println($var);
}
```

Stacks 栈 - “后进先出”

```
# create a Stacks
push(@stack, "apple");
push(@stack, "banana");
push(@stack, "cucumber");

println("Stack is: " . @stack);
$value = pop(@stack);
println("Top item is: " . $value);
println("Stack is: " . @stack[0]);
```

[![2020-03-01-11-38-02](./images/03.webp)](https://images.payloads.online/918fbf78-4f5f-11ec-a2a2-00d861bf4abb.png)

Hashes 更像是Python中的字典 Key-Value

```
$x = 3;
%foo["name"] = "Raphael";
%foo["job"]  = "wasting time";
%foo[$x]     = "Michelangelo";

println("%foo is: " . %foo);
```

[![2020-03-01-11-38-12](./images/04.webp)](https://images.payloads.online/91c85450-4f5f-11ec-bb58-00d861bf4abb.png)

## 创建一个与用户交互的函数

一般，我们通常会在beacon中输入命令给Cobalt Strike，这些命令背后的代码其实都被事件关联起来了，下面来一个示例，做一次我们自己的命令绑定。

```
sub print_hello{
    println("Hello $1");
}

command say {
	print_hello($1);
}
```

加载到Cobalt Strike后，在Aggressor Script控制台输入say Tom就可以运行脚本了：

[![2020-03-01-11-38-22](./images/05.webp)](https://images.payloads.online/920175dc-4f5f-11ec-a32b-00d861bf4abb.png)

[![2020-03-01-11-38-29](./images/06.webp)](https://images.payloads.online/923f427c-4f5f-11ec-b95d-00d861bf4abb.png)

可以发现，Sleep的函数通过$数字来寻找函数参数，这个虽然友好，但是还是有说不出的难受&mldr;

下一课介绍Cobalt Strike的菜单创建以及快捷键绑定。

[←Windows特权提升漏洞-符号](https://payloads.online/archivers/2020-03-21/1/)[Cobalt Strike Aggressor Script （第二课）→](https://payloads.online/archivers/2020-03-02/5/)
