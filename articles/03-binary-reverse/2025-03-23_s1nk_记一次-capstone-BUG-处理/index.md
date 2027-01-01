---
title: 记一次 capstone BUG 处理
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/%E8%AE%B0%E4%B8%80%E6%AC%A1-capstone-bug-%E5%A4%84%E7%90%86
published_at: '2025-03-23'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 踩坑
- 逆向工程
summary: 最近在使用 angr 搞一些东西，在 angr 所依赖的 capstone 5.x 版本(图中使用的是截止本文发表时 capstone 的 5.x 版本的最新版 5.0.6) 中发现了一个 capstone 的问题。 问题如下图所示
  显然，这条指令读取的是 W27 和 W8，写的是 NZCV (标志寄存器)，但是 re...
license: 版权归原作者所有
content_hash: sha256:76f945d59eb1bb5cfd08af34b1a3abbeb626e5e56f06fb71eb8008861b1c13ba
---

> **原文标题**：记一次 capstone BUG 处理
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/%E8%AE%B0%E4%B8%80%E6%AC%A1-capstone-bug-%E5%A4%84%E7%90%86>
> **发布日期**：2025-03-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在使用 angr 搞一些东西，在 angr 所依赖的 capstone 5.x 版本(图中使用的是截止本文发表时 capstone 的 5.x 版本的最新版 5.0.6) 中发现了一个 capstone 的问题。

问题如下图所示

![image.png](./images/01.webp)

![image.png](./images/02.webp)

显然，这条指令读取的是 W27 和 W8，写的是 NZCV (标志寄存器)，但是 regs_access 的返回是读了 W8 写了 W27 和 NZCV。

```
Registers read: w8
Registers modified: nzcv w27
```

查找相关 issues 发现了一个 2020 的 issues

<https://github.com/capstone-engine/capstone/issues/1653>

并且在 2021 已经合并了

<https://github.com/capstone-engine/capstone/pull/1655>

就在我摸不到头脑的时候，突然注意到

![image.png](./images/03.webp)

next 是 6.x 的分支，也就是说这个bug确实修了但是 5.x 没修。

看了一下 commit ，改动也很简单。

![image.png](./images/04.webp)

在 `printOperand` 函数里对着改一下即可，然后编译一个动态链接库替换进去。

```cpp
cmake -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=ON
cmake --build build
cp libcapstone.dylib  /Users/gaoyucan/.pyenv/versions/3.10.15/lib/python3.10/site-packages/capstone/lib/
```

![image.png](./images/05.webp)
