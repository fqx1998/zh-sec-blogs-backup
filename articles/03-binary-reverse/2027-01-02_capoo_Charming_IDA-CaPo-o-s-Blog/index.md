---
title: Charming_IDA CaPoωo's Blog
author: capoo
blog_name: CaPoωo's Blog
blog_url: https://capoo.me/
source_url: https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-reverse/charmingida
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: Charming_IDA 打开，之后找到入口： ​ 然后找到main 很明显这里在获取输入了之后 调用了change函数，之后把change出来的东西交给check去比较 看change： 逐个字符遍历过去ASCII码-1 然后交给check检查，看看是否相等
  这个 UHC@QzHC@0rm/...
license: 版权归原作者所有
content_hash: sha256:3991bb4b0ebf8a56a805f09e120b5232467cdd3f209e75654517ecb6989f1aef
---

> **原文标题**：Charming_IDA CaPoωo's Blog
> **作者 / 博客**：capoo（[CaPoωo's Blog](https://capoo.me/)）
> **原文链接**：<https://capoo.me/ctf/hgame-mini-2025/hgame-mini-2025-reverse/charmingida>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Charming_IDA

打开，之后找到入口：
​

![Charming_IDA](./images/01.webp)

然后找到main

![Charming_IDA](./images/02.webp)

很明显这里在获取输入了之后 调用了change函数，之后把change出来的东西交给check去比较

看change：

![Charming_IDA](./images/03.webp)

逐个字符遍历过去ASCII码-1

然后交给check检查，看看是否相等

![Charming_IDA](./images/04.webp)

这个 UHC@QzHC@0rm/s^b/lo0dw2c| 就是-1之后的结果

构造payload

```python
cipher = "UHC@QzHC@^0r^m/s^b/lo0dw2c|"
flag = "".join(chr(ord(c) + 1) for c in cipher)
print("Correct input should be:", flag)
```

flag VIDAR{IDA_1s_n0t_c0mp1ex3d}

‍

‍

运行断点调试 发现程序运行的时候 aGZLzLgVlxvjgZL 从G`Lz`​Lg{vLxvjG`Lz`​Lg{vLxvjxvj22 变成了 This_is_the_keyThis_is_the_keykey!!

这是为什么呢？

找到相关的字符串 设置断点 并动态调试

![Charming_IDA](./images/05.webp)

![Charming_IDA](./images/06.webp)
