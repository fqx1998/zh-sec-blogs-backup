---
title: Turing Complete解法分享
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/turing-complete-solutions
published_at: '2024-05-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 技术
- 游戏
- 生活
summary: 谁说我在玩游戏了？我在学数电！（叉腰
license: 版权归原作者所有
content_hash: sha256:cb2c1e0b67bcee3b6be46a12110e70ccc454011bcc444616e5793ab9299b3422
---

> **原文标题**：Turing Complete解法分享
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/turing-complete-solutions>
> **发布日期**：2024-05-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

【持续更新ing…】

前几天玩通了，但是感觉布线有点乱于是从头打一遍。正好做个笔记。

### 基础逻辑电路

#### 原力觉醒

![](./images/01.webp)

#### 与非门(NAND)

![](./images/02.webp)

![](./images/03.webp)

Not And嘛,反过来的and操作，但是好像物理上更好实现，所以是整个数电的基础。

#### 非门(NOT)

![](./images/04.webp)

#### 与门(AND)

Not(Not AND)

![](./images/05.webp)

#### 或非门(NOR)

![](./images/06.webp)

注意到真值表和AND门刚好完全反过来。于是考虑对两个输入取非。

#### 或门(OR)

![](./images/07.webp)

NOR门去掉Not即可。

#### 高电平(ON)

![](./images/08.webp)

#### 第二刻

![](./images/09.webp)

观察输入可以发现仅在A = 1 B = 0输出1，即(A and not B)

#### 异或门(XOR)

![](./images/10.webp)

查询可以找到A xor B =( (A or not B ) and ( not A or B ) )

#### 三路或门

![](./images/11.webp)

#### 三路与门

![](./images/12.webp)

#### 同或门(XNOR)

![](./images/13.webp)

not xor.

### 算数运算

#### 成对的麻烦

多于两个输出真，画出卡诺图、卡诺圈。

![](./images/14.webp)

得到关系式P = AB + AC + AD + BC + BD + CD。

于是可以画出电路图

![](./images/15.webp)

按理说应该是会有门更少的办法的（但是我懒嘛

#### 奇数个信号

只有当奇数个输入1后输出才为1，只能用三个元件。

考虑xor的性质，a xor b xor b = a.所以如果很多个输入都xor了之后得到为0，说明输入有偶数个1，否则有奇数个1。

![](./images/16.webp)

#### 信号计数

输出有三位，分别考虑。

第一位可以用上题的方法，四个输入xor即可。

第二位是上上题的方法，

第三位将四个AND即可。

![](./images/17.webp)

#### 半加器

化简知道：Ci = A xor B, Ci+1 = A and B

![](./images/18.webp)

#### 全加器

同样，Ci = A xor B xor C, Ci+1 = AC + AB + BC

![](./images/19.webp)

#### 加倍

![](./images/20.webp)

#### 八位或

![](./images/21.webp)

#### 八位非

![](./images/22.webp)

#### 八位加法器

我没记错是有两种实现来着

同步进位加法器和异步进位加法器

1.异步进位：逐个相加即可。

![](./images/23.webp)

2.同步进位：不太好设计（咕咕咕了

原理参考BV1aL41177Si

#### 相反数

-x = not x +1

![](./images/24.webp)

#### 1位解码器

![](./images/25.webp)

#### 3位解码器

当然是用开关乱糊了

![](./images/26.webp)

#### 逻辑引擎

比较麻烦的是没有实现按位与然后需要重新画一遍。

![](./images/27.webp)

### 存储器

#### 奇变偶不变

![](./images/28.webp)
