---
title: PWN相关的奇淫技巧
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/pwn/pwn_skill
published_at: '2023-12-23'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:9d4402ef6afd418eb285ddff2da1e66e45f2267c58745cf7f04213e6536133ac
---

> **原文标题**：PWN相关的奇淫技巧
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/pwn/pwn_skill>
> **发布日期**：2023-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

技巧。。学个 pwn 吧

## 启动 shell 的几种方式

- /bin/sh
- $0

## sendline 与 send

sendline 比 send 在数据末尾加一个换行符，在 read 进行输入操作的时候要格外主要 send 和 sendline 的使用时机。
当 read 读取 IO 的字节数量为 40 个时，我们用 sendline 输入了 40 个字符串，但是末尾残留一个换行符，可能会导致下一次 read 直接读取这个缓冲中的换行符导致输入数据错误

[汇编](/tags/%E6%B1%87%E7%BC%96/)
