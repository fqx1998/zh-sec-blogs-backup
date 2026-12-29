---
title: pyc字节码解读 ---- Avengers Assemblewriteup
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/85
published_at: '2022-03-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- Hugo
- FixIt
- Writeup
summary: '##题目名字Avengers Assemble 这是之前MHSCTF的一道题 打开是pyc的字节码文件 ##解读 参考文章 https://www.jianshu.com/p/10e6bc633938 这个程序的逻辑就是 输入flag
  然后把存储的数值格式的数字转成字符进行比较 pwd = input() if (co...'
license: 版权归原作者所有
content_hash: sha256:8db8beb9c5f3a345c163571fb345b3beb4b104285ae2a173dc4c068699951261
---

> **原文标题**：pyc字节码解读 ---- Avengers Assemblewriteup
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/85>
> **发布日期**：2022-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-01-27，文中内容可能已过时。

##题目名字Avengers Assemble
这是之前MHSCTF的一道题
打开是pyc的字节码文件
[![pyc](http://blog.shenghuo2.top/usr/uploads/2022/03/2891499447.png)](http://blog.shenghuo2.top/usr/uploads/2022/03/2891499447.png?size=large)

##解读
参考文章
<https://www.jianshu.com/p/10e6bc633938>
这个程序的逻辑就是 输入flag 然后把存储的数值格式的数字转成字符进行比较

```
pwd = input()
if (compare(pwd)== true)
    print("right")
```

##解析

![QLG%5IX7)~W5WA`0U7[HT66.png](http://blog.shenghuo2.top/usr/uploads/2022/03/901080890.png)

红色为循环标志 这段是把数组中的所有元素 7个为一组
每个数值减去循环i
即第一个数字-0 第二个-1
第八个数字-0
附上exp

```
pwd = [102,109,99,106,127,53,116,95,122,113,120,118,100,55,51,103,57,128]
for i in range(len(pwd)):
    if i in range(7):
        res = pwd[i] - i
        print(chr(res),end = '')
    if i in range(7,14):
        res = pwd[i] - i + 7
        print(chr(res),end = '')
    if i in range(14,21):
        res = pwd[i] - i + 14
        print(chr(res),end = '')
```
