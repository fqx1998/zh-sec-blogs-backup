---
title: '# 基础语法'
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/IT/re3
published_at: '2023-09-24'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编语言
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:0a0b1f830eebdae7e471c89b06ce5718cf659547c09ac2df5dcd27eab03bf8e7
---

> **原文标题**：# 基础语法
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/IT/re3>
> **发布日期**：2023-09-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

汇编语法

# 基础语法

## 标号

为一个段命名，标号指代了一个地址，如 codesg

```nasm
codesg segment
```

这个段由以下命令定义结束

```nasm
codesg ends
```

## 声明段的类型

段的类型可能是代码也可能是数据，需要加以声明 `assume`

```nasm
assume cs:codesg
```

## 几种结束

- 段结束

```nasm
段名 ends
```

- 程序结束

```nasm
end
```

- 程序返回

```nasm
mov ax, 4c00H
```

## 示例程序

编写 1.asm

```nasm
assume cs:codesg
```

执行编译和链接

```shell
masm 1.asm
```

## 设置程序入口

用一个标号标识，用 `end 标号` 结束程序入口

```nasm
assume cs:codesg
```

小知识

程序被加载到内存后，还会在其前方设置一段内存设置代码 (psp) 用于与程序通信，运行时并不会从程序直接开始，而是从 psp 开始

## 数据的存储

对于 x86CPU, 数据在内存中是小端存储
我们规定关于一个地址编号
0x0001->0xFFFF
前为低地址，后为高地址，是按内存编号的方向区分
对于数据 0x1234 (十六进制数据，需要 16 个比特位存储)
需要拆分为两个字节存储

r 注意

在计算机中一个字节的存储可以完整存储，是没有大小端之分的

这个数据需要在两个相邻地址中存储，这就涉及到了谁先谁后的问题。
大端存储：高位数据 0x1200 需要存储在低地址，低位数据 0x34 需要存储在高地址。
小端存储：低位数据存储在低地址，高位数据存储在高地址。

x86CPU 小端存储的数据读入 CPU 寄存器的时候都会自动反转字节

[汇编语言](/tags/%E6%B1%87%E7%BC%96%E8%AF%AD%E8%A8%80/)
