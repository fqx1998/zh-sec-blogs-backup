---
title: Dectf MISC出题思路
author: Lwwww
blog_name: Lwwww's Blog
blog_url: https://lwwww.top/
source_url: https://lwwww.top/2025/03/11/MISC%E5%87%BA%E9%A2%98%E6%80%9D%E8%B7%AF
published_at: '2025-03-11'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hexo Theme Keep
summary: Hexo Theme Keep
license: 版权归原作者所有
content_hash: sha256:f884e692cfcda610c0d4155d0f998ff22c4198aa14944ee67b848b6d0f48ba72
---

> **原文标题**：Dectf MISC出题思路
> **作者 / 博客**：Lwwww（[Lwwww's Blog](https://lwwww.top/)）
> **原文链接**：<https://lwwww.top/2025/03/11/MISC%E5%87%BA%E9%A2%98%E6%80%9D%E8%B7%AF>
> **发布日期**：2025-03-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MISC出题思路

### 100简单：**Owidth**

**兽语或者佛曰迷惑 实则零宽隐写**

Dem0n说她好胖😭然后甩我个经典语录

随波逐流语录‌‌‌‌‍‍﻿﻿：‌‌‌‌‌﻿‍‍‌‌‌‌‍‬‬‌‌‌‌‌‍‬‬‍‌‌‌‌‍‍﻿﻿‌‌‌‌‍‌‍‌‌‌‌‌‌﻿‌﻿‌‌‌‌‍‬﻿‍‌‌‌‌‌﻿‌‌‌‌‌‌‍‬﻿‬‌‌‌‌‍‍﻿﻿‌‌‌‌‍‬‌‬‌‌‌‌‍﻿‍‍流逐逐波随浪波随波随浪波逐波波浪波逐流波洪流随随浪波逐流逐洋逐随逐流流流波随洋波波逐波波流逐波洋逐随逐波逐随随波洋波波随波流随流流洋逐随随随逐逐波波‌‌‌‌‍‍

flag{q1_5hi_D3m0n_bu_pwn}

### 100 **OSINT**

![image](D:/lwwblog/source/images/202502/20250302112722878-1746784581033-1.png)

### **![image](D:/lwwblog/source/images/202502/20250302112729668-1746784581033-3.jpg)**

flag{齐鲁驾校}

### 150**开学了 记得mm不记得xh**

Wea5e1开学要抢课迫在眉睫了，大学的第二个学期就只能眼睁睁得看着别人把好课抢走吗，他现在只记得密码不记得学号了，然后他问导员要学号，剑刃导员却给了一串这个 88bd91a429e2bf0d275e5005286d91a77ce1cefd 还剑剑得说反正你是打CTF的，你肯定随手就解了,但是剑就剑在这个哈希是 学号+2025 ~~(不是加法是位数)~~ 的值不是学号的哈希，于是Wea5e1求助帅气的学长大人Lww

Lww告诉Wea5e1他的[blog](http://lwwww.top/)里面有学号的规律

2024020611022025

考点hash爆破 爆破学号给出学号的规则 学号的hash

提示1：flag{学号}

提示2：sha1

flag{202402061102}

### 300中难：**嘛嘛嘛 嘛嘛嘛 嘛嘛嘛**

音频类隐写图片 表面mp3 实际是wav文件 silenteye藏图片的十六进制表面png实际jpg

​ 图片盲水印给出提示 base Z64码表改变并且 给出flag格式

木马exe拿出来十六进制扔到TXT 找到回连的ip flag{hash(ip)}

提示：安静点，用眼看

### 400困难：**这里空空的**

正常Excel表是zip 下面藏一个flagzip zip里面无名文件（windows无法执行空白文件） 文件里面是异或flag 异或值是1020

flag.zip要用解压软件拿出来才行不能正常解压在压回去（知识点是压回去会导致文件结构发生变化不适配excel的文件结果xml文件发生变化） excel表一直正常 改变出题思路直接隐写excel 隐藏的sheet表里有异或提示

W\SWJtW]␁^␟␁␄␝PUPEFYWE^M

flag{Dem0n-15-beautiful}

提示：zip里面的文件怎么没有名字？

这样看起来也简单的
