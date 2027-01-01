---
title: 【笔记】计算机原理课程学习笔记
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/a95c796
published_at: '2025-11-29'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 学生
- 记录
- Python
- C
- ctf
summary: 第一章 操作系统 软件硬件相配合 例子 整型，浮点数都有内存溢出可能 有符号→第一位变1→负数 结合律：浮点数不一定成立（？我知道python里好像精度不同浮点数会出问题，但这个例子不是这个原因） 内存有限-硬件寄存器速度match-cache高速缓存
  cpu-寄存器-disk-mainmemory-cache硬件，前...
license: 版权归原作者所有
content_hash: sha256:f83afb5277dc81c17d39d89d89f29e72676da1aa5f30b7da19b2207bcf1f9303
---

> **原文标题**：【笔记】计算机原理课程学习笔记
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/a95c796>
> **发布日期**：2025-11-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 第一章

- 操作系统
- 软件硬件相配合
- 例子

  - 整型，浮点数都有内存溢出可能
    - 有符号→第一位变1→负数
  - 结合律：浮点数不一定成立（？我知道python里好像精度不同浮点数会出问题，但这个例子不是这个原因）
  - 内存有限-硬件寄存器速度match-cache高速缓存
    - cpu-寄存器-disk-mainmemory-cache硬件，前者一部分
    - cache没有去mainmemory取
  - 内存访问次数导致的区别

    ![a95c796-1.png](./images/01.webp)
  - memory referencing bug example
    - 访问内存越界（数组访问无限制）
      - 数组在内存中存放是连续的，存储起始位置就是指针

```
typedef struct {
    int a[2];
    double d;
} struct_t;

double fun(int i) {
    volatile struct_t s;
    s.d = 3.14;
    s.a[i] = 1073741824; /* Possibly out of bounds */
    return s.d;
}
```

![a95c796-2.png](./images/02.webp)

![a95c796-3.png](./images/03.webp)

## Bits,Bytes and Integers

- each bit is 0 or 1
- 电压不同决定的
  （第一次视频结束）
