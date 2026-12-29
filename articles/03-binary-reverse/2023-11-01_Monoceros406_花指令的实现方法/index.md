---
title: 花指令的实现方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/11/01/%E8%8A%B1%E6%8C%87%E4%BB%A4%E7%9A%84%E5%AE%9E%E7%8E%B0%E6%96%B9%E6%B3%95
published_at: '2023-11-01'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: '花指令的实现方法简单jmpOD能骗过去，IDA正常识别。 12345__asm{ jmp label1 db junkcode label1:} 多层跳转1234567891011__asm{ jmp label1 db junkcode
  label1: jmp label2 db junkcode'
license: 版权归原作者所有
content_hash: sha256:fe62bd9ea29ebc715e24fb5b8c463180f19d06793ad1d9440d19641ca616fd1f
---

> **原文标题**：花指令的实现方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/11/01/%E8%8A%B1%E6%8C%87%E4%BB%A4%E7%9A%84%E5%AE%9E%E7%8E%B0%E6%96%B9%E6%B3%95>
> **发布日期**：2023-11-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简单jmp

OD能骗过去，IDA正常识别。

```c++
__asm{
    	jmp label1
    	db junkcode
    label1:
}
```

### 多层跳转

```c++
__asm{
        jmp label1
    	db junkcode
    label1:
    	jmp label2
    	db junkcode
    label2:
    	jmp label3
    	db junkcode
    label3:
}
```

## jnx和jx条件跳转

```c++
__asm{
    	jz label1
    	jnz label1
    	db junkcode
    label:
}
```

## 永真条件跳转

```c++
__asm{
        push ebx
        xor ebx,ebx
        test ebx,ebx
        jnz label1
        jz label2
    label1:
        _emit junkcode
    label2:
        pop ebx
}
//...
__asm{
        clc
        jnz label1
        _emit junkcode
    label1:
}
```
