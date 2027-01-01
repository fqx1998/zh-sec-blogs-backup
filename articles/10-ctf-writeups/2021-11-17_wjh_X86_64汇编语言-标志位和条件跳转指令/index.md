---
title: X86_64汇编语言：标志位和条件跳转指令
author: wjh
blog_name: WJH's Blog
blog_url: https://blog.wjhwjhn.com/
source_url: https://blog.wjhwjhn.com/posts/x86_64%E6%B1%87%E7%BC%96%E8%AF%AD%E8%A8%80%E6%A0%87%E5%BF%97%E4%BD%8D%E5%92%8C%E6%9D%A1%E4%BB%B6%E8%B7%B3%E8%BD%AC%E6%8C%87%E4%BB%A4
published_at: '2021-11-17'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Pwn
- CTF
summary: 这几个东西，当初学汇编的时候没咋认真看，今天整理一下。 在 RE 的 VM 里或者 PWN 的 Fix 里用到都蛮多的。 标志位 进位标志 CF (Carry Flag) 零标志 ZF (Zero Flag) 符号标志 SF
  (Sign Flag) 奇偶标志 PF（Parity Flag） 溢出标志 OF (Overf...
license: 版权归原作者所有
content_hash: sha256:7f9493c07e7e87e85c847f5752e6d9f469d496b52c77ea08fc1cbeb52f6d6197
---

> **原文标题**：X86_64汇编语言：标志位和条件跳转指令
> **作者 / 博客**：wjh（[WJH's Blog](https://blog.wjhwjhn.com/)）
> **原文链接**：<https://blog.wjhwjhn.com/posts/x86_64%E6%B1%87%E7%BC%96%E8%AF%AD%E8%A8%80%E6%A0%87%E5%BF%97%E4%BD%8D%E5%92%8C%E6%9D%A1%E4%BB%B6%E8%B7%B3%E8%BD%AC%E6%8C%87%E4%BB%A4>
> **发布日期**：2021-11-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-05-17，文中内容可能已过时。

这几个东西，当初学汇编的时候没咋认真看，今天整理一下。

在 RE 的 VM 里或者 PWN 的 Fix 里用到都蛮多的。

## 标志位

1. 进位标志 CF (Carry Flag)
2. 零标志 ZF (Zero Flag)
3. 符号标志 SF (Sign Flag)
4. 奇偶标志 PF（Parity Flag）
5. 溢出标志 OF (Overflow Flag)
6. 辅助进位标志 AF(Auxiliary Flag)
7. 方向标志 DF(Direction Flag)
8. 中断允许标志 IF(Interrupt Flag)
9. 陷阱标志 TF(Trap Flag)

## 条件跳转指令表

| 指令助记符 | 检查标记位 | 说明 | 比较类型 |
| --- | --- | --- | --- |
| JZ | ZF == 1 | 等于 0 则跳转 | 无符号比较 |
| JE | ZF == 1 | 相等则跳转 | 无符号比较 |
| JNZ | ZF == 0 | 不等于 0 则跳转 | 无符号比较 |
| JNE | ZF == 0 | 不相等则跳转 | 无符号比较 |
| JS | SF == 1 | 符号为负则跳转 | 有符号比较 |
| JNS | SF == 0 | 符号为正则跳转 | 有符号比较 |
| JP/JPE | PF == 1 | “1”的个数为偶数则跳转 | 无符号比较 |
| JNP/JPO | PF == 0 | “1”的个数为奇数则跳转 | 无符号比较 |
| JO | OF == 1 | 溢出则跳转 | 有符号比较 |
| JNO | OF == 0 | 无溢出则跳转 | 有符号比较 |
| JC | CF == 1 | 进位则跳转 | 无符号比较 |
| JB | CF == 1 | 小于则跳转 | 无符号比较 |
| JNAE | CF == 1 | 不大于则跳转 | 无符号比较 |
| JNB | CF == 0 | 不小于则跳转 | 无符号比较 |
| JAE | CF == 0 | 大于等于则跳转 | 无符号比较 |
| JBE | CF == 1 or ZF == 1 | 小于等于则跳转 | 无符号比较 |
| JNA | CF == 1 or ZF == 1 | 不大于则跳转 | 无符号比较 |
| JNBE | CF == 0 or ZF == 0 | 不小于则跳转 | 无符号比较 |
| JA | CF == 0 or ZF == 0 | 大于则跳转 | 无符号比较 |
| JL | SF != OF | 小于则跳转 | 有符号比较 |
| JNGE | SF != OF | 不大于则跳转 | 有符号比较 |
| JNL | SF == OF | 不小于则跳转 | 有符号比较 |
| JGE | SF == OF | 大于等于则跳转 | 有符号比较 |
| JLE | ZF != OF or ZF == 1 | 小于等于则跳转 | 有符号比较 |
| JNG | ZF != OF or ZF == 1 | 不小于则跳转 | 有符号比较 |
| JNLE | SF == OF and ZF == 0 | 不小于等于则跳转 | 有符号比较 |
| JG | SF == OF and ZF == 0 | 大于则跳转 | 有符号比较 |
