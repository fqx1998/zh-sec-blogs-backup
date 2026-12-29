---
title: baby_rop详解 - Aaron
author: aar0n3906
blog_name: Aaron | Learning
blog_url: https://aar0n3906.github.io/
source_url: https://aar0n3906.github.io/2024/06/03/DASCTFxHDCTF-baby_rop
published_at: '2024-06-03'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Android
- iOS
- Rev
- CTF
summary: 在线网安炒粉
license: 版权归原作者所有
content_hash: sha256:78e908ceb83f640d3f9f7b5815fabd27981e0cf95945f94a1a3d99ebbdc677cd
---

> **原文标题**：baby_rop详解 - Aaron
> **作者 / 博客**：aar0n3906（[Aaron | Learning](https://aar0n3906.github.io/)）
> **原文链接**：<https://aar0n3906.github.io/2024/06/03/DASCTFxHDCTF-baby_rop>
> **发布日期**：2024-06-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 分析程序

在程序中动调跟进可以看到一段类似smc的操作

![image-20240604205942743](./images/01.webp)

我们在这块代码执行完异或 **0x2a** 后再去查看异或后的值

![image-20240606204004592](./images/02.webp)

可以看到一些提示字符和示例用法

![image-20240606204108658](./images/03.webp)

再往上是一些数据段我们可以将其全部选中转为汇编代码

![image-20240606204309213](./images/04.webp)

我们单步运行跟踪执行流发现可以执行到上方代码，调用了一个rand伪随机然后有两处异或

在第一次执行到

![image-20240606204711569](./images/05.webp)

的时候异或的两个寄存器的值分别为 0x25649D88 和 0x25649DA8

![image-20240606204958823](./images/06.webp)

得到结果为32，推测是对输入的长度进行校验

对接下来的汇编进行分析

![image-20240606205614657](./images/07.webp)

已知 rdi的值为0，r9的值为1，cmovz是两者相等才会将r9的值赋给rdi
如果输入长度不符合32位那么单步步进会走到exit的地址

![](./images/08.webp)

再次调整输入的长度发现rdi的值被r9赋值变为1

![image-20240606205851795](./images/09.webp)

通过长度验证后发现进入了新的加密函数中，并且将输入存入rdi寄存器中进行加密

![image-20240606210308662](./images/10.webp)

转入函数发现

![image-20240606210533612](./images/11.webp)

![image-20240606210545625](./images/12.webp)

加密函数就是对传入的值进行 加法和异或

## 编写脚本

在执行完第一次长度校验后在第二次循环中退出了程序，应该是在上方的rax与输入的rdi进行校验

我们可以在断点处写idapy代码提取寄存器的值

```
print('rax = '+hex(get_reg_value('rax')))
print('rsi = '+hex(get_reg_value('rsi')))
```

然后将进行判断的汇编 **cmovz** 修改为 **cmovnz**
然后将输入修改为长度不为32的值

![image-20240606211536988](./images/13.png)

```
rax = 0x11db2a3f
rsi = 0x9a7ba6984ab8636b
rax = 0x30836d0f
rsi = 0x8f739f7345dc15cf
rax = 0xad48145
rsi = 0x399f7938c150ea1a
rax = 0x1ecb02bb
rsi = 0x7d454145674f5dd5
```

得到数据和key值可得脚本如下

```
data = [0x9a7ba6984ab8636b, 0x8f739f7345dc15cf, 0x399f7938c150ea1a, 0x7d454145674f5dd5]
enc = [0x11db2a3f, 0x30836d0f, 0xad48145, 0x1ecb02bb]
key = 0x343230324E494448 # HDIN2024
flag = ''

for i in range(len(data)):
    data[i] ^= enc[i]
    tmp = (data[i] - key) ^ key
    for j in range(8):
        byte = (tmp >> (j * 8)) & 0xFF
        flag += chr(byte)
print(flag)
#DASCTF{R0p_is_so_cr34y_1n_re!!!}
```

---

- [Previous
  Ciscn初赛](/2024/05/19/Ciscn%E5%88%9D%E8%B5%9B%E9%83%A8%E5%88%86%E9%A2%98%E8%A7%A3/ "Ciscn初赛")
- [Next
  RCTF Rev复现](/2024/07/30/RCTF-Rev%E5%A4%8D%E7%8E%B0/ "RCTF Rev复现")

---

##### [CATALOG](#)

---

##### [FEATURED TAGS](/tags/)

[Rev](/tags/#Rev "Rev")
[Android](/tags/#Android "Android")
[WriteUp](/tags/#WriteUp "WriteUp")

---

##### FRIENDS

- [SWDD](https://shangwendada.top/)
- [Ak0er](https://Ak0er.github.io/)
- [N1ght](https://www.n1ght.cn/)
- [LilRan](https://blog.xinshi.fun/)
- [洋参](https://twogoat.github.io/)
