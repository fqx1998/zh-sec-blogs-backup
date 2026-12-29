---
title: BUUCTF-REVERSE
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/buuctf-reverse
published_at: '2024-10-06'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- BUUCTF
- Reverse
- WriteUp
summary: 1.easyre IDA打开 F5得到源码 可以得到源程序的逻辑处理 得到flag{this\ Is\ a\ EaSyRe} 2.reverse1 IDA打开 shift+F12查看字符串 进入right flag的函数模块
  分析函数发现，strncmp是c库函数中用来比较的函数 Line28. if !strncmp
license: 版权归原作者所有
content_hash: sha256:0497e72b5216271af41be8ac0293016802273c2fe7ad258142425f43347cfacc
---

> **原文标题**：BUUCTF-REVERSE
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/buuctf-reverse>
> **发布日期**：2024-10-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1.easyre

- IDA打开
- F5得到源码
- 可以得到源程序的逻辑处理
- 得到flag{this_Is_a_EaSyRe}

## 2.reverse1

- IDA打开
- shift+F12查看字符串
- 进入right flag的函数模块
- 分析函数发现，strncmp是c库函数中用来比较的函数
- `Line28. if ( !strncmp(Str1, Str2, v2) )`
- 当str1与str2相同时输出right flag
- str1是输入，str2是已有字符串
- 双击str2能看见对应的字符串内容{hello_world}
- 继续分析函数

![](./images/01.png)

- 这里对str2进行了变换
- 将111换成了48，即o变为了0，在IDA中点击数字按下R可以转化为字符
- 得到flag{hell0_w0rld}

## 3.reverse2

- IDA打开查字符串直接发现了flag
- 但这肯定不是正确的
- 查看伪c代码，发现对flag进行了替换将i和r换成了1
- 最终得到flag{hack1ng_fo1_fun}

## 4.内涵的软件

- IDA打卡，发现主函数直接返回了另一个函数
- 继续查看内嵌函数
- 发现类似flag的内容，尝试提交，成功
- flag{49d3c93df25caad81232130f3d2ebfad}

![](./images/02.png)

## 5.新年快乐

- 用IDA打卡发现只有两个函数，猜测是套壳了
- 用EXEinfo查看发现有UPX壳
