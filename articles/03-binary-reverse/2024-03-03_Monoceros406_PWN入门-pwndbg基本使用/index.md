---
title: PWN入门-pwndbg基本使用
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/03/PWN%E5%85%A5%E9%97%A8-pwndbg%E5%9F%BA%E6%9C%AC%E4%BD%BF%E7%94%A8
published_at: '2024-03-03'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- PWN
summary: 'PWN入门-pwndbg基本使用1234567891011121314151617181920212223file attachment #打开程序attachmentrun #从头开始运行start #运行到入口点 一般为mainb
  *地址 #某地址下断点b main #某符号下断点n #步过s #单步c #断点后运...'
license: 版权归原作者所有
content_hash: sha256:bc9cb402187531fd7a0a4a4067b6fc9931f0a7cee6684347925e7024c7cbada1
---

> **原文标题**：PWN入门-pwndbg基本使用
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/03/PWN%E5%85%A5%E9%97%A8-pwndbg%E5%9F%BA%E6%9C%AC%E4%BD%BF%E7%94%A8>
> **发布日期**：2024-03-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```bash
file attachment #打开程序attachment
run #从头开始运行
start #运行到入口点 一般为main
b *地址 #某地址下断点
b main #某符号下断点
n #步过
s #单步
c #断点后运行
i b #查看已有断点
i r #查看所有寄存器的值
stack 20 #查看20层栈
disass main #反汇编符号
p *地址 #查看某地址的值
p &func #查看某符号函数的地址
set *地址=值 #将某地址处改值
d b 断点编号 #删除某断点
disable b 断点编号 #禁用某断点
enable b 断点编号 #启用某断点
r<payload.dat #程序标准输入从文件payload.dat输入
x/20i $rip #查看从寄存器rip指向的地址开始20条汇编指令
x/20g 地址 #查看地址内容 20行 每行8字节
search xxx #查找某内容地址
distance 地址 地址 #计算俩地址距离
```
