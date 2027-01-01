---
title: IDA二三记
author: ixout
blog_name: ixout's blog
blog_url: https://ixout.github.io/
source_url: https://ixout.github.io/posts/18259
published_at: '2025-04-15'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: ida!!
license: 版权归原作者所有
content_hash: sha256:b0997bd5f3942e25d6e6ee9b6edef966baef733767caa3d25b59cb2d1a58fde6
---

> **原文标题**：IDA二三记
> **作者 / 博客**：ixout（[ixout's blog](https://ixout.github.io/)）
> **原文链接**：<https://ixout.github.io/posts/18259>
> **发布日期**：2025-04-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

用了三年ida, 还是只会f5

# 参数解析

ida有时针对函数参数返回值的识别并不准确, 可以通过一些办法进行修复

## compiler

ida选项栏`Options->Compiler`可以重新设置代码分析方案

例如这是某次比赛的一道exe程序

![](./images/01.webp)

但ida似乎并没有认出来, 还是使用的linux式的参数解析, 导致看起来十分怪异

这时候只需要重新设置一下Compiler, 解析就正确了

![](https://cdn.jsdelivr.net/gh/ixout/ixout.github.io@main/img/PixPin_2025-07-16_22-02-12.png)

看起来舒服多了

![](./images/02.webp)

## __usercall

__usercall是IDA Pro中用于表示自定义调用约定的特殊修饰符，主要用于分析那些不使用标准调用约定

标准格式类似如下

```c
int __usercall func@<eax>(int arg1@<ecx>, int arg2@<edx>, int arg3)
```

1. eax代表返回值由eax传递, 如果如果返回值大于寄存器所能表示的那么可以通过更多寄存器来分别代表高位低位
2. ecx, edx, 分别代表第一个第二个参数
3. 没有标注的参数通过栈传递

至于具体怎么填, 还得根据函数的汇编代码来进行修改

IDA Pro中还有另一个类似的修饰符`userpurge`, 它与usercall的主要区别在于：

- __usercall：调用者负责清理堆栈
- __userpurge：被调用者负责清理堆栈

上一个例子也可以通过这个方法, 逐个手工修改, 效果相同

# PY切换坑

ida的python一直用的是52下载的和ida打包的绿色python

将ida版本升级到ida9.1后, 想着顺带着升级一下python版本, 用`idapyswitch`切换一下, 再启动竟然就报错了

![](./images/03.webp)

`Unexpected fatal error while initializing python runtime. Please run idapyswitch to confirm or change the used Python runtime`

网上搜一下解决方案, 搜到的解决方案大多是设置`PYTHONHOME`环境变量, 无非是系统变量长期修改和启动时临时修改的差罢了

前者会导致部分其他依赖python的程序运行出错, 后者过于麻烦, 故都不想采用

之前ida77的时候没设置`PYTHONHOME`变量, 照样用的好好的, 那想来还是有解决办法的

运行ida的cli工具`idat.exe`, 希望终端能有更多的错误日志

![](./images/04.webp)

观察到其他部分都没什么大问题, 但有一个奇怪的路径`/pypath/python310.zip`, 但安装目录下并没有这个文件, 而去到先前用的py38文件夹中一看, 确实有一个zip包

那想来就是这个问题了, 去python官网下了一个便携版python, 解压出来就有一个`python3xx.zip`, 将其复制到目标切换的python目录下, 再次启动ida就没有报错, 问题解决
