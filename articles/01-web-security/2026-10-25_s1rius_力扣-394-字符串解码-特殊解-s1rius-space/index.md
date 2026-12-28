---
title: 力扣 394.字符串解码 特殊解 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2025/02/leetcode%20394
published_at: '2026-10-25'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 力扣 394.字符串解码 特殊解
license: 版权归原作者所有
content_hash: sha256:11a71e1e9afa84ab0fd5ae46f732190a07b21f6acc8c0ae5fec651b47fc67422
---

> **原文标题**：力扣 394.字符串解码 特殊解 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2025/02/leetcode%20394>
> **发布日期**：2026-10-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了一种解决力扣394题字符串解码问题的独特方法，该方法不使用传统的辅助栈结构，而是巧妙利用Python的eval函数特性。作者通过将输入字符串转换为有效的Python表达式，直接使用eval函数执行解码操作，简化了传统解法中需要维护栈结构的复杂性。文章展示了如何将不同示例转换为对应的Python表达式，并分析了该方法的时间复杂度和空间复杂度均为O(n)。这种解法体现了Python语言特性的灵活运用，为类似字符串处理问题提供了新的解决思路。

力扣 394.字符串解码 特殊解

[394.字符串解码](https://leetcode.cn/problems/decode-string)

> 一种独创的 不用辅助栈的解(笑)

![lc394-shot](./images/01.webp)

## 思路

不用栈 遍历字符串转 python 表达式 eval 直出

## 解题过程

对于 python，我们可用 eval 函数将一串字符串当作 python 语句直接执行

那么对于四个例子我们可以转换成代码中注释部分的表达式

Python

```python
eval('3*("a") + 2*("bc")')
eval('3*("a"+2*("c"))')
eval('2*("abc")+3*("cd")+"ef"')
eval('"abc"+3*("cd")+"xyz"')
```

## 复杂度

- 时间复杂度: O(n)
- 空间复杂度: O(n)

## Code

Python

```python
class Solution:
    def decodeString(self, s: str) -> str:
        func = '' # 用于存表达式
        for i in range(len(s)):
            if s[i].isdigit():
                if i > 0 and not s[i - 1].isdigit():
                    func += "+"
                func += s[i]
            elif s[i] == "[":
                func += "*("
            elif s[i] == "]":
                func += ")"
                if i < len(s) - 1 and s[i + 1] != "]" and not s[i + 1].isdigit():
                    func += "+"
            else:
                if i == 0 or not s[i - 1].isalpha():
                    func += '"'
                func += s[i]
                if i == len(s) - 1 or not s[i + 1].isalpha():
                    func += '"'
        print(func)
        return eval(func)
```

[#leetcode](/tags/leetcode/) [#算法](/tags/%E7%AE%97%E6%B3%95/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2025/02/leetcode%20394/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
