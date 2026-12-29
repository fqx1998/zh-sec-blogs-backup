---
title: Python 跳出多层循环
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/python-break-nested-loops
published_at: '2014-03-13'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:9d347a1a189b7901b0039755d60748d7457660d8b08cf07a5206ec26df4bf3c6
---

> **原文标题**：Python 跳出多层循环
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/python-break-nested-loops>
> **发布日期**：2014-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2014-03-13 00:54
更新时间: 2014-03-13 00:54

Python 本身没有 `break n` 和 `goto` 的语法，这也造成了 Python 难以跳出多层（特定层数）循环。下面是几个跳出多层（特定层数）循环的 tip。

## 自定义异常

```python
class getoutofloop(Exception):
    pass

try:
    for i in range(5):
        for j in range(5):
            for k in range(5):
                if i == j == k == 3:
                    raise getoutofloop()
                else:
                    print i, '----', j, '----', k
except getoutofloop:
    pass
```

## 封装为函数 return

```python
def test():
    for i in range(5):
        for j in range(5):
            for k in range(5):
                if i == j == k == 3:
                    return
                else:
                    print i, '—-', j, '—-', k

test()
```

## `for … else …` 用法

上面的两种都是只能跳出多层而不能跳出特定层数的循环，接下来的这个正是为了跳出特定层数的循环。

```python
for i in range(5):
    for j in range(5):
        for k in range(5):
            if i == j == k == 3:
                break
            else:
                print i, '—-', j, '—-', k
        else:
            continue
        break
    else:
        continue
    break
```
