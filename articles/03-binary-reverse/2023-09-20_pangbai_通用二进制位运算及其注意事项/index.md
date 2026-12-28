---
title: 通用二进制位运算及其注意事项
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/IT/bit
published_at: '2023-09-20'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- IT
- re
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:7c4a77ccbce287a18ed335575ec11c47e77363f71f95f676e793c2f60c12685b
---

> **原文标题**：通用二进制位运算及其注意事项
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/IT/bit>
> **发布日期**：2023-09-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

巩固通用计算机二进制位运算相关内容，增强数据加解密的能力

## 一。位运算的结果与参与运算的变量的符号有关

二进制正负表示方法

- 原码
- 反码
- 补码

这里我们只会用到原码与补码
通用位运算 `& | ^ << >> ~`

### 当有负数参与时

首先进行与正数相同的位运算 (负数都是补码表示的)

#### & | ^

```c
// 进行按位与 & amp;
```

#### <<>>

对于 `<< >>` 移位操作
`<<` 二进制整体左移 (符号位和前面的去掉)，会在低位补 0, 不论正负都一样
`>>` 二进制整体右移

- 对于正数，会在高位补 0
- 对于负数，会在高位补 1

```c
正数右移
```

[IT](/tags/IT/)
 [re](/tags/re/)
