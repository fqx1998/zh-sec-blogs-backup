---
title: 【Reverse】手脱UPX&&网鼎杯Re694-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/%E6%89%8B%E8%84%B1upx%E7%BD%91%E9%BC%8E%E6%9D%AFre694
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:db65fb0d59280a54b026fb46857ef34d3569fb75432d0f64e8290ca62b45da1b
---

> **原文标题**：【Reverse】手脱UPX&&网鼎杯Re694-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/%E6%89%8B%E8%84%B1upx%E7%BD%91%E9%BC%8E%E6%9D%AFre694>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 网鼎杯Re694

题目附件

#### 查壳

![QQ截图20220826185328](./images/01.webp)

UPX壳，试试自动脱壳工具

![QQ截图20220826185530](./images/02.webp)

这时候就要意识到，要手动脱壳了。

#### 寻找程序入口点EP(用x64dbg打开)

![QQ截图20220826190242](./images/03.webp)

{tabs-pane 1°}黑框代表软件的暂停位置{/tabs-pane}
{tabs-pane 2°}取消勾选系统断点，这样软件打开时默认跳至程序的入口点。如果勾选，那么在程序载入的时候按下F9键，也会跳到程序入口点的位置{/tabs-pane}
{tabs-pane 3°}此处为UPX壳的一大特征，将寄存器存入栈（等同于pushad）{/tabs-pane}

按下F8，单步步过

#### 寻找原程序入口点OEP

![QQ截图20220826193030](./images/04.webp)

发现右边寄存器窗口RSP寄存器变为红色，即可使用平衡堆栈法(又称ESP定律)

![QQ截图20220826193136](./images/05.webp)

继续跳过直到彻底跳出push指令后，在RSP寄存器处右键，点击“在内存窗口中转到”

![QQ截图20220826193155](./images/06.webp)

在下面内存窗口中，右击与RSP地址相同处，添加硬件断点。之后F9运行。

![20220826193246](./images/07.webp)

看到pop指令时，就离原始OEP不远了，因为执行完pop指令意味着壳代码告一段落了（即解压代码结束）。

![QQ截图20220826193341](./images/08.webp)

看到后面有个jump函数，jump后跟的地址大概率就是原程序的OPE了。我们给jump指令打上断点，F9运行，直到到达jump指令处。

![QQ截图20220826194010-1661516438963](./images/09.webp)

按下F7单步步入，就能看见函数和代码段了。

![QQ截图20220826193923](./images/10.webp)

#### 使用Scylla进行脱壳

此时，使用x64dbg带的插件Scylla进行脱壳。

![QQ截图20220826194106](./images/11.webp)

![QQ截图20220826195037](./images/12.webp)

用IDA64打开，就能发现脱壳完毕。

#### IDA64打开dump后的exe

![QQ截图20220901141801](./images/13.webp)

很明显v7就是flag。
我们先进入函数sub_7FF734801235再进入1230函数，最后再到1840函数。
很明显，a1指向v7，并且在倒数第二行，对v7进行了一个异或操作。

![QQ截图20220901143647](./images/14.webp)

接下来继续分析，1005明显是个比较函数。
把里面的函数都逛了一圈，并没有什么线索。于是将注意力放在了11E5上。

![QQ截图20220901141209](./images/15.webp)

a1依旧指向v7函数。关键又在1276函数处。我们继续跟进。

![QQ截图20220901141228](./images/16.webp)

函数的逻辑即将v7数组加上10后的结果再异或0x50，再与D000的数据进行比较。

![QQ截图20220901141239](./images/17.webp)

联系到之前的加密，我们可以写出解题脚本

```py
x=[0x4B,0x48,0x79,0x13,0x45,0x30,0x5C,0x49,0X5A,0X79,0X13,0x70,0x6D,0x78,0x13,0x6F,0x48,0x5D,0x64,0x64]
y={}
for i in range(len(x)):
    y[i]=((x[i]^0x50)-10)^0x66
for i in range(len(x)):
    print(chr(y[i]),end="")
```

得到结果

![QQ截图20220901150738](./images/18.webp)

### 赛后总结

第一次手脱UPX的壳，其实当时都已经找到OEP了，但是在使用插件的时候，没dump反而直接fix dump，最后肯定是打不开了。（没了解原理的痛。。。）最后发现自己猪鼻时，距离比赛结束也不久了。。。
参考文章
[脱UPX的三种方法](https://www.anquanke.com/post/id/99750)
[upx原理](https://bbs.pediy.com/thread-268159.htm)
[upx原理](https://blog.csdn.net/zacklin/article/details/7419001)
[ESP定律](https://www.52pojie.cn/thread-394116-1-1.html)
[手脱UPX](https://www.52pojie.cn/thread-1534675-1-1.html)
