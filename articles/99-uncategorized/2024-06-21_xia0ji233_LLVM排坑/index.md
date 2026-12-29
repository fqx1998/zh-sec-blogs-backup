---
title: LLVM排坑
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2024/06/21/LLVM%E6%8E%92%E5%9D%91
published_at: '2024-06-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 记录一下LLVM踩的坑
license: 版权归原作者所有
content_hash: sha256:e9ff0be76216be189fc54f83ef07158639e92576b0ca128662d5173daccad80c
---

> **原文标题**：LLVM排坑
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2024/06/21/LLVM%E6%8E%92%E5%9D%91>
> **发布日期**：2024-06-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

记录一下LLVM踩的坑

LLVM遇到什么坑都更新在这里，防止其它师傅踩&二次自己踩。

## ConstantFP

在测试 OLLVM BogusControlFlow 的代码的时候遇到了下面两条指令：

```c++
Value *LHS = ConstantFP::get(Type::getFloatTy(F.getContext()), 1.0);
Value *RHS = ConstantFP::get(Type::getFloatTy(F.getContext()), 1.0);
```

直接会被阻塞，运行起来看上去像死循环了一样。原理还没弄清楚，暂时可行的方法就是不使用 ConstantFP 而是使用 ConstantInt 去构造不透明谓词[1]。

## 参考文献

- [1]：<http://www.qfrost.com/posts/llvm/llvmollvm%E6%8E%92%E5%9D%91%E4%BC%98%E5%8C%96/>
