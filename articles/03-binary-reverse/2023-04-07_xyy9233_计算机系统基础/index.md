---
title: 计算机系统基础
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2023/04/07/ji-suan-ji-xi-tong-ji-chu
published_at: '2023-04-07'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 计算机系统基础
- 求知欲
- 好奇心
- 勇毅前行
summary: 计算机系统基础绪论冯诺依曼结构一种将程序指令存储器和数据存储器合并在一起的一种计算机组织结构 运算器（ALU） 控制器（Controller） （前两个称为CPU（MPU 存储器（Memory） 输入设备（Input device）
license: 版权归原作者所有
content_hash: sha256:6ca74a886978ee4c0928eb181b2a0d91b070f2edd677a549b9efa75ba4a9b100
---

> **原文标题**：计算机系统基础
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2023/04/07/ji-suan-ji-xi-tong-ji-chu>
> **发布日期**：2023-04-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[计算机系统基础](/tags/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%B3%BB%E7%BB%9F%E5%9F%BA%E7%A1%80/)

发布日期:   2023-04-07

---

## 绪论

### 冯诺依曼结构

一种将程序指令存储器和数据存储器合并在一起的一种计算机组织结构

- 运算器（ALU）
- 控制器（Controller）

（前两个称为CPU（MPU

- 存储器（Memory）
- 输入设备（Input device）
- 输出设备（Output Device）

后两个叫IO设备

![697508b76e3781cdd09216f282dce4d](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\697508b76e3781cdd09216f282dce4d.png)

- 数据总线（Data Bus）：在CPU与RAM之间来回传送需要处理或是需要储存的数据。
- 地址总线（Address Bus）：用来指定在RAM（Random Access Memory）之中储存的数据的地址。
- 控制总线（Control Bus）：将微处理器控制单元（Control Unit）的信号，传送到周边设备。
- 扩展总线（Expansion Bus）：外部设备和计算机主机进行数据通信的总线，例如ISA总线，PCI总线。
- 局部总线（Local Bus）：取代更高速数据传输的扩展总线。

其中的[数据总线](https://baike.baidu.com/item/%E6%95%B0%E6%8D%AE%E6%80%BB%E7%BA%BF/272650?fromModule=lemma_inlink)DB（Data Bus）、[地址总线](https://baike.baidu.com/item/%E5%9C%B0%E5%9D%80%E6%80%BB%E7%BA%BF/4307936?fromModule=lemma_inlink)AB（Address Bus）和[控制总线](https://baike.baidu.com/item/%E6%8E%A7%E5%88%B6%E6%80%BB%E7%BA%BF/272568?fromModule=lemma_inlink)CB（Control Bus），也统称为[系统总线](https://baike.baidu.com/item/%E7%B3%BB%E7%BB%9F%E6%80%BB%E7%BA%BF?fromModule=lemma_inlink)，即通常意义上所说的总线。

## 信息的表示和处理

### 二进制

### addressing and Byte Ordering（字节序（大小端））

![45d407b6c4cf35fd989a1e533eb67d7](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\45d407b6c4cf35fd989a1e533eb67d7.png)

（上：大端；下：小端）

（endian：（查不到）《格列佛游记》无所谓之争）

x86小端多，网络协议大端多

### Word Size（字长）

Until recently，most machines used 32bits（4bytes）as word size

Limits addresses to 4GB(2^32 bytes)

TiB更精确，TB小点（不同单位不一样）

![36c50892cbd27aee0ae0fe7808306ac](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\36c50892cbd27aee0ae0fe7808306ac.png)

### Representing Pointers

### Representing Code

指令集不同，跨平台能力不同

#### 封装格式：PE（可移zhi），ELF

### Boolean Algebra

#### And&；Or|；“Not~”；Xor^（异或）；

异或异或太重要了！！！！

![81680077440ffe2b18d57c076c5854d](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\81680077440ffe2b18d57c076c5854d.png)

### Logical Operations in C（逻辑）

||（或；&&（与；！（非；

**short Circuit**前成立后不执行

有效防止除零和空指针运算

### Shift Operations in C(位移)

<<;>>(算术右移（补数据最高位）；逻辑右移)

### Undefined Behavior（未定义行为）

可读性

### Operator precedence issues

加减大于位移

## 汇编

底层实现

### 代码示例

gcc -o1 p1.c p2.c -o p

-o1优化，p1.c,p2.c编译为p文件

![a2d70754da27d5fd6f1c7350bd0b254](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\a2d70754da27d5fd6f1c7350bd0b254.png)

linker链接部分错误更隐蔽

##### 汇编转换

![34d396975b427229df4709a9b91c51f](C:\Users\17687\Desktop\HexoBlog\source\_posts\jiji\34d396975b427229df4709a9b91c51f.png)

##### 反汇编工具（linux）：

objdump -d winword.exe

gdb sum

---

*文章作者:* [W3nL0u](/about)

*文章链接:* <https://github.com/xyy9233/xyy9233.github.io.git/2023/04/07/ji-suan-ji-xi-tong-ji-chu/>

*版权声明:* 本博客所有文章除特別声明外，均采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可协议。转载请注明来源 [W3nL0u](/about) !

[计算机系统基础](/tags/%E8%AE%A1%E7%AE%97%E6%9C%BA%E7%B3%BB%E7%BB%9F%E5%9F%BA%E7%A1%80/)

上一篇

[![程序设计综合实践练习](./images/01.webp)

 程序设计综合实践练习](/2023/04/13/cheng-xu-she-ji-zong-he-shi-jian-lian-xi/)

2023-04-13  W3nL0u

[OJ](/tags/OJ/)

下一篇

[![思想道德与法制](./images/02.webp)

 思想道德与法制](/2023/02/05/si-xiang-dao-de-yu-fa-zhi/)

2023-02-05  W3nL0u

[思修](/tags/%E6%80%9D%E4%BF%AE/)

目录
