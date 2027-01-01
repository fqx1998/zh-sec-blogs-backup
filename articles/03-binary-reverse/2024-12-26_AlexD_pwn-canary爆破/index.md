---
title: 'pwn: canary爆破'
author: AlexD
blog_name: Alex
blog_url: https://alexdkfighter.github.io/
source_url: https://alexdkfighter.github.io/2024/12/27/pwn/canary%E7%88%86%E7%A0%B4
published_at: '2024-12-26'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- pwn基础
summary: canary爆破原理 对于Canary，虽然每次进程重启后Canary不同，但是同一个进程中的不同线程的Cannary是相同的，并且通过fork函数创建的子进程中的canary也是相同的，因为fork函数会直接拷贝父进程的内存。而且fork在canary报错之后会重新运行，不会改变canary。
  所以见到fork大概率...
license: 版权归原作者所有
content_hash: sha256:c80c71088dccb82756f837ae98b7104e68e8c5ffcc4efdc23041b9c47d830381
---

> **原文标题**：pwn: canary爆破
> **作者 / 博客**：AlexD（[Alex](https://alexdkfighter.github.io/)）
> **原文链接**：<https://alexdkfighter.github.io/2024/12/27/pwn/canary%E7%88%86%E7%A0%B4>
> **发布日期**：2024-12-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## canary爆破原理

对于Canary，虽然每次进程重启后Canary不同，但是同一个进程中的不同线程的Cannary是相同的，并且通过fork函数创建的子进程中的canary也是相同的，因为fork函数会直接拷贝父进程的内存。而且fork在canary报错之后会重新运行，不会改变canary。
所以见到fork大概率是canary爆破的问题。
fork即子线程创建函数：

- 在父进程中，返回新创建的子进程的PID。
- 在子进程中，返回0。
- 如果发生错误，`fork` 返回-1，父进程会获得一个负值。

## 题目示例

我们用NewStar的题目来做示例。[ezcanary](https://github.com/alexdkfighter/CTFblog-challenge/tree/main/canary)
[![2024-12-27-110419.png](./images/01.webp)](https://postimg.cc/V0q6gt2x)
可以发现源代码中有fork，且有canary。
我们需要用while来反复使用fork来爆破canary。
所以我们用for循环，在子线程中修改canary的一个字节的值，如果修改错误，会报错，但不会影响父线程。而且有while，所以可以无限制的尝试。

在脚本中正是用aaa函数爆破一个字节的canary。
用bbb完成循环，爆破canary。
而getshell是已有的后门函数。
p64(0)则还是为了添加一个0x8，移动到ret。
当爆破完了之后，输入cat flag跳出循环。
