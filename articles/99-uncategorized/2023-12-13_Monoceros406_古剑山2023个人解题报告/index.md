---
title: 古剑山2023个人解题报告
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/13/%E5%8F%A4%E5%89%91%E5%B1%B12023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A
published_at: '2023-12-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 解题报告
summary: 古剑山2023个人解题报告Father&Son打开main程序，发现解密后dump文件。 直接运行后取文件，发现flag输出乱码，但是直接运行会出现前半flag。 仔细看main程序，发现有pokedata行为，但不知道修改内存地址在哪里。
  想到TEA加密处密钥有两个都是0，有些奇怪，更改第四个发现flag。 i ha...
license: 版权归原作者所有
content_hash: sha256:bf47953e22bfb51a4c7bdd942859533aad624afbb2c462a57f87d561a7ea85b2
---

> **原文标题**：古剑山2023个人解题报告
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/13/%E5%8F%A4%E5%89%91%E5%B1%B12023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A>
> **发布日期**：2023-12-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Father&Son

打开main程序，发现解密后dump文件。

直接运行后取文件，发现flag输出乱码，但是直接运行会出现前半flag。

仔细看main程序，发现有pokedata行为，但不知道修改内存地址在哪里。

想到TEA加密处密钥有两个都是0，有些奇怪，更改第四个发现flag。

## i have the flag

打开html输入FAKE-TOKEN失败，审计代码ck函数发现非常可疑，使用exp：

```python
enc=[118, 108, 112, 115, 111, 104, 104, 103, 120, 52, 53, 54]
for i in range(len(enc)):
    print(chr(enc[i]-3),end='')
```

得simpleedu123，得：flag{muWn9NU0H6erBN/w+C7HVg}

## 字节码

```python
#由fjU1MmYyNWcyNmcyOTgyYjY4MTc5NWMzZjc0ZzllNzMyfGhibWc=解密得
s='~552f25g26g2982b681795c3f74g9e732|hbmg'
s=s[::-1]
for i in range(len(s)):
    print(chr(ord(s[i])-1),end='')
```
