---
title: 2024 长城杯铁人三项半决赛第二赛区 wp | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2024/05/awdwp
published_at: '2024-05-16'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 2024 长城杯铁人三项半决赛第二赛区 wp (未整理完)
license: 版权归原作者所有
content_hash: sha256:abff3587b8058d9949c99af6a2e968b04c5b8ae3ddaa366cd80709564c8d60ff
---

> **原文标题**：2024 长城杯铁人三项半决赛第二赛区 wp | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2024/05/awdwp>
> **发布日期**：2024-05-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章主要介绍了在长城杯铁人三项比赛中的CFS和AWD两个项目的安全漏洞及修复方法。在CFS项目中，发现了备份文件泄露和流量包明文的问题，以及web目录下的rce漏洞；在AWD项目中，则针对PHP和Java项目提出了具体的修复方案，包括路径穿越和命令执行漏洞的修复。这些安全问题对于比赛的安全性和公平性具有重要意义，及时修复漏洞有助于保障赛事的正常进行。

2024 长城杯铁人三项半决赛第二赛区 wp

(未整理完)

## CFS

#### misc1

备份文件泄露

下载后是流量包

流量包存在明文 flag

（这里可能是非预期，预期是 aes 破解到 test 密码后，有个页面有个 flag）

![image-20240421174259759](./images/01.webp)

#### misc2

流量里还有一个 flag.zip

导出后

爆破得密码为 123456

#### web

存在 rce 查看解析目录后 echo 一句话木马进去

连接后 cat /flag 啥啥啥.txt

flag get

![屏幕截图 2024-04-21 175236](./images/02.webp)

## AWD

题目附件备份：

[php](/files/php.7z)

[java1](/files/jsp.7z)

[java2](/files/java.7z)

#### php

hook 流量发现一个 php 路径穿越

`/frontend/ajax/getfile?file=../../../../../../flag.txt`

修复：

将/和.等用于路径穿越的字符过滤置空

![image-20240421182144415](./images/03.webp)

#### java1

一个 java

`/forget.jsp?cmd1=cat+/flag.txt`

修复 把 cmd1 字段改成复杂密码 使攻击者无法连接

![image-20240421182841159](./images/04.webp)

[#awd](/tags/awd/) [#长城杯](/tags/%E9%95%BF%E5%9F%8E%E6%9D%AF/) [#铁人三项](/tags/%E9%93%81%E4%BA%BA%E4%B8%89%E9%A1%B9/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2024/05/awdwp/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
