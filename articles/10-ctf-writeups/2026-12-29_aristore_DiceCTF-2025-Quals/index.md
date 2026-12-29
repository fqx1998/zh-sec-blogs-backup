---
title: DiceCTF 2025 Quals
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/DiceCTF2025Quals
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: DiceCTF 2025 Quals misc题解：通过搜索PDF文档直接获取flag，以及分析网络流量截获加密压缩包，逆向密码生成程序并利用时间戳、区域设置和用户名组合破解密码。
license: 版权归原作者所有
content_hash: sha256:a5da214d6db7ccf9d3439f36ae5af8f9401742cd851ca2e2d12a13ee9e598fde
---

> **原文标题**：DiceCTF 2025 Quals
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/DiceCTF2025Quals>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[DiceCTF 2025 Quals](https://ctf.dicega.ng/)
>
> 比赛时间：29 Mar 2025 05:00 CST - 31 Mar 2025 05:00 CST
>
> 复现的题目用🔁标注

# Misc

## bcu-binding

### Challenge

> misc/bcu-binding
>
> hgarrereyn
>
> Comrades, we found this old manual in our basement. Can you see if there’s anything interesting about it?
>
> Downloads
>
> [cpu_documentation.pdf](https://static.dicega.ng/uploads/22f369fcd45e5b4cf677ed7ba7716be7b586561ad90cbbe228f7e2e3edba05cc/cpu_documentation.pdf)

### Solution

![DiceCTF2025Quals-1](./images/01.webp)

一搜`flag` 就找到在这里了

flag

```
🚩dice{r3ad1ng_th4_d0cs_71ccd}
```

## dicecap

### Challenge

### Solution

搜索`flag`找到这条流量里有个压缩包

![DiceCTF2025Quals-2](./images/02.webp)

导出后打开发现是经过加密的

![DiceCTF2025Quals-3](./images/03.webp)

经尝试发现不是伪加密，继续分析流量

![DiceCTF2025Quals-4](./images/04.webp)

发现这里正在传输一个Linux的可执行文件

![DiceCTF2025Quals-5](./images/05.webp)

用IDA打开发现是一个用来生成密码的程序

c

```c
1  v1 = time(0LL);  // 获取当前UNIX时间戳
2  sprintf(s, "%d", (unsigned int)(v1 - v1 % 60));  // 向下取整到最近的分钟
3  src = setlocale(6, &locale);  // 获取当前区域设置
4  strncpy(dest, src, 5uLL);  // 复制前5个字符
5  dest[5] = 0;  // 确保字符串以null结尾
6  v3 = getlogin();  // 获取当前登录用户名
7  strcat(v6, s);
8  strcat(v6, dest);
9  strcat(v6, v3);
10  printf("The password is:%s\n", v6);  // 将[时间戳][区域前5字符][用户名]组合起来输出
```

因此如果当前时间是2025-03-29 13:40:00（UNIX时间戳1743248400），区域设置为”zh_CN”，用户名为”kali”，则生成的密码就应该是`1743226800zh_CNkali`，事实也正是如此

![DiceCTF2025Quals-6](./images/06.webp)

因此往回翻翻看有没有相关的记录，发现这条中提到了一个时间戳`1743126493`

![DiceCTF2025Quals-7](./images/07.webp)

因此密码的时间戳部分应该就是`1743126480`

![DiceCTF2025Quals-8](./images/08.webp)

接着往下找，从这条流量可以得知用户名应该是`hacker`。因为用户在试密码，可以知道前半部分是密码，那么后半部分应该就是用户名了。

Dice CTF的主办方在美国纽约，因此推测区域是`en_US`

组合起来就是`1743126480en_UShacker`，用这个密码解开压缩包得到flag

flag

```
🚩dice{5k1d_y0ur_w@y_t0_v1ct0ry_t0d4y!!!}
```
