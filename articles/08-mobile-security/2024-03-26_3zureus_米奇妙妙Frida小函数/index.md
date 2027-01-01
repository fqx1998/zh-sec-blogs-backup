---
title: 米奇妙妙Frida小函数
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2024/03/26/%E7%B1%B3%E5%A5%87%E5%A6%99%E5%A6%99Frida%E5%B0%8F%E5%87%BD%E6%95%B0
published_at: '2024-03-26'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- Andriod
- frida
summary: 学学你的
license: 版权归原作者所有
content_hash: sha256:73899cf8c1ae84173310a9dc673899e8006128340844bb7f83a4f73c3a4b70e8
---

> **原文标题**：米奇妙妙Frida小函数
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2024/03/26/%E7%B1%B3%E5%A5%87%E5%A6%99%E5%A6%99Frida%E5%B0%8F%E5%87%BD%E6%95%B0>
> **发布日期**：2024-03-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# TraverseModules

`TraverseModules` 是 Frida 提供的一个用于遍历模块的函数。它接受两个参数：`scope` 和 `callbacks`。

- `scope` 参数指定了遍历的范围，可以是 "single"、"all" 或 "exports"。在这段代码中，使用了 "single"，表示只遍历当前进程加载的模块。
- `callbacks` 参数是一个包含各种回调函数的对象，用于处理遍历过程中的不同事件和结果。这段代码并未提供具体的回调函数，因此默认使用 Frida 的默认回调函数。

EP.

```js
var libil2cpp = TraverseModules('single', {name: 'libil2cpp.so'});
```

通过传递 `{name: 'libil2cpp.so'}` 作为筛选条件，代码指定了要查找的目标模块的名称为 "libil2cpp.so"。
