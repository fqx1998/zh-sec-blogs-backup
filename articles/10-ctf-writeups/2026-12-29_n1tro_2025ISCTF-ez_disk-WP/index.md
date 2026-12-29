---
title: 2025ISCTF ez_disk WP
author: n1tro
blog_name: n1troの小破站
blog_url: https://www.n1tro.site/
source_url: https://www.n1tro.site/ctf/42.html
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 题目描述：xx警方在翻斗小区抓捕了嫌疑人，并扣押了电脑里一个奇怪的虚拟磁盘，里面藏了犯罪嫌疑人的奇妙资料，运用所学尝试破解吧。考点：磁盘取证分析，零宽隐写 附件打开是一个虚拟磁盘文件，用dis...
license: 版权归原作者所有
content_hash: sha256:eeeda28bc076762192f7c5619b734e8f3a8a06415889ac38571715a3f5d04b84
---

> **原文标题**：2025ISCTF ez_disk WP
> **作者 / 博客**：n1tro（[n1troの小破站](https://www.n1tro.site/)）
> **原文链接**：<https://www.n1tro.site/ctf/42.html>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

题目描述：xx警方在翻斗小区抓捕了嫌疑人，并扣押了电脑里一个奇怪的虚拟磁盘，里面藏了犯罪嫌疑人的奇妙资料，运用所学尝试破解吧。

考点：磁盘取证分析，零宽隐写
附件打开是一个虚拟磁盘文件，用diskgenius打开看看，可以得到一个加密压缩包，但是没有密码，也不是伪加密，常规爆破也没有结果

![](./images/01.webp)

根据题目描述去手工分析一下这个vmdk，可以在文件末尾发现有疑似倒序的jpg文件头

![](./images/02.webp)

并且上拉可以发现有提示：what do you think the bytes below?

![](./images/03.webp)

将提示下的数据提取出来倒序输出一下，可以发现文件尾部跟的是txt文档，夹着零宽字符，提取出来另存成txt，复制内容把隐写的零宽提出来获取压缩包密码，解开后即可获取flag

![](./images/04.webp)

![](./images/05.png)

![](./images/06.webp)

注意这里汉字编码用的utf-8，不换的话看的不明显。

![](./images/07.webp)

![](./images/08.webp)

![](./images/09.webp)

![](./images/10.webp)
