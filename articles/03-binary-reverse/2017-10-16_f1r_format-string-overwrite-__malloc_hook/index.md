---
title: format string overwrite __malloc_hook
author: f1r
blog_name: Flier's Blog
blog_url: https://f1r.github.io/
source_url: https://f1r.github.io/2017/10/16/format-string-overwrite-malloc-hook
published_at: '2017-10-16'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- PWN
- FORMAT STRING
summary: format string & reload & __malloc_hookWhen we can use format string to write our data to any address, this elf file
  is marked as reload. So we can’t easily writ...
license: 版权归原作者所有
content_hash: sha256:b3a8030baee08b6e3bbb0c32c51226cea093240cdc67716594ff201579d74fcf
---

> **原文标题**：format string overwrite __malloc_hook
> **作者 / 博客**：f1r（[Flier's Blog](https://f1r.github.io/)）
> **原文链接**：<https://f1r.github.io/2017/10/16/format-string-overwrite-malloc-hook>
> **发布日期**：2017-10-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

---

## format string & reload & __malloc_hook

When we can use **format string** to write our data to any address, this elf file is marked as reload. So we can’t easily write our data to got table to control the ip.

We can still control the ip by writing data to the address of **__malloc_hook** in glibc.

*Does **printf** function call **malloc**?*

- *When we use **printf** and the **format string** cantains ‘%**WIDTH**s’ and the **WIDTH** is over 32 bytes, **printf** will call malloc to allocate more memory for itself.*

*How to use **printf**‘s calling **malloc**?*

- When we know the base address of **glibc**, we can write our data to libc.
- When we overwrite **__malloc_hook** in glibc, we can control the flow of **malloc** function.
- We can use **format string** to
- - write “/bin/sh” on the address in r/w segment
- - write the address of **system** in glibc on the address of **__malloc_hook**
- - use ‘%**WIDTH**s’ (**WIDTH** is the address of ‘/bin/sh’ **minus 32**) to call **malloc** while **__malloc_hook** is the address of system.Due to that the first parameter of **malloc** is the **size** we need and the first parameter of **system** is the address of the **cmd** we call **system(cmd)**, we successfully execute the cmd like ‘/bin/sh’.
