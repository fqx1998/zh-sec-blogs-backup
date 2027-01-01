---
title: Ghidra JNI.h 导入
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/ghidra-jni-h-%E5%AF%BC%E5%85%A5
published_at: '2025-02-18'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- Android
- 逆向工程
summary: 笔者环境：MacOS(arm64) / Ghidra 11.3 / NDK 21.4.7075529 File → Parse C Source 然后新建一个空的 Profile 随便个名字并清空一下，然后在 Source files
  to Parse 里加入 NDK 里的 jni.h <NDK PATH>/toolc...
license: 版权归原作者所有
content_hash: sha256:e809f272c612036502365314639ac9c455e355f545838b2588e6da729970b751
---

> **原文标题**：Ghidra JNI.h 导入
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/ghidra-jni-h-%E5%AF%BC%E5%85%A5>
> **发布日期**：2025-02-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 笔者环境：MacOS(arm64) / Ghidra 11.3 / NDK 21.4.7075529

File → Parse C Source 然后新建一个空的 Profile 随便个名字并清空一下，然后在 Source files to Parse 里加入 NDK 里的 jni.h

```
<NDK PATH>/toolchains/llvm/prebuilt/darwin-x86_64/sysroot/usr/include/jni.h
```

直接 Parse to Program cdefs.h 会报错，看起来是这里的 `__SIZE_TYPE__` 宏没定义

![image.png](./images/01.webp)

在 Parse Options 里添加即可

```
-D__SIZE_TYPE__="size_t"
```

最终效果如下图：

![image.png](./images/02.webp)
