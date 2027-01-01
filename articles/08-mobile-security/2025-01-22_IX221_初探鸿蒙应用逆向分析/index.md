---
title: 初探鸿蒙应用逆向分析
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2025/01/22/%E5%88%9D%E6%8E%A2%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E9%80%86%E5%90%91%E5%88%86%E6%9E%90
published_at: '2025-01-22'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- 移动安全
summary: 近年来，鸿蒙应用开发新兴起来，所以本文借一道鸿蒙应用Demo梳理一下鸿蒙的应用程序的逆向方法。 题目附件为hap包。 那么什么是hap包呢? （类比APK包） 官方文档解释如下： 跟APK相似，所以，我们将hap文件解压。 逆向hap包，我们需要关注这里面的
  ./ets/modules.abc 和 ./libs。（类比...
license: 版权归原作者所有
content_hash: sha256:dd6cc197c981df9020bfb4a1cacff890dfa21738d4518d200ab24167f25da512
---

> **原文标题**：初探鸿蒙应用逆向分析
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2025/01/22/%E5%88%9D%E6%8E%A2%E9%B8%BF%E8%92%99%E5%BA%94%E7%94%A8%E9%80%86%E5%90%91%E5%88%86%E6%9E%90>
> **发布日期**：2025-01-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0. 概述

近年来，鸿蒙应用开发新兴起来，所以本文借一道鸿蒙应用Demo梳理一下鸿蒙的应用程序的逆向方法。

> 鸿蒙的定位不是替代安卓，而是实现万物互联。鸿蒙OS是一款面向万物互联新时代的、全场景、分布式的操作系统，实现OS与 硬件解绑、生态共享、跨端共享等。

# 1. 实战-SU_Harmony

题目附件为`hap`包。

## 1.1 HAP包

那么什么是hap包呢? （**类比APK包**）

官方文档解释如下：

> HAP（Harmony Ability Package）是应用安装和运行的基本单元。HAP包是由代码、资源、第三方库、配置文件等打包生成的模块包，其主要分为两种类型：entry和feature。
>
> entry：应用的主模块，作为应用的入口，提供了应用的基础功能。
>
> feature：应用的动态特性模块，作为应用能力的扩展，可以根据用户的需求和设备类型进行选择性安装。
>
> 应用程序包可以只包含一个基础的entry包，也可以包含一个基础的entry包和多个功能性的feature包。

跟APK相似，所以，我们将hap文件解压。

![](./images/01.webp)

逆向hap包，我们需要关注这里面的 `./ets/modules.abc` 和 `./libs`。（类比逆向APK的java层和so层）

即 ArkTS源码的编译结果（ArkTS是鸿蒙原生应用的开发语言）和动态库 。

## 1.2 逆向分析module.abc

modules.abc的反编译工具我们使用基于jadx和abcde开发的abc-decompiler。

（[https://github.com/ohos-decompiler/abc-decompiler）](https://github.com/ohos-decompiler/abc-decompiler%EF%BC%89)

使用abc-decompiler打开modules.abc后可见源代码结构如下：

![](./images/02.webp)

跟进源代码中main包的pages目录，这里包含了该程序中的所有的页面，这里只有一个Index页面。

明显看到了这几个敏感的地方。

![](./images/03.webp)

我们看onSubmit事件, 跟进handleInput

找到#~@0>#handleInput，看到调用了libentry.so，故check函数逻辑在so里。

![](./images/04.webp)

## 1.3 逆向分析libentry.so

定位入口函数

![](./images/05.webp)

双击跟进

![](./images/06.webp)

![](./images/07.webp)

![](./images/08.webp)

找到了check函数 sub_3750 。

首先看到一大坨，这里使用了ollvm的指令混淆,把运算变复杂了,超级难看。

![](./images/09.webp)

审计代码，猜出flag_len = 32。

指令混淆根据 vxxx=0.0可以看懂代码逻辑，代码量不太大。

![](./images/10.webp)

比较的地方和密文数据很容易找到，sub_57B0才是真正的算法 。

![](./images/11.webp)

提取密文

![](./images/12.webp)

```c
999272289930604998,
1332475531266467542,
1074388003071116830,
1419324015697459326,
978270870200633520,
369789474534896558,
344214162681978048,
2213954953857181622.
```

### 1.3.1 主要加密运算分析

跟进 sub_57B0

![](./images/13.webp)

以下6个函数是加密

![](./images/14.webp)

我们对运算处理函数进行逐个分析：（每个函数都有指令混淆）

sub_62F0

![](./images/15.webp)

sub_CC10

![](./images/16.webp)

sub_6D20

![](./images/17.webp)

sub_8270

![](./images/18.webp)

sub_9890

![](./images/19.webp)

sub_A8F0

![](./images/20.webp)

sub_C160

![](./images/21.webp)

整理一下

![](./images/22.webp)

逻辑差不多这样.

我们可以发现其实就是完全平方

(((x*x+(x)*2))-3)/2

### 1.3.2 完全平方 Math 求解

求解的话：

把密文乘2+3等于x*x+2x,再加1就凑成完全平方，然后开根号就是x+1 再减1就是x

解题脚本：

```python
import math

numbers = [
    999272289930604998,
    1332475531266467542,
    1074388003071116830,
    1419324015697459326,
    978270870200633520,
    369789474534896558,
    344214162681978048,
    2213954953857181622
]

result_str = ""

for index, value in enumerate(numbers):
    updated_value = value * 2 + 4
    result = math.sqrt(updated_value) - 1
    result_str += f"{hex(int(result))+','}"
print(result_str)

hex_values = [
    0x54435553, 0x614d7b46, 0x575f6837, 0x646c726f,
    0x535f7349, 0x33425f30, 0x31747561, 0x7d6c7566
]

flag = ""
for value in hex_values:
    temp = f"{value:08x}"
    strr = ""

    # 每两个十六进制数字转换为一个字符
    for j in range(0, 8, 2):
        hex_pair = temp[j:j+2]
        char_value = chr(int(hex_pair, 16))
        strr += char_value

    strr = strr[::-1]
    flag += strr
# 输出最终结果
print(flag)

# SUCTF{Ma7h_WorldIs_S0_B3aut1ful}
```
