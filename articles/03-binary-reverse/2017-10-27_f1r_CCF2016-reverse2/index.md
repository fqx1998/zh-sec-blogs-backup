---
title: CCF2016-reverse2
author: f1r
blog_name: Flier's Blog
blog_url: https://f1r.github.io/
source_url: https://f1r.github.io/2017/10/27/CCF2016-reverse2
published_at: '2017-10-27'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- REVERSE
summary: CCF2016 软件破解2分析 此处代码段有无法解析的指令 程序在输入密码后，用输入的密码作为argv[1]，以原程序的path作为argv[0]开启了新的子线程
license: 版权归原作者所有
content_hash: sha256:ca1ec880da98d6c374e1a0451bf3e6e4b04b303d6609a3449ddfcd57fa9b1e04
---

> **原文标题**：CCF2016-reverse2
> **作者 / 博客**：f1r（[Flier's Blog](https://f1r.github.io/)）
> **原文链接**：<https://f1r.github.io/2017/10/27/CCF2016-reverse2>
> **发布日期**：2017-10-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# CCF2016 软件破解2

## 分析

![](./images/01.png)

此处代码段有无法解析的指令

![](./images/02.png)

程序在输入密码后，用输入的密码作为argv[1]，以原程序的path作为argv[0]开启了新的子线程

![](./images/03.png)

此处向子线程写入了一些数据

![](./images/04.png)

观察其参数，写入子线程的目标目标地址为

![](./images/05.png)

直接手动patch

![](./images/06.png)

反编译后观察加密

![](./images/07.png)

与`wlcome to CFF te`异或后加1

![](./images/08.png)

结果与之比对

![](./images/09.png)

## Decode

```python
xor_str="elcome to CFF te"aim_str = "\x25\x5c\x5c\x2b\x2f\x5d\x19\x36\x2c\x64\x72\x76\x80\x66\x4e\x52"flag = ""print len(xor_str),len(aim_str)for x in range(0,len(xor_str)):    flag += chr(ord(xor_str[x]) ^ ord(aim_str[x]) - 1)print flag
```
